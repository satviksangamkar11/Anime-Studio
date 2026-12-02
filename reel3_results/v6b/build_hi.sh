#!/bin/bash
cd "D:/aai work/anime_studio_merge/reel3_results"
VS="../voice_system"; V=view; F=flow_videos/wm; O=own010
declare -A CLIP=( [001]="$F/V1_take2_clean.mp4" [002S]="$V/SHOT-002S_redo.mp4" [003]="$V/SHOT-003.mp4" [004]="$F/V4_takeA_clean.mp4" [005]="$F/V5_takeB_clean.mp4" [006R]="$V/SHOT-006R_meeting_redo.mp4" [006S]="$V/SHOT-006S_redo.mp4" [008A]="$F/V8A_clean.mp4" [008B]="$V/SHOT-008B.mp4" [009]="$V/SHOT-009.mp4" [010]="$O/owner_010_crowned_NOWATERMARK.mp4" [011]="$V/SHOT-011_redo.mp4" [012A]="$V/SHOT-012A_redo.mp4" [013B]="$V/SHOT-013B_fixed.mp4" [014]="$V/SHOT-014_redo.mp4" [015A]="$V/SHOT-015A_redo.mp4" [016A]="$V/SHOT-016A_redo.mp4" [016C]="$V/SHOT-016R_finale_tongue_hold.mp4" [016B]="$V/SHOT-016B_redo.mp4" )
ORDER="001 002S 003 004 005 006R 006S 008A 008B 009 010 011 012A 013B 014 015A 016A 016C 016B"
SPEECH=" 006S 011 013B 014 015A 016A "
i=0; : > v6b/listh.txt
for u in $ORDER; do
  c="${CLIP[$u]}"; o=$(printf "v6b/h%02d_%s.mp4" $i $u)
  vf="[0:v]scale=768:1344:force_original_aspect_ratio=increase,crop=768:1344,setsar=1,fps=24,format=yuv420p[v]"
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$c"); fo=$(python -c "print(max(0,$d-0.12))")
  if [ "$u" = "016C" ]; then
    ffmpeg -y -v error -i "$c" -filter_complex "$vf;[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st=$fo:d=0.12[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k $o
  else
    vo="$VS/$(python -c "import json;print(json.load(open('v6b/sel_hi.json'))['$u'].replace(chr(92),'/'))")"
    if [[ "$SPEECH" == *" $u "* ]]; then mv=0.03; else mv=0.5; fi
    ffmpeg -y -v error -i "$c" -i "$vo" -filter_complex "$vf;[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=$mv[m];[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=300|300,volume=1.2[n];[m][n]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=$fo:d=0.12[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k $o
  fi
  echo "file '$(basename $o)'" >> v6b/listh.txt; i=$((i+1))
done
ffmpeg -y -v error -loop 1 -framerate 24 -t 6 -i "../reel3_pack/refs/FRAME_016C_END_OWNER_v2__FROZEN_2026-11-16.png" -i "$VS/$(python -c "import json;print(json.load(open('v6b/sel_hi.json'))['END'])")" -filter_complex "[0:v]scale=1536:2688:flags=lanczos,zoompan=z='1+0.07*on/144':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=768x1344:fps=24,fade=t=in:st=0:d=0.4,fade=t=out:st=5.4:d=0.6,format=yuv420p[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=400|400,volume=1.2,apad=whole_dur=6[a]" -map "[v]" -map "[a]" -t 6 -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k v6b/h19_END.mp4
echo "file 'h19_END.mp4'" >> v6b/listh.txt
cd v6b && ffmpeg -y -v error -f concat -safe 0 -i listh.txt -c copy rawh.mp4 && ffmpeg -y -v error -i rawh.mp4 -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a aac -b:a 192k ../FINAL_REEL3_HINDI_v7_with_ending.mp4
cd ..; ffprobe -v error -show_entries format=duration -of csv=p=0 FINAL_REEL3_HINDI_v7_with_ending.mp4
ffmpeg -y -v error -i FINAL_REEL3_HINDI_v7_with_ending.mp4 -c:v libx264 -b:v 1700k -maxrate 2200k -bufsize 4400k -c:a aac -b:a 96k FINAL_REEL3_HINDI_v7_with_ending_small.mp4
ffmpeg -y -v error -i FINAL_REEL3_HINDI_v7_with_ending.mp4 -vn -c:a libmp3lame -b:a 160k FINAL_REEL3_HINDI_v7_with_ending_audio.mp3
ls -la FINAL_REEL3_HINDI_v7_with_ending_small.mp4 FINAL_REEL3_HINDI_v7_with_ending_audio.mp3 | awk '{print $5,$9}'
