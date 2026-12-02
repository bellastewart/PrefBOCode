from common import *
B=block('suite_breadth'); C=cells(B)
tasks=sorted({k[0] for k in C}); methods=sorted({k[1] for k in C})
print(len(tasks),methods)
print('codes',collections.Counter(r['code'] for r in B), 'budgets',collections.Counter(r['budget'] for r in B))
bad=[(k,sorted(v)) for k,v in C.items() if sorted(v)!=list(range(20))]; print('cells w/ seedset != 0..19:',len(bad), 'ncells',len(C))
print('cp grids',collections.Counter(tuple(r['cp_n']) for r in B))
print('human total',collections.Counter((r['method'],r['counts']['N_O']+r['counts']['N_D']) for r in B))
print('final==last cp', sum(abs(r['final']['regret']-r['cp_reg'][-1])>1e-12 for r in B))
print('s per task consistent', all(len({r['s'] for r in B if tid(r)==t})==1 for t in tasks))
print('betas',collections.Counter((r['method'],r['beta'],r['exact_h']) for r in B))
neg=[r for r in B if min(r['cp_reg'])<0]; negf=[r for r in B if r['cp_reg'][-1]<0]
print('neg any cp',len(neg),'neg final',len(negf),collections.Counter((tid(r)[:2]) for r in neg), 'min',min(min(reg(r)) for r in B))
print(collections.Counter(r['method'] for r in neg))
# frozen list check
fz=json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))
print(type(fz), list(fz.keys())[:10] if isinstance(fz,dict) else len(fz))
