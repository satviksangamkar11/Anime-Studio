#!/usr/bin/env bash
# Owner 12-01: Kaal Bhairava part C draft, G4 and A100 tried in parallel; G4 priority, A100 fine if it comes first. usage: loop_par.sh A100 | G4
# Each GPU has its own batch copy (own session name). The first session that is READY writes the flag and runs;
# the other loop stops; if it also got a session, it kills its runner and stops that session at once.
G=$1
if [ "$G" = A100 ]; then B=kaal_bhairava_c; else B=kaal_bhairava_cg; fi
S=$(echo "$B" | tr '_' '-')
export TEMP="D:/aai work/tmp_build" TMP="D:/aai work/tmp_build"
O="D:/aai work/flow_outputs/kaal_bhairava_c"; mkdir -p "$O"
FLAG="$O/kaal_GPU_STARTED.txt"
LOG="D:/aai work/anime_studio/PROJECT_LOG.md"
cd "D:/aai work/anime_studio_merge/director" || exit 1
n=1
while [ $n -le 600 ]; do
  [ -f "$FLAG" ] && { echo "$G: other GPU started ($(cat "$FLAG")), stopping"; exit 0; }
  L="$O/kaal_${G}_$n.log"
  python run_colab_batch.py $B --results "$O" --gpu $G --min-free-gb 1 \
    --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 10800 --max-batch-seconds 11400 \
    --no-qa --owner-waives-canary --go > "$L" 2>&1 &
  P=$!
  while kill -0 $P 2>/dev/null; do
    if grep -q "Session READY" "$L"; then
      # owner 11-28: if both are assigned, G4 wins. A100 waits 90 s before claiming; G4 claims at once and may take over an A100 flag.
      if [ "$G" = A100 ] && [ ! -f "$FLAG" ] && [ -z "$A100_WAITED" ]; then sleep 90; A100_WAITED=1; continue; fi
      if [ "$G" = G4 ] && [ -f "$FLAG" ] && grep -q "^A100 " "$FLAG" && [ $(( $(date +%s) - $(stat -c %Y "$FLAG") )) -lt 300 ] && [ -z "$G4_TOOK" ]; then rm -f "$FLAG"; G4_TOOK=1; fi
      if [ ! -f "$FLAG" ]; then
        echo "$G try $n $(date +%H:%M)" > "$FLAG"
        echo "$(date +%m-%d\ %H:%M) | loop-par-kaal-$G | CMD | kaal $G try $n | GPU ASSIGNED, run started" >> "$LOG"
      elif ! grep -q "^$G " "$FLAG"; then
        kill $P 2>/dev/null; sleep 5; colab stop -s "$S" >> "$L" 2>&1
        echo "$(date +%m-%d\ %H:%M) | loop-par-kaal-$G | CMD | kaal $G try $n | duplicate session stopped (other GPU won)" >> "$LOG"
        exit 0
      fi
    fi
    sleep 10
  done
  wait $P; rc=$?
  echo "rc=$rc" >> "$L"
  if grep -q "colab new failed" "$L"; then
    echo "$(date +%m-%d\ %H:%M) | loop-par-kaal-$G | CMD | kaal $G try $n | no GPU, 0 units" >> "$LOG"
    sleep 60; n=$((n + 1))
  else
    echo "$(date +%m-%d\ %H:%M) | loop-par-kaal-$G | CMD | kaal $G try $n | run ended rc=$rc" >> "$LOG"
    echo "RAN $G try $n rc=$rc"; exit 0
  fi
done
