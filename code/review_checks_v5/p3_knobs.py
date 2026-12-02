import json, glob, numpy as np, collections
N="/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/"
for m in ("pbo_v3_knownS","ours_v3_knownS","sim_design_composite_v3_knownS","pbo_v3"):
    for tag in ("L20","L50"):
        rho=[];lsS=[];lsy=[];s2=[];meth=None
        for f in sorted(glob.glob(N+f"*_{tag}_*__{m}__b100__s*.json")):
            L=json.load(open(f)); h=L["checkpoints"][-1]["hyper"]["pref"]; meth=L["method"]
            s2.append(h["outputscale"]); 
            if "rho" in h: rho.append(h["rho"]); lsS.append(h["ls_a"]); lsy.append(h["ls_y"])
            else: lsy.append(h["lengthscale"])
        lsy=np.array(lsy)
        print(m,tag,"s2 med %.1f"%np.median(s2), ("rho med %.2f [%.2g,%.2g]"%(np.median(rho),min(rho),max(rho)) if rho else ""), ("ls_S med "+str(np.median(np.array(lsS),0).round(2)) if rho else ""), "ls_all/ls_y: n=%d med %.2f min %.2f max %.1f; share at upper bound(1e3) %.2f"%(lsy.shape[1],np.median(lsy),lsy.min(),lsy.max(),(lsy>999).mean()))
    print("   cfg:",{k:meth[k] for k in ("n_cand","n_local","n_chal","chal_raw","opt_restarts","opt_maxiter","rec_raw","rec_restarts","beta","cont","refit_every","ka_prior","ka_known_S","sim_every","n_init_sim")})
# does the a-part / gh-part trajectory of pbo_v3_knownS at d=50 still improve at 100?
for m in ("pbo_v3_knownS","ours_v3_knownS"):
    G=[];A=[]
    for f in sorted(glob.glob(N+f"*_L50_*__{m}__b100__s*.json")):
        L=json.load(open(f)); s=L["noise_scale_s"]; G.append([c["regret_gh"]/s for c in L["checkpoints"]]); A.append([c["regret_a"]/s for c in L["checkpoints"]])
    print(m,"d=50 mean gh part by checkpoint",np.mean(G,0).round(2)); print(m,"d=50 mean a  part by checkpoint",np.mean(A,0).round(2))
# pbo_v3_knownS: g.h deficit of the designs it showed (queries carry no parts; use log diag if present)
L=json.load(open(sorted(glob.glob(N+"*_L50_*__pbo_v3_knownS__b100__s0.json"))[0])); print("diag keys:",list(L["checkpoints"][-1].get("diag",{}).keys())); print({k:(round(v,3) if isinstance(v,float) else v) for k,v in L["checkpoints"][-1]["diag"].items() if k!='ls_a'})
L=json.load(open(sorted(glob.glob(N+"*_L50_*__ours_v3_knownS__b100__s0.json"))[0])); print({k:(round(v,3) if isinstance(v,float) else v) for k,v in L["checkpoints"][-1]["diag"].items() if k!='ls_a'})
# caches
import sys
fz=json.load(open("/global/u2/i/istewart/prefBO/results_v5/frozen_heldout.json"))
for snap in ("v5_R3","v2_584c521_baselines"):
    op=json.load(open(f"/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/{snap}/pmpbo/data/optima.json"))
    hk=[c["key"] for c in fz["heldout_cells"]]; print(snap,"optima cache entries",len(op),"; held-out cells present:",sum(k in op for k in hk),"/",len(hk), "; breadth present:",sum(c["key"] in op for c in fz["breadth_tasks"]),"/24")
    if snap=="v5_R3":
        bad=[(c["short"],op[c["key"]].get("u_opt") if isinstance(op[c["key"]],dict) else op[c["key"]],c["u_opt"]) for c in fz["heldout_cells"] if c["key"] in op and abs((op[c["key"]].get("u_opt") if isinstance(op[c["key"]],dict) else 0)-c["u_opt"])>1e-9]; print("  u_opt mismatches frozen vs cache:",bad[:3], "entry keys:", list(op[hk[0]].keys()) if isinstance(op[hk[0]],dict) else type(op[hk[0]]))
