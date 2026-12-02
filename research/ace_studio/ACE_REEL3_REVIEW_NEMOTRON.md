# Nemotron Super review of ACE_REEL3_PROMPTS_v3.md
model: nvidia/nemotron-3.5-super-vl-120b-a12b
status: OK

- P1, P3, P4: key-scale “D minor” reuses Reel 2’s key; brief forbids copying Reel 2 and demands Reel 3’s own arrangement. Fix: assign distinct minor/modal keys per variant (e.g., C minor, A minor, G Dorian).
- P4: bpm 130 matches a Reel 2 tempo and, combined with D minor, recreates Reel 2’s key/tempo fingerprint. Fix: set BPM to a non-Reel-2 value inside 130–150 (e.g., 138).
