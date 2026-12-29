"""Andre/Diaconis-Isaacs supercharacter theory of U_n(F_q), q prime, built from scratch:
  superclass of 1+x = {1+uxv}, supercharacter chi_lambda(1+x) = |U lambda|/|U lambda U| * sum_{mu in U lambda U} theta(mu(x)),
  theta(t)=exp(2 pi i t/q), functionals acted on by Lambda -> u^T Lambda v^T (restricted to strictly upper entries).
Checks, for (n,q) in the list:
 (i)  every single-box chi_{ij,a} is irreducible (<chi,chi> = 1);
 (ii) the joint value fibres of all single-box characters are exactly the superclasses (so the Andre theory is the
      coarsest theory keeping them as singleton blocks, by the record's criterion SCF = C[E]);
 (iii) every basic supercharacter (labelled rook placement) is the pointwise product of its single-box characters."""
import numpy as np, itertools, sys
def run(n,q):
    pos=[(i,j) for i in range(n) for j in range(i+1,n)]; m=len(pos)
    X=np.array(list(itertools.product(range(q),repeat=m)),dtype=np.int64)  # all x in n(F_q)
    N=len(X)
    def mat(v):
        A=np.zeros((n,n),dtype=np.int64)
        for k,(i,j) in enumerate(pos): A[i,j]=v[k]
        return A
    Us=[np.eye(n,dtype=np.int64)+mat(v) for v in X]
    upper=lambda A: tuple(A[i,j]%q for (i,j) in pos)
    idx={tuple(v):k for k,v in enumerate(X)}
    # superclasses
    sc=-np.ones(N,dtype=int); c=0
    for k in range(N):
        if sc[k]>=0: continue
        x=mat(X[k])
        for u in Us:
            ux=u@x
            for v in Us:
                sc[idx[upper(ux@v)]]=c
        c+=1
    def orbit(L, two_sided=True):
        S=set()
        for u in Us:
            uL=u.T@L
            if two_sided:
                for v in Us: S.add(upper(uL@v.T))
            else: S.add(upper(uL))
        return S
    w=np.exp(2j*np.pi/q)
    def chi(L):
        O2=orbit(L); O1=orbit(L,False)
        M=np.array(sorted(O2),dtype=np.int64)
        return len(O1)/len(O2)*(w**((X@M.T)%q)).sum(1)
    E={}
    for (i,j) in pos:
        for a in range(1,q):
            L=np.zeros((n,n),dtype=np.int64); L[i,j]=a; E[(i,j,a)]=chi(L)
    irr=all(abs((np.abs(v)**2).sum()/N-1)<1e-9 for v in E.values())
    V=np.round(np.array(list(E.values())).T,8)
    fib={}
    for k in range(N): fib.setdefault(tuple(np.round(V[k].real,6))+tuple(np.round(V[k].imag,6)),set()).add(k)
    fibres=sorted(sorted(s) for s in fib.values())
    classes={}
    for k in range(N): classes.setdefault(sc[k],[]).append(k)
    same = fibres==sorted(sorted(s) for s in classes.values())
    prod_ok=True; nrook=0
    for r in range(2,n):
        for boxes in itertools.combinations(pos,r):
            if len({b[0] for b in boxes})<r or len({b[1] for b in boxes})<r: continue
            for labs in itertools.product(range(1,q),repeat=r):
                L=np.zeros((n,n),dtype=np.int64); P=np.ones(N,dtype=complex)
                for (i,j),a in zip(boxes,labs): L[i,j]=a; P*=E[(i,j,a)]
                prod_ok&= np.allclose(chi(L),P); nrook+=1
    print(f"U_{n}(F_{q}): |U|={N}, {c} superclasses, {len(E)} single-box chars; (i) irreducible {irr}; (ii) fibres = superclasses {same}; (iii) product formula on {nrook} rook placements {prod_ok}",flush=True)
for n,q in [(3,2),(3,3),(4,2),(3,5),(4,3),(5,2)]: run(n,q)
