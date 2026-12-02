"""pmpbo: preferential BO with partially measurable preferences (experiment package).

Importing this package sets torch's default dtype to float64. Besides being
what GP code wants, it is required for exact scoring: bocode 1.0.1's RE
problems build their outputs with ``torch.zeros`` in the default dtype, which
would otherwise round every objective to float32.
"""
import torch

torch.set_default_dtype(torch.float64)
