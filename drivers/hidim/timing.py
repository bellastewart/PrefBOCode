import json, glob, sys
for t in sys.argv[1:]:
    for f in sorted(glob.glob(f"/pscratch/sd/i/istewart/prefbo_runs/v14_hidim/{t}/*__s0.json")):
        d = json.load(open(f)); print(t, d["method"]["name"], round(d["timing"]["total"]), d["counts"], d["code_version"])
