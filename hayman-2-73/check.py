"""Numerical checks of the He-Tang-Zhang construction (arXiv:2603.20883) for
Hayman-Lingham Problem 2.73 (Rubel).

(1) Basin D of 0 for f(z1,z2) = (z2, (z2^2 - z1)/2): sample points, iterate, and
    confirm every basin point lies in D1 u D2 = {|z1|<25,|z2|<5} u {|z1|>=10+|z2|},
    and that A(L(z)) lies in S = {|u - v^2| < 1 + |v|}  (Prop. 2.3).
(2) Marty check for Lemma 3.1: sup of the spherical derivative |v|/(1+|u+vz|^2)
    over (u,v) in S and |z| <= R stays bounded (normality <=> locally bounded
    spherical derivatives).
(3) Symbolic identity: for F = U(a,b) + z V(a,b),
    F_b F_az - F_a F_bz = -(U_a V_b - U_b V_a), and for F = G(z,H(a,b)) the same
    expression vanishes identically (so (ii) excludes factorization).
"""
import numpy as np, sympy as sp
rng = np.random.default_rng(3)
f = lambda z1, z2: (z2, (z2*z2 - z1) / 2)

N = 400000
R = 30.0
z1 = (rng.uniform(-R, R, N) + 1j*rng.uniform(-R, R, N))
z2 = (rng.uniform(-8, 8, N) + 1j*rng.uniform(-8, 8, N))
w1, w2 = z1.copy(), z2.copy()
alive = np.ones(N, bool)
for _ in range(200):
    with np.errstate(over='ignore', invalid='ignore'):
        w1, w2 = f(w1, w2)
    alive &= np.isfinite(w1) & np.isfinite(w2) & (np.abs(w1) < 1e6) & (np.abs(w2) < 1e6)
basin = alive & (np.abs(w1) < 1e-8) & (np.abs(w2) < 1e-8)
b1, b2 = z1[basin], z2[basin]
inD = ((np.abs(b1) < 25) & (np.abs(b2) < 5)) | (np.abs(b1) >= 10 + np.abs(b2))
x, y = b2/25, b1/25
u, v = x + y*y, y
inS = np.abs(u - v*v) < 1 + np.abs(v)
print(f"(1) sampled {N} points, {basin.sum()} in basin; outside D1uD2: {(~inD).sum()}; image outside S: {(~inS).sum()}")
print("    max |z1| in basin sample:", round(np.abs(b1).max(), 2), " max |z2|:", round(np.abs(b2).max(), 2))

# (2) Marty: sample (u,v) in S with |v| up to 1e4, z in |z|<=2
M = 2_000_000
vv = 10**rng.uniform(-3, 4, M) * np.exp(2j*np.pi*rng.uniform(size=M))
dd = (1 + np.abs(vv)) * np.sqrt(rng.uniform(size=M)) * np.exp(2j*np.pi*rng.uniform(size=M))
uu = vv*vv + dd
zz = 2*np.sqrt(rng.uniform(size=M)) * np.exp(2j*np.pi*rng.uniform(size=M))
sph = np.abs(vv) / (1 + np.abs(uu + vv*zz)**2)
print(f"(2) max spherical derivative over {M} samples with |z|<=2: {sph.max():.4f}")

# (3) symbolic identities
a, b, z = sp.symbols('a b z')
U, V = sp.Function('U')(a, b), sp.Function('V')(a, b)
F = U + z*V
e = sp.diff(F, b)*sp.diff(F, a, z) - sp.diff(F, a)*sp.diff(F, b, z)
print("(3) F=U+zV:", sp.simplify(e + (sp.diff(U, a)*sp.diff(V, b) - sp.diff(U, b)*sp.diff(V, a))) == 0)
H = sp.Function('H')(a, b); w = sp.Symbol('w'); G = sp.Function('G')
Fg = G(z, H)
e2 = sp.diff(Fg, b)*sp.diff(Fg, a, z) - sp.diff(Fg, a)*sp.diff(Fg, b, z)
print("    F=G(z,H(a,b)) gives", sp.simplify(e2))
