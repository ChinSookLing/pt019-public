# k11-pt019-q114-rerun (PT-019 Q114, TEST) — installed by Hesper under the PT-019 K11 standing authority (Tuzi 2026-12-07 20:21)
Approval: Hesper runs K11 for PT-019 (standing rule 2026-12-07 20:21; technical work without asking, rule 2026-12-09 12:47). No non-author READ before install (recorded in card PT019-Q114-A03); results are TEST only.

Changes vs main 5c3426f6 (PIN 177ea81d…):
1. new dispatcher/jobs/kit/q114/ — pt019/ = byte-identical copies of the Hesper-sandbox files used by PT019-Q112 (q109/run chain6_v5.py, chain6_v6.py, cl7/cl7load.py 7272416b…, ext/, frozen/q052, zips/; q109/q109_long.py; q109/work/plane_low_inputs.tsv d113dcf2…; q029/q099/frozen/q058; q111/run111.py, long111.py, c45force111.py, cl7chain/*.py), run114.sh (core runner, Hesper), KIT.SHA256SUMS (all 106 files).
2. new dispatcher/jobs/k11-pt019-q114-rerun.sh: kit check, fresh working copy each start (checked against KIT.SHA256SUMS), run114.sh with K11 python3 at nice 10; only the five Q111 harness files get their absolute sandbox prefix /workspace/work/pt019 replaced by the working-copy path (reloc.txt records before/after sha + diff); frozen files untouched. Refuses to start at/after 2026-12-10 18:00 +08; killed after 3 h or at 2026-12-10 20:00 +08; watchdog MemAvailable ≥ 5 GiB, disk ≥ 20%. Outputs summary.txt, res.tar.gz, outputs.sha256 in ckpt.
3. new dispatcher/gates/q114-rerun-stop.sh; entry.sh menu lines k11-pt019-q114-rerun, q114-rerun-stop; README.txt lines.
4. workflow: two choices added; PIN → see commit message.
Not changed: every existing job, gate, kit (PT-005 Puck jobs untouched; paused k11-p599a untouched); install / publish logic.
Sandbox pilot (TEST, Hesper): run114.sh end-to-end on CPython 3.14.4 aarch64 (uv build) and the job script end-to-end under a fake HOME — see card.
