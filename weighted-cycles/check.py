# Zhang's proposal: out-weight >= n/k at every vertex  =>  a directed cycle with sum 1/f(e) <= k.
# Counterexample family: Cayley digraph on Z/2t, arcs x->x+1 (weight 2), x->x+2 (weight 1).
# Enumerate ALL simple directed cycles exactly (rational arithmetic) and report their costs.
from fractions import Fraction as F
def cycles(n, gens):
    out = set()
    def dfs(start, v, path, seen, cost, s):
        for g, w in gens:
            u = (v + g) % n
            if u == start: out.add((tuple(path), cost + F(1, w), s + g)); continue
            if u > start and u not in seen:
                seen.add(u); path.append(u); dfs(start, u, path, seen, cost + F(1, w), s + g); path.pop(); seen.discard(u)
    for st in range(n): dfs(st, st, [st], {st}, F(0), 0)
    return out
for t in range(2, 13):
    n = 2 * t; cs = cycles(n, [(1, 2), (2, 1)])
    costs = {c for _, c, _ in cs}; sums = {s for _, _, s in cs}
    print(f"t={t:2d} n={n:2d}: {len(cs):6d} simple cycles, costs {sorted(costs)}, generator sums {sorted(sums)}; out-weight 3; "
          f"conclusion fails for k in [{F(2*t,3)}, {t})")
# sanity check (not a counterexample test): with extra +3 arcs of weight 1 the enumeration does find cheaper cycles
cs = cycles(8, [(1, 2), (2, 1), (3, 1)])
print("sanity Z/8 with extra +3 arcs (weight 1): min cycle cost", min(c for _, c, _ in cs))
