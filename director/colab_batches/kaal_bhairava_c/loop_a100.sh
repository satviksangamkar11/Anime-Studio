#!/usr/bin/env bash
# Owner 12-01: Kaal Bhairava part C draft on an A100 ("grab the 100"). Retries every 60 s until assigned; run_colab_batch proves start,
# fetches the clip at once and stops only its own session (kaal-bhairava-c). Inkling's L4 session is not touched.
export TEMP="D:/aai work/tmp_build" TMP="D:/aai work/tmp_build"
O="D:/aai work/flow_outputs/kaal_bhairava_c"; mkdir -p "$O"
LOG="D:/aai work/anime_studio/PROJECT_LOG.md"
cd "D:/aai work/anime_studio_merge/director" || exit 1
n=1
while [ $n -le 300 ]; do
  L="$O/a100_$n.log"
  python run_colab_batch.py kaal_bhairava_c --results "$O" --gpu A100 --min-free-gb 1 \
    --requirements "D:/aai work/kaggle_h3_test/wan2gp_src/requirements.txt" --deadline-seconds 10800 --max-batch-seconds 11400 \
    --no-qa --owner-waives-canary --go > "$L" 2>&1
  rc=$?; echo "rc=$rc" >> "$L"
  if grep -q "colab new failed" "$L"; then
    echo "$(date +%m-%d\ %H:%M) | loop-kaal-a100 | CMD | try $n | no A100, 0 units" >> "$LOG"; sleep 60; n=$((n + 1))
  else
    echo "$(date +%m-%d\ %H:%M) | loop-kaal-a100 | CMD | try $n | run ended rc=$rc" >> "$LOG"; exit 0
  fi
done
