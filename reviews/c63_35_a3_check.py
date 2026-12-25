"""Independent checks for ECON-C63-35-A3 (two-date bond economy, moment and oracle bounds)."""
from fractions import Fraction as Fr
import random, math, itertools
import numpy as np
random.seed(5)
def H(mu,k): return sum(w*max(y-k,0) for y,w in mu)
def root(mu,lam):
    # exact root of lam*k - H_mu(k) via the tail-sum scan (25) on sorted atoms
    at=sorted(mu); xs=[Fr(0)]+[y for y,_ in at]
    for j in range(1,len(xs)):
        P=sum(w for y,w in at[j-1:]); S=sum(w*y for y,w in at[j-1:])
        k=S/(lam+P)
        if xs[j-1]<=k<=xs[j]: return k
    raise Exception
def price(h,mu):
    b,w,B=h; lam=(1+b)*B/w; return b*root(mu,lam)/w
def demand(h,y,q):
    b,w,B=h; return max((b*y/q-w)/(1+b),0)
box=[(Fr(a),Fr(c),Fr(d)) for a in (Fr(1,4),Fr(1,2),Fr(3,4)) for c in (Fr(1,2),Fr(1),Fr(2)) for d in (Fr(1,6),Fr(1,3),Fr(1,2))]
# --- constants of Theorem 3/4 over the box (monotone in each coordinate, so corners suffice; checked on corners+grid) ---
def consts(h):
    b,w,B=h; qm=b/(w+(1+b)*B); qp=3*b/(w+(1+b)*B)
    Cq=qp/B; Lq=3*b/((1+b)*qm**2); Ly=b/((1+b)*qm)
    return Cq,Lq*Cq,Ly,b/((1+b)*B),2*w/(1+b)+3*B
g=[(Fr(1,4)+Fr(i,8),Fr(1,2)+Fr(3*j,8),Fr(1,6)+Fr(k,12)) for i in range(5) for j in range(5) for k in range(5)]
M=[max(consts(h)[i] for h in g) for i in range(5)]
print("max over 125-point box grid: C_q =",M[0],"(claimed 324/19)  L_qC_q =",M[1],"(477/5)  L_y =",M[2],"(21/10)  beta/((1+beta)B) =",M[3],"(18/7)  max b =",M[4],"(47/10)")
print("constant max(2C_q, 2+2L_qC_q) =",max(2*M[0],2+2*M[1]),"(claimed 964/5)")
# --- Theorem 2: exact equilibria on random atomic laws, clearing, bracket, (9) and (10) ---
bad=0
for t in range(400):
    h=random.choice(box); b,w,B=h; lam=(1+b)*B/w
    n=random.randint(1,6); ys=[Fr(random.randint(100,300),100) for _ in range(n)]; ws=[Fr(random.randint(1,9)) for _ in range(n)]; Z=sum(ws)
    mu=list(zip(ys,[x/Z for x in ws])); q=price(h,mu); k=q*w/b
    if sum(wt*demand(h,y,q) for y,wt in mu)!=B: bad+=1
    if not (1/(1+lam)<=k<=3/(1+lam)): bad+=1
    qm=b/(w+(1+b)*B); qp=3*b/(w+(1+b)*B)
    qc=qm+(qp-qm)*Fr(random.randint(0,100),100); D=sum(wt*demand(h,y,qc) for y,wt in mu)
    if abs(qc-q)>qc/B*abs(D-B): bad+=1
    # (10) with a perturbed law (W1 computed by CDF integral)
    mu2=[(min(Fr(3),max(Fr(1),y+Fr(random.randint(-20,20),100))),wt) for y,wt in mu]
    W=sum(wt*abs(y2-y) for (y,wt),(y2,_) in zip(mu,mu2))  # coupling cost >= W1, so check the weaker side carefully:
    q2=price(h,mu2)
    if abs(q-q2)>b/((1+b)*B)*W: bad+=1
