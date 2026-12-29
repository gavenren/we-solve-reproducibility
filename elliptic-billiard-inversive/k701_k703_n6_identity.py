# k701-k703, N = 6: for ANY centrally symmetric hexagon inscribed in a circle (unit points Y_i, Y_{i+3} = -Y_i),
# the polygon X_i = (sum_{j=i-1}^{i+1} Y_j) + conj-type product term (circumcentre formula numerator) has
# signed area exactly -4 times the area of Y. Exact symbolic check with sympy (points x, y, z on the unit circle).
import sympy as sp
x, y, z = sp.symbols('x y z', nonzero=True)
Y = [x, y, z, -x, -y, -z]
cj = lambda w: sp.Integer(1)/w if w in (x, y, z) else (-sp.Integer(1)/(-w))
def conj(e): return e.subs({x: 1/x, y: 1/y, z: 1/z}, simultaneous=True)
def re(e): return (e + conj(e))/2
def im(e): return (e - conj(e))/(2*sp.I)
X = []
for i in range(6):
    a, b, c = Y[i-1], Y[i], Y[(i+1) % 6]; P = a*b*c
    X.append((re(a+b+c+P), -im(a+b+c-P)))   # (sum cos + cos(sum), -(sum sin - sin(sum)))
Yc = [(re(w), im(w)) for w in Y]
def area(Pl): return sum(Pl[i][0]*Pl[(i+1) % 6][1] - Pl[(i+1) % 6][0]*Pl[i][1] for i in range(6))/2
print("area(X) + 4 area(Y) =", sp.simplify(sp.together(sp.expand(area(X) + 4*area(Yc)))))
