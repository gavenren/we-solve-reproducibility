"""Eremenko's rectangular-lattice covering problem (record prb_5284ca31): f_a'(0) = 2/lambda(c), where lambda is the
hyperbolic density (curvature -1, Delta log lambda = lambda^2) of C minus Lambda_a at the centre c=(a+ib)/2.
By the reflection symmetries, lambda restricted to Q=[0,a/2]x[0,b/2] has zero normal derivative on all four sides,
with a cusp at the lattice point 0.  Write log lambda = log lam_s + v, lam_s = 1/(r log(1/r)) (exact cusp metric,
Delta log lam_s = lam_s^2), so  Delta v = lam_s^2 (e^{2v} - 1),  dv/dn = -d(log lam_s)/dn on the sides x=a/2, y=b/2,
dv/dn = 0 on the axes.  Cell-centred finite differences + Newton.  Corner value by quadratic extrapolation."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, sys
def solve(a,N):
    b=np.sqrt(1-a*a); Lx,Ly=a/2,b/2
    nx=N; ny=max(4,int(round(N*Ly/Lx)))
    hx,hy=Lx/nx,Ly/ny
    x=(np.arange(nx)+0.5)*hx; y=(np.arange(ny)+0.5)*hy
    X,Y=np.meshgrid(x,y,indexing='ij'); R=np.hypot(X,Y); L=np.log(1/R)
    lam2=1/(R*L)**2
    # d(log lam_s)/dr = -(1/r) + 1/(r L)  ; normal derivative on x=Lx: (x/r) * d/dr ; on y=Ly: (y/r) d/dr
    def dlog(xx,yy):
        r=np.hypot(xx,yy); l=np.log(1/r); g=(-1/r+1/(r*l)); return g*xx/r, g*yy/r
    n=nx*ny; idx=lambda i,j:i*ny+j
    rows=[];cols=[];vals=[]; rhs_bc=np.zeros(n)
    for i in range(nx):
        for j in range(ny):
            k=idx(i,j); diag=0.0
            for di,dj,h in ((1,0,hx),(-1,0,hx),(0,1,hy),(0,-1,hy)):
                ii,jj=i+di,j+dj
                if 0<=ii<nx and 0<=jj<ny:
                    rows.append(k);cols.append(idx(ii,jj));vals.append(1/h**2); diag-=1/h**2
                else:
                    # Neumann: ghost = v_k + h*g (outward normal derivative g)
                    if di==1:   g=-dlog(Lx,y[j])[0]       # outward normal +x
                    elif dj==1: g=-dlog(x[i],Ly)[1]       # outward normal +y
                    else: g=0.0                            # axes
                    rhs_bc[k]+= g/h                        # (ghost - v)/h^2 = g/h
    A=sp.csr_matrix((vals,(rows,cols)),shape=(n,n))+sp.diags(np.zeros(n))
    Dg=np.array([-(2/hx**2+2/hy**2)]*n)
    # boundary cells have fewer neighbours: recompute diagonal as minus number of interior neighbours
    deg=np.zeros(n)
    for r_,c_ in zip(rows,cols): pass
    cnt=np.bincount(rows,weights=vals,minlength=n)
    A=A-sp.diags(cnt)
    l2=lam2.ravel(); v=np.zeros(n)
    for it in range(60):
        F=A@v - rhs_bc*(-1) - l2*(np.exp(2*v)-1)
        F=A@v + rhs_bc - l2*(np.exp(2*v)-1)
        J=A-sp.diags(2*l2*np.exp(2*v))
        dv=spl.spsolve(J.tocsc(),-F); v+=dv
        if np.abs(dv).max()<1e-13: break
    V=v.reshape(nx,ny)
    # corner (Lx,Ly): cells at distance h/2,3h/2,5h/2 along the diagonal-ish; use 2D quadratic extrapolation on last 3x3
    xs=x[-3:]; ys=y[-3:]; Z=V[-3:,-3:]
    M=[];rv=[]
    for p in range(3):
        for q in range(3):
            dx,dy=xs[p]-Lx,ys[q]-Ly; M.append([1,dx,dy,dx*dx,dy*dy,dx*dy]); rv.append(Z[p,q])
    coef=np.linalg.lstsq(np.array(M),np.array(rv),rcond=None)[0]
    vc=coef[0]; c=np.hypot(Lx,Ly); lam_c=np.exp(vc)/(c*np.log(1/c))
    return 2/lam_c, it
if __name__=="__main__":
    a=float(sys.argv[1])
    for N in [int(t) for t in sys.argv[2:]]:
        fp,it=solve(a,N); print(f"a={a:.6f} N={N}: f_a'(0) ~ {fp:.8f} (Newton its {it})",flush=True)
