"""Independent checks of Propositions 1 and 2 and the Section 5 entrant tables in We-Solve
issue #1463 (ECON-Q54-371). For small n, the set of attainable vectors (E D_0..E D_n)
over ALL joint laws with given marginals (LP over 2^n states) is compared with the linear
image of the triangular table polytope (1) through support functions in random directions."""
import itertools, random
import numpy as np
from scipy.optimize import linprog

def D_vec(x, h):
    # optimal dispatch: serve r highest-h failures; D_r = sum of waiting h's
    hs = sorted([h[i] for i in range(len(x)) if x[i]], reverse=True)
    return [sum(hs[r:]) for r in range(len(x)+1)]

def joint_support(p, h, w, sense=1):
    n=len(p); ST=list(itertools.product([0,1],repeat=n))
    obj=[sense*np.dot(w, D_vec(s,h)) for s in ST]
    A=[[1]*len(ST)]+[[s[i] for s in ST] for i in range(n)]; b=[1]+list(p)
    r=linprog(obj,A_eq=A,b_eq=b,bounds=[(0,1)]*len(ST),method='highs'); assert r.status==0
    return sense*r.fun

def table_support(p, h, w, sense=1):
    # h sorted decreasing assumed; variables u_{jk}, 1<=k<=j<=n
    n=len(p); g=[h[j]-(h[j+1] if j+1<n else 0) for j in range(n)]; S=np.cumsum(p)
    var={}; 
    for j in range(1,n+1):
        for k in range(1,j+1): var[(j,k)]=len(var)
    def U(j,k):
        if k==0: return ('c',1.0)
        if k>j or j==0: return ('c',0.0)
        return ('v',var[(j,k)])
    A_ub=[];b_ub=[];A_eq=[];b_eq=[]
    def row(terms):  # terms: list of (coef, U)
        a=np.zeros(len(var)); c=0.0
        for coef,(t,v) in terms:
            if t=='c': c+=coef*v
            else: a[v]+=coef
        return a,c
    for j in range(1,n+1):
        for k in range(1,j+1):
            a,c=row([(1,U(j-1,k)),(-1,U(j,k))]); A_ub.append(a); b_ub.append(-c)
            a,c=row([(1,U(j,k)),(-1,U(j-1,k-1))]); A_ub.append(a); b_ub.append(-c)
        a,c=row([(1,U(j,k)) for k in range(1,j+1)]); A_eq.append(a); b_eq.append(S[j-1]-c)
    # L_r(u) = sum_j g_j sum_{k=r+1}^j u_jk
    obj=np.zeros(len(var))
    for r in range(n+1):
        for j in range(1,n+1):
            for k in range(r+1,j+1): obj[var[(j,k)]]+=w[r]*g[j-1]
    res=linprog(sense*obj,A_ub=A_ub,b_ub=b_ub,A_eq=A_eq,b_eq=b_eq,bounds=[(0,1)]*len(var),method='highs')
    assert res.status==0
    return sense*res.fun

random.seed(7); err1=0; err2=0
for trial in range(150):
    n=random.choice([2,3,4,5])
    p=[random.random() for _ in range(n)]
    h=sorted([random.uniform(0,10) for _ in range(n)],reverse=True)
    if trial%5==0: h[-1]=h[-2]   # ties
    w=[random.gauss(0,1) for _ in range(n+1)]
    for sense in (1,-1):
        err1=max(err1,abs(joint_support(p,h,w,sense)-table_support(p,h,w,sense)))
    # Prop 2 endpoints
    g=[h[j]-(h[j+1] if j+1<n else 0) for j in range(n)]; S=np.cumsum(p)
    for r in range(n+1):
        e=[0]*(n+1); e[r]=1
        lo=joint_support(p,h,e,1); hi=joint_support(p,h,e,-1)
        Lm=sum(g[j]*max(0,S[j]-r) for j in range(n))
        Lp=sum(g[j]*sum(sorted(p[:j+1],reverse=True)[r:]) for j in range(n))
        err2=max(err2,abs(lo-Lm),abs(hi-Lp))
print("Prop 1: support functions of joint-law set vs table image, 150 random cases (n=2..5, both senses): max err", err1)
print("Prop 2: LP min/max of E D_r vs formula (3), all r: max err", err2)

# simultaneous attainment by the two explicit constructions (exact integration over U)
def construct_expect(p,h,kind):
    n=len(p); S=np.concatenate([[0],np.cumsum(p)])
    # breakpoints of U in [0,1)
    if kind=='floor': bps=sorted(set([0,1]+[ (np.ceil(s)-s)%1 for s in S]))
    else: bps=sorted(set([0,1]+list(p)))
    tot=np.zeros(n+1)
    for a,b in zip(bps[:-1],bps[1:]):
        if b-a<1e-15: continue
        U=(a+b)/2
        if kind=='floor': x=[int(np.floor(U+S[i+1])-np.floor(U+S[i])) for i in range(n)]
        else: x=[int(U<p[i]) for i in range(n)]
        tot+= (b-a)*np.array(D_vec(x,h))
    return tot
err3=0
for trial in range(300):
    n=random.choice([2,3,4,5,6]); p=[random.random() for _ in range(n)]
    h=sorted([random.uniform(0,10) for _ in range(n)],reverse=True)
    g=[h[j]-(h[j+1] if j+1<n else 0) for j in range(n)]; S=np.cumsum(p)
    lo=construct_expect(p,h,'floor'); hi=construct_expect(p,h,'common')
    for r in range(n+1):
        Lm=sum(g[j]*max(0,S[j]-r) for j in range(n))
        Lp=sum(g[j]*sum(sorted(p[:j+1],reverse=True)[r:]) for j in range(n))
        err3=max(err3,abs(lo[r]-Lm),abs(hi[r]-Lp))
print("Prop 2: floor and common-uniform constructions attain all endpoints simultaneously, 300 cases n<=6: max err", err3)
