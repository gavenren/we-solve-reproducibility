"""Brute-force check of the six-vertex counterexample (We-Solve prb_662e3371..., con_f8700206...).
Enumerates every legal pressing word and lists the successful ones, then computes
the insertion-deletion distance (len(a)+len(b)-2*LCS)."""
from itertools import combinations
V=range(1,7)
E={frozenset(e) for e in [(1,2),(2,3),(3,4),(4,5),(5,1),(2,6)]}
B={4,5}
def press(E,B,v):
    N={v}|{w for w in V if frozenset((v,w)) in E}
    E2=set(E)
    for a,b in combinations(sorted(N),2):
        e=frozenset((a,b)); E2^={e}
    return frozenset(E2), frozenset(B ^ N)
succ=[]; nodes=0
def dfs(E,B,word):
    global nodes; nodes+=1
    if not E and not B: succ.append(word)
    for v in sorted(B): dfs(*press(E,B,v),word+str(v))
dfs(frozenset(E),frozenset(B),'')
def lcs(a,b):
    T=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    for i in range(len(a)):
        for j in range(len(b)): T[i+1][j+1]=T[i][j]+1 if a[i]==b[j] else max(T[i][j+1],T[i+1][j])
    return T[-1][-1]
print('legal prefixes explored:',nodes)
print('successful words:',succ)
for a,b in combinations(succ,2): print(a,b,'distance',len(a)+len(b)-2*lcs(a,b))
