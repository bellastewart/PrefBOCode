"""Loader: one row per run for all lifted/native RE33/RE37/RE41 runs relevant to the RE33 question.
Keeps checkpoints (x_rec, regret), design-duel queries, simulated designs, hypers."""
import json, glob, os, pickle, sys
ROOT='/pscratch/sd/i/istewart/prefbo_runs/'
dirs=['v2_E1_confirm']+['v2_E2_dim_NS%d'%n for n in (0,100,200,300,500,600)]
for b in ['v2_E5_da1','v2_E5_da2','v2_E5_da4','v2_E5_da4_lam2','v2_E5_heldback']: dirs+=[b,b+'_NS10d']
dirs+=['suite_lift','suite_lift_NS10d']
rows=[]
for d in dirs:
    fs=sorted(glob.glob(ROOT+d+'/*.json'))
    print(d,len(fs),flush=True)
    for f in fs:
        j=json.load(open(f)); m=j['method']; t=j['task']; qs=j['queries']
        rows.append(dict(dir=d,file=os.path.basename(f),task_key=j['task_key'],task=t,problem=t['problem'],a=t['a'],a_coords=tuple(t['a_coords']),lam=t['lam'],
            lift_d=t['lift_d'],method=m['name'],kind=j.get('kind'),budget=j['budget'],seed=j['seed'],n_init_sim=m['n_init_sim'],beta=m['beta'],exact_h=m['exact_h'],
            s=j['noise_scale_s'],u_opt=j['u_opt'],refs=j['refs'],x_opt=j['x_opt'],counts=j['counts'],schedule=j['schedule'],fit_status=j.get('fit_status'),
            ck_n=[c['n_human'] for c in j['checkpoints']],ck_reg=[c['regret'] for c in j['checkpoints']],ck_x=[c['x_rec'] for c in j['checkpoints']],
            ck_hyper=[c.get('hyper') for c in j['checkpoints']],ck_diag=[c.get('diag') for c in j['checkpoints']],
            dq=[(q['x1'],q['x2'],q['label']) for q in qs if q['type']=='D'],
            oq=[(q['y1'],q['y2'],q['label']) for q in qs if q['type']=='O'],
            sq=[(q['x'],q['y'],q['how']) for q in qs if q['type']=='S'],
            rounds=j.get('rounds'),timing=j.get('timing')))
pickle.dump(rows,open('cache/runs.pkl','wb'))
print(len(rows))
