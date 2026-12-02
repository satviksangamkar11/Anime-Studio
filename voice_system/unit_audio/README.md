# Unit audio (H3)

Source: frozen RELOCK v4 tracks; unit placement from the timeline JSON (new_start); windows from units_v2. Wavs: 24 kHz mono PCM_16, length = render_frames/24 s.

| file | lang | length s | speech start s | speech end s | rule |
|---|---|---|---|---|---|
| unit_audio\en\011.wav | en | 5.166667 | 0.2 | 2.568 | single line at its RELOCK placement; silence elsewhere |
| unit_audio\en\014.wav | en | 5.875 | 0.4 | 4.626 | single line at its RELOCK placement; silence elsewhere |
| unit_audio\en\016A.wav | en | 5.166667 | 0.3 | 3.876 | single line at its RELOCK placement; silence elsewhere |
| unit_audio\en\013.wav | en | 5.875 | 3.009 | 5.145 | 013B only at its window; 013N zeroed (conditioning copy) |
| unit_audio\en\013_full.wav | en | 5.875 | 0.2 | 5.145 | 013N + 013B at their RELOCK windows (post mix) |
| unit_audio\en\015A.wav | en | 4.458333 | 0.2 | 3.14 | 015AB take cut at word boundary him|so (faster-whisper), 20 ms fade-out |
| unit_audio\en\015AB_full.wav | en | 8.916667 | 0.2 | 5.773 | whole 015AB sentence (015A + 015B lines) at 015A start; post mix only |
| unit_audio\hi\011.wav | hi | 5.166667 | 0.2 | 2.104 | single line at its RELOCK placement; silence elsewhere |
| unit_audio\hi\014.wav | hi | 5.875 | 0.4 | 3.697 | single line at its RELOCK placement; silence elsewhere |
| unit_audio\hi\016A.wav | hi | 5.166667 | 0.299 | 3.318 | single line at its RELOCK placement; silence elsewhere |
| unit_audio\hi\013.wav | hi | 5.875 | 2.979 | 5.301 | 013B only at its window; 013N zeroed (conditioning copy) |
| unit_audio\hi\013_full.wav | hi | 5.875 | 0.2 | 5.301 | 013N + 013B at their RELOCK windows (post mix) |
| unit_audio\hi\015A.wav | hi | 4.458333 | 0.2 | 3.23 | 015AB take cut at word boundary कीजिए|ताकि (faster-whisper), 20 ms fade-out |
| unit_audio\hi\015AB_full.wav | hi | 8.916667 | 0.2 | 5.447 | whole 015AB sentence (015A + 015B lines) at 015A start; post mix only |

015B has no audio (silent listener). Units are 011, 013, 014, 015A, 016A; 015AB_full and 013_full are for the post mix.
