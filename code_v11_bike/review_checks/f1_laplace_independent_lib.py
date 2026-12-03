"""numpy Laplace solver shared by review scripts (same code as in f1_laplace_independent.py)."""
import numpy as np
# ---------------- independent numpy implementation ----------------
def np_kernel(A, B, ls, os_):
    d2 = (((A[:, None, :] - B[None, :, :]) / ls) ** 2).sum(-1)
    return os_ * np.exp(-0.5 * d2)
def sig(z): return 1.0 / (1.0 + np.exp(-z))
def np_laplace(X, comps, mu, ls, os_, iters=200, tol=1e-13):
    """Mode of sum_k log sig(f_w - f_l) - 0.5 (f-mu)^T K^-1 (f-mu); never inverts K (Rasmussen-Williams style)."""
    n = len(X); K = np_kernel(X, X, ls, os_)
    D = np.zeros((len(comps), n)); D[np.arange(len(comps)), comps[:, 0]] = 1; D[np.arange(len(comps)), comps[:, 1]] = -1
    f = mu.copy()
    for it in range(iters):
        z = D @ f; g = D.T @ (1 - sig(z)); W = D.T @ ((sig(z) * (1 - sig(z)))[:, None] * D)
        f_new = mu + K @ np.linalg.solve(np.eye(n) + W @ K, W @ (f - mu) + g)
        done = np.abs(f_new - f).max() < tol; f = f_new
        if done: break
    z = D @ f; g = D.T @ (1 - sig(z)); W = D.T @ ((sig(z) * (1 - sig(z)))[:, None] * D)
    loglik = -np.log1p(np.exp(-z)).sum()
    quad = 0.5 * g @ (f - mu)            # at the mode K^-1 (f-mu) = g
    logdet = np.linalg.slogdet(np.eye(n) + K @ W)[1]
    return dict(f=f, g=g, W=W, K=K, mll=loglik - quad - 0.5 * logdet, loglik=loglik, quad=quad, logdet=logdet, it=it,
                stat=np.abs(f - mu - K @ g).max())
def np_predict(Xs, X, mu_s, L, ls, os_):
    ks = np_kernel(Xs, X, ls, os_); n = len(X)
    mean = mu_s + ks @ L["g"]
    cov = np_kernel(Xs, Xs, ls, os_) - ks @ np.linalg.solve(np.eye(n) + L["W"] @ L["K"], L["W"] @ ks.T)
    return mean, np.diag(cov)

