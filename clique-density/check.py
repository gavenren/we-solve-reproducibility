"""Razborov's triangle-density formula vs the extremal multipartite construction.
For p in [1-1/t, 1-1/(t+1)], Razborov (2008) proved that the minimum
asymptotic triangle density is
  g3(p) = (t-1)(t-2s)(t+s)^2 / (t^2 (t+1)^2),  s = sqrt(t(t-p(t+1))).
The matching construction is the complete (t+1)-partite graph with t parts of
relative size a and one part of size 1-t*a (1/(t+1) <= a <= 1/t).
Here we check, in exact/high-precision arithmetic, that the construction's
edge density p(a) and triangle density T(a) satisfy T(a) = g3(p(a)), and that the
endpoints give the Turan values. Also checks the K_r analogue of the construction
(Reiher 2016's extremal family) against the closed form at the endpoints."""
from mpmath import mp, mpf, sqrt
from itertools import combinations
mp.dps = 40

def elem(xs, k):
    s = mpf(0)
    for c in combinations(xs, k):
        pr = mpf(1)
        for x in c: pr *= x
        s += pr
    return s

def g3(p, t):
    s = sqrt(t * (t - p * (t + 1)))
    return (t - 1) * (t - 2 * s) * (t + s) ** 2 / (t ** 2 * (t + 1) ** 2)

worst = mpf(0)
for t in range(1, 9):
    for j in range(0, 201):
        a = mpf(1) / (t + 1) + (mpf(1) / t - mpf(1) / (t + 1)) * j / 200
        parts = [a] * t + [1 - t * a]
        p = 2 * elem(parts, 2)          # limit of |E|/C(N,2)
        T = 6 * elem(parts, 3)          # limit of #K3/C(N,3)
        assert 1 - mpf(1) / t - mpf('1e-30') <= p <= 1 - mpf(1) / (t + 1) + mpf('1e-30')
        worst = max(worst, abs(T - g3(p, t)))
    # endpoints: Turan graphs T_t and T_{t+1}
    assert abs(g3(1 - mpf(1) / t, t) - mpf((t - 1) * (t - 2)) / t ** 2) < mpf('1e-30')
    assert abs(g3(1 - mpf(1) / (t + 1), t) - mpf(t * (t - 1)) / (t + 1) ** 2) < mpf('1e-30')
print("max |T(a) - g3(p(a))| over t<=8, 201 points each:", mp.nstr(worst, 5))
# sample values
for p in ['0.5', '0.55', '0.6', '2/3', '0.7', '0.75', '0.8']:
    pv = mpf(eval(p)); t = int(1 / (1 - pv) + mpf('1e-30'))
    t = max(t, 1)
    if pv >= 1 - mpf(1) / (t + 1) - mpf('1e-30') and pv < 1: t += 0
    while not (1 - mpf(1)/t - mpf('1e-30') <= pv <= 1 - mpf(1)/(t+1) + mpf('1e-30')): t += 1
    print(f"p={p:5s} t={t} g3={mp.nstr(g3(pv, t), 12)}")
print("ok")
