# Job k11-pt019-q100-stress (PT-019 TF-N M2, Q100; every number it produces is TEST, nothing here is PROOF).
# What: large-bitlength stress test of Opus's frozen poly45 v2 (PT019-Q093-A02, iterative egcd that replaces the
#   recursive egcd behind RecursionError F1101 / GPT Q090-A00 COUNTEREXAMPLE). Inputs 64 .. 1,048,576 bits (random signed
#   pairs, common-factor pairs, edge cases), deep-egcd adversarial inputs (consecutive Fibonacci pairs, n up to 1,500,000,
#   five sign/order variants), rule() on random LLL planes and on the Q087 plane with (F_n, -F_(n-1)), the a49v2 selector
#   on U = F_n p - F_(n-1) q (n up to 100,000). Per case: no exception; result equals an independent reference
#   (math.gcd + Bezout identity + own Euclid + lattice.egcd; rule: own A45 first-hit search with a pow()-Bezout pair,
#   closed certificate 6 min >= D, frozen rule with a raised recursion limit where it fits); Euclid step count vs the
#   Q084-A00 yardstick 24*lam + 8L + 200 evaluated with L dropped (stricter). The old recursive poly45 runs on the same
#   deep inputs only to record where it raises RecursionError (smallest n, per recursion limit 1000..100000 and per
#   extra stack padding 0..500 frames, entry egcd and rule; plus a per-n scan 960..1040 at the default limit), i.e. the
#   crash point depends on the stack frames and has no fixed n threshold (Kimi Q097 FIX).
# Code: kit/q100/opus = Opus files byte-identical to PT019-Q093-A02.zip (sha256 adecff10...e5f2): a49/{poly45,lattice,
#   selector}.py, a49v2/{poly45,lattice,selector}.py, w/q093.py (42156120...), w/eq.out, w/long.out; their lines of
#   Opus's SHA256SUMS in SHA256SUMS.opus-subset. kit/q100/q100_stress.py = harness (Hesper); it pins every Opus sha at
#   import and never edits Opus code (counting = pass-through wrapper around the module attribute egcd).
# Approval: Tuzi 2026-12-09 08:11 (+08) approved this job on K11 (PT-019, Hesper runs K11 for PT-019).
# Time cap: hard deadline 2026-12-10 20:00 +08 (epoch 1796904000): no task starts after 19:45 +08 and every task is
#   killed by timeout at 19:45 +08, then summary + DONE; the job refuses to start at/after 20:00 +08. Absolute stop
#   2026-12-10 23:59 +08; nothing of this job may run on K11 from 2026-12-11 00:00 +08.
# Steps (marker in $W/steps; finished steps are skipped on restart):
#   1 kit check (every start): KIT.SHA256SUMS, poly45 v2 sha a9ce1a4c..., Opus subset lines; copy kit to $W/kit (once)
#   2 regression gate (every start): Opus q093.py eq output byte-identical to Opus eq.out (995cd08d...); q093.py long
#     run and diffed against Opus long.out (recorded, not gating: frozen crash lines are frame/version dependent);
#     harness tasks E0:edge and CS:pilot must report fail=0
#   3 tasks: q100_stress.py plan full (136 tasks, heaviest first), LANES=8 at nice 10, each task atomic (.part ->
#     rename on '#end'), finished tasks skipped on restart; per-task timeout = time left to 19:45 +08
#   4 summary (always, also when tasks are missing) -> summary.txt + tasks.tar.gz + outputs.sha256; done flag.
# Guards: flock; refuses while $STATE/<job>.stopped exists; MemAvailable >= 5 GiB and disk >= 20% free (start + 30 s
#   watchdog -> INCIDENT + SIGTERM -> STOP); stop file (gate q100-stress-stop): no new task, running ones finish, then
#   summary + STOP. Any STOP writes .stopped: no auto rerun until q100-stress-clear.
# Run order (Hesper presses): install -> checkpoint (no k11-job unit active) -> k11-pt019-q100-stress -> checkpoint.
set +x
set -uo pipefail
OUT=/tmp
source "${HOME}/k11-gate/dispatcher/gates/lib.sh"
N=k11-pt019-q100-stress
W="$WORK/$N"; CK="$W/ckpt"; STEPS="$W/steps"; KD="$D/jobs/kit/q100"; KW="$W/kit"; TD="$W/tasks"
STOPF="$STATE/$N.stop"; STOPPED="$STATE/$N.stopped"
V2_SHA=a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e
SUBSET_SHA=e2f849685dc9a6c7034084f95b0c7a9aa32bc5212d411b039432d4e458d749d3
EQ_SHA=995cd08d5a48cee1438e2241a6f1e75bfa4a00a1eb514325502d17b3afbc0f9c
HARD_DL=1796904000        # 2026-12-10 20:00:00 +08
TASK_DL=1796903100        # 2026-12-10 19:45:00 +08
LANES=8
MEM_FLOOR_KB=5242880
PY="python3 -I -S -B"
ts() { date '+%F %T %Z'; }
sha() { sha256sum "$1" | cut -d' ' -f1; }
mem_avail_kb() { awk '/^MemAvailable:/{print $2}' /proc/meminfo; }
disk_free_ok() { df -P -B1 "$WORK" | awk 'NR==2{exit !($4 >= $2 / 5)}'; }
step_ok() { [[ -f "$STEPS/$1.ok" ]]; }
step_done() { ts > "$STEPS/$1.ok"; }
install -d "$W" "$CK" "$STEPS" "$TD"
exec >>"$W/run.log" 2>&1
echo "$(ts) start $N"
snap() {
  local nd nt
  cp -f "$W/hashes.txt" "$W/gate.txt" "$W/times.tsv" "$W/summary.txt" "$W/outputs.sha256" "$W/INCIDENT" "$W/plan.txt" "$CK/" 2>/dev/null
  [[ -f "$W/tasks.tar.gz" ]] && cp -f "$W/tasks.tar.gz" "$CK/"
  nd=$(ls "$TD"/t_*.tsv 2>/dev/null | wc -l); nt=0; [[ -f "$W/plan.txt" ]] && nt=$(wc -l < "$W/plan.txt")
  printf '{"job":"%s","tasks_done":%s,"of":%s,"fail_rows":%s,"steps":"%s","incident":%s,"stopped":%s,"done":%s,"hard_deadline":"2026-12-10 20:00:00 +08","label":"TEST","time":"%s"}\n' \
    "$N" "$nd" "$nt" "$(cat "$TD"/t_*.tsv 2>/dev/null | awk '/^#end/{split($4,a,"=");s+=a[2]}END{print s+0}')" \
    "$(ls "$STEPS" 2>/dev/null | sed 's/\.ok$//' | tr '\n' ' ')" \
    "$([[ -f "$W/INCIDENT" ]] && echo true || echo false)" "$([[ -f "$STOPPED" ]] && echo true || echo false)" \
    "$([[ -f "$STATE/$N.done" ]] && echo true || echo false)" "$(ts)" > "$CK/latest.json.tmp" && mv "$CK/latest.json.tmp" "$CK/latest.json"
  return 0
}
fail() {
  touch "$W/watch.off"
  echo "$(ts) STOP $N: $1"
  ts > "$STOPPED"; echo "$1" >> "$STOPPED"
  [[ "$(cat "$STATE/active" 2>/dev/null)" == "$N" ]] && rm -f "$STATE/active"
  rm -f "$W/RUNNING"; snap; exit 1
}
exec 9>"$W/runner.lock"
flock -n 9 || { echo "$(ts) another runner holds $W/runner.lock, not starting"; exit 1; }
if [[ -f "$STOPPED" ]]; then echo "$(ts) refusing: $STOPPED exists (gate q100-stress-clear after Hesper/Tuzi OK)"; rm -f "$STATE/active"; exit 1; fi
(( $(date +%s) < HARD_DL )) || fail "hard deadline 2026-12-10 20:00 +08 passed; not starting"
[[ -f "$W/INCIDENT" ]] && fail "INCIDENT file present: $(cat "$W/INCIDENT")"
[[ -f "$STOPF" ]] && fail "stop file present before start"
[[ -f "$W/RUNNING" ]] && echo "$(ts) previous run did not end cleanly ($(cat "$W/RUNNING")); resuming from finished tasks"
echo "$(ts) pid $$" > "$W/RUNNING"
echo "$(ts) before: $(grep -E '^(MemTotal|MemAvailable):' /proc/meminfo | tr -s ' ' | tr '\n' ' ') nproc=$(nproc) $(python3 --version 2>&1)"
(( $(mem_avail_kb) >= MEM_FLOOR_KB + 4000000 )) || fail "MemAvailable < 5 GiB + 4 GB at start"
disk_free_ok || fail "disk < 20% free at start"
rm -f "$W/watch.off"
( i=0; while [[ ! -f "$W/watch.off" ]]; do
    why=""
    (( $(mem_avail_kb) < MEM_FLOOR_KB )) && why="MemAvailable $(mem_avail_kb) kB < ${MEM_FLOOR_KB} kB"
    disk_free_ok || why="${why:+$why; }disk < 20% free"
    if [[ -n "$why" && ! -f "$W/INCIDENT" ]]; then
      echo "$(ts) $why" > "$W/INCIDENT"; pkill -TERM -f "q100_stress.py task" 2>/dev/null
    fi
    (( i % 10 == 0 )) && snap; i=$(( i + 1 )); sleep 30
  done ) & WPID=$!

