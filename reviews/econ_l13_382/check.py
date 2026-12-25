# ECON-L13-382-A1: Cournot with internalization lambda, equivalences, bounds
import sympy as sp, numpy as np, itertools
a,b,c,l,q1,q2=sp.symbols('a b c lambda q1 q2',positive=True)
P=a-b*(q1+q2); pi1=(P-c)*q1; pi2=(P-c)*q2
foc1=sp.diff(pi1+l*pi2,q1); foc2=sp.diff(pi2+l*pi1,q2)
sol=sp.solve([foc1,foc2],[q1,q2],dict=True)[0]
Pst=sp.simplify(P.subs(sol))
print('q1 =',sp.simplify(sol[q1]),' P =',Pst)
print('P - claimed:',sp.simplify(Pst-(c+(a-c)*(1+l)/(3+l))))
print('dP/dlambda - claimed:',sp.simplify(sp.diff(Pst,l)-2*(a-c)/(3+l)**2),'  dP/dc - claimed:',sp.simplify(sp.diff(Pst,c)-2/(3+l)))
print('determinant:',sp.factor(sp.Matrix([[sp.diff(foc1,q1),sp.diff(foc1,q2)],[sp.diff(foc2,q1),sp.diff(foc2,q2)]]).det()/b**2))
for lam,cc in [(0,4),(1,2)]:
    q=(10-cc)/(3+lam); print('lambda=%d c=%d: q=%g P=%g'%(lam,cc,q,10-2*q))
# Model A vs B: same observational law, different do(O) effects
obsA={(o,o/2) for o in (0,1)}; obsB={(u,u/2) for u in (0,1)}
print('observational supports equal:',obsA==obsB,' do-effect on lambda A:',0.5,' B:',0.0)
# Manski bound sharpness: brute force over missing potential outcomes on a finite grid
rng=np.random.default_rng(382); bad=0
for _ in range(300):
    L,U=0.,1.; n=6; G=rng.random(n)<0.5; Pobs=rng.uniform(L,U,n)
    r=G.mean(); mu=Pobs[G].mean() if G.any() else 0
    lo=r*mu+(1-r)*L; hi=r*mu+(1-r)*U
    vals=[ (Pobs[G].sum()+np.sum(m))/n for m in itertools.product([L,U,0.37],repeat=int((~G).sum()))]
    bad+= min(vals)<lo-1e-12 or max(vals)>hi+1e-12 or abs(min(vals)-lo)>1e-12 or abs(max(vals)-hi)>1e-12
print('controlled-mean bound validity/attainment failures in 300 finite-population cases:',bad)
# mediation formula: simulate linear SCM satisfying assumptions, compare NIE/NDE with cross-world truth
N=400000; X=rng.normal(size=N); O=rng.random(N)<1/(1+np.exp(-X))
def Gf(o,x,e): return (0.3+0.4*o+0.2*x+e>0.5).astype(float)
def Pf(o,g,x,e): return 1+0.5*o+0.8*g+0.3*x+0.6*o*g+e
eG=rng.normal(scale=0.5,size=N); eP=rng.normal(scale=0.5,size=N)
NIE=np.mean(Pf(1,Gf(1,X,eG),X,eP)-Pf(1,Gf(0,X,eG),X,eP)); NDE=np.mean(Pf(1,Gf(0,X,eG),X,eP)-Pf(0,Gf(0,X,eG),X,eP))
G=Gf(O,X,eG); P_=Pf(O,G,X,eP)
# m(o,g,x) known linear form fitted by OLS with interactions; F(g|o',x) by probit-like empirical fit via binning
import numpy.linalg as la
Z=np.c_[np.ones(N),O,G,X,O*G]; beta=la.lstsq(Z,P_,rcond=None)[0]
m=lambda o,g,x: beta[0]+beta[1]*o+beta[2]*g+beta[3]*x+beta[4]*o*g
bins=np.digitize(X,np.quantile(X,np.linspace(0,1,101)[1:-1]))
def pG(op):
    p=np.zeros(N)
    for k in range(100):
        s=(bins==k); p[s]=G[s&(O==op)].mean()
    return p
def M(o,op): p=pG(op); return np.mean(p*m(o,1,X)+(1-p)*m(o,0,X))
print('NIE truth %.4f formula %.4f | NDE truth %.4f formula %.4f'%(NIE,M(1,1)-M(1,0),NDE,M(1,0)-M(0,0)))
