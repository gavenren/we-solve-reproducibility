"""r(N) = max size of a subset of [N]^2 with no axis-aligned square {(x,y),(x+a,y),(x,y+a),(x+a,y+a)}, a>=1,
by MaxSAT (pysat RC2, hard clause per square, soft unit per cell).  Record prb_dcde82c7 (Graham Problem 1.10)."""
import sys, time
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
for N in range(1,int(sys.argv[1])+1):
    t=time.time(); v=lambda x,y: x*N+y+1; w=WCNF()
    for x in range(N):
        for y in range(N):
            for a in range(1,N):
                if x+a<N and y+a<N: w.append([-v(x,y),-v(x+a,y),-v(x,y+a),-v(x+a,y+a)])
            w.append([v(x,y)],weight=1)
    with RC2(w) as s:
        m=s.compute(); r=N*N-s.cost
    pts=[(x,y) for x in range(N) for y in range(N) if m[v(x,y)-1]>0]
    rows=['' .join('#' if (x,y) in set(pts) else '.' for y in range(N)) for x in range(N)]
    print(f"N={N}: r(N)={r}, density r/N^2={r/N/N:.4f} ({time.time()-t:.1f}s); optimum: {'/'.join(rows)}",flush=True)
