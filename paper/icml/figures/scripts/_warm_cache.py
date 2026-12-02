"""Pre-parse every log directory used by the figures (optional; each figure script also does this on demand)."""
import logs
for d in ['v5_heldout_knownS', 'v5_heldout_knownS_baselines', 'v5_K6_baselines', 'v5_K7_residual_knownS',
          'suite_breadth', 'suite_baselines', 'suite_baselines2']:
    logs.load(d)
