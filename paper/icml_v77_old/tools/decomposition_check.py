import json, glob, csv, statistics as st
from collections import defaultdict
R=defaultdict(dict)
for r in csv.DictReader(open('/global/u2/i/istewart/prefBO/analysis_heldout/runs_rescored.csv')):
    if r['n']=='100' and r['lift_d']=='50':
        R[r['method']][(r['problem'],int(r['seed']))]=float(r['regret'])
for f in glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/*L50*.json'):
    d=json.load(open(f)); R['btr'][(d['task']['problem'],d['seed'])]=d['final']['regret']/d['noise_scale_s']
P=['RE34','RE35','RE41','RE42','RE61']
def pooled(m): return [st.mean(R[m][(p,s)] for p in P) for s in range(10)]
for m in ['pbo_v3_knownS','residual_two_phase_lin','residual_two_phase_trueg','btr','ours_v3_knownS','sim_design_composite_v3_knownS','ours_v3','pbo_v3']:
    print(m, round(st.mean(pooled(m)),3))
def diff(a,b):
    x=[u-v for u,v in zip(pooled(a),pooled(b))]; return round(st.mean(x),3), round(st.stdev(x)/len(x)**.5,3), sum(v>0 for v in x)
print('pbo_knownS - res_lin', diff('pbo_v3_knownS','residual_two_phase_lin'))
print('res_lin - btr', diff('residual_two_phase_lin','btr'))
print('btr - ours', diff('btr','ours_v3_knownS'))
print('sim_design - ours', diff('sim_design_composite_v3_knownS','ours_v3_knownS'))
print('pbo_knownS - ours', diff('pbo_v3_knownS','ours_v3_knownS'))
print('ours_v3 - ours_knownS', diff('ours_v3','ours_v3_knownS'))
print('pbo_v3 - ours_v3', diff('pbo_v3','ours_v3'))
print('pbo_knownS - btr', diff('pbo_v3_knownS','btr'))
# --- K7 (told-S proxy-plus-residual), d = 50, final regret / s
for f in glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_K7_residual_knownS/*L50*.json'):
    d=json.load(open(f)); R[d['method']['name']][(d['task']['problem'],d['seed'])]=d['final']['regret']/d['noise_scale_s']
for m in ['residual_two_phase_trueg_knownS','residual_two_phase_lin_knownS']:
    print(m, 'n', len(R[m]), 'pooled', round(st.mean(pooled(m)),3), {p: round(st.mean(R[m][(p,s)] for s in range(10)),2) for p in P})
    print('  ', m, '- ours', diff(m,'ours_v3_knownS'))
    for p in P:
        x=[R[m][(p,s)]-R['ours_v3_knownS'][(p,s)] for s in range(10)]
        print('    ',p, round(st.mean(x),2), round(st.stdev(x)/10**.5,2), 'ours better', sum(v>0 for v in x))
# --- K6b: BOPE-then-refine with 40 outcome comparisons (sensitivity arm added after review), d = 50
files=glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_K6b_btr_o40/*.json'); print('K6b logs', len(files))
for f in files:
    d=json.load(open(f))
    if d['task']['lift_d']==50:
        m=d['method']['name'] if isinstance(d['method'],dict) else d['method']
        R['btr40'][(d['task']['problem'],d['seed'])]=d['final']['regret']/d['noise_scale_s']
print('btr40 d=50 runs', len(R['btr40']), 'pooled', round(st.mean(pooled('btr40')),3), {p: round(st.mean(R['btr40'][(p,s)] for s in range(10)),2) for p in P})
print('btr40 - ours', diff('btr40','ours_v3_knownS'))
print('btr - btr40', diff('btr','btr40'))
for p in P:
    x=[R['btr40'][(p,s)]-R['ours_v3_knownS'][(p,s)] for s in range(10)]
    print('   ',p, round(st.mean(x),2), round(st.stdev(x)/10**.5,2), 'ours better', sum(v>0 for v in x))
# --- K7 guessed proxy, split of regret into g∘h and a parts at d = 50
from collections import defaultdict as dd
G=dd(list)
for f in glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_K7_residual_knownS/*L50*.json'):
    d=json.load(open(f))
    if d['method']['name']=='residual_two_phase_lin_knownS':
        s_=d['noise_scale_s']; G[d['task']['problem']].append((d['final']['regret_gh']/s_, d['final']['regret_a']/s_))
for p in P: print('lin_knownS split', p, round(st.mean(x for x,_ in G[p]),2), round(st.mean(y for _,y in G[p]),2))
