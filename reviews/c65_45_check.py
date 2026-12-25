"""Numerical illustration for ECON-C65-45-A1/A2/A3 (no continuous viscosity solution when sigma=0).

A3/A2 example: v_s = x + 2 sgn(v) sqrt|v|, v(0,x)=0 (time-reversed). For x>0 the solution is
positive with v >= s^2; closed form s = q - (x/2) log(1+2q/x), q = sqrt(v). For x<0, v = -v(s,-x).
A1 example: v_s = sgn(v) sqrt|v|, v(0,x) = tanh x, so v = +-(sqrt|tanh x| + s/2)^2.
Checks: closed forms against RK4, the bound v >= s^2, the jump at x=0, and the growth
inequalities on a grid (with the statement's convention sgn(0) = -1).
"""
import math, itertools
def rk4(f, w, s, n=20000):
    h = s/n
    for _ in range(n):
        k1 = f(w); k2 = f(w+h/2*k1); k3 = f(w+h/2*k2); k4 = f(w+h*k3); w += h/6*(k1+2*k2+2*k3+k4)
    return w
sg = lambda y: math.copysign(math.sqrt(abs(y)), y)
def closed(s, x):
    lo, hi = 0.0, 10.0
    for _ in range(200):
        q = (lo+hi)/2
        if q - x/2*math.log(1+2*q/x) < s: lo = q
        else: hi = q
    return lo*lo
print("A3: s=1/2, v(s,x) closed form vs RK4, and v >= s^2:")
for x in [1e-1, 1e-2, 1e-3, 1e-6]:
    c = closed(0.5, x); r = rk4(lambda w: x + 2*sg(w), 0.0, 0.5)
    print(f"   x={x:g}: closed {c:.7f}, rk4 {r:.7f}, >= 0.25: {c >= 0.25}; at -x: {-c:.7f}")
print("A1: s=1/2, v(s,x) = +-(sqrt|tanh x| + s/2)^2 vs RK4:")
for x in [1e-1, 1e-3, -1e-3, -1e-1]:
    exact = math.copysign((math.sqrt(abs(math.tanh(x))) + 0.25)**2, x)
    print(f"   x={x:g}: formula {exact:.7f}, rk4 {rk4(sg, math.tanh(x), 0.5):.7f}")
sgn = lambda y: 1.0 if y > 0 else -1.0
ok3 = ok1 = True
for x, y, z in itertools.product([i/4 for i in range(-40, 41)], [i/8 for i in range(-200, 201)], [-3, 0, 3]):
    g3 = x + 2*sg(y); g1 = sg(y)
    ok3 &= sgn(y)*g3 <= 2*(1+abs(x)+abs(y)+z*z) + 1e-12 and abs(g3) <= 2*(1+abs(x)+math.exp(2*abs(y))+z*z) + 1e-12
    ok1 &= sgn(y)*g1 <= 1*(1+abs(x)+abs(y)+z*z) + 1e-12 and abs(g1)+abs(math.tanh(x)) <= 1+abs(x)+math.exp(abs(y))+z*z + 1e-12
print("growth inequalities on grid: A3 (k=2,alpha=2,p=1):", ok3, "; A1 (k=1):", ok1)
