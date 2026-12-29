"""Decide r(N) >= k by SAT (cadical, totalizer at-most on removed cells = hitting set of all squares)."""
import sys, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
N,k=int(sys.argv[1]),int(sys.argv[2]); v=lambda x,y: x*N+y+1   # var true = cell REMOVED
cl=[[v(x,y),v(x+a,y),v(x,y+a),v(x+a,y+a)] for x in range(N) for y in range(N) for a in range(1,N) if x+a<N and y+a<N]
card=CardEnc.atmost([v(x,y) for x in range(N) for y in range(N)],bound=N*N-k,top_id=N*N,encoding=EncType.totalizer)
t=time.time()
with Solver(name='cadical195',bootstrap_with=cl+card.clauses) as s:
    r=s.solve()
    print(f"N={N}, k={k}: {'SAT (r(N) >= k)' if r else 'UNSAT (r(N) < k)'}  ({time.time()-t:.1f}s)",flush=True)
