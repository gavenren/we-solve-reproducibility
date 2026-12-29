"""Peres question tau_TV(1/2) <= c T(1/2) for lazy reversible chains (answered by GKOP arXiv:1209.0039 Thm 1.9).
(1) Two-state lazy chains: sup of tau(1/2)/T(1/2) over a fine grid (record claims sup = 1, not attained).
(2) Exhaustive-in-sets computation of T(1/2), t_prod, tau(1/2), tau(1/4) for random lazy reversible chains, n<=9:
    check T/2 <= t_prod <= T (GKOP proof of Thm 1.9) and report max of tau(1/2)/T(1/2) and tau(1/4)/T(1/2).
(3) beta > 1/2: symmetric two-state chain, T(beta)=0 for beta>1/2 while tau grows."""
import numpy as np, itertools, math
from fractions import Fraction as Fr
def tau(P,mu,delta,tmax=10**5):
    Q=np.eye(len(mu)); t=0
    while t<tmax:
        if 0.5*np.abs(Q-mu).sum(1).max()<=delta+1e-15: return t
        Q=Q@P; t+=1
    return None
def hit(P,A):
    n=len(P); B=[i for i in range(n) if i not in A]; h=np.zeros(n)
    if B:
        M=np.eye(len(B))-P[np.ix_(B,B)]; h[B]=np.linalg.solve(M,np.ones(len(B)))
    return h
def params(P,mu):
    n=len(mu); T=0; tp=0
    for k in range(1,n+1):
        for A in itertools.combinations(range(n),k):
            m=mu[list(A)].sum(); h=hit(P,set(A)).max()
            if m>=0.5-1e-12: T=max(T,h)
            tp=max(tp,m*h)
    return T,tp
# (1) two-state
best=(0,None)
for a in np.concatenate([np.linspace(1e-4,0.5,300),[1e-6,1e-5]]):
    for b in np.linspace(1e-4,0.5,300):
        P=np.array([[1-a,a],[b,1-b]]); mu=np.array([b,a])/(a+b)
        T,_=params(P,mu); t=tau(P,mu,0.5)
        if t/T>best[0]: best=(t/T,(a,b,t,T))
print("(1) two-state sup tau(1/2)/T(1/2) on grid:",best)
# also the record's family b=1/2-e, a=e^2
for e in (0.1,0.03,0.01,0.003):
    a,b=e*e,0.5-e; P=np.array([[1-a,a],[b,1-b]]); mu=np.array([b,a])/(a+b)
    T,_=params(P,mu); print(f"   e={e}: tau={tau(P,mu,0.5)}, T={T:.4f}, ratio={tau(P,mu,0.5)/T:.4f}")
# (2) random chains
rng=np.random.default_rng(7); r12=0; r14=0; okS=True; cnt=0
for n in range(2,10):
    for trial in range(150 if n<8 else 40):
        W=rng.exponential(1,(n,n))**rng.choice([1,2,3]); W=np.triu(W,1); W=W+W.T
        if rng.random()<0.5:  # sparse/path-like
            mask=np.triu(rng.random((n,n))<0.3,1); mask=mask|mask.T
            for i in range(n-1): mask[i,i+1]=mask[i+1,i]=True
            W=W*mask
        deg=W.sum(1); P=0.5*np.eye(n)+0.5*W/deg[:,None]; mu=deg/deg.sum()
        T,tp=params(P,mu)
        okS&= (T/2<=tp*(1+1e-8)) and (tp<=T*(1+1e-8))  # relative tolerance: one 3-state chain has tp/T = 1+1.5e-9 from roundoff
        t2,t4=tau(P,mu,0.5),tau(P,mu,0.25)
        if t2 is None or t4 is None: continue
        r12=max(r12,t2/T); r14=max(r14,t4/T); cnt+=1
print(f"(2) {cnt} random lazy reversible chains (n=2..9): T/2<=t_prod<=T always: {okS}; max tau(1/2)/T(1/2)={r12:.3f}; max tau(1/4)/T(1/2)={r14:.3f}")
# (3)
for e in (0.1,0.01,0.001):
    P=np.array([[1-e,e],[e,1-e]]); mu=np.array([.5,.5])
    print(f"(3) symmetric two-state e={e}: tau(1/4)={tau(P,mu,0.25)}, T(beta)=0 for every beta>1/2 (only A=Omega qualifies)")
