# Laurent expansions at Q+ (t_0 = 1/eps) on Tran's curve for the angle sums used in the k203a/k204/k303a/k304 proof:
# F1 = sum sin(2 phi_i) (billiard P) uses pairs (t_{-1},t_0),(t_0,t_1); F2 = sum sin(phi_i+phi_{i+1}) (outer P') uses triples.
# sin phi = H (x+y)(xy+q)/(mu^2 x y), cos phi = ((mu^2-1)(x^2+y^2)-2xy)/(2 mu^2 x y); the overall factor H is dropped.
import sympy as sp
e,r,k,q,m=sp.symbols('epsilon r k q mu',positive=True)
ORD=4
x=1/e
def root(sign):
    y=sign*sp.I*r; Y=sp.symbols('Y')
    eq=lambda y: y**2*(1+r**2*e**2)-2*k*e*y+r**2+q**2*e**2
    for _ in range(ORD):
        y=sp.expand(sp.series(y-eq(y)/sp.diff(eq(Y),Y).subs(Y,y),e,0,ORD).removeO())
    return y
t1=root(1); tm1=root(-1)
def nxt(a,b): return sp.expand(sp.series(2*k*b/(b**2+r**2)-a,e,0,ORD).removeO())
t2=nxt(x,t1); tm2=nxt(x,tm1)
def ser(expr,n=0): return sp.expand(sp.series(expr,e,0,n).removeO())
# build sin/cos phi as Laurent series per pair
def sc(a,b):
    s=ser((a+b)*(a*b+q)/(m**2*a*b),2); c=ser(((m**2-1)*(a*a+b*b)-2*a*b)/(2*m**2*a*b),2); return s,c
S={}
for name,(a,b) in {'m2':(tm2,tm1),'m1':(tm1,x),'0':(x,t1),'1':(t1,t2)}.items(): S[name]=sc(a,b)
tot=0
for u,v in [('m2','m1'),('m1','0'),('0','1')]:
    su,cu=S[u]; sv,cv=S[v]; tot+=sp.expand(su*cv+cu*sv)
tot=sp.expand(tot)
print('F2 e^-2:',sp.factor(tot.coeff(e,-2)),' e^-1:',sp.factor(tot.coeff(e,-1)), ' e^-3:', sp.factor(tot.coeff(e,-3)))
s1=0
for u in ['m1','0']:
    su,cu=S[u]; s1+=sp.expand(2*su*cu)
s1=sp.expand(s1)
print('F1 e^-3:',sp.factor(s1.coeff(e,-3)),' e^-2:',sp.factor(s1.coeff(e,-2)),' e^-1:',sp.factor(s1.coeff(e,-1)))
