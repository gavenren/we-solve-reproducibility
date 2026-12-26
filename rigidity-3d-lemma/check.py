"""Checks of the finite computations in van Dobben de Bruyn–Tyomkyn, arXiv:2612.38174, Lemma 2.2.
(1) B_S T = 0 where only x-y, x-z, y-z commutativity is used (verified with sympy
    noncommutative symbols inside each class, commuting across classes).
(2) psi(T) (x1=y2=1, others 0) has rank 6, rows 7,8,9,2,3,6 lower triangular det -1.
(3) K5 is a circuit of the generic 3D rigidity matroid: rank 9 and every 9 of the 10 rows independent
    (exact rational random point; generic rank is >= rank at any point, and <= 9 by the trivial motions)."""
import sympy as sp, itertools, random
from sympy.physics.quantum import Operator
n=5
# noncommutative within each class: model x_i as noncommutative symbols, and represent
# cross-class commutativity by working in a tensor product: use sympy's commutative=False
# symbols per class and implement the product of an x-word and a y-word as an ordered pair.
# Simplest exact model: since every entry is linear and each product in B_S T is (linear in one
# class)*(linear in another class) or (linear)*(constant), check symbolically with three
# separate noncommutative symbol sets and a canonical ordering x<y<z for cross-class products.
X=sp.symbols('x1:6',commutative=False); Y=sp.symbols('y1:6',commutative=False); Z=sp.symbols('z1:6',commutative=False)
cls={**{s:0 for s in X},**{s:1 for s in Y},**{s:2 for s in Z}}
def canon(e):
    e=sp.expand(e); out=0
    for term in sp.Add.make_args(e):
        c,nc=term.args_cnc()
        nc_sorted=sorted(nc,key=lambda s:cls[s])  # move factors of different classes past each other
        # within a class, order must be preserved (stable sort keeps it)
        out+=sp.Mul(*c)*sp.Mul(*nc_sorted)
    return sp.expand(out)
P=[(X[i],Y[i],Z[i]) for i in range(n)]
rows=[]
for i,j in itertools.combinations(range(n),2):
    r=[0]*(3*n)
    for t in range(3):
        r[3*i+t]=P[i][t]-P[j][t]; r[3*j+t]=P[j][t]-P[i][t]
    rows.append(r)
T=[]
for i in range(n):
    x,y,z=P[i]
    T+= [[1,0,0,y,z,0],[0,1,0,-x,0,z],[0,0,1,0,-x,-y]]
ok=all(canon(sum(rows[a][b]*T[b][c] for b in range(3*n)))==0 for a in range(10) for c in range(6))
print("(1) B_S T = 0 using only cross-class commutativity:",ok)
sub={X[0]:1,Y[1]:1}
psiT=sp.Matrix([[sp.sympify(e).subs(sub).subs({s:0 for s in X+Y+Z}) if not isinstance(e,int) else e for e in row] for row in T])
sel=psiT.extract([6,7,8,1,2,5],list(range(6)))
print("(2) rank psi(T) =",psiT.rank()," selected rows lower-triangular:",sel==sp.Matrix(sel).lower_triangular(), " det =",sel.det())
random.seed(3)
pt={s:sp.Rational(random.randint(-50,50),random.randint(1,20)) for s in X+Y+Z}
R=sp.Matrix([[sp.sympify(e).subs(pt) for e in r] for r in rows])
print("(3) rank of K5 rigidity matrix at a random rational point:",R.rank(),
      " every 9 rows independent:",all(R.extract([k for k in range(10) if k!=d],list(range(15))).rank()==9 for d in range(10)))
