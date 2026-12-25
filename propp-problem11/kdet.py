import numpy as np, random
from az import aztec
def primes_1mod4(k,start=2**30):
    ps=[]; n=start
    while len(ps)<k:
        n+=1
        if n%4==1 and all(n%q for q in range(3,int(n**0.5)+1,2)) and n%2: ps.append(n)
    return ps
def sqrtm1(p):
    for a in range(2,1000):
        r=pow(a,(p-1)//4,p)
        if r*r%p==p-1: return r
def detmod(M,p):
    M=M.copy()%p; n=M.shape[0]; d=1
    for c in range(n):
        piv=np.nonzero(M[c:,c])[0]
        if len(piv)==0: return 0
        r=c+piv[0]
        if r!=c: M[[c,r]]=M[[r,c]]; d=-d
        d=d*int(M[c,c])%p; inv=pow(int(M[c,c]),p-2,p)
        f=(M[c+1:,c]*inv)%p
        M[c+1:,c:]=(M[c+1:,c:]-np.outer(f,M[c,c:])%p)%p
    return d%p
def count_det(cells,nprimes=None):
    B=[c for c in cells if (c[0]+c[1])%2==0]; W=[c for c in cells if (c[0]+c[1])%2]
    if len(B)!=len(W): return 0
    wi={c:k for k,c in enumerate(W)}; n=len(B)
    est=int(n*0.6)+10   # digits bound heuristic: log10 count <= n*log10(2)? use 4 neighbours -> <= n*log10(4)/2.. generous
    if nprimes is None: nprimes=int(n*0.345/9)+4
    ps=primes_1mod4(nprimes); res=[]
    for p in ps:
        I=sqrtm1(p); M=np.zeros((n,n),dtype=np.int64)
        for a,(i,j) in enumerate(B):
            for (di,dj),wt in (((0,1),1),((0,-1),1),((1,0),I),((-1,0),I)):
                c=(i+di,j+dj)
                if c in wi: M[a,wi[c]]=wt
        res.append(detmod(M,p))
    # CRT for value v with |v| = count, det = unit * count where unit in {±1,±i}: try the 4 units
    from functools import reduce
    Mod=reduce(lambda a,b:a*b,ps)
    def crt(rs):
        x=0
        for r,p in zip(rs,ps):
            m=Mod//p; x=(x+r*m*pow(m,-1,p))%Mod
        return x
    cands=[]
    for unit in range(4):
        rs=[(r*pow(pow(sqrtm1(p),unit,p),p-2,p))%p for r,p in zip(res,ps)]
        for sgn in (1,-1):
            v=crt([(sgn*r)%p for r,p in zip(rs,ps)])
            cands.append(v)
    small=min(cands)
    return small
if __name__=='__main__':
    from az import count
    for w in (2,4,6):
        for x in range(0,6):
            R=aztec(x+w)-aztec(x); a=count(R); b=count_det(R); print(w,x,a,b,a==b)
