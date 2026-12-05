import glob, json, os
D = os.path.dirname(os.path.abspath(__file__))
print("| problem | d | m | cells | λ | (i) cost | (ii) min near-max | (iii) corner | (iv) sdU/s | (v) uopt chk | centre | strict5 | MOPTA rule | fails |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for f in sorted(glob.glob(f"{D}/screen/*.json")):
    for r in json.load(open(f)):
        g = lambda k, fmt="{:.2f}": (fmt.format(r[k]) if isinstance(r.get(k), (int, float)) else "–")
        print(f"| {r['problem']} | {r.get('d','')} | {r.get('m','')} | {r.get('a_coords')} | {r.get('lam')} | {g('cost_s')} | {g('cost_min_s')} | {g('corner_s')} | {g('sdU_s')} | {g('uopt_check_s','{:.3f}')} | {g('centre_s')} | {r.get('strict5')} | {r.get('mopta_rule')} | {'; '.join(r.get('fails', [])) or r.get('why') or r.get('error','')} |")
