# brahma HI line fit report

Speech seconds: duration minus leading/trailing silence (silencedetect, peak minus 40 dB, 0.2 s pause).
fit = trimmed_s <= window_s. net_wps = words / trimmed_s.

| unit | speed | words | window_s | duration_s | trimmed_s | net_wps | fit | speed_supported | file |
|---|---|---|---|---|---|---|---|---|---|
| 006B | 1.0 | 4 | 3.5 | 3.04 | 3.04 | 1.32 | True | True | audio_tests\brahma\hi\006B_s1.0.mp3 |
| 006B | 1.15 | 4 | 3.5 | 3.2 | 3.2 | 1.25 | True | True | audio_tests\brahma\hi\006B_s1.15.mp3 |
| 011 | 1.0 | 4 | 3.3 | 2.72 | 2.72 | 1.47 | True | True | audio_tests\brahma\hi\011_s1.0.mp3 |
| 011 | 1.15 | 4 | 3.3 | 2.56 | 2.56 | 1.56 | True | True | audio_tests\brahma\hi\011_s1.15.mp3 |
| 013B | 1.0 | 4 | 2.5 | 3.28 | 3.28 | 1.22 | False | True | audio_tests\brahma\hi\013B_s1.0.mp3 |
| 013B | 1.15 | 4 | 2.5 | 2.88 | 2.88 | 1.39 | False | True | audio_tests\brahma\hi\013B_s1.15.mp3 |
| 015A | 1.0 | 4 | 3.0 | 1.52 | 1.52 | 2.63 | True | True | audio_tests\brahma\hi\015A_s1.0.mp3 |
| 015A | 1.15 | 4 | 3.0 | 1.28 | 1.28 | 3.12 | True | True | audio_tests\brahma\hi\015A_s1.15.mp3 |
| 015A_fix | 1.0 | 4 | 3.0 | 1.92 | 1.92 | 2.08 | True | True | audio_tests\brahma\hi\015A_fix_s1.0.mp3 |
| 015A_fix | 1.15 | 4 | 3.0 | 1.76 | 1.76 | 2.27 | True | True | audio_tests\brahma\hi\015A_fix_s1.15.mp3 |
| 015B | 1.0 | 4 | 2.6 | 2.16 | 2.16 | 1.85 | True | True | audio_tests\brahma\hi\015B_s1.0.mp3 |
| 015B | 1.15 | 4 | 2.6 | 2.16 | 2.16 | 1.85 | True | True | audio_tests\brahma\hi\015B_s1.15.mp3 |
| 015B_fix | 1.0 | 6 | 2.6 | 2.64 | 2.64 | 2.27 | False | True | audio_tests\brahma\hi\015B_fix_s1.0.mp3 |
| 015B_fix | 1.15 | 6 | 2.6 | 2.0 | 2.0 | 3.0 | True | True | audio_tests\brahma\hi\015B_fix_s1.15.mp3 |
