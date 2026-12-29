# k803, N = 3: exact Laurent expansion at Q+ (t_0 = 1/eps) of F = sum_{i mod 3} N_i/(t_i t_{i+1}),
# t_{j+3} = t_j. Locus: t_2 (forward) = t_{-1} (backward) at Q+ (constant terms).
import sys
exec(open('k803_even_flint.py').read().split("t = {0: t0")[0].replace("KT = 8", "KT = 12"))
diff = t2.c.get(0, G.w(0)) - tm1.c.get(0, G.w(0))
g = diff.a.gcd(diff.b) if diff.b != 0 else diff.a
print("locus factors:", [str(f) for f, e in g.factor()[1]])
tt = {0: t0, 1: t1, 2: t2}
T = lambda j: tt[j % 3]
mu2 = nu + 1; ap = mu2 + 1; am = 1 - mu2
def h(x, y): return (x*y + q)*nu*G.w(2).inv()
def term(a, x, y, z):
    Ni = (x*ap + a*am)*(y*ap + z*am) - h(a, x)*h(y, z)*4
    return Ni*(x*y).inv()
tot = None
for i in range(3):
    s = term(T(i-1), T(i), T(i+1), T(i+2))
    tot = s if tot is None else tot + s
pp = sorted(p for p in tot.c if p < 0)
print("principal powers:", pp, "K =", tot.K)
for p in pp:
    v = tot.c[p]
    for part, nm in ((v.a, 're'), (v.b, 'im')):
        if part == 0: continue
        print(p, nm, "factors:", [str(f) for f, e in part.factor()[1]])
