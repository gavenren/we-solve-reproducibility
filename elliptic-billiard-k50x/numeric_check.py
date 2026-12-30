# 40-digit numerics for k501/k502/k503 (odd N, winding one): A/A_K, A'/A'_K', A''/A''_K'' and the quantities used in the proof:
# sw*A and G = A_O*sw + 2|L|^2 (constant for P and P'; not constant for the inner polygon P''), plus a negative control.
import numpy as np, mpmath as mp, sys
mp.mp.dps=40
sys.path.insert(0,'../elliptic-billiard-inversive')
import os; os.chdir('../elliptic-billiard-inversive')
exec(open("k107_k108_check.py").read().split("\nfor (a, b) in [(1.5")[0])
def quants(Q, M=None):
    X=[(mp.mpf(q[0]),mp.mpf(q[1])) for q in Q]; N=len(X)
    if M is not None: X=[(x-M[0],y-M[1]) for x,y in X]
    cr=lambda p,q: p[0]*q[1]-p[1]*q[0]; dt=lambda p,q: p[0]*q[0]+p[1]*q[1]; sub=lambda p,q:(p[0]-q[0],p[1]-q[1])
    A=sum(cr(X[i],X[(i+1)%N]) for i in range(N))/2; w=[]; F=[]
    for i in range(N):
        u=sub(X[i-1],X[i]); v=sub(X[(i+1)%N],X[i]); w.append(2*dt(u,v)*cr(v,u)/(dt(u,u)*dt(v,v)))
        D=sub(X[(i+1)%N],X[i]); n=(-D[1],D[0]); t=dt(X[i],n)/dt(n,n); F.append((t*n[0],t*n[1]))
    AO=sum(cr(F[i],F[(i+1)%N]) for i in range(N))/2; sw=sum(w)
    L=(sum(w[i]*X[i][0] for i in range(N))/4,sum(w[i]*X[i][1] for i in range(N))/4)
    return A,AO,sw,L
def spread(xs): xs=[mp.mpf(x) for x in xs]; return mp.nstr((max(xs)-min(xs))/abs(sum(xs)/len(xs)),3)
for (a,b) in [(mp.mpf('1.5'),mp.mpf(1)),(mp.mpf('2.3'),mp.mpf(1))]:
  for N in (3,5,7,9):
    acm,bcm=C.caustic(a,b,N,1); rows=[]
    for kk in range(6):
        Ps,_,_=C.orbit(a,b,acm,bcm,mp.mpf(kk)*mp.mpf('0.517')+mp.mpf('0.05'),N)
        P=[(mp.mpf(p[0]),mp.mpf(p[1])) for p in Ps]
        Pp=[]; Pc=[]
        for i in range(N):   # outer vertex: tangents at P_i, P_{i+1}; inner: contact with caustic
            p,q=P[i],P[(i+1)%N]
            M=mp.matrix([[p[0]/a**2,p[1]/b**2],[q[0]/a**2,q[1]/b**2]]); s_=mp.lu_solve(M,mp.matrix([1,1])); Pp.append((s_[0],s_[1]))
            dx,dy=q[0]-p[0],q[1]-p[1]; A2=dx**2/acm**2+dy**2/bcm**2; B2=2*(p[0]*dx/acm**2+p[1]*dy/bcm**2); t=-B2/(2*A2); Pc.append((p[0]+t*dx,p[1]+t*dy))
        row=[]
        for Q in (P,Pp,Pc):
            A_,AO,sw,L=quants(Q); G=AO*sw+2*(L[0]**2+L[1]**2); AK=G/sw
            C0=(sum(x for x,_ in Q)/N,sum(y for _,y in Q)/N); AC0=quants(Q,C0)[1]
            row+= [A_/AK, sw*A_, G, A_/AC0]
        rows.append(row)
    cols=list(zip(*rows)); names=['A/A_K','sw*A','G','ctrl A/A_C0']
    out=[]
    for pi,pn in enumerate(['P','Pout','Pin']):
        out.append(pn+': '+' '.join('%s %s'%(names[j],spread(cols[4*pi+j])) for j in range(4)))
    print('a=%s N=%d  value A/A_K=%s | '%(mp.nstr(a,2),N,mp.nstr(cols[0][0],12))+' | '.join(out),flush=True)
