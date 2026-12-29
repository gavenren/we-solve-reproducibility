# k407, N = 8, on the elliptic closure component parametrised by (r, y) (gauss_ratfun_y8.py): exact Laurent
# expansion at Q+ (or Q- with arg 'minus') of the FULL sum of the 8 antipedal vertices. Usage: k407_n8_y.py KT [minus]
import sys
KT_ = int(sys.argv[1]); minus = len(sys.argv) > 2
src = open('k407_flint_w.py').read()
src = src[:src.index("t = {0: t0")].replace("from gauss_ratfun_w import G, d, nu, I", "from gauss_ratfun_y8 import G, d, nu, I").replace("KT = 8", "KT = %d" % KT_)
if minus: src = src.replace("t1 = root(I); tm1 = root(-I)", "t1 = root(-I); tm1 = root(I)")
exec(src)
src7 = open('k407_flint_w.py').read(); exec(src7[src7.index("inv2d = "):src7.index("qs = {")])
N = 8; import os; CTRL = bool(os.environ.get("CTRL"))
fw = [t0, t1]
while len(fw) < N//2 + 1: fw.append(nxt(fw[-2], fw[-1]))
print("t_4 at Q+: lowest powers", sorted(fw[4].c)[:3], "| K =", fw[4].K, flush=True)
tt = {j: fw[j] for j in range(N//2)}
for j in range(N//2): tt[j + N//2] = fw[j].inv()*q
T = lambda j: tt[j % N]
tot = None
for i in range(N if not CTRL else 4):
    s = wterm(T(i-1), T(i), T(i+1), T(i+2))
    tot = s if tot is None else (tot[0] + s[0], tot[1] + s[1])
    print("term", i, "done", flush=True)
for nm, s in zip(("x", "y"), tot):
    print(nm, "Q-" if minus else "Q+", "principal powers:", sorted(p for p in s.c if p < 0), "K =", s.K, flush=True)
