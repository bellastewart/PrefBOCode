"""Independent loader (reviewer). One row per run; checkpoints kept as arrays. No reuse of analysis_E code."""
import json, glob, os, hashlib, pickle, sys
ROOT='/pscratch/sd/i/istewart/prefbo_runs/'
dirs=['v2_E1_confirm','v2_E3_noise']+['v2_E2_dim_NS%d'%n for n in (0,100,200,300,500,600)]+['v2_E4_cost%d'%c for c in (1,2,4,8)]
for b in ['v2_E5_da1','v2_E5_da2','v2_E5_da4','v2_E5_da4_lam2','v2_E5_heldback']: dirs+=[b,b+'_NS10d']
rows=[]
for d in dirs:
    fs=sorted(glob.glob(ROOT+d+'/*.json'))
    print(d,len(fs),flush=True)
    for f in fs:
        try: j=json.load(open(f))
        except Exception as e: print('BAD',f,e); continue
        m=j['method']; t=j['task']
        qs=j['queries']
        hq=hashlib.md5(json.dumps([[q['type'],q.get('x',q.get('x1')),q.get('x2'),q.get('label')] for q in qs if q['type']!='S']).encode()).hexdigest()
        fs_=j.get('fit_status') or {}
        rows.append(dict(dir=d,file=os.path.basename(f),task_key=j['task_key'],problem=t['problem'],a=t['a'],a_coords=tuple(t['a_coords']),lam=t['lam'],
            lift_d=t['lift_d'],target_err=t['target_err'],method=m['name'],kind=j.get('kind'),budget=j['budget'],seed=j['seed'],n_init_sim=m['n_init_sim'],
            c_S=m['c_S'],c_O=m['c_O'],c_D=m['c_D'],exact_h=m['exact_h'],beta=m['beta'],ckpt_every=m['checkpoint_every'],
            s=j['noise_scale_s'],u_opt=j['u_opt'],std_g=j['std_g'],c_a=j['c_a'],refs=j['refs'],x_opt=j['x_opt'],
            N_S=j['counts']['N_S'],N_O=j['counts']['N_O'],N_D=j['counts']['N_D'],final_regret=j['final']['regret'],final_x=j['final']['x_rec'],
            schedule=j['schedule'],fit_status=fs_,fit_failures=j.get('fit_failures'),code_version=j['code_version'],engine=j.get('engine'),qhash=hq,
            n_selfduel=sum(1 for q in qs if q['type']=='D' and q['x1']==q['x2']),
            ck_n=[c['n_human'] for c in j['checkpoints']],ck_reg=[c['regret'] for c in j['checkpoints']],ck_U=[c['U_rec'] for c in j['checkpoints']],
            ck_x=[c['x_rec'] for c in j['checkpoints']],ck_NS=[c['N_S'] for c in j['checkpoints']],ck_NO=[c['N_O'] for c in j['checkpoints']],
            ck_diag=[{k:v for k,v in (c.get('diag') or {}).items() if k!='ls_a'} for c in j['checkpoints']],
            ck_lsa=[(c.get('diag') or {}).get('ls_a') for c in j['checkpoints']],
            dq_frac_bound=[ (sum(1 for v in q['x1']+q['x2'] if v in (0.0,1.0))/ (2*len(q['x1']))) for q in qs if q['type']=='D'],
            ))
pickle.dump(rows,open('runs.pkl','wb'))
print(len(rows))
