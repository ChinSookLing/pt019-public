# Q199 S2A CHECKPOINT

Scope: 40 of 268 original A sites (dom7=12, dispatch7=15, plane7=13). Exact remaining list: result/remaining_A228.tsv (228 unique site ids). Not a closure count. S1 unchanged; no changes to P6/P7 coefficients. No S3/S4/T6. Next: S2B W6 adapters/normalization and associated slots, subject to next prompt. Preserve all candidate conditions and residuals; TEST only; WEB OFF.

Input S1 SHA256: 2b2b1fa1070decf5e1ae2acfc08383fabaefbf6d7ad352f71c997ed9b73494b5. 17 TSV deterministic twice. 55 S1 manifest items, 5 selected prior archive members. Local domain calls 48/48; no full-chain replay.

Rebuild: python3 -I -S -B recalc.py /tmp/s2a_replay
Compare: diff -r result /tmp/s2a_replay
