"""Checks of the finite-bit transfer in ECON-3-A1 (scalar sequences suffice: all operations are entrywise)."""
from fractions import Fraction as Fr
import random, math
random.seed(1)
# ---- 1. exact cascade identity with rounding errors (eq. predictorerror/piexact) ----
def conv(k,x):  # causal convolution, zero prehistory
    return [sum(k[q]*x[t-q] for q in range(min(t+1,len(k)))) for t in range(len(x))]
def kmul(a,b,n):
    c=[Fr(0)]*n
    for i,x in enumerate(a[:n]):
        if x:
            for j,y in enumerate(b[:n-i]): c[i+j]+=x*y
    return c
def R(nu,n): return [(1-nu)**q for q in range(n)]
Dk=[Fr(1),Fr(-1)]; Sk=[Fr(0),Fr(1)]
worst=0
for trial in range(20):
    M,l=random.choice([(2,1),(3,2),(4,2),(5,3)]); D=M+l; T=40
    nus=[Fr(1,M+1)]*M+[Fr(1,l+1)]*l
    rt=[Fr(random.randint(-64,64),64) for _ in range(T)]
    a=[Fr(0)]*D; c=[Fr(0)]*3; e=[[Fr(0)]*T for _ in range(D)]; hs=[]
    for t in range(T):
        hs.append(sum(a)+3*c[0]-3*c[1]+c[2])
        bt=3+t%4  # arbitrary rounding grids
        u=rt[t]
        for j in range(D):
            u=u-a[j]; exact=a[j]+nus[j]*u; rnd=Fr(round(exact*2**bt),2**bt); e[j][t]=rnd-exact; a[j]=rnd
        c=[u,c[0],c[1]]
    n=T
    F=[kmul(R(nu,n),Dk,n) for nu in nus]
    P=[Fr(1)]+[Fr(0)]*(n-1)
    for f in F: P=kmul(P,f,n)
    D3=kmul(kmul(Dk,Dk,n),Dk,n)
    H=kmul(D3,P,n); ImH=[(1 if q==0 else 0)-H[q] for q in range(n)]
    assert H[0]==1
    pred=conv(ImH,rt)
    for j in range(D):
        k=[Fr(1)]+[Fr(0)]*(n-1)
        for h in range(j+1,D): k=kmul(k,F[h],n)
        k=kmul(kmul(kmul(D3,k,n),Sk,n),R(nus[j],n),n)
        pred=[p+q for p,q in zip(pred,conv(k,e[j]))]
    worst=max(worst,max(abs(x-y) for x,y in zip(pred,hs)))
print("cascade identity h~ = (I-H)r~ + D^3 sum_j (prod_{h>j}F_h) S R_j e_j, 20 random runs with rounding: max discrepancy =",worst)
# ---- 2. weighted kernel norms ----
def wnorm(k): return sum((q+1)**2*abs(x) for q,x in enumerate(k))
print("||S||_w =",wnorm([0,1])," ||I-S||_w =",wnorm([1,-1])," ||D^3||_w =",wnorm([1,-3,3,-1]))
ok=True
for Dd in range(2,60):
  for r in range(1,Dd+1):
    nu=1.0/(r+1); rho=1-nu
    Rw=(1+rho)/(1-rho)**3
    Fw=1+nu*((1+rho)/(1-rho)**3-1)/rho
    ok&= Rw<=2*(Dd+1)**3 and Fw<=10*(Dd+1)**3
print("||R_j||_w <= 2(D+1)^3 and ||F_j||_w <= B* = 10(D+1)^3 for all stage rates 1/(r+1), r<=D<60:",ok)
# truncated numeric confirmation of the closed forms
nu=0.2;rho=0.8;n=4000
print("closed form vs truncated sum, rho=0.8:", (1+rho)/(1-rho)**3, sum((q+1)**2*rho**q for q in range(n)))
# ---- 3. error budget ----
for s in [2,4,8,16]:
  for Dd in [5,20,100]:
    Bs=10*(Dd+1)**3; h0=Fr(1,4096*s*(Dd+1))/Fr(Bs)**Dd  # 2^-b0 at the allowed maximum
    pi=s*(171+56*Dd)*Fr(Bs)**Dd*h0
    assert pi<Fr(1,4)
    tail=max(s*h0/Fr(t)**3*(t+1)**2*4 for t in range(1,50))
    assert tail<=1
print("||pi||_{*,2} < 1/4 and tail <= 1/(4(t+1)^2) at the largest admissible 2^-b0: OK")
# ---- 4. J <= 5k and s*beta <= 2^-12 over a range of games ----
bad=0
for n_ in range(2,40):
  for K in [2,3,4,7,8,16,33]:
    s=2**math.ceil(math.log2(max(2,K))); M=n_*s*s
    v=math.ceil(math.log2(2+n_+M))
    for l0 in [0,1,5,20]:
      l=l0+v; k=l+1; delta=Fr(1,n_*(M+l+2)**2); J=math.ceil(math.log2(n_*(M+l+2)**2))
      beta=math.log2(s)/(2**10*s*J)
      if not (J<=5*k and s*beta<=2**-12+1e-15 and v>=3): bad+=1
print("J<=5k, s*beta<=2^-12, v>=3 on",39*7*4,"parameter sets; failures:",bad)
# ---- 5. normalizer scalar bounds ----
def f(v,beta,d,delta):
    u=(math.sqrt(v*v+4)-v)/2; t=1/u
    return beta*(1+t/d)**d/(1+u+delta/4*u*u)
bad=0
for beta in [1e-3,1e-5]:
  for d in [8,16,32]:
    for R_ in [3.0,10.0,50.0]:
      for v in [x*R_/50 for x in range(-50,51)]:
        hh=1e-6*max(1,abs(v)); fp=(f(v+hh,beta,d,0.01)-f(v-hh,beta,d,0.01))/(2*hh); fv=f(v,beta,d,0.01)
        if not (fv>=beta/(3*(R_+1)**2) and fp>=beta/(12*(R_+1)**6)*(1-1e-6) and fp<=2*fv*(1+1e-6)): bad+=1
print("f >= beta/(3(R+1)^2), f' >= beta/(12(R+1)^6), f' <= 2f on |v|<=R grid; failures:",bad)
m=8;beta=1/(2**13*m); print("m f(0) =",m*f(0,beta,16,0.01)," <1 ;  f(3/(m beta)) * m =",m*f(3/(m*beta),beta,16,0.01)," >1")
