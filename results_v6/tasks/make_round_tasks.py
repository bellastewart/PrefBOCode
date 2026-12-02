"""Write a node task file: one pmpbo.run argument line per run, development problem RE37 only."""
import sys
rnd, out = sys.argv[1], f'/pscratch/sd/i/istewart/prefbo_runs/v6_dev_{sys.argv[1]}'
LAM = {4: (3.93, ''), 20: (3.14, ' --lift-d 20'), 50: (3.12, ' --lift-d 50')}
spec = eval(sys.argv[2])  # {d: [methods]}
lines = []
for d, methods in spec.items():
    lam, lift = LAM[d]
    for mth in methods:
        for s in range(10):
            lines.append(f'--problem RE37 --g chebyshev --a bump --a-coords 0 1 2 --lam {lam}{lift} --target-err 0.3 --method {mth} --seed {s} --budget 100 --out {out} --checkpoint-every 10')
open(f'{rnd}_dev.tasks', 'w').write('\n'.join(lines) + '\n')
print(len(lines), 'runs ->', f'{rnd}_dev.tasks')
