# k405 (antipedal of P from f_1) and k407 (antipedal of P' from f_1), small even N (4, 6, 8) excluded by the cluster
# argument of #1534/#1535: exact Laurent expansion at Q+ of the FULL sum (all N terms), with t_{j+N/2} = q/t_j,
# on the N-locus read off from the forward recurrence (t_{N/2} computed from t_0, t_1 must vanish at Q+).
# Usage: python k405_k407_smallN_flint.py {405|407} N [minus]
import sys
rec, N = sys.argv[1], int(sys.argv[2]); minus = len(sys.argv) > 3
src = open('k407_flint_w.py').read()
src = src[:src.index("t = {0: t0")].replace("KT = 8", "KT = 10") if "KT = 8" in src else src[:src.index("t = {0: t0")]
if minus: src = src.replace("t1 = root(I); tm1 = root(-I)", "t1 = root(-I); tm1 = root(I)")
exec(src)
src5 = open('k405_flint_w.py').read(); exec(src5[src5.index("inv2d = "):src5.index("qs = {")])
src7 = open('k407_flint_w.py').read(); exec(src7[src7.index("def g(x)"):src7.index("qs = {")])
fw = [t0, t1]
while len(fw) < N//2 + 1: fw.append(nxt(fw[-2], fw[-1]))
lc = fw[N//2].c.get(0, G.w(0))
gl = lc.a.gcd(lc.b) if lc.b != 0 else lc.a
print("N =", N, "rec", rec, "Q-" if minus else "Q+", "| locus factors:", [str(f) for f, e in gl.factor()[1]])
tt = {j: fw[j] for j in range(N//2)}
for j in range(N//2): tt[j + N//2] = fw[j].inv()*q
T = lambda j: tt[j % N]
tot = None
for i in range(N):
    s = vterm(T(i-1), T(i), T(i+1)) if rec == '405' else wterm(T(i-1), T(i), T(i+1), T(i+2))
    tot = s if tot is None else (tot[0] + s[0], tot[1] + s[1])
for nm, s in zip(("x", "y"), tot):
    pp = sorted(p for p in s.c if p < 0)
    print(nm, "principal powers:", pp, "K =", s.K)
    for p in pp:
        v = s.c[p]
        for part, pn in ((v.a, 're'), (v.b, 'im')):
            if part != 0: print("  ", p, pn, [str(f) for f, e in part.factor()[1]])
