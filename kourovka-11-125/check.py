"""Symbolic checks for Ma–Yang, arXiv:2612.25883, Section 4 (Kourovka 11.125, unbounded class).
R = F4[x1..xm,y1..ym]/(squares), elements = dict {frozenset(monomial vars): coeff in F4}.
Checks, for m = 2, 3:
 (4.1) [X_i(c), Y_j(d)] = (1 + c d x_i y_j) I for all i, j and c, d in F4;
 X_i(c), Y_j(c) have order <= 2 and commute within each family;
 T_a X_i(c) T_a^-1 = X_i(lambda c), T_a Y_j(c) T_a^-1 = Y_j(mu c)  (as matrices over R, T_a semilinear);
 the iterated commutator [h, z2, ..., zm] with h = [e1, z1] equals x1y1...xmym e1 (nonzero);
 C_M(a0) = 0 for a0 = (w, w^-1)  (T_a0 = diag(w, w^2) on M)."""
import itertools
# GF(4) = {0,1,w,w^2} encoded 0,1,2,3 with w^2 = w+1
ADD = lambda a,b: a ^ b
LOG = {1:0,2:1,3:2}; EXP=[1,2,3]
def MUL(a,b):
    if a==0 or b==0: return 0
    return EXP[(LOG[a]+LOG[b])%3]
def INV(a): return EXP[(-LOG[a])%3]
F=[0,1,2,3]
def r_add(r,s):
    out=dict(r)
    for k,v in s.items():
        out[k]=ADD(out.get(k,0),v)
        if out[k]==0: del out[k]
    return out
def r_mul(r,s):
    out={}
    for k1,v1 in r.items():
        for k2,v2 in s.items():
            if k1 & k2: continue
            k=k1|k2; out[k]=ADD(out.get(k,0),MUL(v1,v2))
            if out[k]==0: del out[k]
    return out
def r_scal(c,r): return {k:MUL(c,v) for k,v in r.items() if MUL(c,v)}
ONE={frozenset():1}; ZERO={}
def var(n): return {frozenset([n]):1}
def m_mul(A,B): return [[r_add(r_mul(A[i][0],B[0][j]),r_mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def m_eq(A,B): return all(A[i][j]==B[i][j] for i in range(2) for j in range(2))
I=[[ONE,ZERO],[ZERO,ONE]]
def m_inv_unipotent(A):
    # A has order <= 2 or is I + nilpotent with char 2; compute inverse by power series A^{-1} = sum (I-A)^k
    N=[[r_add(I[i][j],A[i][j]) for j in range(2)] for i in range(2)]  # I - A = I + A in char 2
    S=I; P=I
    for _ in range(12):
        P=m_mul(P,N); S=[[r_add(S[i][j],P[i][j]) for j in range(2)] for i in range(2)]
    return S
def comm(A,B): return m_mul(m_mul(m_inv_unipotent(A),m_inv_unipotent(B)),m_mul(A,B))
for m in (2,3):
    xs=[('x',i) for i in range(m)]; ys=[('y',j) for j in range(m)]
    X=lambda i,c: [[ONE,ZERO],[r_scal(c,var(xs[i])),ONE]]
    Y=lambda j,c: [[ONE,r_scal(c,var(ys[j]))],[ZERO,ONE]]
    ok41=all(m_eq(comm(X(i,c),Y(j,d)), [[r_add(ONE,r_scal(MUL(c,d),r_mul(var(xs[i]),var(ys[j])))),ZERO],[ZERO,r_add(ONE,r_scal(MUL(c,d),r_mul(var(xs[i]),var(ys[j]))))]])
             for i in range(m) for j in range(m) for c in F for d in F)
    okord=all(m_eq(m_mul(X(i,c),X(i,c)),I) and m_eq(m_mul(Y(i,c),Y(i,c)),I) for i in range(m) for c in F)
    okcomm=all(m_eq(m_mul(X(i,c),X(k,d)),m_mul(X(k,d),X(i,c))) and m_eq(m_mul(Y(i,c),Y(k,d)),m_mul(Y(k,d),Y(i,c))) for i in range(m) for k in range(m) for c in F for d in F)
    # T_a: (r e1 + s e2) -> lam*sigma(r) e1 + lam^2 sigma(s) e2, sigma(x)=x, sigma(y)=lam*mu*y
    def sigma(r,lam,mu):
        out={}
        for k,v in r.items():
            ny=sum(1 for t in k if t[0]=='y'); f=1
            for _ in range(ny): f=MUL(f,MUL(lam,mu))
            if MUL(f,v): out[k]=MUL(f,v)
        return out
    def T(vec,lam,mu): return [r_scal(lam,sigma(vec[0],lam,mu)), r_scal(MUL(lam,lam),sigma(vec[1],lam,mu))]
    def Tinv(vec,lam,mu): return T(vec,INV(lam),INV(mu))
    def act(Mx,vec): return [r_add(r_mul(Mx[0][0],vec[0]),r_mul(Mx[0][1],vec[1])), r_add(r_mul(Mx[1][0],vec[0]),r_mul(Mx[1][1],vec[1]))]
    # test T X T^-1 = X(lam c) on a spanning set of vectors (all monomial multiples of e1, e2)
    mons=[frozenset(s) for r in range(0,3) for s in itertools.combinations(xs+ys,r)]
    vecs=[[{k:1},ZERO] for k in mons]+[[ZERO,{k:1}] for k in mons]
    okT=True
    for lam in (1,2,3):
        for mu in (1,2,3):
            for i in range(m):
                for c in F:
                    for v in vecs:
                        if T(act(X(i,c),Tinv(v,lam,mu)),lam,mu)!=act(X(i,MUL(lam,c)),v): okT=False
                        if T(act(Y(i,c),Tinv(v,lam,mu)),lam,mu)!=act(Y(i,MUL(mu,c)),v): okT=False
    # commutator chain in M ⋊ K: [v, z] = v^{-1} v^z = (z-1)v for z scalar (1+x_i y_i)
    h=[r_mul(r_mul(var(xs[0]),var(ys[0])),ONE),ZERO]   # [e1, z1] = x1 y1 e1
    for i in range(1,m):
        zi=r_mul(var(xs[i]),var(ys[i])); h=[r_mul(zi,h[0]),r_mul(zi,h[1])]
    target=frozenset(xs+ys)
    okchain = h[0]=={target:1} and h[1]==ZERO
    # C_M(a0) = 0: T_a0 = diag(w, w^2) with sigma trivial (lam*mu=1)
    w=2; okfix = all(T(v,w,INV(w))!=v for v in vecs)
    print(f"m={m}: (4.1) {ok41}; involutions {okord}; families commute {okcomm}; T_a conjugation formulas {okT}; [h,z2..zm] = x1y1..xmym e1: {okchain}; T_a0 fixes no basis vector (diag(w,w^2)): {okfix}")