# 1. kit check (every start)
( cd "$KD" && sha256sum -c --quiet KIT.SHA256SUMS ) || fail "KIT.SHA256SUMS mismatch"
[[ "$(sha "$KD/opus/a49v2/poly45.py")" == "$V2_SHA" ]] || fail "poly45 v2 sha differs from a9ce1a4c"
[[ "$(sha "$KD/opus/SHA256SUMS.opus-subset")" == "$SUBSET_SHA" ]] || fail "Opus subset SHA256SUMS differs"
( cd "$KD/opus" && sha256sum -c --quiet SHA256SUMS.opus-subset ) || fail "Opus files differ from their SHA256SUMS lines"
if ! step_ok kit; then
  rm -rf "$KW.new"; cp -a "$KD" "$KW.new" || fail "kit copy failed"; rm -rf "$KW"; mv "$KW.new" "$KW"
  { echo "KIT.SHA256SUMS OK $(sha "$KD/KIT.SHA256SUMS")"; echo "poly45 v2 $V2_SHA OK; Opus subset $SUBSET_SHA OK"
    echo "q100_stress.py $(sha "$KD/q100_stress.py")"; } > "$W/hashes.txt"
  step_done kit
fi
( cd "$KW" && sha256sum -c --quiet KIT.SHA256SUMS ) || fail "working kit copy changed"
# 2. regression gate (every start)
echo "$(ts) gate: $(command -v python3) $(python3 --version 2>&1)" >> "$W/hashes.txt"
{ echo "$(ts) gate start ($(python3 --version 2>&1))"
  ( cd "$KW/opus/w" && nice -n 10 python3 -I -B q093.py eq > "$W/gate_eq.out" 2>&1 ); echo "q093 eq rc=$? sha=$(sha "$W/gate_eq.out")"
  ( cd "$KW/opus/w" && nice -n 10 python3 -I -B q093.py long > "$W/gate_long.out" 2>&1 ); echo "q093 long rc=$? sha=$(sha "$W/gate_long.out") (Opus long.out c0be56f6...)"
  diff "$KW/opus/w/long.out" "$W/gate_long.out" && echo "long: byte-identical to Opus long.out" || echo "long: differs from Opus long.out (recorded only; frame/version dependent)"
  cat "$W/gate_long.out"
  ( cd "$W" && nice -n 10 $PY "$KW/q100_stress.py" task E0:edge "$W/gate_e0.tsv" ); echo "E0 rc=$? $(tail -n 1 "$W/gate_e0.tsv" 2>/dev/null)"
  ( cd "$W" && nice -n 10 $PY "$KW/q100_stress.py" task CS:pilot "$W/gate_cs.tsv" ); echo "CS rc=$? $(tail -n 1 "$W/gate_cs.tsv" 2>/dev/null)"
  cut -f2,9 "$W/gate_cs.tsv" 2>/dev/null
} > "$W/gate.txt" 2>&1
[[ "$(sha "$W/gate_eq.out")" == "$EQ_SHA" ]] || fail "GATE: q093.py eq output differs from Opus eq.out (see gate.txt)"
grep -q '^#end E0:edge rows=16 fail=0$' "$W/gate_e0.tsv" || fail "GATE: E0:edge not fail=0"
grep -q '^#end CS:pilot rows=21 fail=0$' "$W/gate_cs.tsv" || fail "GATE: CS:pilot not fail=0"
step_done gate
snap
# 3. tasks
$PY "$KW/q100_stress.py" plan full > "$W/plan.txt" || fail "plan failed"
NT=$(wc -l < "$W/plan.txt")
rm -f "$TD"/*.part
one() {
  local i=$1 tid f t0 rc left
  tid=$(sed -n "${i}p" "$W/plan.txt"); f=$(printf '%s/t_%03d.tsv' "$TD" "$i")
  [[ -f "$f" ]] && return 0
  [[ -f "$STOPF" || -f "$W/INCIDENT" ]] && return 0
  left=$(( TASK_DL - $(date +%s) )); (( left > 60 )) || { touch "$W/deadline.hit"; return 0; }
  (( $(mem_avail_kb) >= MEM_FLOOR_KB + 500000 )) || { echo "$(ts) task $i not started: MemAvailable low" > "$W/INCIDENT"; return 0; }
  t0=$(date +%s)
  ( cd "$W" && timeout -s TERM -k 30 "$left" nice -n 10 $PY "$KW/q100_stress.py" task "$tid" "$f" ) 2> "$f.err"; rc=$?
  if (( rc == 0 )) && [[ -f "$f" ]] && tail -n 1 "$f" | grep -q "^#end $tid "; then rm -f "$f.err"; else rm -f "$f"; mv -f "$f.err" "$TD/failed_$(printf '%03d' "$i").err" 2>/dev/null; fi
  printf '%s\t%s\t%s\trc=%s\t%ss\n' "$(ts)" "$i" "$tid" "$rc" "$(( $(date +%s) - t0 ))" >> "$W/times.tsv"
}
export -f one ts mem_avail_kb
export TD KW PY STOPF W TASK_DL MEM_FLOOR_KB
if ! step_ok tasks; then
  seq 1 "$NT" | xargs -P $LANES -I{} bash -c 'one {}'
  nd=$(ls "$TD"/t_*.tsv 2>/dev/null | wc -l)
  echo "$(ts) tasks pass ended: $nd of $NT finished"
  (( nd == NT )) && step_done tasks
fi
snap
# 4. summary (always; lists missing tasks)
{ $PY "$KW/q100_stress.py" summary "$TD"/t_*.tsv
  echo "plan $NT tasks; finished $(ls "$TD"/t_*.tsv 2>/dev/null | wc -l)"
  for i in $(seq 1 "$NT"); do [[ -f "$(printf '%s/t_%03d.tsv' "$TD" "$i")" ]] || echo "MISSING task $i $(sed -n "${i}p" "$W/plan.txt") $(grep -P "\t$i\t" "$W/times.tsv" | tail -n 1 | cut -f4,5)"; done
  [[ -f "$W/deadline.hit" ]] && echo "DEADLINE 19:45 +08 reached: unfinished tasks were killed / not started"
  echo "gate: $(grep -E '^(q093|long:|E0|CS)' "$W/gate.txt" | tr '\n' ' ')"
  echo "label TEST; nothing here is PROOF"; } > "$W/summary.txt" 2>&1 || fail "summary failed"
( cd "$W" && tar -czf tasks.tar.gz --sort=name --mtime='2026-12-09 00:00:00' --owner=0 --group=0 --numeric-owner tasks plan.txt times.tsv gate.txt gate_eq.out gate_long.out gate_e0.tsv gate_cs.tsv ) || fail "tar failed"
( cd "$W" && sha256sum summary.txt tasks.tar.gz plan.txt gate.txt > outputs.sha256 && sha256sum -c --quiet outputs.sha256 ) || fail "outputs.sha256 failed"
[[ -f "$W/INCIDENT" ]] && fail "INCIDENT: $(cat "$W/INCIDENT") (summary written)"
[[ -f "$STOPF" ]] && fail "stopped by q100-stress-stop (summary written)"
touch "$W/watch.off"; kill "$WPID" 2>/dev/null
rm -f "$W/RUNNING"
ts > "$STATE/$N.done"; echo "DONE $N (TEST)"; snap
