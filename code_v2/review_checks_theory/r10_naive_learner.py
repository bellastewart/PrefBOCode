"""r10: Monte-Carlo check of Prop. naive (a) three-query learner and (b) {S,D} learner
(setting_and_identifiability.tex, rev. 2), exactly as specified in the proof, on tiny instances.
d=2, m=1, d_a=1 (active coordinate = x_2). Binomial sampling replaces individual Bernoulli draws
(the learners are non-adaptive / two-stage, so this is exact). Sample sizes are multiplied by
`scale` to probe the slack of the constants."""
import numpy as np
rng = np.random.default_rng(10)
sig = lambda u: 1 / (1 + np.exp(-u))
logit = lambda p: np.log(p / (1 - p))
kap = lambda D: 2 + 2 * np.cosh(D)

Bh, Bg, Ba, L, sS, m = 1.0, 0.5, 0.5, 1.0, 0.1, 1
lx, la = 0.5, 0.5
kx = lambda X, Z: np.exp(-((X[:, None, :] - Z[None, :, :]) ** 2).sum(-1) / (2 * lx ** 2))
ka1 = lambda u, v: np.exp(-(u[:, None] - v[None, :]) ** 2 / (2 * la ** 2))

def make_instance(kind):
    # h in the Bh-ball of H_kx: h = sum c_i kx(.,p_i), norm^2 = c^T K c
    P = rng.uniform(0, 1, (4, 2)); c = rng.normal(size=4)
    c *= Bh * rng.uniform(0.6, 1.0) / np.sqrt(c @ kx(P, P) @ c)
    h = lambda X: kx(X, P) @ c
    # a in the Ba-ball of H_ka (function of x_2)
    if kind == "extremal_a":
        u = np.array([0.0, 1.0]); ca = np.array([1.0, -1.0]) * rng.choice([-1, 1])
    else:
        u = rng.uniform(0, 1, 3); ca = rng.normal(size=3)
    ca *= Ba / np.sqrt(ca @ ka1(u, u) @ ca)
    a = lambda X: ka1(X[:, 1], u) @ ca
    # g: |g|<=Bg, Lip<=L on [-Bh,Bh]
    if kind == "needle_g":
        y0 = rng.uniform(-0.3, 0.3); g = lambda y: np.clip(Bg - L * np.abs(y - y0), -Bg, Bg)
    else:
        w = rng.uniform(1, 2); ph = rng.uniform(0, 6); g = lambda y: Bg * np.sin(w * y + ph) * min(1.0, L / (Bg * w))
    return h, g, a

def nets(eps):
    eta = eps / (5 * (L * np.sqrt(m) * Bh + Ba))
    # rho = max(d_kx, d_ka) <= ||.||_2 / min(lx,la): Euclidean radius eta*min(lx,la) suffices
    r = eta * min(lx, la); k = int(np.ceil(np.sqrt(2) / (2 * r)))
    g1 = (np.arange(k) + 0.5) / k
    C = np.stack(np.meshgrid(g1, g1, indexing="ij"), -1).reshape(-1, 2)
    etaA = eps / (10 * Ba); kA = int(np.ceil(1 / (2 * etaA * la)))
    NA = (np.arange(kA) + 0.5) / kA
    return C, NA

def run_a(inst, eps, delta, scale, C, NA):
    h, g, a = inst
    etaY = eps / (60 * L); kY = int(np.ceil(2 * Bh / (2 * etaY)))
    NY = -Bh + (np.arange(kY) + 0.5) * 2 * Bh / kY
    P = len(C) + len(NA)
    nO = int(np.ceil(scale * 1800 * kap(2 * Bg) ** 2 / eps ** 2 * np.log(6 * len(NY) / delta)))
    nS = int(np.ceil(scale * 7200 * sS ** 2 * L ** 2 * m / eps ** 2 * np.log(6 * m * P / delta)))
    nD = int(np.ceil(scale * 50 * kap(2 * Bg + 2 * Ba) ** 2 / eps ** 2 * np.log(6 * len(NA) / delta)))
    # step 1
    p = sig(g(NY) - g(NY[0])); ph = rng.binomial(nO, p) / nO
    ghat = logit(np.clip(ph, sig(-2 * Bg), sig(2 * Bg))); ghat[0] = 0.0
    gh = lambda z: ghat[np.abs(z[:, None] - NY[None, :]).argmin(1)]
    # step 2
    XU = np.stack([np.full(len(NA), 0.5), NA], -1)
    hbC = h(C) + sS / np.sqrt(nS) * rng.normal(size=len(C))
    hbU = h(XU) + sS / np.sqrt(nS) * rng.normal(size=len(NA))
    # step 3
    U = lambda X: g(h(X)) + a(X)
    pd = sig(U(XU) - U(XU[:1])); pdh = rng.binomial(nD, pd) / nD
    D = 2 * Bg + 2 * Ba
    ahat = logit(np.clip(pdh, sig(-D), sig(D))) - (gh(hbU) - gh(hbU[:1])); ahat[0] = 0.0
    # step 4
    Uhat = gh(hbC) + ahat[np.abs(C[:, 1][:, None] - NA[None, :]).argmin(1)]
    xh = C[Uhat.argmax()]
    return xh, (len(NY) - 1) * nO, (len(NA) - 1) * nD, P * nS