print("Theorem 2 on 400 random rational laws (clearing, bracket, (9), (10) with a coupling): failures",bad)
# --- Theorem 4: histogram method on random laws, residual <= L_y/n and price error <= 18/(7n) ---
worst=0;worstp=0
for t in range(300):
    h=random.choice(box); b,w,B=h; Cq,_,Ly,c4,_=consts(h)
    N=random.randint(1,8); ys=[Fr(random.randint(1000,3000),1000) for _ in range(N)]; ws=[Fr(random.randint(1,9)) for _ in range(N)]; Z=sum(ws); mu=list(zip(ys,[x/Z for x in ws]))
    n=random.choice([1,2,3,5,10,40])
    bins={}
    for y,wt in mu:
        i=min(int((y-1)*n/2),n-1); bins[i]=bins.get(i,0)+wt
    mun=[(1+(Fr(2*i+1,n)),wt) for i,wt in bins.items()]
    qn=price(h,mun); qtrue=price(h,mu)
    rho=abs(sum(wt*demand(h,y,qn) for y,wt in mu)-B)
    # delta_nu = W1(b#mu_n, b#mu) <= coupling cost along the bin map
    dnu=sum(wt*abs(demand(h,1+Fr(2*min(int((y-1)*n/2),n-1)+1,n),qn)-demand(h,y,qn)) for y,wt in mu)
    worst=max(worst,max(rho,dnu)*n/Fr(21,10)); worstp=max(worstp,abs(qn-qtrue)*n/Fr(18,7))
print("Theorem 4, 300 random laws and bin counts: max residual/(2.1/n) =",float(worst)," max price error/(18/(7n)) =",float(worstp)," (both must be <= 1)")
# --- Section 6 ---
h6=(Fr(1,2),Fr(1),Fr(1,3))
print("Section 6 prices: delta_2 ->",price(h6,[(Fr(2),Fr(1))]),"; (d1+d3)/2 ->",price(h6,[(Fr(1),Fr(1,2)),(Fr(3),Fr(1,2))]))
ok=all(price(h6,[(Fr(1),1-t),(Fr(3),t)])==((1+2*t)/3 if t<=Fr(1,4) else 3*t/(1+2*t)) for t in [Fr(i,40) for i in range(1,40)])
print("(27) switch path at 39 rational t: exact match",ok)
# mean-2 laws: prices within [2/3,3/4]
pr=[]
for t in range(2000):
    n=random.randint(1,4); ys=[Fr(random.randint(100,300),100) for _ in range(n)]; ws=[Fr(random.randint(1,9)) for _ in range(n)]
    Z=sum(ws); mu=list(zip(ys,[x/Z for x in ws])); m=sum(y*w for y,w in mu)
    # shift into mean 2 by mixing with an endpoint atom
    if m<2: a=(2-m)/(3-m); mu=[(y,w*(1-a)) for y,w in mu]+[(Fr(3),a)]
    elif m>2: a=(m-2)/(m-1); mu=[(y,w*(1-a)) for y,w in mu]+[(Fr(1),a)]
    assert sum(y*w for y,w in mu)==2
    pr.append(price(h6,mu))
print("Prop 5: 2000 random mean-2 laws, price range [",min(pr),",",max(pr),"] within [2/3,3/4]:",min(pr)>=Fr(2,3) and max(pr)<=Fr(3,4))
# --- Section 8 counterexample ---
mu8=[(Fr(1),Fr(3,4)),(Fr(3),Fr(1,4))]
print("Section 8: q* =",price(h6,mu8))
for e in [Fr(1,2),Fr(1,10),Fr(1,1000)]:
    qe=1/(2*(1+e)); b1=demand(h6,1,qe); b3=demand(h6,3,qe)
    print(f"   e={e}: b(1)={b1}, b(3)={b3}, int b - B = {Fr(3,4)*b1+Fr(1,4)*b3-Fr(1,3)}, W1(nu_e,nu*) = {Fr(3,4)*b1+Fr(1,4)*(b3-Fr(4,3))}, nu_e({{0}}) = 0 vs 3/4")
