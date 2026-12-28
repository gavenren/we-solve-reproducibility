"""Colourings c_M(x) = floor(|x|^2/s^2) mod M avoiding monochromatic congruent copies of a collinear triple with gaps ps, qs.
Key identity (Stewart): for b = (q a + p c)/(p+q) with |a-c| = (p+q)s:  q|a|^2 + p|c|^2 - (p+q)|b|^2 = pq(p+q) s^2.
Claim: c_M works iff M divides no integer in I(p,q) = [(p+q)(pq-1)+1, (p+q)(pq+1)-1]  (the 'if' direction is proved;
the record's M = (p+q)(pq+1) always qualifies). (1) exact rational check of the identity; (2) the least admissible M,
m(p,q), for coprime p<=q<=12 vs (p+q)(pq+1); (3) random real tests in R^2..R^5 with both moduli: no monochromatic copy."""
from fractions import Fraction as Fr
import random, math
random.seed(5)
def least_M(p,q):
    L=(p+q)*(p*q-1)+1; U=(p+q)*(p*q+1)-1
    M=1
    while any(v%M==0 for v in range(L,U+1)): M+=1
    return M
# (1) identity, exact
for t in range(2000):
    p,q=random.randint(1,9),random.randint(1,9); n=random.randint(1,5); s=Fr(random.randint(1,9),random.randint(1,9))
    a=[Fr(random.randint(-50,50),random.randint(1,7)) for _ in range(n)]
    u=[Fr(random.randint(-9,9),1) for _ in range(n)]
    nu=sum(x*x for x in u)
    if nu==0: continue
    # direction need not be unit for the identity check: scale s by |u| implicitly: use |a-c|^2 directly
    c=[a[i]+(p+q)*s*u[i] for i in range(n)]; b=[(q*a[i]+p*c[i])/(p+q) for i in range(n)]
    N=lambda x:sum(y*y for y in x)
    assert q*N(a)+p*N(c)-(p+q)*N(b) == Fr(p*q,p+q)*N([c[i]-a[i] for i in range(n)])
print("Stewart identity verified exactly on 2000 random rational configurations")
rows=[]
for q in range(1,13):
    for p in range(1,q+1):
        if math.gcd(p,q)!=1: continue
        rows.append((p,q,least_M(p,q),(p+q)*(p*q+1)))
print("p q  least admissible M  vs record (p+q)(pq+1):")
for p,q,m,M in rows: print(f"{p:2d} {q:2d}  {m:5d}  {M:5d}")
print("cases with least M strictly smaller:",sum(1 for r in rows if r[2]<r[3]),"of",len(rows))
# (3) random real tests
viol=0; tests=0
for t in range(200000):
    p,q=random.choice([(1,1),(1,2),(1,3),(2,3),(1,4),(3,4)]); s=random.uniform(0.1,3); n=random.randint(2,5)
    a=[random.uniform(-20,20) for _ in range(n)]; u=[random.gauss(0,1) for _ in range(n)]; nu=math.sqrt(sum(x*x for x in u)); u=[x/nu for x in u]
    b=[a[i]+p*s*u[i] for i in range(n)]; c=[a[i]+(p+q)*s*u[i] for i in range(n)]
    for M in {least_M(p,q),(p+q)*(p*q+1)}:
        col=[math.floor(sum(y*y for y in x)/s**2)%M for x in (a,b,c)]
        tests+=1
        if col[0]==col[1]==col[2]: viol+=1
print(f"random real configurations: {tests} colouring tests, {viol} monochromatic copies")
