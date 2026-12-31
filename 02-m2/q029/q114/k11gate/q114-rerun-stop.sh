# Stop k11-pt019-q114-rerun at once (Hesper presses it if the job misbehaves or the time cap is near). Stops the systemd unit
# (kills every process of the job), writes the .stopped flag (no auto rerun, also not after a reboot) and clears STATE/active.
# Finished output files stay in ~/k11/work/k11-pt019-q114-rerun/ for checkpoint.
set +x
set -uo pipefail
source "$(dirname "$0")/lib.sh"
n=k11-pt019-q114-rerun; w="$WORK/$n"
install -d "$w"
{ date '+%F %T %Z'; echo "stopped by gate q114-rerun-stop"; } >> "$STATE/$n.stopped"
[[ "$(cat "$STATE/active" 2>/dev/null)" == "$n" ]] && rm -f "$STATE/active"
systemctl --user stop "k11-job-$n" 2>/dev/null || true
rm -f "$w/RUNNING"
echo "$(date '+%F %T %Z') stopped by gate q114-rerun-stop" >> "$w/run.log" 2>/dev/null || true
note "stopped $n (no auto rerun)"
