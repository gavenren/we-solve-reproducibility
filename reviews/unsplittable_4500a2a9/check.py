# con_4500a2a9: cost-preserving unsplittable flow counterexample (9-arc instance)
import itertools
from fractions import Fraction as F
arcs={('s','t1'):(2,15),('s','t2'):(3,15),('s','u'):(0,24),('u','v'):(0,15),('u','t3'):(2,15),('v','t1'):(0,15),('v','w'):(0,15),('w','t2'):(0,15),('w','t3'):(0,15)}
dem={'t1':15,'t2':10,'t3':15}; dmax=max(dem.values())
def paths(a,t,seen=()):
    if a==t: yield (a,); return
    for (p,q) in arcs:
        if p==a and q not in seen:
            for rest in paths(q,t,seen+(a,)): yield (a,)+rest
P={t:list(paths('s',t)) for t in dem}; print('paths:',P)
edges=lambda path: list(zip(path,path[1:]))
# fractional flow from the write-up
frac={'t1':{('s','t1'):10,('s','u','v','t1'):5},'t2':{('s','t2'):6,('s','u','v','w','t2'):4},'t3':{('s','u','t3'):10,('s','u','v','w','t3'):5}}
x={e:0 for e in arcs}
for t,d in frac.items():
    assert sum(d.values())==dem[t]
    for p,a in d.items():
        for e in edges(p): x[e]+=a
print('x =',x); print('capacities ok:',all(x[e]<=arcs[e][1] for e in arcs),' no-bottleneck:',all(arcs[e][1]>=dmax for e in arcs))
cx=sum(arcs[e][0]*x[e] for e in arcs); print('c(x) =',cx)
best=None
for choice in itertools.product(*[P[t] for t in dem]):
    y={e:0 for e in arcs}
    for t,p in zip(dem,choice):
        for e in edges(p): y[e]+=dem[t]
    ok=all(y[e]<=x[e]+dmax for e in arcs); cy=sum(arcs[e][0]*y[e] for e in arcs)
    print([len(p) for p in choice],'cost',cy,'within x+dmax' if ok else 'violates')
    if ok: best=cy if best is None else min(best,cy)
print('min cost of admissible unsplittable flows:',best,'> c(x)?',best>cx)
# also: LP check that no other splittable flow matters is irrelevant; the claim is per-x.
