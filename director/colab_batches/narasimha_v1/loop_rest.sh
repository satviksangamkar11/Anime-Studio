#!/usr/bin/env bash
# Owner 11-27: Sangeeta account, rest-7 2K finals; retry A100 / H100 every minute until a GPU is assigned, then let the run finish.
export TEMP="D:/aai work/tmp_build" TMP="D:/aai work/tmp_build"
O="D:/aai work/flow_outputs/narasimha_d2"
LOG="D:/aai work/anime_studio/PROJECT_LOG.md"
cd "D:/aai work/anime_studio_merge/director" || exit 1
n=1
while [ $n -le 240 ]; do
  g=A100   # 11-27: H100 rejected (no entitlement on this account); owner added Colab Pro
  L="$O/rest7_sangeeta_$n.log"
  python run_colab_batch.py narasimha_v2_rest7 --results "$O/rest7_sangeeta" --gpu $g --min-free-gb 1 \
    --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 12600 --max-batch-seconds 14400 \
    --no-qa --owner-waives-canary --go > "$L" 2>&1
  rc=$?
  echo "rc=$rc" >> "$L"
  if grep -q "colab new failed" "$L"; then
    echo "$(date +%m-%d\ %H:%M) | loop-rest7 | CMD | rest7 $g try $n | no GPU, 0 units" >> "$LOG"
    sleep 60; n=$((n + 1))
  else
    echo "$(date +%m-%d\ %H:%M) | loop-rest7 | CMD | rest7 $g try $n | run ended rc=$rc" >> "$LOG"
    echo "RAN $g try $n rc=$rc"; exit 0
  fi
done
