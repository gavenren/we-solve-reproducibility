"""Monochromatic 3-APs in 2-colourings of [n] (Graham; record prb_c2bc54a4).
(a) exact check of the record's identity M = T - C/2 + R/2 for every colouring, r=2 (n<=14) and r=3 (n<=9);
(b) exact minimum V(n) by MaxSAT (pysat RC2): an AP is monochromatic iff it falsifies one of
    (x_a or x_b or x_c), (not x_a or not x_b or not x_c), and it cannot falsify both;
(c) compare V(n)/n^2 with random 1/16 and the quoted asymptotic bounds 1675/32768 and 117/2192."""
import itertools, sys, time
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
def aps(n): return [(a,a+d,a+2*d) for d in range(1,n) for a in range(1,n+1-2*d)]
def ident(n,r):
    A=aps(n); T=len(A)
    w={(i,j):(2*j-i<=n)+(2*i-j>=1)+((j-i)%2==0) for i in range(1,n+1) for j in range(i+1,n+1)}
    for c in itertools.product(range(r),repeat=n):
        col=lambda k:c[k-1]
        M=sum(col(a)==col(b)==col(e) for a,b,e in A); R=sum(len({col(a),col(b),col(e)})==3 for a,b,e in A)
        C=sum(wt for (i,j),wt in w.items() if col(i)!=col(j))
        if 2*M!=2*T-C+R: return False
    return True
print("(a) identity M = T - C/2 + R/2:", all(ident(n,2) for n in range(3,15)), "(r=2, n<=14);", all(ident(n,3) for n in range(3,10)), "(r=3, n<=9)",flush=True)
print(f"(c) constants: random 1/16={1/16:.6f}; quoted lower 1675/32768={1675/32768:.6f}; quoted upper 117/2192={117/2192:.6f}")
N=int(sys.argv[1]) if len(sys.argv)>1 else 40
for n in range(3,N+1):
    t=time.time(); A=aps(n); w=WCNF()
    for a,b,e in A: w.append([a,b,e],weight=1); w.append([-a,-b,-e],weight=1)
    w.append([1])  # colour symmetry
    with RC2(w) as s:
        m=s.compute(); V=s.cost
    col=''.join('R' if v>0 else 'B' for v in m[:n])
    print(f"n={n}: T={len(A)}, V(n)={V}, random T/4={len(A)/4:.2f}, V/n^2={V/n**2:.4f}, optimal colouring {col} ({time.time()-t:.1f}s)",flush=True)
