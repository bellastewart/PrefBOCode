"""Protocol scan: every run log (json with task+method) modified since 15:25 today, anywhere the dev agent could write."""
import json, os, sys, time, glob, collections
T0 = time.mktime(time.strptime("2026-11-30 15:25:00", "%Y-%m-%d %H:%M:%S"))
roots = ["/global/u2/i/istewart/prefBO", "/pscratch/sd/i/istewart/prefbo_runs"]
rows = collections.Counter(); bad = []; times = collections.defaultdict(list)
for r in roots:
    for dp, dn, fn in os.walk(r):
        if '/envs/' in dp or '__pycache__' in dp: continue
        for f in fn:
            if not f.endswith('.json'): continue
            p = os.path.join(dp, f)
            try: mt = os.path.getmtime(p)
            except OSError: continue
            if mt < T0: continue
            try: d = json.load(open(p))
            except Exception: continue
            if not (isinstance(d, dict) and 'task' in d and 'method' in d): continue
            prob = d['task'].get('problem'); m = d['method'].get('name') if isinstance(d['method'], dict) else d['method']
            key = (os.path.relpath(dp, r) if r in dp else dp, prob, d.get('code_version'))
            rows[key] += 1; times[key].append(mt)
            if prob != 'RE37': bad.append((p, prob, m, d.get('code_version'), time.strftime('%H:%M:%S', time.localtime(mt))))
for k in sorted(rows):
    ts = times[k]; print(k, rows[k], time.strftime('%H:%M:%S', time.localtime(min(ts))), time.strftime('%H:%M:%S', time.localtime(max(ts))))
print("NON-RE37 logs since 15:25:", len(bad))
c = collections.Counter((os.path.dirname(b[0]), b[1], b[2], b[3]) for b in bad)
for k, v in sorted(c.items()): print("  ", k, v)
