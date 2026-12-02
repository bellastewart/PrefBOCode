# Independent loader: raw JSON logs -> one pickle of per-run records (no use of suite/analyze.py)
import json, glob, os, pickle, hashlib, sys
R="/pscratch/sd/i/istewart/prefbo_runs/"
recs=[]
for blk in ["suite_breadth","suite_lam","suite_da","suite_lift","suite_lift_NS10d","suite_repl"]:
    fs=sorted(glob.glob(R+blk+"/*"))
    for f in fs:
        if not f.endswith(".json"):
            print("NONJSON",f); continue
        d=json.load(open(f))
        t=d['task']; s=d['noise_scale_s']
        q=d['queries']
        hq=hashlib.md5(json.dumps([ {k:v for k,v in x.items()} for x in q if x['type']!='S'],sort_keys=True).encode()).hexdigest()
        hall=hashlib.md5(json.dumps(q,sort_keys=True).encode()).hexdigest()
        r=dict(block=blk,file=os.path.basename(f),task_key=d['task_key'],problem=t['problem'],g=t['g'],a=t['a'],
               held_back=t['held_back'],a_coords=tuple(t['a_coords']) if t['a_coords'] else None,lam=t['lam'],lift_d=t['lift_d'],
               method=d['method']['name'],n_init_sim=d['method']['n_init_sim'],exact_h=d['method'].get('exact_h'),beta=d['method'].get('beta'),
               seed=d['seed'],budget=d['budget'],s=s,u_opt=d['u_opt'],x_opt=d['x_opt'],
               counts=d['counts'],code=d['code_version'],fit_status=d.get('fit_status'),fit_failures=d.get('fit_failures'),
               cp_n=[c['n_human'] for c in d['checkpoints']],
               cp_reg=[c['regret'] for c in d['checkpoints']],
               cp_U=[c['U_rec'] for c in d['checkpoints']],
               cp_x=[c['x_rec'] for c in d['checkpoints']],
               cp_NS=[c['N_S'] for c in d['checkpoints']],cp_NO=[c['N_O'] for c in d['checkpoints']],cp_ND=[c['N_D'] for c in d['checkpoints']],
               cp_extra=[{k:v for k,v in c.items() if k not in ('diag','hyper','x_rec')} for c in d['checkpoints']],
               final=d.get('final'),refs=d.get('refs'),keys=sorted(d.keys()),schedule=d['schedule'],hq=hq,hall=hall,
               wall=(d.get('timing') or {}).get('total'),cli=d['cli'],method_cfg=d['method'],
               n_selfduel=sum(1 for x in q if x['type']=='D' and x['x1']==x['x2']),
               d=len(d['checkpoints'][0]['x_rec']), versions=d.get('versions'), nj=d.get('n_jittered_pairs'))
        recs.append(r)
    print(blk,len(fs),file=sys.stderr)
pickle.dump(recs,open("runs.pkl","wb"))
