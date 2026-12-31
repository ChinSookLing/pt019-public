import sys, os, runpy, json
tgt = os.path.realpath(sys.argv[1]); out = sys.argv[2]; argv = sys.argv[3:]
mon = sys.monitoring; TID = 3; mon.use_tool_id(TID, 'cov'); hits = set()
def line(code, ln):
    if code.co_filename == tgt: hits.add(ln)
    return mon.DISABLE
mon.register_callback(TID, mon.events.LINE, line); mon.set_events(TID, mon.events.LINE)
sys.argv = [tgt] + argv
try:
    runpy.run_path(tgt, run_name='__main__')
finally:
    mon.set_events(TID, 0); json.dump(sorted(hits), open(out, 'w'))
