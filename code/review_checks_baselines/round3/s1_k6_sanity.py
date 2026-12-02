"""Read-only sanity check of v5_K6_baselines (bope_then_refine_knownS). No comparison with any other method.
Per run: completeness, counts, simulations (total; before the first design duel), the acceptance criteria T1-T6 of the
baselines agent (re-implemented here), the round-2 'stuck' criterion of notes/27 (R100 >= 1 s, regret within 0.25 s of R100
at every checkpoint from 60, recommendation moved < 0.05 from 60 to 100), share of the last 30 design duels that repeat one
pair, fitted proxy scale, failures."""
import json, glob, os, re, collections, numpy as np
D = "/pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/"
cells = collections.OrderedDict()
for l in open("/global/u2/i/istewart/prefBO/baselines/tasks3/K6_baselines_knownS_bope.tasks"):
    if not l.strip(): continue
    pr = re.search(r"--problem (\S+)", l).group(1); ld = re.search(r"--lift-d (\d+)", l); cells.setdefault((pr, int(ld.group(1)) if ld else 0), set()).add(int(re.search(r"--seed (\d+)", l).group(1)))
js = glob.glob(D + "*.json"); print(len(js), "json;", len(glob.glob(D + "*.failed")), ".failed;", len(glob.glob(D + "*.tmp")), ".tmp")
rows = collections.defaultdict(list); codes = collections.Counter(); flags = collections.Counter()
for p in js:
    L = json.load(open(p)); s = L["noise_scale_s"]; c = L["checkpoints"]; t = L["task"]; key = (t["problem"], t["lift_d"] or 0)
    codes[L["code_version"]] += 1
    r = np.array([x["regret"] / s for x in c]); q = L["queries"]
    if [x["n_human"] for x in c] != list(range(10, 101, 10)): flags["checkpoint grid"] += 1
    cnt = L["counts"]
    if (cnt["N_O"], cnt["N_D"]) != (20, 80): flags[f"counts {cnt}"] += 1
    if any(not np.isfinite(v) for v in r): flags["non-finite regret"] += 1
    if (r < -1e-9).any(): flags[f"negative regret {t['problem']}"] += 1
    if L.get("fit_failures", 0): flags["fit_failures>0"] += 1
    if L["baseline_settings"].get("acq_failures", 0): flags["acq_failures>0"] += 1
    if L["method"].get("ka_known_S") is not True: flags["known_S not set"] += 1
    if c[-1]["hyper"]["pref"].get("residual_dims") != [0, 1, 2]: flags["residual dims != S"] += 1
    fd = next(i for i, x in enumerate(q) if x["type"] == "D")
    Dq = [x for x in q if x["type"] == "D"]; R = [x for x in L["rounds"] if x["action"] == "D"]
    dist = [max(abs(a - b) for a, b in zip(x["x1"], x["x2"])) for x in Dq]; far = [d_ > 0.9 for d_ in dist]
    st = best = 0
    for i in range(1, len(Dq)):
        sh = Dq[i]["x1"] in (Dq[i - 1]["x1"], Dq[i - 1]["x2"]) or Dq[i]["x2"] in (Dq[i - 1]["x1"], Dq[i - 1]["x2"])
        st = st + 1 if (far[i] and sh) else 0; best = max(best, st)
    cp = {x["n_human"]: x for x in c}
    T = {"T1": sum(far) / len(Dq) <= 0.40, "T2": best <= 5,
         "T3": max(R[min(49, len(R) - 1)]["n_plausible"] / R[min(49, len(R) - 1)]["n_cand"], R[-1]["n_plausible"] / R[-1]["n_cand"]) <= 0.5,
         "T4": R[-1]["u_D"] / max(R[4]["u_D"], 1e-12) <= 0.5, "T5": max(cp[n]["regret"] for n in (70, 80, 90, 100)) / s - cp[60]["regret"] / s <= 1.0,
         "T6": cp[100]["regret_a"] / s <= 3.0}
    mv = float(np.abs(np.array(c[-1]["x_rec"]) - np.array(c[5]["x_rec"])).max())
    stuck = r[-1] >= 1 and np.abs(r[5:] - r[-1]).max() < 0.25 and mv < 0.05
    last = [frozenset((tuple(x["x1"]), tuple(x["x2"]))) for x in Dq[-30:]]
    rows[key].append(dict(seed=L["seed"], NS=cnt["N_S"], S_before=sum(x["type"] == "S" for x in q[:fd]), S_after=sum(x["type"] == "S" for x in q[fd:]), T=T,
                          stuck=stuck, mv=mv, rep=max(last.count(z) for z in set(last)) / len(last), c=c[-1]["hyper"]["pref"].get("proxy_scale"),
                          gh=cp[100]["regret_gh"] / s, a=cp[100]["regret_a"] / s, wall=L["timing"]["total"]))
print("code versions", dict(codes)); print("flags", dict(flags))
print("cell | runs (missing seeds) | N_S; before 1st D; after | runs failing any of T1-T6 (which) | stuck (round-2 criterion) | rec moved 60->100 median | top-pair share last 30 (max) | scale c median [min,max] | median R100 split gh / a | wall s median")
tot = collections.Counter()
for key, seeds in cells.items():
    v = rows.get(key, []); got = {x["seed"] for x in v}
    fails = collections.Counter(k for x in v for k, ok in x["T"].items() if not ok); nf = sum(not all(x["T"].values()) for x in v)
    tot["runs"] += len(v); tot["fail"] += nf; tot["stuck"] += sum(x["stuck"] for x in v); tot.update({k: n for k, n in fails.items()})
    if v:
        print(f"{key[0]} d={key[1] or 'nat'} | {len(v)} ({sorted(seeds - got)}) | {np.mean([x['NS'] for x in v]):.0f}; {np.mean([x['S_before'] for x in v]):.0f}; {max(x['S_after'] for x in v)} | {nf} {dict(fails)} | {sum(x['stuck'] for x in v)} | {np.median([x['mv'] for x in v]):.3f} | {np.mean([x['rep'] for x in v]):.2f} ({max(x['rep'] for x in v):.2f}) | {np.median([x['c'] for x in v]):.2f} [{min(x['c'] for x in v):.2f},{max(x['c'] for x in v):.2f}] | {np.median([x['gh'] for x in v]):.2f} / {np.median([x['a'] for x in v]):.2f} | {np.median([x['wall'] for x in v]):.0f}")
    else:
        print(f"{key[0]} d={key[1] or 'nat'} | 0")
print("total", dict(tot))
