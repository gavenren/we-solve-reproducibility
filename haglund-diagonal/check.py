"""Independent check of [s_lam] J_lam(X;q,t) = c_lam(q,t) := prod_{s in lam}(1 - q^{a(s)} t^{l(s)+1})
for all partitions of n <= 4. Macdonald P_lam is computed from scratch by Gram-Schmidt of the
monomial basis (dominance-compatible order) for the q,t-inner product
<p_l,p_m> = delta_{lm} z_l prod_i (1-q^{l_i})/(1-t^{l_i}).  J_lam = c_lam P_lam (Macdonald,
Symmetric Functions, Ch. VI, (8.3)). We then check that the specialization t = q^k of
[s_lam]J_lam/(1-q)^n lies in N[q] and equals prod_s [a(s)+k(l(s)+1)]_q (zero when k = 0)."""
import sympy as sp
from sympy.utilities.iterables import partitions as sparts
from math import factorial
from collections import Counter
from itertools import permutations
q,t=sp.symbols('q t')
def parts(n): return [tuple(sorted(sum([[k]*v for k,v in p.items()],[]),reverse=True)) for p in sparts(n)]
def dom_le(a,b):
    sa=sb=0
    for i in range(max(len(a),len(b))):
        sa+=a[i] if i<len(a) else 0; sb+=b[i] if i<len(b) else 0
        if sa>sb: return False
    return True
def zee(l):
    z=1
    for k,m in Counter(l).items(): z*=k**m*factorial(m)
    return z
def p_in_m(l,P):
    # coefficient of m_mu in p_l = number of ways to distribute parts of l into "boxes" giving exponent vector mu
    n=sum(l); res={}
    for mu in P:
        L=len(mu); cnt=0
        # assign each part of l to one of L variables so that sums equal mu
        def rec(i,acc):
            nonlocal cnt
            if i==len(l):
                if tuple(acc)==mu: cnt+=1
                return
            for j in range(L):
                if acc[j]+l[i]<=mu[j]:
                    acc[j]+=l[i]; rec(i+1,acc); acc[j]-=l[i]
        rec(0,[0]*L); res[mu]=cnt
    return res
def kostka(lam,mu):
    # number of SSYT of shape lam, content mu (brute force fill by rows)
    n=sum(lam); cells=[(i,j) for i in range(len(lam)) for j in range(lam[i])]
    word=[]; [word.extend([k]*m) for k,m in enumerate(mu)]
    cnt=0
    for perm in set(permutations(word)):
        T={c:v for c,v in zip(cells,perm)}
        if all((j==0 or T[(i,j-1)]<=T[(i,j)]) and (i==0 or T[(i-1,j)]<T[(i,j)]) for (i,j) in cells): cnt+=1
    return cnt
ok=True
for n in range(1,5):
    P=sorted(parts(n),key=lambda l:[sum(l[:i+1]) for i in range(len(l))])
    N=len(P); idx={l:i for i,l in enumerate(P)}
    A=sp.zeros(N,N)  # p_l = sum_mu A[l,mu] m_mu
    for l in P:
        for mu,c in p_in_m(l,P).items(): A[idx[l],idx[mu]]=c
    Ainv=A.inv()     # m_mu = sum_l Ainv[mu,l] p_l
    G=sp.diag(*[zee(l)*sp.prod([(1-q**i)/(1-t**i) for i in l]) for l in P])
    Gm=sp.simplify(Ainv*G*Ainv.T)   # Gram matrix of monomials
    ip=lambda u,v: sp.simplify((u.T*Gm*v)[0])
    Pv={}
    for lam in P:
        v=sp.zeros(N,1); v[idx[lam]]=1
        for mu in Pv:
            if dom_le(mu,lam) and mu!=lam:
                v=v-sp.simplify(ip(v,Pv[mu])/ip(Pv[mu],Pv[mu]))*Pv[mu]
        Pv[lam]=sp.simplify(v)
    K=sp.Matrix(N,N,lambda i,j:kostka(P[i],P[j]))  # s_lam = sum_mu K[lam,mu] m_mu
    Kinv=K.inv()  # m_mu = sum_lam Kinv[mu,lam] s_lam
    for lam in P:
        svec=(Pv[lam].T*Kinv)  # coefficients of P_lam in Schur basis
        coeff=sp.simplify(svec[idx[lam]])
        conj=[sum(1 for r in lam if r>j) for j in range(lam[0])]
        al=[(lam[i]-j-1,conj[j]-i-1) for i in range(len(lam)) for j in range(lam[i])]
        c=sp.prod([1-q**a*t**(l+1) for a,l in al])
        J=sp.simplify(c*coeff)
        line=f"{lam}: [s_lam]P_lam = {coeff}; [s_lam]J_lam = c_lam: {sp.simplify(J-c)==0}"
        good=(sp.simplify(J-c)==0)
        for k in range(0,4):
            v=sp.expand(sp.cancel(J.subs(t,q**k)/(1-q)**n))
            pred=sp.expand(sp.prod([sum(q**r for r in range(a+k*(l+1))) for a,l in al]))
            pol=sp.Poly(v,q) if v!=0 else None
            good&=(sp.expand(v-pred)==0) and (pol is None or all(cc>=0 for cc in pol.coeffs()))
            if k==2: line+=f"; k=2: {sp.factor(v)}"
        ok&=good
        print(line, "OK" if good else "FAIL", flush=True)
print("ALL OK" if ok else "FAIL")
