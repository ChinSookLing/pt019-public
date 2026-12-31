# k11-pt019-q100-stress (PT-019 Q100, TEST) — installed by Hesper on Tuzi's approval 2026-12-09 08:11 (+08)
Approval: Tuzi 2026-12-09 08:11 (+08) approved this PT-019 job on K11; Hesper runs K11 for PT-019 (standing rule 2026-12-07 20:21). No non-author READ before install this time (Hesper card PT019-Q100-A03 records this); results are TEST only.

Changes vs main ed817291 (PIN 4c39ef69…):
1. new dispatcher/jobs/kit/q100/opus/ — 9 files byte-identical to PT019-Q093-A02.zip (sha256 adecff10413299ee0108cda9340f16cb936c385754cfc12d04990e3f5468e5f2): a49/{poly45,lattice,selector}.py (frozen v1, poly45 22fa8940…), a49v2/{poly45,lattice,selector}.py (poly45 v2 a9ce1a4c…e44e), w/q093.py (42156120…f47f), w/eq.out, w/long.out; SHA256SUMS.opus-subset = their 9 lines from Opus's SHA256SUMS (e2f84968…).
2. new dispatcher/jobs/kit/q100/q100_stress.py (harness, Hesper; sha256 b07c7365584e0296f22a76994c272c68927d9b2d8e1c6f152ba0d26335eb9b0e) + KIT.SHA256SUMS (14b99e9be55c5150292e06327627dd494c215f72e3eae83d138d1988ebc76b4f).
3. new dispatcher/jobs/k11-pt019-q100-stress.sh (sha256 f2739ffac72d4cc76aa62fc57037010dee0c403fc5963b6428ab33dd1d4ded3a): kit check, regression gate every start (q093 eq byte-identical; long diff recorded; E0/CS pilot fail=0), 136 tasks on 8 lanes nice 10 heaviest first, resumable; hard deadline 2026-12-10 20:00 +08 (tasks killed at 19:45 +08, then summary + DONE; refuses to start after 20:00); watchdog MemAvailable ≥ 5 GiB, disk ≥ 20%.
4. new dispatcher/gates/q100-stress-clear.sh; entry.sh menu lines k11-pt019-q100-stress, q100-stress-stop, q100-stress-clear; README.txt lines.
5. workflow: three choices added; PIN → 177ea81db19a42b2b19e016d965c3a863c9ed4150a23c2def66221bdb4efa2bf.
Not changed: every existing job, gate, kit (PT-005 Puck jobs untouched; paused k11-p599a untouched); install / publish logic.
Sandbox pilot (TEST, Hesper, Python 3.12.16): job script end-to-end on the pilot plan (34 tasks, 833 rows, 0 failing; resume after kill OK); heavy-task timings used for ordering: EF n=200000 71 s, ER 65536 bits 31 s, SV n=10000 23 s; serial full ≈ 5.9 h sandbox; wall ≈ longest task (SV n=100000, est. ≈ 2.5 h).
