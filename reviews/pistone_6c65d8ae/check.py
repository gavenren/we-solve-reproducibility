# con_6c65d8ae: four-point counterexample to Pistone's Question 47 (AIM list)
import sympy as sp
x,y=sp.symbols('x y'); D=[(0,0),(1,1),(2,2),(0,1)]; O=[1,x,y,x*y]
E_=sp.Matrix([[sp.sympify(m).subs({x:a,y:b}) for m in O] for a,b in D])
print('evaluation matrix rank:',E_.rank())
def interp(g):
    vals=sp.Matrix([g.subs({x:a,y:b}) for a,b in D]); c=E_.solve(vals); return sp.expand(sum(ci*m for ci,m in zip(c,O)))
r1,r2=interp(x**2),interp(y**2); print('x^2 ==',r1,'   y^2 ==',r2)
f1,f2=sp.expand(x**2-r1),sp.expand(y**2-r2); print('f1 =',sp.factor(f1),'  f2 =',sp.factor(f2))
print('solve f1=f2=0:',sp.solve([f1,f2],[x,y],dict=True))
print('f1,f2 at (3,3):',f1.subs({x:3,y:3}),f2.subs({x:3,y:3}))
# Groebner basis of I(D) vs ideal (f1,f2)
G=sp.groebner([f1,f2],x,y,order='grevlex'); print('groebner(f1,f2) =',list(G),'(both share the factor x-y, so V is positive-dimensional)')
h=x*(y-1)*(y-2); print('h on D:',[h.subs({x:a,y:b}) for a,b in D])
print('V(f1,f2,h):',sp.solve([f1,f2,h],[x,y],dict=True))
