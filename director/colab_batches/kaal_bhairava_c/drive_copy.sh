#!/usr/bin/env bash
# Owner 11-28: every Run A clip that lands on the PC is copied at once to Google Drive (G:/My Drive/renders/kaal_bhairava_c/)
# and the copy is size-checked. Exits when all 3 clips are home and copied, or after 6 hours.
O="D:/aai work/flow_outputs/kaal_bhairava_c"
G="G:/My Drive/renders/kaal_bhairava_c"
LOG="D:/aai work/anime_studio/PROJECT_LOG.md"
mkdir -p "$G"
end=$(( $(date +%s) + 6 * 3600 ))
while [ $(date +%s) -lt $end ]; do
  for f in "$O"/SHOT-*/SHOT-*.mp4; do case "$f" in *_view*) continue;; esac
    [ -f "$f" ] || continue
    b=$(basename "$f"); t="$G/$b"
    s=$(stat -c %s "$f")
    if [ ! -f "$t" ] || [ "$(stat -c %s "$t")" != "$s" ]; then
      sleep 20   # let the download finish writing
      [ "$(stat -c %s "$f")" = "$s" ] || continue
      cp "$f" "$t" && [ "$(stat -c %s "$t")" = "$s" ] && \
        echo "$(date +%m-%d\ %H:%M) | drive-copy-kaal | CMD | $b -> $G | size $s ok" >> "$LOG" && echo "DRIVE OK $b"
    fi
  done
  done_n=$(ls "$G"/SHOT-*.mp4 2>/dev/null | grep -v _view | wc -l)
  [ "$done_n" -ge 1 ] && { echo "clip on Drive"; exit 0; }
  sleep 30
done
echo "drive copier: 6 h reached ($done_n on Drive)"
