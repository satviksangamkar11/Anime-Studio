#!/usr/bin/env bash
# Owner 11-27: try both Colab accounts in parallel; the first GPU that is assigned runs the batch, the other loop stops.
# usage: loop_both.sh sangeeta|satvik
ACC=$1
export TEMP="D:/aai work/tmp_build" TMP="D:/aai work/tmp_build"
O="D:/aai work/flow_outputs/narasimha_d2"
FLAG="$O/final8_GPU_STARTED.txt"
LOG="D:/aai work/anime_studio/PROJECT_LOG.md"
if [ "$ACC" = satvik ]; then
  export COLAB_CMD="C:/Users/Satvik/AppData/Roaming/uv/tools/google-colab-cli/Scripts/python.exe|D:/aai work/tools/colab_satvik/colab_satvik.py"
fi
cd "D:/aai work/anime_studio_merge/director" || exit 1
n=1
while [ $n -le 120 ]; do
  [ -f "$FLAG" ] && { echo "$ACC: other account started ($(cat "$FLAG")), stopping"; exit 0; }
  if [ $((n % 2)) -eq 1 ]; then g=A100; else g=H100; fi   # owner 11-27: no G4, A100 and H100 only
  L="$O/final8_${ACC}_$n.log"
  python run_colab_batch.py narasimha_v2_final8 --results "$O/final8_$ACC" --gpu $g --min-free-gb 1 \
    --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 14000 --max-batch-seconds 14400 \
    --no-qa --owner-waives-canary --go > "$L" 2>&1 &
  P=$!
  while kill -0 $P 2>/dev/null; do
    if grep -q "Session READY" "$L" && [ ! -f "$FLAG" ]; then
      echo "$ACC $g try $n $(date +%H:%M)" > "$FLAG"
      echo "$(date +%m-%d\ %H:%M) | loop-$ACC | CMD | final8 $g try $n | GPU ASSIGNED, run started" >> "$LOG"
    fi
    sleep 15
  done
  wait $P; rc=$?
  echo "rc=$rc" >> "$L"
  if grep -q "colab new failed" "$L"; then
    echo "$(date +%m-%d\ %H:%M) | loop-$ACC | CMD | final8 $g try $n | no GPU, 0 units" >> "$LOG"
    sleep 60; n=$((n + 1))
  else
    echo "$(date +%m-%d\ %H:%M) | loop-$ACC | CMD | final8 $g try $n | run ended rc=$rc" >> "$LOG"
    echo "$ACC RAN $g try $n rc=$rc"; exit 0
  fi
done
