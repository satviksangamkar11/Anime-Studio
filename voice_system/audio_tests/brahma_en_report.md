# brahma EN line fit report

Speech seconds: duration minus leading/trailing silence (silencedetect, peak minus 40 dB, 0.2 s pause).
fit = trimmed_s <= window_s. net_wps = words / trimmed_s.

| unit | speed | words | window_s | duration_s | trimmed_s | net_wps | fit | speed_supported | file |
|---|---|---|---|---|---|---|---|---|---|
| 006B | 1.0 | 3 | 3.5 | 1.36 | 1.36 | 2.21 | True | True | audio_tests\brahma\en\006B_s1.0.mp3 |
| 006B | 1.15 | 3 | 3.5 | 1.36 | 1.36 | 2.21 | True | True | audio_tests\brahma\en\006B_s1.15.mp3 |
| 011 | 1.0 | 10 | 3.3 | 3.84 | 3.84 | 2.6 | False | True | audio_tests\brahma\en\011_s1.0.mp3 |
| 011 | 1.15 | 10 | 3.3 | 3.68 | 3.68 | 2.72 | False | True | audio_tests\brahma\en\011_s1.15.mp3 |
| 013B | 1.0 | 7 | 2.5 | 2.56 | 2.56 | 2.73 | False | True | audio_tests\brahma\en\013B_s1.0.mp3 |
| 013B | 1.15 | 7 | 2.5 | 2.48 | 2.48 | 2.82 | True | True | audio_tests\brahma\en\013B_s1.15.mp3 |
| 015A | 1.0 | 9 | 3.0 | 4.64 | 3.503 | 2.57 | False | True | audio_tests\brahma\en\015A_s1.0.mp3 |
| 015A | 1.15 | 9 | 3.0 | 3.12 | 3.12 | 2.88 | False | True | audio_tests\brahma\en\015A_s1.15.mp3 |
| 015B | 1.0 | 8 | 2.6 | 2.48 | 2.48 | 3.23 | True | True | audio_tests\brahma\en\015B_s1.0.mp3 |
| 015B | 1.15 | 8 | 2.6 | 2.48 | 2.48 | 3.23 | True | True | audio_tests\brahma\en\015B_s1.15.mp3 |
