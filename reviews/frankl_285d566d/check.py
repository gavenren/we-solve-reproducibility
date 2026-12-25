# con_285d566d (Frankl, height <= 5): independent checks of the arithmetic steps and of the
# auxiliary lemmas on random families. The structural lemmas are checked by hand in the review.
import sympy as sp, random, itertools, math
k,m,G,t,r0,L,SP,L0,n=sp.symbols('k m Gamma t r0 L S_P L0 n')
# (5.1): from (k-2)t <= (k-1)(1+m+G)-(1+m+L0), t >= n+L-r0, L0 = L-1-SP, n = m+k
lhs=(k-2)*(m+k+L-r0); rhs=(k-1)*(1+m+G)-(1+m+(L-1-SP))
expr=sp.expand(rhs-lhs)            # >= 0
target=sp.expand((k-1)*G+(k-2)*(r0+1-k)+1+SP-(k-1)*L)
print('(5.1) rearrangement exact:',sp.simplify(expr-target)==0)
# Step 2: plug L>=1+SP
s2=sp.expand(target.subs(L,1+SP)); print('Step 2 identity:',sp.simplify(s2-((k-1)*G-(k-2)*(SP-r0+k)))==0)
# Step 3 simplification: e0(r0-2)+tau+tau(r0-1) = omega r0 - 2 e0 with e0=omega-tau
om,tau=sp.symbols('omega tau'); print('Step 3 identity:',sp.simplify((om-tau)*(r0-2)+tau+tau*(r0-1)-(om*r0-2*(om-tau)))==0)
# Step 6: n*lambda(r0) < Gamma+2r0-1  <=>  (r0-1)(n-1-r0) < 0
lam=r0**2/(n-1+r0); Gam=(r0-1)*(r0-2)/2
print('Gamma+2r0-1 = r0(r0+1)/2:',sp.simplify(Gam+2*r0-1-r0*(r0+1)/2)==0)
print('2n r0 - (r0+1)(n-1+r0) = (r0-1)(n-1-r0):',sp.expand(2*n*r0-(r0+1)*(n-1+r0)-(r0-1)*(n-1-r0))==0)
nu=sp.symbols('nu',positive=True); R=sp.symbols('R',positive=True)
print('lambda(r) = r-nu+nu^2/(nu+r):',sp.simplify(R**2/(nu+R)-(R-nu+nu**2/(nu+R)))==0)
# Step 5 numerics: omega*lambda'(r0) >= 1 over all admissible integer cases
bad=0
for N in range(5,300):
    v=N-1
    for rr in range(3,N-1):
        lp=1-v*v/(v+rr)**2
        for tt in range(1,rr+1):           # tau blocks through x0, r0-tau full pairs
            w=N-1-(rr-tt)
            if w<2*tt: continue             # each block contributes >=2 to omega
            if w*lp<1-1e-12: bad+=1
print('Step 5: cases with omega*lambda\'(r0) < 1 (n<300):',bad)
# Theorem 6.1: g(a)=a(a-1)(a-2)-2(n-2)(2a-n) on [n/2,n]
for N in (6,7):
    a=sp.symbols('a'); g=a*(a-1)*(a-2)-2*(N-2)*(2*a-N)
    crit=[c for c in sp.solve(sp.diff(g,a),a) if c.is_real and N/2<=c<=N]
    vals=[g.subs(a,c) for c in crit+[sp.Rational(N,2),N]]
    print(f'n={N}: min g on [n/2,n] = {float(min(vals)):.4f}')
a=sp.symbols('a'); g5=a*(a-1)*(a-2)-2*3*(2*a-5); print('n=5: g(25/7) =',g5.subs(a,sp.Rational(25,7)),' g\'(25/7) =',float(sp.diff(g5,a).subs(a,sp.Rational(25,7))))
for N in range(8,60):
    g=a*(a-1)*(a-2)-2*(N-2)*(2*a-N); assert g.subs(a,sp.Rational(N,2))>0 and sp.diff(g,a).subs(a,sp.Rational(N,2))>0
print('n>=8: g(n/2)>0 and g\'(n/2)>0 checked for 8<=n<60')
# Lemma 4.1 and Lemma 1.2 on random families; Theorem 1 sanity on random height<=5 families
random.seed(285)
def closure(gens):
    F=set(gens); ch=True
    while ch:
        ch=False
        for x in list(F):
            for y in list(F):
                if x|y not in F: F.add(x|y); ch=True
    return F
def height(F):
    Fs=sorted(F,key=lambda s:bin(s).count('1')); h={}
    for s in Fs: h[s]=1+max([h[x] for x in h if x!=s and x&s==x],default=0)
    return max(h.values())
b41=b12=bT=0; cnt={1:0,2:0,3:0,4:0,5:0}
for trial in range(4000):
    N=random.randint(2,8); gens=[random.randint(1,2**N-1) for _ in range(random.randint(1,8))]
    F=closure(gens); H=height(F); T=max(F,key=lambda s:bin(s).count('1')); mm=bin(T).count('1')
    if H<=2 and len(F)>mm+1: b12+=1
    if H<=3:
        Q=[x for x in F if x!=T and not any(y!=T and y!=x and y&x==x for y in F)]
        c=len(Q); D=[T&~q for q in Q]; d0=bin(T&~(sum(set(D)) if False else __import__('functools').reduce(lambda p,q:p|q,D,0))).count('1')
        if len(F)>1+c+c*(c-1)//2+d0 or len(F)>1+mm+c*(c-1)//2: b41+=1
    if H<=5:
        cnt[H]+=1
        if not any(2*sum(1 for A in F if A>>x&1)>len(F) for x in range(N)): bT+=1
print('random families by height:',cnt,'| Lemma 1.2 violations:',b12,'| Lemma 4.1 violations:',b41,'| Theorem 1 (strict majority) failures:',bT)
