"""#X(F_{2^k}) for k<=8, by brute force over P^3(F_{2^k}) with galois-free GF(2^k) arithmetic (log tables)."""
import itertools, numpy as np
MOD={1:0b11,2:0b111,3:0b1011,4:0b10011,5:0b100101,6:0b1000011,7:0b10000011,8:0b100011011}
def field(k):
    q=2**k; mul=np.zeros((q,q),dtype=np.int64)
    for a in range(q):
        for b in range(q):
            r=0;aa=a;bb=b
            while bb:
                if bb&1:r^=aa
                bb>>=1;aa<<=1
                if aa>>k&1:aa^=MOD[k]
            mul[a,b]=r
    return q,mul
terms=[(5,0,0,0),(3,1,1,0),(2,2,0,1),(2,1,2,0),(2,0,3,0),(1,0,2,2),(0,5,0,0),(0,3,1,1),(0,2,1,2),(0,1,3,1),(0,0,5,0),(0,0,2,3),(0,0,0,5)]
for k in range(1,9):
    q,mul=field(k)
    pw=np.zeros((q,6),dtype=np.int64); pw[:,0]=1
    for e in range(1,6): pw[:,e]=mul[pw[:,e-1],np.arange(q)]
    # points of P^3: normalise first nonzero coord to 1
    cnt=0
    for lead in range(4):
        rest=3-lead
        grids=np.array(list(itertools.product(range(q),repeat=rest)),dtype=np.int64).reshape(-1,rest) if rest else np.zeros((1,0),dtype=np.int64)
        n=grids.shape[0]; P=np.zeros((n,4),dtype=np.int64); P[:,lead]=1; P[:,lead+1:]=grids
        val=np.zeros(n,dtype=np.int64)
        for t in terms:
            m=np.ones(n,dtype=np.int64)
            for i,e in enumerate(t): m=mul[m,pw[P[:,i],e]]
            val^=m
        cnt+=int((val==0).sum())
    print(f"k={k} q={q}: #X = {cnt}")
