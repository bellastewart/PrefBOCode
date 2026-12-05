"""Write tasks/REST_node{0..N-1}.tasks: every BL_node*.tasks run whose result json does not exist yet."""
import glob, re, sys
D = '/pscratch/sd/i/istewart/prefbo_runs/drivers/hidim'; N = int(sys.argv[1])
lines = [l.strip() for i in range(4) for l in open(f'{D}/tasks/BL_node{i}.tasks') if l.strip()]
miss = []
for l in lines:
    g = lambda k: re.search(rf'--{k} (\S+)', l).group(1)
    pat = f"{g('out')}/{g('problem')}_*__{g('method')}__b{g('budget')}__s{g('seed')}.json"
    if not glob.glob(pat): miss.append(l)
for i in range(N):
    open(f'{D}/tasks/REST_node{i}.tasks', 'w').write('\n'.join(miss[i::N]) + '\n')
print(f'{len(lines)} runs, {len(miss)} missing, split over {N} nodes')
