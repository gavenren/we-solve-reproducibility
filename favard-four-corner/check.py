"""Numerical Favard length of the N-th four-corner Cantor iterate K_N (unit square start,
4^N squares of side 4^-N), Fav = (1/pi) int_0^pi |proj_theta K_N| dtheta, by exact
interval-union lengths on a midpoint grid in theta (symmetry: average over [0, pi/4]
suffices since K_N is invariant under the dihedral symmetries of the square)."""
import numpy as np, math
def corners(N):
    pts=np.zeros((1,2))
    for k in range(1,N+1):
        s=4.0**(-k)
        offs=np.array([[0,0],[3*s,0],[0,3*s],[3*s,3*s]])
        pts=(pts[:,None,:]+offs[None,:,:]).reshape(-1,2)
    return pts  # lower-left corners, side 4^-N
def fav(N,M=4000):
    P=corners(N); s=4.0**(-N); tot=0.0
    for j in range(M):
        th=(j+0.5)/M*(math.pi/4)
        c,sn=math.cos(th),math.sin(th)
        a=P[:,0]*c+P[:,1]*sn          # projection of lower-left corner
        w=s*(c+sn)                     # projected width of a square
        a.sort(); b=a+w
        # union length of intervals [a_i, a_i+w] with sorted starts
        ends=np.maximum.accumulate(b)
        gaps=np.maximum(a[1:]-ends[:-1],0)
        tot+=(b.max()-a[0])-gaps.sum()
    return tot/M
for N in range(1,10):
    F=fav(N, 4000 if N<8 else 1500)
    print(f"N={N}  Fav(K_N)={F:.6f}  N*Fav={N*F:.4f}  N*Fav/log(N+2)={N*F/math.log(N+2):.4f}", flush=True)
