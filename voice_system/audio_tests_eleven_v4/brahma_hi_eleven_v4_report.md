# brahma HI line fit report (model eleven_v4)

Speech seconds: duration minus leading/trailing silence (silencedetect, peak minus 40 dB, 0.2 s pause).
fit = trimmed_s <= window_s. net_wps = words / trimmed_s.

| unit | speed | take | model | words | window_s | duration_s | trimmed_s | net_wps | fit | speed_supported | file |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 006B | 1.0 | 1 | eleven_v4 | 4 | 3.5 | 2.72 | 2.72 | 1.47 | True | True | audio_tests_eleven_v4\brahma\hi\006B_s1.0_t1.mp3 |
| 006B | 1.0 | 2 | eleven_v4 | 4 | 3.5 | 2.8 | 2.8 | 1.43 | True | True | audio_tests_eleven_v4\brahma\hi\006B_s1.0_t2.mp3 |
| 006B | 1.15 | 1 | eleven_v4 | 4 | 3.5 | 2.8 | 2.8 | 1.43 | True | True | audio_tests_eleven_v4\brahma\hi\006B_s1.15_t1.mp3 |
| 006B | 1.15 | 2 | eleven_v4 | 4 | 3.5 | 2.72 | 2.72 | 1.47 | True | True | audio_tests_eleven_v4\brahma\hi\006B_s1.15_t2.mp3 |
| 011 | 1.0 | 1 | eleven_v4 | 4 | 3.3 | 2.72 | 2.72 | 1.47 | True | True | audio_tests_eleven_v4\brahma\hi\011_s1.0_t1.mp3 |
| 011 | 1.0 | 2 | eleven_v4 | 4 | 3.3 | 2.64 | 2.64 | 1.52 | True | True | audio_tests_eleven_v4\brahma\hi\011_s1.0_t2.mp3 |
| 011 | 1.15 | 1 | eleven_v4 | 4 | 3.3 | 2.64 | 2.64 | 1.52 | True | True | audio_tests_eleven_v4\brahma\hi\011_s1.15_t1.mp3 |
| 011 | 1.15 | 2 | eleven_v4 | 4 | 3.3 | 2.64 | 2.64 | 1.52 | True | True | audio_tests_eleven_v4\brahma\hi\011_s1.15_t2.mp3 |
| 013B | 1.0 | 1 | eleven_v4 | 4 | 2.5 | 3.36 | 3.36 | 1.19 | False | True | audio_tests_eleven_v4\brahma\hi\013B_s1.0_t1.mp3 |
| 013B | 1.0 | 2 | eleven_v4 | 4 | 2.5 | 3.28 | 3.28 | 1.22 | False | True | audio_tests_eleven_v4\brahma\hi\013B_s1.0_t2.mp3 |
| 013B | 1.15 | 1 | eleven_v4 | 4 | 2.5 | 3.36 | 3.36 | 1.19 | False | True | audio_tests_eleven_v4\brahma\hi\013B_s1.15_t1.mp3 |
| 013B | 1.15 | 2 | eleven_v4 | 4 | 2.5 | 3.28 | 3.28 | 1.22 | False | True | audio_tests_eleven_v4\brahma\hi\013B_s1.15_t2.mp3 |
| 015A | 1.0 | 1 | eleven_v4 | 7 | 3.0 | 3.68 | 3.68 | 1.9 | False | True | audio_tests_eleven_v4\brahma\hi\015A_s1.0_t1.mp3 |
| 015A | 1.0 | 2 | eleven_v4 | 7 | 3.0 | 3.6 | 3.6 | 1.94 | False | True | audio_tests_eleven_v4\brahma\hi\015A_s1.0_t2.mp3 |
| 015A | 1.15 | 1 | eleven_v4 | 7 | 3.0 | 3.68 | 3.68 | 1.9 | False | True | audio_tests_eleven_v4\brahma\hi\015A_s1.15_t1.mp3 |
| 015A | 1.15 | 2 | eleven_v4 | 7 | 3.0 | 3.76 | 3.76 | 1.86 | False | True | audio_tests_eleven_v4\brahma\hi\015A_s1.15_t2.mp3 |
| 015B | 1.0 | 1 | eleven_v4 | 6 | 2.6 | 2.32 | 2.32 | 2.59 | True | True | audio_tests_eleven_v4\brahma\hi\015B_s1.0_t1.mp3 |
| 015B | 1.0 | 2 | eleven_v4 | 6 | 2.6 | 2.4 | 2.4 | 2.5 | True | True | audio_tests_eleven_v4\brahma\hi\015B_s1.0_t2.mp3 |
| 015B | 1.15 | 1 | eleven_v4 | 6 | 2.6 | 2.4 | 2.4 | 2.5 | True | True | audio_tests_eleven_v4\brahma\hi\015B_s1.15_t1.mp3 |
| 015B | 1.15 | 2 | eleven_v4 | 6 | 2.6 | 2.32 | 2.32 | 2.59 | True | True | audio_tests_eleven_v4\brahma\hi\015B_s1.15_t2.mp3 |

## Mean trimmed seconds per unit and speed

| unit | speed | takes | mean_trimmed_s | ratio vs 1.0 |
|---|---|---|---|---|
| 006B | 1.0 | 2 | 2.76 | 1.0 |
| 006B | 1.15 | 2 | 2.76 | 1.0 |
| 011 | 1.0 | 2 | 2.68 | 1.0 |
| 011 | 1.15 | 2 | 2.64 | 0.985 |
| 013B | 1.0 | 2 | 3.32 | 1.0 |
| 013B | 1.15 | 2 | 3.32 | 1.0 |
| 015A | 1.0 | 2 | 3.64 | 1.0 |
| 015A | 1.15 | 2 | 3.72 | 1.022 |
| 015B | 1.0 | 2 | 2.36 | 1.0 |
| 015B | 1.15 | 2 | 2.36 | 1.0 |

## Mean ratio of trimmed seconds versus speed 1.0

- speed 1.15: mean ratio 1.001 over 5 unit(s)
