import sys
from functools import lru_cache
def aztec(n):  # cells (i,j) with |i+0.5|+|j+0.5| <= n
    return {(i,j) for i in range(-n,n) for j in range(-n,n) if abs(i+0.5)+abs(j+0.5)<=n}
def count(cells):
    rows=sorted({i for i,j in cells}); cols=sorted({j for i,j in cells}); c0=min(cols); W=max(cols)-c0+1
    grid={(i,j-c0) for i,j in cells}
    # broken-profile DP cell by cell, row-major; state = bitmask of cells in next W positions already covered
    from collections import defaultdict
    cur={0:1}
    order=[(i,j) for i in range(min(rows),max(rows)+1) for j in range(W)]
    for (i,j) in order:
        nxt=defaultdict(int)
        for mask,v in cur.items():
            filled=mask&1; rest=mask>>1
            if (i,j) not in grid:
                if filled: continue
                nxt[rest]+=v; continue
            if filled: nxt[rest]+=v; continue
            # horizontal to (i,j+1)
            if j+1<W and (i,j+1) in grid and not (rest&1): nxt[rest|1]+=v
            # vertical to (i+1,j): bit W-1 of rest
            if (i+1,j) in grid: nxt[rest|(1<<(W-1))]+=v
        cur=nxt
    return cur.get(0,0)

if __name__=="__main__":
  for w in range(1,5):
    print('w=',w,[count(aztec(x+w)-aztec(x)) for x in range(0,8)])
