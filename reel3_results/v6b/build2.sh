#!/bin/bash
# usage: build2.sh en|hi
L=$1; cd "D:/aai work/anime_studio_merge/reel3_results"
if [ "$L" = "en" ]; then SEL=v6b/sel.json; NAME=ENGLISH; else SEL=v6b/sel_hi.json; NAME=HINDI; fi
mkdir -p v8$L
VS="../voice_system"; V=view; F=flow_videos/wm; O=own010
declare -A CLIP=( [001]="$F/V1_take2_clean.mp4" [002S]="$V/SHOT-002S_redo.mp4" [003]="$V/SHOT-003.mp4" [004]="$F/V4_takeA_clean.mp4" [005]="$F/V5_takeB_clean.mp4" [006R]="$V/SHOT-006R_meeting_redo.mp4" [006S]="$V/SHOT-006S_redo.mp4" [008A]="$F/V8A_clean.mp4" [008B]="$V/SHOT-008B.mp4" [009]="$V/SHOT-009.mp4" [010]="$O/owner_010_crowned_NOWATERMARK.mp4" [011]="$V/SHOT-011_redo.mp4" [012A]="$V/SHOT-012A_redo.mp4" [013B]="$V/SHOT-013B_fixed.mp4" [014]="$V/SHOT-014_redo.mp4" [015A]="$V/SHOT-015A_redo.mp4" [016A]="$V/SHOT-016A_redo.mp4" [016C]="$V/SHOT-016R_finale_tongue_hold.mp4" [016B]="$V/SHOT-016B_redo.mp4" [END]="own_last/LAST_SHOT_clean.mp4" )
ORDER="001 002S 003 004 005 006R 006S 008A 008B 009 010 011 012A 013B 014 015A 016A 016C 016B END"
i=0; : > v8$L/list.txt
for u in $ORDER; do
  c="${CLIP[$u]}"; o=$(printf "v8$L/%02d_%s.mp4" $i $u)
  vf="[0:v]scale=768:1344:force_original_aspect_ratio=increase,crop=768:1344,setsar=1,fps=24,format=yuv420p[v]"
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$c"); fo=$(python -c "print(max(0,$d-0.12))")
  if [ "$u" = "016C" ]; then
    ffmpeg -y -v error -i "$c" -filter_complex "$vf;[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st=$fo:d=0.12[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k $o
  else
    vo="$VS/$(python -c "import json;print(json.load(open('$SEL'))['$u'].replace(chr(92),'/'))")"
    sp=$(python -c "import json;s=json.load(open('v6b/speech_spans2.json')).get('$u');print(s[1] if s else '')")
    if [ -n "$sp" ]; then
      ma="[0:a]aresample=48000,aformat=channel_layouts=stereo,volume='if(between(t,0,$sp),0.02,1)':eval=frame[m]"; dl=300; mv=1
    elif [ "$u" = "END" ]; then ma="[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.8[m]"; dl=1000
    else ma="[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.5[m]"; dl=300; fi
    ffmpeg -y -v error -i "$c" -i "$vo" -filter_complex "$vf;$ma;[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=$dl|$dl,volume=1.2[n];[m][n]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=$fo:d=0.12[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k $o
  fi
  echo "file '$(basename $o)'" >> v8$L/list.txt; i=$((i+1))
done
cd v8$L && ffmpeg -y -v error -f concat -safe 0 -i list.txt -c copy raw.mp4 && ffmpeg -y -v error -i raw.mp4 -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a aac -b:a 192k ../FINAL_REEL3_${NAME}_v8_FINAL.mp4
cd ..; ffprobe -v error -show_entries format=duration -of csv=p=0 FINAL_REEL3_${NAME}_v8_FINAL.mp4
ffmpeg -y -v error -i FINAL_REEL3_${NAME}_v8_FINAL.mp4 -c:v libx264 -b:v 1700k -maxrate 2200k -bufsize 4400k -c:a aac -b:a 96k FINAL_REEL3_${NAME}_v8_FINAL_small.mp4
ls -la FINAL_REEL3_${NAME}_v8_FINAL_small.mp4 | awk '{print $5}'
