# prefbo environment

Activate (one-liner):

```bash
source /pscratch/sd/i/istewart/envs/prefbo/bin/activate && export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
```

- uv venv, CPython 3.12.13, at `/pscratch/sd/i/istewart/envs/prefbo` (created 2026-11-30, uv 0.11.23).
- Pinned versions: `requirements.lock.txt` (79 packages). Key pins: torch 2.15.0 (+cu132 build, `torch.cuda.is_available()` is True on the login-node A100), botorch 0.18.1, gpytorch 1.15.2, linear-operator 0.6.1, bocode 1.0.1 (extras `modact`, `truss`), numpy 2.5.5, scipy 1.18.1, pandas 3.1.2, matplotlib 3.11.2, pytest 9.2.0.
- Rebuild: `uv venv --python 3.12 <dir> && uv pip install --python <dir>/bin/python -r requirements.lock.txt`
- `BOCODE_CACHE_DIR` keeps bocode's download-on-demand cache out of `~/.cache/bocode`. Nothing has been downloaded into it: the Mazda / MOPTA08 problems fetch and execute precompiled binaries with no pinned checksum and were deliberately not run.
- Install note: the first `uv pip install` failed on a broken entry in the shared uv cache (`jinja2-3.1.6 ... METADATA: No such file or directory`); worked around with `uv pip install --no-cache jinja2==3.1.6`. The shared cache itself was not modified by hand.
- /pscratch is purged periodically; if the env disappears, rebuild from the lock file.
