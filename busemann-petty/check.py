"""Ball's cube counterexample to Busemann-Petty: the unit cube Q_n (volume 1)
has central hyperplane sections of volume at most sqrt(2) (K. Ball 1986).
Let B be the Euclidean ball of volume 1; its central sections have volume
s_n = omega_{n-1} * omega_n^{-(n-1)/n}. If s_n > sqrt(2), shrinking B slightly
gives a ball L with vol(L) < 1 = vol(Q_n) but every central section of L larger
than every central section of Q_n, i.e. a counterexample in dimension n.
We list n where s_n > sqrt(2) (expected: n >= 10, matching Ball's result) and
s_n -> sqrt(e)."""
from mpmath import mp, mpf, pi, gamma, sqrt, e
mp.dps = 30
om = lambda k: pi ** (mpf(k) / 2) / gamma(mpf(k) / 2 + 1)
for n in range(2, 31):
    s = om(n - 1) * om(n) ** (-mpf(n - 1) / n)
    print(n, mp.nstr(s, 12), "counterexample" if s > sqrt(2) else "")
print("sqrt(2) =", mp.nstr(sqrt(2), 12), " sqrt(e) =", mp.nstr(sqrt(e), 12))
