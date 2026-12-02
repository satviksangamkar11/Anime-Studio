#!/bin/bash
# Downloads audio sections listed in clip_list.tsv and converts to mono 24 kHz wav. Raw sources deleted after conversion.
D="D:/aai work/anime_studio_merge/voice_research"
C="$D/clips"
while IFS=$'\t' read -r name id chan title sect char; do
  url="https://www.youtube.com/watch?v=$id"
  yt-dlp --no-playlist -x --audio-format wav --download-sections "$sect" -o "$C/${name}_src.%(ext)s" "$url" > "$C/${name}.dl.log" 2>&1 || { echo "FAIL $name" ; continue; }
  src=$(ls "$C/${name}_src."* 2>/dev/null | head -1)
  ffmpeg -y -loglevel error -i "$src" -ac 1 -ar 24000 "$C/${name}.wav" && rm -f "$src" && echo "OK $name $id"
done < "$D/clip_list.tsv"
echo DONE
