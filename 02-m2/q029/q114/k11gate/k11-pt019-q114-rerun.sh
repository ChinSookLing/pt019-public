# Job k11-pt019-q114-rerun (PT-019 TF-N M2, Q114; every number it produces is TEST, nothing here is PROOF).
# What: different-machine rerun of the PT019-Q112 set (Q109 CL6 chain6_v6 + Q111 CL7 g2cl7, both with Opus's poly45 v2
#   a9ce1a4c..., plus the frozen v1 contrast runs) with K11's own python3, to compare field by field against the CPython 3.12.16
#   (Q109/Q111) and 3.13.5 (Q112) logs of the Hesper sandbox. Commands and arguments exactly as Q112 RUN112.sh:
#   Q109 seven commands; q109_long v1|v2 x fib|pl|pllong; Q111 chain 45 8, chain 46 8, edge 3 20, stress 2 3000, w6 1 2000;
#   c45force111 7 452 20000; long111 v2|v1 x fib|pad|pl.  Core runner: kit/q114/run114.sh.
# Code: kit/q114/pt019 = byte-identical copies of the sandbox files used by Q112 (q109/run chain6_v5/v6 + cl7 + ext + frozen +
#   zips, q109/q109_long.py, q109/work/plane_low_inputs.tsv, q029/q099/frozen/q058, q111 run111/long111/c45force111 +
#   cl7chain); KIT.SHA256SUMS pins every file. In the working copy the five Q111 harness files get the sandbox prefix
#   /workspace/work/pt019 replaced by the working-copy path (recorded in reloc.txt); frozen files are never edited.
# Approval: PT-019 K11 standing authority (Tuzi 2026-12-07 20:21; Q114 by acting chair Hesper 2026-12-09).
# Time cap: refuses to start at/after 2026-12-10 18:00 +08 (epoch 1796896800); the run is killed by timeout after 3 h or at
#   2026-12-10 20:00 +08 (epoch 1796904000), whichever is first; absolute stop 2026-12-10 23:59 +08, nothing of this job runs
#   on K11 from 2026-12-11 00:00 +08. Expected wall ~15-30 min.
# Guards: flock; refuses while $STATE/<job>.stopped exists; MemAvailable >= 5 GiB and disk >= 20% free (start + 30 s watchdog
#   -> INCIDENT + kill -> STOP); gate q114-rerun-stop stops the unit at once and writes .stopped (no auto rerun).
# Output (ckpt): summary.txt, res.tar.gz (q109/run/out, q109/logs, q111/logs, ENV.txt, reloc.txt, master.log), outputs.sha256.
set +x
set -uo pipefail
OUT=/tmp
source "${HOME}/k11-gate/dispatcher/gates/lib.sh"
N=k11-pt019-q114-rerun
W="$WORK/$N"; CK="$W/ckpt"; KD="$D/jobs/kit/q114"; R="$W/run"
STOPPED="$STATE/$N.stopped"
START_DL=1796896800      # 2026-12-10 18:00:00 +08
HARD_DL=1796904000       # 2026-12-10 20:00:00 +08
CAP=10800
MEM_FLOOR_KB=5242880
ts() { date '+%F %T %Z'; }
mem_avail_kb() { awk '/^MemAvailable:/{print $2}' /proc/meminfo; }
disk_free_ok() { df -P -B1 "$WORK" | awk 'NR==2{exit !($4 >= $2 / 5)}'; }
# kill every process whose working directory is inside the working copy (the run's inner timeouts sit in their own process
# groups, so a group kill does not reach them; systemd also kills the unit's cgroup when this script exits)
killcwd() { local p c; for p in /proc/[0-9]*; do c=$(readlink "$p/cwd" 2>/dev/null) || continue
  [[ "$c" == "$1" || "$c" == "$1"/* ]] && kill -TERM "${p#/proc/}" 2>/dev/null; done; return 0; }
install -d "$W" "$CK"
exec >>"$W/run.log" 2>&1
echo "$(ts) start $N"
snap() {
  cp -f "$W/summary.txt" "$W/outputs.sha256" "$W/INCIDENT" "$W/res.tar.gz" "$R/ENV.txt" "$R/master.log" "$R/reloc.txt" "$CK/" 2>/dev/null
  printf '{"job":"%s","incident":%s,"stopped":%s,"done":%s,"label":"TEST","time":"%s","master":"%s"}\n' "$N" \
    "$([[ -f "$W/INCIDENT" ]] && echo true || echo false)" "$([[ -f "$STOPPED" ]] && echo true || echo false)" \
    "$([[ -f "$STATE/$N.done" ]] && echo true || echo false)" "$(ts)" "$(tail -n 1 "$R/master.log" 2>/dev/null | tr -d '"')" > "$CK/latest.json.tmp" \
    && mv "$CK/latest.json.tmp" "$CK/latest.json"
  return 0
}
fail() {
  touch "$W/watch.off"; echo "$(ts) STOP $N: $1"
  ts > "$STOPPED"; echo "$1" >> "$STOPPED"
  [[ "$(cat "$STATE/active" 2>/dev/null)" == "$N" ]] && rm -f "$STATE/active"
  rm -f "$W/RUNNING"; snap; exit 1
}
exec 9>"$W/runner.lock"
flock -n 9 || { echo "$(ts) another runner holds $W/runner.lock, not starting"; exit 1; }
if [[ -f "$STOPPED" ]]; then echo "$(ts) refusing: $STOPPED exists"; rm -f "$STATE/active"; exit 1; fi
now=$(date +%s)
(( now < START_DL )) || fail "start deadline 2026-12-10 18:00 +08 passed; not starting"
[[ -f "$W/INCIDENT" ]] && fail "INCIDENT file present: $(cat "$W/INCIDENT")"
echo "$(ts) pid $$" > "$W/RUNNING"
echo "$(ts) before: $(grep -E '^(MemTotal|MemAvailable):' /proc/meminfo | tr -s ' ' | tr '\n' ' ') nproc=$(nproc) $(python3 --version 2>&1)"
(( $(mem_avail_kb) >= MEM_FLOOR_KB + 2000000 )) || fail "MemAvailable < 5 GiB + 2 GB at start"
disk_free_ok || fail "disk < 20% free at start"
# kit check, fresh working copy every start (the whole run is cheap; nothing is resumed)
( cd "$KD" && sha256sum -c --quiet KIT.SHA256SUMS ) || fail "KIT.SHA256SUMS mismatch"
rm -rf "$R"; install -d "$R"; cp -a "$KD/pt019" "$R/tree" || fail "kit copy failed"
T="$(realpath "$R/tree")"
( cd "$T/.." && sed 's#  \./pt019/#  ./tree/#' "$KD/KIT.SHA256SUMS" | grep '  ./tree/' | sha256sum -c --quiet ) || fail "working copy differs from kit"
rm -f "$W/watch.off" "$W/run.pid" "$W/timeout.hit"
( i=0; while [[ ! -f "$W/watch.off" ]]; do
    why=""
    (( $(mem_avail_kb) < MEM_FLOOR_KB )) && why="MemAvailable $(mem_avail_kb) kB < ${MEM_FLOOR_KB} kB"
    disk_free_ok || why="${why:+$why; }disk < 20% free"
    if [[ -n "$why" && ! -f "$W/INCIDENT" ]]; then echo "$(ts) $why" > "$W/INCIDENT"; [[ -f "$W/run.pid" ]] && kill -TERM "$(cat "$W/run.pid")" 2>/dev/null; killcwd "$T"; fi
    (( i % 4 == 0 )) && snap; i=$(( i + 1 )); sleep 30
  done ) & WPID=$!
left=$(( HARD_DL - $(date +%s) )); (( left > CAP )) && left=$CAP
echo "$(ts) run114 start, timeout ${left}s, python3 = $(command -v python3) $(python3 --version 2>&1)"
timeout -s TERM -k 60 "$left" bash "$KD/run114.sh" "$T" python3 & echo $! > "$W/run.pid"; wait $!; rc=$?; rm -f "$W/run.pid"
echo "$(ts) run114 rc=$rc"
killcwd "$T"; sleep 2   # nothing of the run may outlive run114 (cap / watchdog / normal end)
(( rc == 124 || rc == 137 )) && echo "$(ts) TIMEOUT (cap ${left}s)" > "$W/timeout.hit"
# summary
{ echo "PT019-Q114 K11 rerun summary (TEST only; nothing here is PROOF)"
  echo "run114 rc=$rc"; [[ -f "$W/timeout.hit" ]] && cat "$W/timeout.hit"
  cat "$R/ENV.txt"; echo "--- master.log"; cat "$R/master.log"
  echo "--- rc"; cat "$T/q109/run/out/rc.txt" "$T/q109/logs/rc_long.txt" "$T/q111/logs/rc.txt" "$T/q111/logs/rc_long.txt" 2>&1
  echo "--- OUT.sha256 sha $(sha256sum "$T/q109/run/out/OUT.sha256" 2>/dev/null | cut -d' ' -f1)"
  echo "--- c45force"; cat "$T/q111/logs/c45force.out" 2>&1
  echo "--- stderr tails"; for f in "$T"/q109/run/out/*.err "$T"/q109/logs/*.err "$T"/q111/logs/*.err; do echo "$(basename "$(dirname "$f")")/$(basename "$f"): $(tail -n 1 "$f" | cut -c1-200)"; done
  echo "label TEST; nothing here is PROOF"; } > "$W/summary.txt" 2>&1
cp -f "$R/ENV.txt" "$R/master.log" "$R/reloc.txt" "$T/" 2>/dev/null
( cd "$T" && tar -czf "$W/res.tar.gz" --sort=name --mtime='2026-12-09 00:00:00' --owner=0 --group=0 --numeric-owner \
    q109/run/out q109/logs q111/logs ENV.txt master.log reloc.txt ) || fail "tar failed"
( cd "$W" && sha256sum summary.txt res.tar.gz > outputs.sha256 ) || fail "outputs.sha256 failed"
[[ -f "$W/INCIDENT" ]] && fail "INCIDENT: $(cat "$W/INCIDENT") (summary written)"
[[ -f "$W/timeout.hit" ]] && fail "timeout cap hit (summary written)"
(( rc == 0 )) || fail "run114 rc=$rc (summary written)"
touch "$W/watch.off"; kill "$WPID" 2>/dev/null
rm -f "$W/RUNNING"
[[ "$(cat "$STATE/active" 2>/dev/null)" == "$N" ]] && rm -f "$STATE/active"
ts > "$STATE/$N.done"; echo "DONE $N (TEST)"; snap
