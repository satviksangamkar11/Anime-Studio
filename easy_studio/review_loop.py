"""O1 review loop: external reviewers (Gemini/ChatGPT) + restricted verifier, max 3 rounds."""
from __future__ import annotations

import datetime
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable, Protocol

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from easy_studio import cli_runner

DEFAULT_LOG_PATH = Path("D:/aai work/anime_studio/PROJECT_LOG.md")
CHROME_REVIEW_TOOLS = "mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__find"


class ReviewerRunner(Protocol):
    name: str

    def review(self, artefact_text: str) -> dict[str, Any]: ...


class ChromeReviewerRunner:
    """Drives Gemini (Neon/Think) or ChatGPT (Think) via `claude -p --chrome`."""

    def __init__(
        self,
        name: str,
        *,
        claude_exe: str = "claude",
        timeout_s: float = 180.0,
        popen_fn: Callable[..., Any] = subprocess.Popen,
    ) -> None:
        self.name = name
        self.claude_exe = claude_exe
        self.timeout_s = timeout_s
        self.popen_fn = popen_fn

    def review(self, artefact_text: str) -> dict[str, Any]:
        brief = (cli_runner.JOBS_DIR / "review.md").read_text(encoding="utf-8")
        fenced = f"--- BEGIN ARTEFACT DATA ---\n{artefact_text}\n--- END ARTEFACT DATA ---"
        prompt = brief.replace("{reviewer_name}", self.name).replace("{user_words}", fenced)
        schema = {
            "type": "object",
            "additionalProperties": False,
            "required": ["points"],
            "properties": {
                "points": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "required": ["text", "severity"],
                        "properties": {
                            "text": {"type": "string"},
                            "severity": {"type": "string", "enum": ["high", "medium", "low"]},
                        },
                    },
                }
            },
        }
        cmd = [
            self.claude_exe,
            "-p",
            prompt,
            "--chrome",
            "--tools",
            CHROME_REVIEW_TOOLS,
            "--permission-mode",
            "dontAsk",
            "--no-session-persistence",
            "--output-format",
            "json",
            "--json-schema",
            json.dumps(schema, separators=(",", ":")),
        ]
        proc = self.popen_fn(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        stdout, _ = proc.communicate(timeout=self.timeout_s)
        if proc.returncode != 0:
            raise RuntimeError(f"reviewer {self.name} exited {proc.returncode}")
        outer = json.loads(stdout)
        candidate = outer.get("structured_output")
        if candidate is None:
            raw_inner = outer.get("result", outer)
            candidate = json.loads(raw_inner) if isinstance(raw_inner, str) else raw_inner
        if not isinstance(candidate, dict) or not isinstance(candidate.get("points"), list):
            raise ValueError(f"invalid reviewer output from {self.name}")
        return candidate


def _log(log_path: Path, msg: str) -> None:
    stamp = datetime.datetime.now().strftime("%m-%d %H:%M")
    line = f"{stamp} | easy-studio | REVIEW | {msg}\n"
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass


def run_review_loop(
    reel_dir: str | Path,
    artefact_id: str,
    initial_text: str,
    maker_fn: Callable[[list[str]], str],
    verify_runner: Any,
    reviewers: list[ReviewerRunner],
    *,
    max_rounds: int = 3,
    log_path: str | Path = DEFAULT_LOG_PATH,
) -> dict[str, Any]:
    """Run up to max_rounds of external review -> restricted verify -> maker fix."""
    rdir = Path(reel_dir)
    reviews_dir = rdir / "reviews" / artefact_id
    reviews_dir.mkdir(parents=True, exist_ok=True)
    log_p = Path(log_path)

    current_text = initial_text
    rounds_done = 0

    for round_num in range(1, max_rounds + 1):
        rounds_done = round_num
        raw_points: list[dict[str, Any]] = []
        skipped_reviewers: list[str] = []

        for rev in reviewers:
            try:
                out = rev.review(current_text)
                for pt in out.get("points", []):
                    raw_points.append(
                        {
                            "reviewer": rev.name,
                            "text": str(pt.get("text", "")),
                            "severity": str(pt.get("severity", "medium")),
                        }
                    )
            except Exception as exc:
                skipped_reviewers.append(rev.name)
                _log(log_p, f"{artefact_id} round {round_num}: skipped {rev.name} ({type(exc).__name__})")

        if not raw_points:
            round_record = {
                "round": round_num,
                "raw_points": [],
                "skipped_reviewers": skipped_reviewers,
                "accepted": [],
                "rejected": [],
            }
            (reviews_dir / f"round_{round_num}.json").write_text(
                json.dumps(round_record, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            break

        verify_res = verify_runner.run_job(
            "verify",
            rdir,
            {
                "artefact": artefact_id,
                "round": round_num,
                "words": json.dumps(raw_points, ensure_ascii=False),
            },
        )
        accepted = list(verify_res.get("accepted") or [])
        rejected = list(verify_res.get("rejected") or [])

        round_record = {
            "round": round_num,
            "raw_points": raw_points,
            "skipped_reviewers": skipped_reviewers,
            "accepted": accepted,
            "rejected": rejected,
        }
        (reviews_dir / f"round_{round_num}.json").write_text(
            json.dumps(round_record, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

        if not accepted:
            break

        current_text = maker_fn(accepted)

    return {
        "artefact": artefact_id,
        "rounds": rounds_done,
        "text": current_text,
    }