# --- Appendix B witnesses ---
def binom_gap(n):
    rho=[(Fr(j,n),Fr(math.comb(n,j),2**(n-1))) for j in range(0,n+1,2)]
    tau=[(Fr(j,n),Fr(math.comb(n,j),2**(n-1))) for j in range(1,n+1,2)]
    mom=all(sum(w*x**p for x,w in rho)==sum(w*x**p for x,w in tau) for p in range(n))
    gap=abs(H(rho,Fr(1,2))-H(tau,Fr(1,2)))
    return mom,gap,Fr(math.comb(n-2,n//2-1),n*2**(n-1))
print("binomial witnesses (41): (moments match below n, gap == formula) for n=2..20 even:",all(m and g==f for m,g,f in [binom_gap(n) for n in range(2,21,2)]))
th=np.linspace(-np.pi,np.pi,400001)[:-1]
def fejer(N): return np.ones_like(th) if N==1 else (np.sin(N*th/2)**2/(N*np.sin(th/2)**2+1e-300))
fail=0
for m in range(1,16):
    a=(1+np.sin(th))/2
    w1=fejer(2*m); w1/=w1.sum(); w2=fejer(m); w2/=w2.sum()
    mom=max(abs((w1*a**p).sum()-(0.5*(w2*a**p).sum()+0.5*0.5**p)) for p in range(m+1))
    gap=(w1*np.maximum(a-.5,0)).sum()-0.5*(w2*np.maximum(a-.5,0)).sum()
    if mom>1e-9 or gap<1/(4*np.pi*(2*m-1))-1e-9: fail+=1
print("Fejer witnesses m=1..15: moment match to 1e-9 and hinge gap >= 1/(4 pi (2m-1)): failures",fail)
# --- Appendix C truncation error ---
def trunc_err(m):
    x=np.linspace(-1,1,2001); worst=0
    for phi in np.linspace(0,np.pi,601):
        c=[(np.sin(phi)-phi*np.cos(phi))/np.pi,(phi-np.sin(phi)*np.cos(phi))/np.pi]+[ (np.sin((j-1)*phi)/(j-1)-np.sin((j+1)*phi)/(j+1))/(np.pi*j) for j in range(2,m+1)]
        p=c[0]+sum(c[j]*np.cos(j*np.arccos(x)) for j in range(1,m+1))
        worst=max(worst,np.abs(np.maximum(x-np.cos(phi),0)-p).max())
    return worst
print("Appendix C: max |hinge - degree-m Chebyshev truncation| vs eta_m:",[(m,round(trunc_err(m),5),round((1/m+1/(m+1))/np.pi,5)) for m in [1,2,4,8,16]])
# --- Theorem 7 code construction ---
m=8; words=[]
for wd in itertools.product([0,1],repeat=m):
    if all(sum(a!=b for a,b in zip(wd,u))>m/4 for u in words): words.append(wd)
kap=math.log(2)-(-0.25*math.log(.25)-.75*math.log(.75))
print(f"Theorem 7: greedy code m={m}: {len(words)} words >= exp(kappa m) = {math.exp(kap*m):.2f}")
def W1line(mu,nu):
    pts=sorted(set([x for x,_ in mu]+[x for x,_ in nu])); F=G=0; tot=0
    for i,x in enumerate(pts[:-1]):
        F+=sum(w for y,w in mu if y==x); G+=sum(w for y,w in nu if y==x); tot+=abs(F-G)*(pts[i+1]-x)
    return tot
def mub(bw,m):
    out=[]
    for i,bi in enumerate(bw):
        l,u=Fr(i,m),Fr(i+1,m); z=(l+u)/2
        out+= [(z,Fr(1,m))] if bi==0 else [(l,Fr(1,2*m)),(u,Fr(1,2*m))]
    return out
ok=all(W1line(mub(a,m),mub(b,m))==Fr(sum(x!=y for x,y in zip(a,b)),2*m*m) for a,b in itertools.combinations(words[:12],2))
print("(40) W1(mu_b,mu_c) = d_H/(2m^2) exactly on 66 pairs:",ok, "; all means 1/2:",all(sum(x*w for x,w in mub(a,m))==Fr(1,2) for a in words))