def run_b(inst, eps, delta, scale, C, NA):
    h, g, a = inst
    etaY = eps / (20 * L); kY = int(np.ceil(2 * Bh / (2 * etaY)))
    NY = -Bh + (np.arange(kY) + 0.5) * 2 * Bh / kY
    nS = int(np.ceil(scale * 3200 * sS ** 2 * L ** 2 * m / eps ** 2 * np.log(4 * m * len(C) / delta)))
    nD = int(np.ceil(scale * 50 * kap(2 * Bg + 2 * Ba) ** 2 / eps ** 2 * np.log(4 * len(NY) * len(NA) / delta)))
    hb = h(C) + sS / np.sqrt(nS) * rng.normal(size=len(C))
    key = np.abs(hb[:, None] - NY[None, :]).argmin(1) * len(NA) + np.abs(C[:, 1][:, None] - NA[None, :]).argmin(1)
    _, idx = np.unique(key, return_index=True)
    R = C[idx]
    U = lambda X: g(h(X)) + a(X)
    pd = sig(U(R) - U(R[:1])); pdh = rng.binomial(nD, pd) / nD
    D = 2 * Bg + 2 * Ba
    Uh = logit(np.clip(pdh, sig(-D), sig(D))); Uh[0] = 0
    return R[Uh.argmax()], 0, (len(R) - 1) * nD, len(C) * nS

fine1 = np.linspace(0, 1, 301)
FINE = np.stack(np.meshgrid(fine1, fine1, indexing="ij"), -1).reshape(-1, 2)

def regret(inst, xh, C):
    h, g, a = inst
    U = lambda X: g(h(X)) + a(X)
    return max(U(FINE).max(), U(C).max()) - U(xh[None, :])[0]

eps, delta = 0.4, 0.1
C, NA = nets(eps)
print(f"eps={eps} delta={delta}; |C|={len(C)} N_A={len(NA)}")
for name, fn in (("(a) three-query", run_a), ("(b) {S,D}", run_b)):
    for scale in (1.0, 1e-2, 1e-3, 1e-4, 1e-5):
        regs = []; cnt = None
        for rep in range(150):
            kind = ("generic", "needle_g", "extremal_a")[rep % 3]
            inst = make_instance(kind)
            xh, nO, nD, nS = fn(inst, eps, delta, scale, C, NA)
            regs.append(regret(inst, xh, C)); cnt = (nO, nD, nS)
        regs = np.array(regs)
        print(f"{name} scale={scale:g}: N_O={cnt[0]:.3g} N_D={cnt[1]:.3g} N_S={cnt[2]:.3g} | "
              f"fail rate P(r>eps)={np.mean(regs > eps):.3f} (target <= {delta}), max r={regs.max():.3f}, mean r={regs.mean():.4f}")

# (c) outcome-only learner (B_a := 0) vs Delta_a: regret <= Delta_a + 2 eps'  (Cor. T2a(g))
print("Cor T2a(g): {S,O} learner (three-query with B_a:=0); check r <= Delta_a + 2*eps' and compare with Delta_a/2")
def delta_a(inst, pts):
    h, g, a = inst
    f = g(h(pts)); s = f.max() - f
    dk = np.sqrt(np.maximum(0, 2 - 2 * ka1(pts[:, 1], pts[:, 1])))
    return (Ba * dk - s[:, None] - s[None, :]).max()
sub = FINE[rng.choice(len(FINE), 1500, replace=False)]
viol = 0; rows = []
for rep in range(40):
    inst = make_instance(("generic", "extremal_a")[rep % 2])
    h, g, a = inst
    Dl = delta_a(inst, np.vstack([sub, C]))
    # learner ignores a: Uhat = ghat(hbar)
    xh, *_ = run_a((h, g, lambda X: np.zeros(len(X))), eps / 4, delta, 1e-2, C, NA[:1])
    r = regret(inst, xh, C)
    rows.append((r, Dl)); viol += r > Dl + 2 * eps / 4 + 1e-9
rows = np.array(rows)
print(f"violations of r <= Delta_a + 2eps': {viol}/40; r/Delta_a range [{(rows[:,0]/rows[:,1]).min():.3f},{(rows[:,0]/rows[:,1]).max():.3f}], Delta_a range [{rows[:,1].min():.3f},{rows[:,1].max():.3f}]")
