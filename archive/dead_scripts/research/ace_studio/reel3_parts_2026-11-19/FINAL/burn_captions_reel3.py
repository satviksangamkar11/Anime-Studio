"""Reel 3 burned captions, same locked style as Reel 2 v4 (burn_captions_reel1_style.py): Baloo 2 ExtraBold white,
black outline, green #3CFF4E word pop, cards 4 (en) / 3 (hi) words, centre (510,1290). Text = ElevenLabs final takes
(selected_*.json), 002S not in video. Line times = word alignment on the owner's final exports.
Usage: python burn_captions_reel3.py [--preview]"""
import sys, subprocess, runpy
from pathlib import Path
sys.path.insert(0, "D:/aai work/anime_studio_merge/director")
import build_final_reel as bfr  # noqa: E402
bfr.CAPTION_FONT, bfr.CAPTION_FONT_FILE = "CapBaloo2 XB", "CapBaloo2_XB.ttf"
HERE = Path(__file__).parent; CAP = HERE / "captions"
SRC = Path("G:/My Drive/Kalika puran/Reel 3 FINAL (2026-11-20)/export (full quality videos)")
D = runpy.run_path(sys.argv[sys.argv.index("--lines") + 1]) if "--lines" in sys.argv else None
def ass_for(lang, rows):
    fits = bfr.caption_fits(CAP / bfr.CAPTION_FONT_FILE, lang)
    cues = [c for a, b, t in rows for c in bfr.word_cues(t, a, b, lang, fits)]
    out = CAP / f"reel3_{lang}.ass"; out.write_text(bfr.caption_ass(cues, lang, CAP), encoding="utf-8"); return out
if __name__ == "__main__":
    preview = "--preview" in sys.argv
    for lang, t in (("en", 70.0), ("hi", 70.0)):
        ass = ass_for(lang, D[lang.upper()])
        src = SRC / f"FINAL_REEL3_{lang.upper()}_1080p_FINAL.mp4"
        vf = f"ass={ass.name}:fontsdir=.:shaping=complex"
        if preview:
            cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-copyts", "-i", str(src), "-vf", vf, "-frames:v", "1", f"prev_{lang}.png"]
        else:
            cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(src), "-vf", vf, "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                   "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(HERE / f"export_captioned/FINAL_REEL3_{lang.upper()}_captioned.mp4")]
        subprocess.run(cmd, check=True, cwd=CAP); print(lang, "done")
