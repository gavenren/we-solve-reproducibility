# Build A in S_3 (compressed shift) with eigenvalues 3/5, 0, -5/13 and the cubic F(x,y) = det(I - x Re A - y Im A).
import sympy as sp
x, y, z = sp.symbols('x y z')
a = [sp.Rational(3,5), sp.Integer(0), sp.Rational(-5,13)]
s = [sp.sqrt(1-t**2) for t in a]
n = 3
A = sp.zeros(n)
for i in range(n):
    A[i,i] = a[i]
    for j in range(i+1, n):
        A[i,j] = s[i]*s[j]*sp.prod([-sp.conjugate(a[k]) for k in range(i+1, j)])
A = sp.simplify(A); print("A =", A)
ReA = (A + A.H)/2; ImA = (A - A.H)/(2*sp.I)
# S_n check: contraction with rank(I - A^*A) = 1, eigenvalues inside the disc
D = sp.simplify(sp.eye(n) - A.H*A); print("rank(I - A*A) =", D.rank(), " eig(A*A) =", [sp.nsimplify(e) for e in (A.H*A).eigenvals()])
F = sp.expand(sp.simplify((sp.eye(n) - x*ReA - y*ImA).det()))
print("F =", F)
print("factor over Q:", sp.factor_list(F))
# absolute irreducibility: a reducible plane cubic is singular; check the projective closure is smooth
Fh = sp.expand(z**3*F.subs({x: x/z, y: y/z}))
G = sp.groebner([Fh, sp.diff(Fh,x), sp.diff(Fh,y), sp.diff(Fh,z)], x, y, z, order='grevlex')
# smooth iff the only common zero is (0,0,0): the ideal contains a power of each variable
print("singular-locus Groebner basis:", list(G.exprs))
