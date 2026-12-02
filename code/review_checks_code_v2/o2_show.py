import json, re, sys
rows = [json.loads(l) for l in open('o1_optima.jsonl')]
print(f"{len(rows)} keys checked; max improvement over cached optimum: {max(r['improve_in_s'] for r in rows):+.2e} s ({max(r['improve_over_cached'] for r in rows):+.2e} raw)")
for r in rows:
    k = r['key']; s = r['s']; h = json.loads(k.split('|')[0]); rest = '|'.join(k.split('|')[1:])
    short = f"{h['problem']} {h['a']}{h['a_coords'] if h['a']!='held_back' else ''} te{h['target_err']} {rest}"
    if 'floor_best_member' in r:
        print(f"{short:58s} du={r['improve_in_s']:+.1e}s | corner cached {r.get('cached_best_corner',float('nan'))/s:6.2f}s{'' if r.get('cached_corner_exact') else '(<=)'} mine {r['my_best_corner_regret_vs_cached_uopt']/s:6.2f}s | floor cached {r.get('cached_bope_floor',float('nan'))/s:6.2f}s; over argmax-g(h) set best/mean/worst {r['floor_best_member']/s:6.2f}/{r['floor_mean_member']/s:6.2f}/{r['floor_worst_member']/s:6.2f}s")
    else:
        print(f"{short:58s} du={r['improve_in_s']:+.1e}s | corner cached {r.get('cached_best_corner',float('nan'))/s:6.2f}s floor cached {r.get('cached_bope_floor',float('nan'))/s:6.2f}s")
