from common import *
import pandas as pd
pd.set_option('display.width',250)
FS=json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_sweeps.json'))
for b in FS['blocks']:
    print(b['name'],b['x_name'],[ (c['id'],[(a['x'],a['task']['lam'],a['task'].get('lift_d'),a['out'],len(a['methods'])) for a in c['arms']]) for c in b['chains']])
    print({k for c in b['chains'] for a in c['arms'] for k in a.keys()}, {k for k in b.keys()})
# index all runs by (task_key, lift, method+NS, seed) -> list of (block, rec)
idx=collections.defaultdict(list)
for r in recs: idx[(r['task_key'],r['lift_d'],mname(r),r['seed'])].append(r)
dups=[(k,[r['block'] for r in v]) for k,v in idx.items() if len(v)>1]
print('keys present in >1 directory:',len(dups), collections.Counter(tuple(sorted(b)) for k,b in dups))
nid=sum(1 for k,v in idx.items() if len(v)>1 and len({r['hall'] for r in v})>1 or (len(v)>1 and len({tuple(r['cp_reg']) for r in v})>1))
print('  of which NOT bit-identical (queries or checkpoint regrets):',nid)
print('codes by block/method:'); 
for k,v in sorted(collections.Counter((r['block'],r['method'],r['code']) for r in recs if r['block']!='suite_breadth').items()): print('  ',k,v)
print('seeds per block cell:',collections.Counter((r['block'],) for r in recs))
cc=collections.defaultdict(set)
for r in recs:
    if r['block']!='suite_breadth': cc[(r['block'],r['task_key'],r['lift_d'],mname(r))].add(r['seed'])
print('sweep cells:',len(cc),'cells with seed set != 0..9:',[(k[0],k[3]) for k,v in cc.items() if sorted(v)!=list(range(10))])
print('versions:',collections.Counter(json.dumps(r['versions'],sort_keys=True) for r in recs).most_common(3))
print('method cfg differences between repl-copy and suite for pbo methods:')
print(collections.Counter((r['block'],r['method'],r['budget'],tuple(r['cp_n'])==tuple(range(10,101,10))) for r in recs if r['block']=='suite_repl'))
