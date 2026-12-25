# con_976a9134: degree<=p moves connect every fiber of the Birkhoff (ranking) model.
# Independent check: enumerate ALL surveys with n voters, group into fibers by summary,
# and test connectivity when any sub-multiset of size k<=K may be swapped for another
# multiset with the same summary. Run with K=p (the claim) and K=p-1 (should fail for p>=3).
import itertools, collections, sys
def run(p,nmax,K):
    perms=list(itertools.permutations(range(p))); P=len(perms)
    def summ(ms):
        s=[0]*(p*p)
        for i in ms:
            for r,c in enumerate(perms[i]): s[r*p+c]+=1
        return tuple(s)
    res={}
    for n in range(1,nmax+1):
        surveys=list(itertools.combinations_with_replacement(range(P),n))
        fib=collections.defaultdict(list)
        for x in surveys: fib[summ(x)].append(x)
        parent={}
        def find(a):
            while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
            return a
        for x in surveys: parent[x]=x
        groups={}
        for x in surveys:
            seen=set()
            for k in range(1,min(K,n)+1):
                for idx in itertools.combinations(range(n),k):
                    s=tuple(x[i] for i in idx)
                    if s in seen: continue
                    seen.add(s)
                    rest=list(x)
                    for i in sorted(idx,reverse=True): del rest[i]
                    key=(tuple(rest),summ(s))
                    if key in groups:
                        a,b=find(groups[key]),find(x)
                        if a!=b: parent[a]=b
                    else: groups[key]=x
        disc=sum(1 for F in fib.values() if len({find(x) for x in F})>1)
        res[n]=(len(surveys),len(fib),max(len(F) for F in fib.values()),disc)
    return res
for p,nmax in [(3,7),(4,5)]:
    for K in (p,p-1):
        for n,(ns,nf,mx,d) in run(p,nmax,K).items():
            print(f"p={p} K={K} n={n}: surveys {ns}, fibers {nf}, largest fiber {mx}, disconnected fibers {d}")
# p=3 two-point fiber
perms=list(itertools.permutations(range(3)))
ones=[x for x in itertools.combinations(range(6),3) if all(sum(perms[i][r]==c for i in x)==1 for r in range(3) for c in range(3))]
print('p=3 surveys of 3 voters with all-ones summary:',[[perms[i] for i in x] for x in ones])
