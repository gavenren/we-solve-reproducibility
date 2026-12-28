"""Exhaustive check, n <= 8, of the record's q=1 claims for set partitions:
A(pi) = arcs (consecutive elements within a block).  For each nu:
 (a) every mu with A(mu) >= A(nu) is a coarsening of nu;
 (b) #{mu : A(mu) >= A(nu)} = #{partitions of the blocks of nu into chains of the interval order B<C iff max B < min C},
     and the map (merge each chain) is a bijection onto that set;
 (c) P_nu = p_nu (i.e. every coarsening mu of nu has A(mu) >= A(nu)) iff every block of nu is an interval."""
import itertools
def setparts(s):
    if not s: yield []; return
    f=s[0]
    for p in setparts(s[1:]):
        for i in range(len(p)): yield p[:i]+[[f]+p[i]]+p[i+1:]
        yield [[f]]+p
def norm(p): return tuple(sorted(tuple(sorted(b)) for b in p))
def arcs(p): return {(b[i],b[i+1]) for b in p for i in range(len(b)-1)}
def coarser(mu,nu):  # every block of nu inside a block of mu
    return all(any(set(b)<=set(c) for c in mu) for b in nu)
def block_partitions(blocks):
    yield from setparts(list(range(len(blocks))))
for n in range(1,9):
    P=[norm(p) for p in setparts(list(range(1,n+1)))]
    ok_a=ok_b=ok_c=True
    for nu in P:
        Anu=arcs(nu)
        S={mu for mu in P if arcs(mu)>=Anu}
        if not all(coarser(mu,nu) for mu in S): ok_a=False
        chains=set()
        for bp in block_partitions(list(nu)):
            parts=[[nu[i] for i in grp] for grp in bp]
            if all(all(max(x)<min(y) or max(y)<min(x) for x,y in itertools.combinations(part,2)) for part in parts):
                chains.add(norm([sum(part,()) for part in parts]))
        if chains!=S: ok_b=False
        allco={mu for mu in P if coarser(mu,nu)}
        interval=all(b==tuple(range(b[0],b[-1]+1)) for b in nu)
        if (allco==S)!=interval: ok_c=False
    print(f"n={n}: {len(P)} partitions; (a) {ok_a}  (b) bijection {ok_b}  (c) P=p iff interval blocks {ok_c}",flush=True)
