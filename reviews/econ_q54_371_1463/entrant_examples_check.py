"""Checks of Section 5 (entrant incidence formula (6) and its two-table sharp bounds) and of
the worked examples in Sections 4-5 of We-Solve issue #1463."""
import itertools, random
import numpy as np
from scipy.optimize import linprog

def Zr(x,h,r):
    hs=sorted([h[i] for i in range(len(x)) if x[i]],reverse=True)
    return hs[r-1] if len(hs)>=r else 0.0
def harm(xs,hs,cap):
    w=sorted([hh for xx,hh in zip(xs,hs) if xx],reverse=True); return sum(w[cap:])

random.seed(11); ok6=True
# (6) by brute force: increase in total delay harm and incumbents' part
for trial in range(3000):
    n=random.randint(1,5); r=random.randint(1,n)
    h=[random.choice([0,1,2,3,5,5,8]) for _ in range(n)]; he=random.choice([0,1,2,3,5,8,9])
    x=[random.randint(0,1) for _ in range(n)]; xe=random.randint(0,1)
    order=sorted(range(n),key=lambda i:-h[i])  # incumbents win ties: serve incumbents first among equal h
    inc_fail=[i for i in order if x[i]]
    # dispatch with entrant: rank by h desc, ties -> incumbents first
    cands=[(h[i],1,i) for i in inc_fail]+([(he,0,'e')] if xe else [])
    cands.sort(key=lambda c:(-c[0],-c[1]))
    served=set(c[2] for c in cands[:r])
    before=sum(h[i] for i in inc_fail[r:])
    after_inc=sum(h[i] for i in inc_fail if i not in served)
    after_tot=after_inc+(he if xe and 'e' not in served else 0)
    Z=Zr(x,h,r)
    ok6 &= abs((after_tot-before)-xe*min(he,Z))<1e-12
    ok6 &= abs((after_inc-before)-xe*Z*(1 if Z<he else 0))<1e-12
print("formula (6), 3000 random cases incl. ties and zero costs:", ok6)

def joint_ext(p,pe,h,he,r,phi,sense):
    n=len(p); ST=list(itertools.product([0,1],repeat=n+1))
    obj=[sense*s[n]*phi(Zr(s[:n],h,r)) for s in ST]
    A=[[1]*len(ST)]+[[s[i] for s in ST] for i in range(n+1)]; b=[1]+list(p)+[pe]
    res=linprog(obj,A_eq=A,b_eq=b,bounds=[(0,1)]*len(ST),method='highs'); return sense*res.fun
def table_ext(p,pe,h,he,r,phi,sense):
    n=len(p); S=np.cumsum(p); var={}
    for b in (0,1):
        for j in range(1,n+1):
            for k in range(1,j+1): var[(b,j,k)]=len(var)
    P={0:1-pe,1:pe}
    def U(b,j,k):
        if k==0: return ('c',P[b])
        if k>j or j==0: return ('c',0.0)
        return ('v',var[(b,j,k)])
    def row(terms):
        a=np.zeros(len(var)); c=0.0
        for coef,(t,v) in terms:
            if t=='c': c+=coef*v
            else: a[v]+=coef
        return a,c
    Aub=[];bub=[];Aeq=[];beq=[]
    for b in (0,1):
        for j in range(1,n+1):
            for k in range(1,j+1):
                a,c=row([(1,U(b,j-1,k)),(-1,U(b,j,k))]);Aub.append(a);bub.append(-c)
                a,c=row([(1,U(b,j,k)),(-1,U(b,j-1,k-1))]);Aub.append(a);bub.append(-c)
    for j in range(1,n+1):
        a,c=row([(1,U(b,j,k)) for b in (0,1) for k in range(1,j+1)]);Aeq.append(a);beq.append(S[j-1]-c)
    obj=np.zeros(len(var)); const=0.0
    for j in range(r,n+1):
        a,c=row([(phi(h[j-1]),U(1,j,r)),(-phi(h[j-1]),U(1,j-1,r))]); obj+=a; const+=c
    res=linprog(sense*obj,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=[(0,1)]*len(var),method='highs')
    return sense*res.fun+const
err=0
for trial in range(200):
    n=random.randint(1,4); r=random.randint(1,n)
    p=[random.random() for _ in range(n)]; pe=random.random()
    h=sorted([random.uniform(0,10) for _ in range(n)],reverse=True); he=random.uniform(0,12)
    for phi in (lambda z:min(he,z), lambda z: z*(1 if z<he else 0)):
        for sense in (1,-1):
            err=max(err,abs(joint_ext(p,pe,h,he,r,phi,sense)-table_ext(p,pe,h,he,r,phi,sense)))
print("entrant two-table bounds vs LP over joint laws, 200 cases n<=4, both phi, min and max: max err",err)

# Section 4 climate-switching example
def costs(q,f):
    one=max(10*.9+0, 10*.5+7*.5+5*q); two=max(9,8.5)+f; return one,two
print("Sec 4: robust WTP at q=0.5:", costs(.5,0)[0]-costs(.5,0)[1], "(claim 2); scenario-2 saving 8+5? ->", 5*.5, "... largest scenario saving claim 2.5")
print("Sec 4: f=1 switch point q where 5q-0.5=1:", 1.5/5)
# Section 5 three-district example: second-crew saving range with marginals 1/2 only, and with pairwise 1/4
ST=list(itertools.product([0,1],repeat=3)); A=[[1]*8]+[[s[i] for s in ST] for i in range(3)]; b=[1,.5,.5,.5]
obj=[1 if sum(s)>=2 else 0 for s in ST]
lo=linprog(obj,A_eq=A,b_eq=b,bounds=[(0,1)]*8,method='highs').fun
hi=-linprog([-o for o in obj],A_eq=A,b_eq=b,bounds=[(0,1)]*8,method='highs').fun
A2=A+[[s[i]*s[j] for s in ST] for i,j in itertools.combinations(range(3),2)]; b2=b+[.25]*3
lo2=linprog(obj,A_eq=A2,b_eq=b2,bounds=[(0,1)]*8,method='highs').fun
hi2=-linprog([-o for o in obj],A_eq=A2,b_eq=b2,bounds=[(0,1)]*8,method='highs').fun
print(f"Sec 5: Pr(N>=2) range, marginals only [{lo:.6f},{hi:.6f}] (claim [1/4,3/4]); with pairwise 1/4 [{lo2:.6f},{hi2:.6f}] (claim 3/4-2t, t in [0,1/4])")
print("Sec 5 entrant example: 0.4*min(9,5) =",0.4*min(9,5))
