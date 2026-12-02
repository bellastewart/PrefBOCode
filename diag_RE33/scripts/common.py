import sys, pickle, numpy as np, torch, json
sys.path.insert(0,'/global/u2/i/istewart/prefBO/diag_RE33/code')
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
_T={}
def get_task(tdict):
    k=json.dumps(tdict,sort_keys=True)
    if k not in _T:
        _T[k]=Task(TaskConfig(**tdict))
    return _T[k]
def parts(task,X):
    """returns gh(x), a(x) (scaled, raw U units)"""
    X=torch.as_tensor(X,dtype=torch.double)
    with torch.no_grad():
        h,ar=task._h_a(X)
        return task.g(h).numpy(), (task.cfg.lam*task.c_a*ar).numpy()
def load():
    return pickle.load(open('/global/u2/i/istewart/prefBO/diag_RE33/cache/runs.pkl','rb'))
SHORT={'ours_v2_beta1':'ours','pbo_v2_beta1':'pbo','sim_design_composite_v2_beta1':'simdes','ours_v2_beta1_exacth':'ours_x','sim_design_composite_v2_beta1_exacth':'simdes_x','pbo_eubo':'eubo','bope':'bope'}
def tlabel(r):
    t=r['task']; d=t['lift_d'] or 'nat'
    return f"{t['problem']}|{t['a']}{list(t['a_coords']) if t['a']=='bump' else ''}|lam{t['lam']:g}|d{d}"
