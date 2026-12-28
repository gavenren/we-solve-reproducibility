# Kourovka 21.18 (Bergman): exact factorization G = A1 A2 A3 (subsets) with |A2| not dividing |<A2>|?
# Brute-force search in S4: A2 = a b-subset whose generated subgroup H has b not dividing |H|; then look for A1, A3.
import itertools, sys
n = 4
G = list(itertools.permutations(range(n)))
idx = {g: i for i, g in enumerate(G)}
def mul(p, q): return tuple(p[q[i]] for i in range(n))   # p*q : first q then p
M = [[idx[mul(G[i], G[j])] for j in range(len(G))] for i in range(len(G))]
def gen(S):
    H = {idx[tuple(range(n))]} | set(S); frontier = list(H)
    while frontier:
        x = frontier.pop()
        for s in S:
            y = M[x][s]
            if y not in H: H.add(y); frontier.append(y)
    return H
N = len(G); found = 0
for (a, b, c) in [(2, 4, 3), (3, 4, 2), (1, 4, 6), (6, 4, 1), (2, 8, ...)][:4]:
    for A2 in itertools.combinations(range(N), b):
        H = gen(A2)
        if len(H) % b == 0: continue
        for A1 in itertools.combinations(range(N), a):
            X = [M[x][y] for x in A1 for y in A2]
            if len(set(X)) != a*b: continue
            Xs = set(X)
            # A3: need X*A3 = G exactly; choose c elements z with X*z pairwise disjoint
            cands = [z for z in range(N)]
            def bt(start, used, chosen):
                if len(chosen) == c: return chosen if len(used) == N else None
                for z in range(start, N):
                    S = {M[x][z] for x in X}
                    if S & used: continue
                    r = bt(z+1, used | S, chosen + [z])
                    if r: return r
                return None
            A3 = bt(0, set(), [])
            if A3:
                print("FOUND", (a, b, c), "A1=", [G[i] for i in A1], "A2=", [G[i] for i in A2], "|<A2>|=", len(H), "A3=", [G[i] for i in A3]); found += 1
                sys.exit(0)
print("none in S4 for these size triples")
