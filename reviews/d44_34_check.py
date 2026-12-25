"""Exact checks of the all-friction example in ECON-D44-34-A3 (serial price-1 offers)."""
from fractions import Fraction as Fr
import itertools
def U(x,eta):
    if x<-2: return (1+4*eta)*x+4*eta
    if x<=3: return x-eta*x*x
    return (1-6*eta)*x+9*eta
c=Fr(1,32)
grid=lambda a,b,n:[a+(b-a)*Fr(k,n) for k in range(n+1)]
bad=[];minEU=None;minpost=None
for rho in grid(Fr(1,4),Fr(1,2),8):
  p=(1-rho)/2
  for tau in grid(Fr(9,10),Fr(19,20),5):
    for eta in grid(Fr(1,100),Fr(1,50),4):
      # low-signal (z=0), budget 2 first bidder: enumerate all pure complete policies
      # outcomes: z_j in {0,1} w.p. (1-p,p); report + w.p. tau if z_j=1, 1-tau if z_j=0
      val=lambda zj: Fr(1,4)+Fr(3,2)*zj
      pol={}
      pol['decline']=Fr(0)
      for acc in (0,1):
        pol[('enter',acc)]=sum(pr*U((val(zj)-1-c) if acc else -c,eta) for zj,pr in ((1,p),(0,1-p)))
      for aplus,aminus in itertools.product((0,1),repeat=2):
        tot=Fr(0)
        for zj,pz in ((1,p),(0,1-p)):
          for rep,pr in (('+',tau if zj else 1-tau),('-',1-tau if zj else tau)):
            a=aplus if rep=='+' else aminus
            tot+=pz*pr*U((val(zj)-1-2*c) if a else -2*c,eta)
        pol[('acquire',aplus,aminus)]=tot
      best=max(pol,key=pol.get); vals=sorted(pol.values(),reverse=True)
      if best!=('acquire',1,0) or not vals[0]>vals[1] or not vals[0]>0: bad.append((rho,tau,eta,best))
      minEU=vals[0] if minEU is None else min(minEU,vals[0])
      rp=tau*p/(tau*p+(1-tau)*(1-p)); rm=(1-tau)*p/((1-tau)*p+tau*(1-p))
      assert rp>=Fr(3,4) and rm<=Fr(1,16)
      # high-signal (z=1), budget 2: enter and accept without info is strictly best
      val1=lambda zj: Fr(5,4)+Fr(3,2)*zj
      q=(1+rho)/2  # P(z_j=1|z_i=1)
      noinfo=sum(pr*U(val1(zj)-1-c,eta) for zj,pr in ((1,q),(0,1-q)))
      others=[Fr(0),U(-c,eta)]+[sum(pz*pr*U((val1(zj)-1-2*c) if a else -2*c,eta) for zj,pz in ((1,q),(0,1-q)) for rep,pr in (('+',tau if zj else 1-tau),('-',1-tau if zj else tau)) for a in [ap if rep=='+' else am]) for ap,am in itertools.product((0,1),repeat=2)]
      assert noinfo>max(others)
print("low-signal budget-2 type: unique optimal policy = enter, acquire, accept iff +, strictly, on a",9*6*5,"point exact grid; violations:",bad,"; min optimal EU =",float(minEU))
p=Fr(1,3); tau=Fr(9,10)
Z=[(Fr(11,16),tau*p),(Fr(-13,16),(1-tau)*(1-p)),(Fr(-1,16),(1-tau)*p+tau*(1-p))]
print("rho=1/3 moments: EZ =",sum(z*w for z,w in Z)," EZ^2 =",sum(z*z*w for z,w in Z)," (claimed 9/80, 241/1280)")
print("budget-1 type: entry+accept cash 1+1/32 > 1, so acceptance infeasible; high-signal budget-2 type (prob 1/4) enters and accepts strictly => revenue >= 1/4; V* <= total budgets 4 => ratio 1/16")
