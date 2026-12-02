import pandas as pd, numpy as np, sys
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500); pd.set_option("display.max_colwidth", 60)
cs = pd.read_csv("cell_stats.csv"); P = pd.read_csv("paired.csv"); H = pd.read_csv("hitting.csv"); HP = pd.read_csv("hitting_paired.csv"); F = pd.read_csv("cell_summary.csv")
SH = {"ours_v2_beta1": "ours", "sim_design_composite_v2_beta1": "simD", "pbo_v2_beta1": "pbo2", "pbo_eubo": "eubo", "bope": "bope", "oracle": "orac", "ours_v2_beta1_exacth": "oursX", "sim_design_composite_v2_beta1_exacth": "simDX"}
def cells(exp, nh=None):
    x = cs[cs.exp == exp]; x = x[x.n_human == (x.budget if nh is None else nh)].copy()
    x["m"] = x.method.map(SH); x["val"] = x.apply(lambda q: f"{q['mean']:.4f}±{q.se:.4f} ({q.mean_s:.2f}s, med {q.median_s:.2f}s, n={q.n})", axis=1)
    t = x.pivot_table(index=["dir", "task", "n_init_sim", "c_D"], columns="m", values="val", aggfunc="first")
    ref = x.groupby(["dir", "task", "n_init_sim", "c_D"]).agg(floor_s=("bope_floor_s", "first"), corner_s=("best_corner_s", "first"), s=("s", "first"))
    return t.join(ref)
def paired(exp, comp=None, nhs=None):
    x = P[P.exp == exp]
    if comp: x = x[x.comparison.str.contains(comp, regex=False)]
    if nhs: x = x[x.n_human.isin(nhs)]
    x = x.copy(); x["res"] = x.apply(lambda q: f"{q['mean']:+.4f}±{q.se:.4f} ({q.mean_s:+.2f}s) t={q.t:+.2f} [{q.A_better}/{q.B_better}/{q.ties}] n={q.n}", axis=1)
    return x.pivot_table(index=["comparison", "dirA", "task"], columns="n_human", values="res", aggfunc="first")
if __name__ == "__main__":
    exp = sys.argv[1]
    print(cells(exp).to_string()); 
    for cmp in sys.argv[2:]:
        a = cmp.split("@"); print(paired(exp, a[0], [int(v) for v in a[1].split(",")] if len(a) > 1 else None).to_string())
