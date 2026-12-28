# Independent brute force over ALL pairs (A, B), not only nested ones, for small groups; prints min slack
# of |A +' B| - (|A| + |B| - 3) under A ∩ (-B) = {0}, to cross-check lev.c.
import itertools, sys
mods = list(map(int, sys.argv[1:])); G = list(itertools.product(*[range(m) for m in mods]))
add = lambda x, y: tuple((a + b) % m for a, b, m in zip(x, y, mods)); neg = lambda x: tuple((-a) % m for a, m in zip(x, mods))
z = G[0]; rest = G[1:]; best = 99; cnt = 0
for ma in range(1 << len(rest)):
    A = [z] + [g for i, g in enumerate(rest) if ma >> i & 1]
    for mb in range(1 << len(rest)):
        B = [z] + [g for i, g in enumerate(rest) if mb >> i & 1]
        if {neg(b) for b in B} & set(A) != {z}: continue
        cnt += 1; R = {add(a, b) for a in A for b in B if a != b}
        best = min(best, len(R) - (len(A) + len(B) - 3))
print("brute", mods, "pairs", cnt, "min slack", best)
