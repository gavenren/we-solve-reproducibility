exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
def antiped(P,M):
    N=len(P); out=[]
    for i in range(N):
        U,V=P[i],P[(i+1)%N]; du=U-M; dv=V-M
        out.append(meet(U,np.array([-du[1],du[0]]),V,np.array([-dv[1],dv[0]])))
    return out
for (a,b) in [(1.5,1.0)]:
  c0=np.sqrt(a*a-b*b); f1=np.array([-c0,0.])
  for N in (4,5,6,8):
    acm,bcm=C.caustic(mpf(a),mpf(b),N,1)
    for kk in range(4):
      Ps,_,_=C.orbit(mpf(a),mpf(b),acm,bcm,mpf(kk)*mpf('0.617')+mpf('0.05'),N); P=[np.array([float(u[0]),float(u[1])]) for u in Ps]
      Pp=tangents_outer(P,a,b)
      print(N, np.mean(antiped(P,f1),axis=0), np.mean(antiped(Pp,f1),axis=0), np.mean(pedal(Pp,f1),axis=0))
