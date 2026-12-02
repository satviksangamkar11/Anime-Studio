#!/usr/bin/env bash
# Lost Child v29 drafts (12-02): usage loop_par_v29.sh A|C A100|G4. G4 and A100 in parallel, first READY runs, NO time limit.
# Each GPU has its own batch copy (own session name). The first session that is READY writes the flag and runs;
# the other loop stops; if it also got a session, it kills its runner and stops that session at once.
K=$1; G=$2
if [ "$G" = A100 ]; then B=lost_child_v29_${K}_draft; else B=lost_child_v29_${K}_draftg; fi
S=$(echo "$B" | tr '_' '-')
export TEMP="D:/aai work/tmp_build" TMP="D:/aai work/tmp_build"
O="D:/aai work/flow_outputs/lost_child_v29/${K}_draft"; mkdir -p "$O"
FLAG="$O/lc${K}_GPU_STARTED.txt"
LOG="D:/aai work/anime_studio/PROJECT_LOG.md"
cd "D:/aai work/anime_studio_merge/director" || exit 1
n=1
while [ $n -le 600 ]; do
  [ -f "$FLAG" ] && { echo "$G: other GPU started ($(cat "$FLAG")), stopping"; exit 0; }
  L="$O/lc${K}_${G}_$n.log"
  python run_colab_batch.py $B --results "$O" --gpu $G --min-free-gb 1 \
    --requirements colab_batches/lost_child_v14/requirements_f4cfc12.txt \
    --no-qa --owner-waives-canary --go > "$L" 2>&1 &
  P=$!
  while kill -0 $P 2>/dev/null; do
    if grep -q "Session READY" "$L"; then
      # owner 11-28: if both are assigned, G4 wins. A100 waits 90 s before claiming; G4 claims at once and may take over an A100 flag.
      if [ "$G" = A100 ] && [ ! -f "$FLAG" ] && [ -z "$A100_WAITED" ]; then sleep 90; A100_WAITED=1; continue; fi
      if [ "$G" = G4 ] && [ -f "$FLAG" ] && grep -q "^A100 " "$FLAG" && [ $(( $(date +%s) - $(stat -c %Y "$FLAG") )) -lt 300 ] && [ -z "$G4_TOOK" ]; then rm -f "$FLAG"; G4_TOOK=1; fi
      if [ ! -f "$FLAG" ]; then
        echo "$G try $n $(date +%H:%M)" > "$FLAG"
        echo "$(date +%m-%d\ %H:%M) | loop-par-lc${K}-$G | CMD | lc${K} try $n | GPU ASSIGNED, run started" >> "$LOG"
      elif ! grep -q "^$G " "$FLAG"; then
        kill $P 2>/dev/null; sleep 5; colab stop -s "$S" >> "$L" 2>&1
        echo "$(date +%m-%d\ %H:%M) | loop-par-lc${K}-$G | CMD | lc${K} try $n | duplicate session stopped (other GPU won)" >> "$LOG"
        exit 0
      fi
    fi
    sleep 10
  done
  wait $P; rc=$?
  echo "rc=$rc" >> "$L"
  if grep -q "colab new failed" "$L"; then
    echo "$(date +%m-%d\ %H:%M) | loop-par-lc${K}-$G | CMD | lc${K} try $n | no GPU, 0 units" >> "$LOG"
    sleep 5; n=$((n + 1))
  else
    echo "$(date +%m-%d\ %H:%M) | loop-par-lc${K}-$G | CMD | lc${K} try $n | run ended rc=$rc" >> "$LOG"
    echo "RAN $G try $n rc=$rc"; exit 0
  fi
done
