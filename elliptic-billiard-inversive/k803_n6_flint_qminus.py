# k803, N = 6: exact Laurent expansion at Q+ (t_0 = 1/eps) of F = sum_{i mod 6} N_i/(t_i t_{i+1}), with
# t_{j+3} = q/t_j (central symmetry on the N = 6 locus). The N = 6 locus is read off from the forward
# recurrence: t_3 (computed from t_1, t_2) must vanish at Q+ (t_3 = q/t_0 -> 0).
import sys
sys.setrecursionlimit(10000)
exec(open("k803_even_flint.py").read().split("t = {0: t0")[0].replace("KT = 8", "KT = 12").replace("t1 = root(I); tm1 = root(-I)", "t1 = root(-I); tm1 = root(I)"))
c3 = t3.c.get(0, G.w(0))
print("t3 constant term at Q+ (locus): real num factors:")
import flint
num = c3.a; numi = c3.b
g = num.gcd(numi) if numi != 0 else num
print("gcd(a,b) =", g.factor())
tt = {0: t0, 1: t1, 2: t2}
for j in range(3): tt[j+3] = tt[j].inv()*q
T = lambda j: tt[j % 6]
mu2 = nu + 1; ap = mu2 + 1; am = 1 - mu2
def h(x, y): return (x*y + q)*nu*G.w(2).inv()
def term(a, x, y, z):
    Ni = (x*ap + a*am)*(y*ap + z*am) - h(a, x)*h(y, z)*4
    return Ni*(x*y).inv()
tot = None
for i in range(6):
    s = term(T(i-1), T(i), T(i+1), T(i+2))
    tot = s if tot is None else tot + s
pp = sorted(p for p in tot.c if p < 0)
print("principal powers:", pp, "K =", tot.K)
for p in pp:
    v = tot.c[p]
    for part, nm in ((v.a, 're'), (v.b, 'im')):
        if part == 0: continue
        print(p, nm, "factors:", [str(f) for f, e in part.factor()[1]])
