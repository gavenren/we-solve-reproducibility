"""Independent checks for the Fibonacci Catch-Up partial result (We-Solve con_a1fd738b..., rev_2e7c472a...).
Values come from the catalogue's one-selection recursion V(R,d) (margin for the player to select);
sign(V) is the win/draw/loss value used in the attempt. Standard library only."""
import sys
from functools import lru_cache
sys.setrecursionlimit(10000)
F=[None,1,2]
while len(F)<40: F.append(F[-1]+F[-2])
x=lambda i:F[3*i-2]; y=lambda i:F[3*i-1]; z=lambda i:F[3*i]
U=lambda j,k:[F[m] for m in range(3*j-2,3*k+1)]
def make(S):
    S=tuple(sorted(S)); idx={v:i for i,v in enumerate(S)}
    @lru_cache(None)
    def V(mask,d):
        if mask==0: return -d
        best=None; m=mask
        while m:
            b=m&-m; m^=b; u=S[b.bit_length()-1]; r=mask^b
            v=V(r,d-u) if u<d else -V(r,u-d)
            if best is None or v>best: best=v
        return best
    full=(1<<len(S))-1
    return S,idx,V,full
sgn=lambda v:(v>0)-(v<0)
# 1. main claim: V(S_n,0)=0 for n = 3k (Fibonacci prefix), and nonzero otherwise
print("1. Fibonacci prefixes S_n, value of the initial position")
for n in range(1,16):
    S,idx,V,full=make(F[1:n+1]); v=V(full,0)
    print(f"  n={n:2d} sum even={sum(F[1:n+1])%2==0} V={v}")
    assert (v==0)==(n%3==0)
nblocks=0
print("2. clean blocks U_{j,k}: draw, no-jump, optimal first picks in T_j, crumb tail-touch loses")
for j in range(1,5):
    for k in range(j,j+4):
        if 3*(k-j+1)>15: continue
        S,idx,V,full=make(U(j,k))
        assert V(full,0)==0                                   # Theorem: clean blocks are draws
        Tj={x(j),y(j),z(j)}
        for u in S:
            val=-V(full^(1<<idx[u]),u)                        # mover's value after first pick u
            if u in Tj: pass
            else: assert sgn(val)==-1,(j,k,u)                 # Theorem no-jump: jumping loses
        opt={u for u in S if -V(full^(1<<idx[u]),u)==0}
        assert opt and opt<=Tj                                # Prop: optimal first picks lie in T_j
        if k>j:                                               # Theorem crumb-tail
            for C in ([x(j)],[y(j)],[x(j),y(j)]):
                R=set(C)|set(U(j+1,k)); mask=sum(1<<idx[v] for v in R); d=sum(C)
                for u in U(j+1,k):
                    r=mask^(1<<idx[u])
                    val=V(r,d-u) if u<d else -V(r,u-d)
                    assert sgn(val)==-1,(j,k,C,u)
        nblocks+=1
        print(f"  U_{{{j},{k}}} ({len(S)} numbers): all checks pass")
print("blocks checked:",nblocks)
