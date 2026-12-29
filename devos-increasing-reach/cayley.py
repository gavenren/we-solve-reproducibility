"""Cayley special case of the reconstructed DeVos average (record notes it is provable via its Lemma 5.9).
Exhaustive over connection sets A_1..A_k (subsets of G minus identity, overlaps allowed) for small groups:
no increasing cycle  =>  check sum|R(v)| >= n(1+sum delta_i).  In a Cayley digraph every vertex has the same R-size, so this is pointwise."""
import itertools
def cyclic(n): return [(i,) for i in range(n)], lambda a,b:((a[0]+b[0])%n,)
def dihedral(m):
    E=[(i,j) for j in range(2) for i in range(m)]
    def mul(a,b):  # r^i s^j * r^k s^l = r^{i + (-1)^j k} s^{j+l}
        return ((a[0]+(b[0] if a[1]==0 else -b[0]))%m,(a[1]+b[1])%2)
    return E,mul
def prod(G1,G2):
    (E1,m1),(E2,m2)=G1,G2
    return [(a,b) for a in E1 for b in E2], lambda x,y:(m1(x[0],y[0]),m2(x[1],y[1]))
groups={'Z%d'%n:cyclic(n) for n in range(3,9)}
groups.update({'D3':dihedral(3),'D4':dihedral(4),'Z2xZ2':prod(cyclic(2),cyclic(2)),'Z2xZ4':prod(cyclic(2),cyclic(4)),'Z2^3':prod(prod(cyclic(2),cyclic(2)),cyclic(2))})
def check(E,mul,k):
    n=len(E); e=E[0]; idx={g:i for i,g in enumerate(E)}; nonid=E[1:]
    viol=0; tested=0
    subsets=[S for r in range(1,n) for S in itertools.combinations(nonid,r)]
    for As in itertools.product(subsets,repeat=k):
        # increasing cycle: g0 a1 a2 ... am = g0 with a_j in A_{l_j}, l_1<...<l_m (m>=2), i.e. a product of elements from increasing labels = e
        # (Cayley: a cycle from any start; cyclic rotation of the label order is covered by also testing rotations)
        bad=False
        for m in range(2,k+1):
            for labs in itertools.combinations(range(k),m):
                for choice in itertools.product(*[As[l] for l in labs]):
                    x=e
                    for a in choice: x=mul(x,a)
                    if x==e:
                        # need distinct vertices along the cycle: partial products distinct
                        pts=[e]; y=e
                        for a in choice[:-1]: y=mul(y,a); pts.append(y)
                        if len(set(pts))==m: bad=True; break
                if bad: break
            if bad: break
        if bad: continue
        tested+=1
        R={e}
        for l in range(k): R|={mul(g,a) for g in R for a in As[l]}
        if len(R)<1+sum(len(A) for A in As): viol+=1
    return tested,viol
for name,(E,mul) in groups.items():
    for k in (2,3):
        if k==3 and len(E)>6: continue
        t,v=check(E,mul,k); print(f"{name} (order {len(E)}), k={k}: {t} cycle-free label tuples, violations {v}",flush=True)
