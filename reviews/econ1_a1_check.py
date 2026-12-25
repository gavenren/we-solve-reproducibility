"""Checks for ECON-1-A1: the variation lemma, the absorption arithmetic, and MORM self-play with eta=1/(24 sqrt D)."""
import numpy as np, itertools, math
from fractions import Fraction as Fr
rng=np.random.default_rng(2)
# ---- arithmetic of Theorem (exact) ----
for D in [1,2,5,100]:
    eta2=Fr(1,576*D); coef=Fr(1,4)-40*D*eta2; assert coef==Fr(13,72)
    # Psi bound = B*(1+40 D eta^2/coef), B=3c+10eta^2: check symbolic form 54c/13 + 5/(208 D)
    for c in [Fr(2),Fr(5,2),Fr(7)]:
        B=3*c+10*eta2; Psi=B*(1+40*D*eta2/coef); assert Psi==Fr(54,13)*c+Fr(5,208*D)
print("absorption arithmetic: coefficient 13/72, Psi <= 54c/13 + 5/(208D), R <= (984/13) sqrt(D) c + 15/(26 sqrt D): exact OK; 76-984/13 =",Fr(76)-Fr(984,13))
# ---- variation lemma on random sparse games ----
def expected(u,profile,i,players):
    # u: array over actions of players (in order 'players'), profile: list of mixed strategies; returns vector over own actions
    pass
worst=0
for trial in range(3000):
    N=rng.integers(2,5); m=[int(rng.integers(1,4)) for _ in range(N)]
    i=0; S=[j for j in range(1,N) if rng.random()<0.6]; J=[i]+S
    shape=[m[j] for j in J]; U=rng.random(shape)
    def r(x):
        T=U
        for k in range(len(J)-1,0,-1): T=np.tensordot(T,x[J[k]],axes=([k],[0]))
        v=T  # vector over own actions
        return v-v@x[i]
    x=[rng.dirichlet(np.ones(mj)*rng.uniform(.2,3)) for mj in m]
    y=[np.clip(xj+rng.normal(0,0.1,len(xj)),1e-9,None) for xj in x]; y=[yj/yj.sum() for yj in y]
    lhs=np.max(np.abs(r(x)-r(y)))**2
    rhs=4*sum(np.sum((np.sqrt(x[j])-np.sqrt(y[j]))**2) for j in J)
    worst=max(worst,lhs/rhs if rhs>0 else 0)
print("variation lemma ||r(x)-r(y)||^2 <= 4 sum_J H^2: max ratio over 3000 random sparse games =",round(worst,4))
# ---- MORM self-play ----
def psi_grad(U,c):
    z=U/c; f=np.where(z<=0,1/(1-z),1+z); fp=np.where(z<=0,1/(1-z)**2,1.0)
    S=np.sum(f**(c-1)); val=c*S**(1/(c-1))
    grad=S**(1/(c-1)-1)*f**(c-2)*fp
    return val,grad
def run(N,m,D,T,games):
    K=max(m); c=2+math.log(K); eta=1/(24*math.sqrt(D))
    # sparse dependency sets
    deps=[]
    for i in range(N):
        others=[j for j in range(N) if j!=i]; rng.shuffle(others); deps.append([i]+sorted(others[:D-1]))
    U=[rng.random([m[j] for j in deps[i]]) for i in range(N)]
    Ucum=[np.zeros(m[i]) for i in range(N)]; rprev=[np.zeros(m[i]) for i in range(N)]; maxreg=0; maxpsi=0
    for t in range(T):
        x=[]
        for i in range(N):
            _,g=psi_grad(eta*Ucum[i],c); w=g*(1+4*eta*rprev[i]); x.append(w/w.sum())
        for i in range(N):
            Tn=U[i]
            for k in range(len(deps[i])-1,0,-1): Tn=np.tensordot(Tn,x[deps[i][k]],axes=([k],[0]))
            r=Tn-Tn@x[i]; Ucum[i]+=r; rprev[i]=r
            maxreg=max(maxreg,Ucum[i].max()); maxpsi=max(maxpsi,psi_grad(eta*Ucum[i],c)[0]/c)
    return maxreg,maxpsi,76*math.sqrt(D)*c
for (N,m,D,T) in [(2,[3,3],2,3000),(4,[3,2,3,2],2,3000),(6,[4]*6,3,2000),(8,[3]*8,8,1500)]:
    best=0
    for rep in range(3):
        mr,mp,bd=run(N,m,D,T,None); best=max(best,mr)
    print(f"MORM self-play N={N} K={max(m)} D={D} T={T}: max regret over 3 random games = {best:.3f}  (bound 76 sqrt(D)(2+log K) = {bd:.1f}); max Psi/c = {mp:.3f} (proof gives <= 54/13+small = 4.15+)")
# ---- separable rule ----
worst=0
for trial in range(2000):
    m=rng.integers(1,6); w=rng.random(m); w=w-w.min(); w=w/(w.max()+1e-12)*rng.uniform(0,1)
    reg=w.max()-w.mean(); worst=max(worst,reg/(1-1/m) if m>1 else 0)
print("separable rule: round-one regret / (1-1/m) max over 2000 draws =",round(worst,4))
