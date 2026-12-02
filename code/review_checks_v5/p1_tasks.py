"""Check K task files against results_v5/frozen_heldout.json."""
import json, shlex, collections, glob, os
R="/global/u2/i/istewart/prefBO/results_v5/"
fz=json.load(open(R+"frozen_heldout.json"))
def ck(c): return (c['problem'],c['g'],c['a'],tuple(c.get('a_coords') or ()),float(c['lam']),c.get('lift_d'))
held={ck(c) for c in fz['heldout_cells']}; assert len(held)==23
breadth={ck(c):c for c in fz['breadth_tasks']}
print("breadth a-types:",collections.Counter((c['a']) for c in fz['breadth_tasks']))
for f in sorted(glob.glob(R+"tasks/K*.tasks")):
    L=[l for l in open(f).read().splitlines() if l.strip()]
    rows=[];
    for l in L:
        t=shlex.split(l); d={}; k=None
        for x in t:
            if x.startswith('--'): k=x[2:]; d[k]=[]
            else: d[k].append(x)
        rows.append(d)
    keys=collections.Counter(tuple(sorted(d.keys())) for d in rows)
    cells=collections.Counter(); meth=collections.Counter(); seeds=collections.Counter(); other=collections.Counter()
    for d in rows:
        c=(d['problem'][0],d['g'][0],d['a'][0],tuple(int(v) for v in d.get('a-coords',[])),float(d['lam'][0]),int(d['lift-d'][0]) if 'lift-d' in d else None)
        cells[c]+=1; meth[d['method'][0]]+=1; seeds[int(d['seed'][0])]+=1
        other[(d['budget'][0],d['out'][0],d['checkpoint-every'][0],d['target-err'][0] if 'target-err' in d else None)]+=1
    dup=len(L)-len(set(L))
    inheld=sum(1 for c in cells if c in held); inbreadth=sum(1 for c in cells if c in breadth)
    print(os.path.basename(f),"lines",len(L),"dups",dup,"cells",len(cells),"in_held",inheld,"in_breadth",inbreadth,"missing_held",len(held-set(cells)))
    print("   methods",dict(meth)); print("   seeds",sorted(seeds.items())); print("   other",dict(other)); print("   argsets",len(keys), "probs",collections.Counter(c[0] for c in cells), "per-cell runs",set(cells.values()))
    if 'K3' in f:
        k1=held
        print("   K3 cells in held:",sum(1 for c in cells if c in held)," all:",sorted(cells)[:20])
        nb=[c for c in breadth if c not in held and c not in cells]; print("   breadth tasks not in K1 nor K3:",nb)
