import sympy as sp, sys
from fractions import Fraction as F
U=sp.symbols('u')
def pred_lead(w):
    m=w//2; e=m*m//2+3*m; den=1
    for j in range(3,m,2): den*=j**(m-j)
    return F(2**e, den**4)
def pred_deg(w):
    m=w//2; return m*m if m%2==0 else m*m-1
for w in map(int,sys.argv[1:]):
    d={}
    for l in open(f'data/kvals_w{w}.txt'): a,b=l.split(); d[int(a)]=int(b)
    xs=sorted(d); k=2 if w%4==0 else 4
    c={0:1,2:F(1,2),6:2,4:1}[w%8]
    roots={}
    for x in xs:
        v=F(d[x])/c; assert v.denominator==1
        r,ex=sp.integer_nthroot(int(v),k); assert ex,(w,x); roots[x]=r
    s=sp.Rational(w,4); pts=[((x+s)**2,roots[x]) for x in xs]
    D=pred_deg(w)//(2*k)
    M=sp.interpolate(pts[:D+1],U)
    ok=all(M.subs(U,uu)==rr for uu,rr in pts)
    lead=F(int(sp.Poly(M,U).LC().p),int(sp.Poly(M,U).LC().q))**k*c
    print(f'w={w}: leftmost const {c}, power {k}, deg_u M={sp.degree(M,U)} (pred {D}), all {len(pts)} points fit: {ok}, extra checks {len(pts)-D-1}, lead matches prediction: {lead==pred_lead(w)}')
    open(f'data/M_w{w}.txt','w').write(str(sp.expand(M))+'\n')
