# Independent recomputation of the Section 6 numbers of #1486 (Phys12_600.md at 12ab15b).
# Only the 47 hypothetical window centres are copied from the companion file (as data); the
# arithmetic below is written from the paper's text, with exact rationals.
from fractions import Fraction as F
centers = [
 [-893890883, -852729106, -848326017, 855895117, 866353749, 880826156, 907347352, 918038966, 941163151, 999997287],
 [-976644901, -966155610, -947458489, -918780917, -897587283, -890837907, -881718041, -877696330, -859195620, -854952590, -847657587, -842964917, 844381737, 872639447, 880696941, 890709290, 916250069, 924131204, 944692527],
 [-900354322, -896208062, -864645052, -860497877, -856896363, -852725090, -842993895, 852141316, 879602006, 886642015, 895633611, 920001057, 926831349, 946036408],
 [-902302608, -868303685, -864128965, -847280295]]
q, r, b0 = F(8387, 10000), F(653, 1000), F(9, 40)
W = lambda t: t**4 * (t*t - b0)**2
lo = lambda g: F(abs(g) - 1, 10**9)
hi = lambda g: F(abs(g) + 1, 10**9)
print("rows per spin:", [len(c) for c in centers], " eigenvalues with multiplicity:", sum((2*s+1)*len(c) for s, c in enumerate(centers)))
print("all window moduli in (q,1):", all(q < lo(g) and hi(g) < 1 for c in centers for g in c))
S4 = sum((2*s+1)*lo(g)**4 for s, c in enumerate(centers) for g in c)
S6 = sum((2*s+1)*hi(g)**6 for s, c in enumerate(centers) for g in c)
S8 = sum((2*s+1)*lo(g)**8 for s, c in enumerate(centers) for g in c)
print("retained order 4 lower %.6f (>= 103.094: %s)" % (S4, S4 >= F(103094, 1000)))
print("retained order 6 upper %.6f (<= 82.301: %s)" % (S6, S6 <= F(82301, 1000)))
print("retained order 8 lower %.6f (>= 66.163: %s)" % (S8, S8 >= F(66163, 1000)))
U, L, V = F(1526906, 1000), F(474699, 1000), F(198837, 1000)
print("U >= 1630 - S4:", 1630 - S4 <= U, " L <= 557 - S6:", 557 - S6 >= L, " V >= 265 - S8:", 265 - S8 <= V)
y = q*q
a = (y*L - V) / (y*U - L); alpha = (y*U - L) / (y - a); beta = U - alpha
print("0<a<y:", 0 < a < y, " alpha,beta>0:", alpha > 0 and beta > 0)
print("two-atom moments equal (U,L,V):", alpha + beta == U, alpha*a + beta*y == L, alpha*a**2 + beta*y**2 == V)
b7 = alpha*a**7 + beta*y**7
print("k=7: bound / q^18 = %.6f  (< 553: %s)" % (b7 / q**18, b7 < 553*q**18))
b65 = float(alpha)*float(a)**6.5 + float(beta)*float(y)**6.5
print("k=13/2: bound / q^17 = %.6f  (> 553: %s)" % (b65 / float(q)**17, b65 > 553*float(q)**17))
# exact form of the k=13/2 claim: alpha a^{13/2} > 553 q^17 - beta y^{13/2}, y^{13/2} = q^13
rhs = 553*q**17 - beta*q**13
print("   exact: rhs>0 and alpha^2 a^13 > rhs^2:", rhs > 0 and alpha**2 * a**13 > rhs**2)
Wsp = [(2*s+1)*sum(W(lo(g)) for g in c) for s, c in enumerate(centers)]
print("retained W sums by spin:", [round(float(x), 6) for x in Wsp], " exceed 2.40386, 13.35049, 13.93007, 4.66258:",
      all(x > F(v, 100000) for x, v in zip(Wsp, [240386, 1335049, 1393007, 466258])))
lhs = 265 - 2*b0*557 + b0**2*1630 - F(34347, 1000)
print("omitted W bound %.6f < 552 W(q) + W(r) = %.6f: %s" % (lhs, 552*W(q) + W(r), lhs < 552*W(q) + W(r)))
print("sum of the four spin constants = 34.347:", F(240386 + 1335049 + 1393007 + 466258, 100000) == F(34347, 1000))
print("convexity threshold 4 + 2r^2/(r^2-b0) + 4r^2/(2r^2-b0) = %.6f (< 11: %s)" % (4 + 2*r*r/(r*r - b0) + 4*r*r/(2*r*r - b0), 4 + 2*r*r/(r*r - b0) + 4*r*r/(2*r*r - b0) < 11))
print("p=166: 1630 r^162 < 1e-14 q^166:", 1630 * r**162 * 10**14 < q**166)
print("W increasing above sqrt(b0) and r^2 > b0:", r*r > b0)
