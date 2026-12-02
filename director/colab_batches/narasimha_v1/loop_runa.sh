#!/usr/bin/env bash
# Owner 11-28: Run A (S3, S6 2K finals, then Ganesha 15 s draft) on the Sangeeta account (main CLI sign-in).
# Retry G4 / A100 alternately every minute until a GPU is assigned; a run that fails AFTER a session started is not retried.
export TEMP="D:/aai work/tmp_build" TMP="D:/aai work/tmp_build"
O="D:/aai work/flow_outputs/run_a"
LOG="D:/aai work/anime_studio/PROJECT_LOG.md"
mkdir -p "$O"
cd "D:/aai work/anime_studio_merge/director" || exit 1
n=1
while [ $n -le 600 ]; do
  if [ $((n % 2)) -eq 1 ]; then g=G4; else g=A100; fi
  L="$O/runa_$n.log"
  python run_colab_batch.py run_a_ganesha_s3s6 --results "$O" --gpu $g --min-free-gb 1 \
    --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 14000 --max-batch-seconds 14400 \
    --no-qa --owner-waives-canary --go > "$L" 2>&1
  rc=$?
  echo "rc=$rc" >> "$L"
  if grep -q "colab new failed" "$L"; then
    echo "$(date +%m-%d\ %H:%M) | loop-runa | CMD | run_a $g try $n | no GPU, 0 units" >> "$LOG"
    sleep 60; n=$((n + 1))
  else
    echo "$(date +%m-%d\ %H:%M) | loop-runa | CMD | run_a $g try $n | run ended rc=$rc" >> "$LOG"
    echo "RAN $g try $n rc=$rc"; exit 0
  fi
done
