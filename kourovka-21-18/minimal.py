# Exhaustive search, over all nonabelian groups of order <= 24 (abelian groups cannot give a counterexample: if
# A2 B = G is exact and A2 lies in H = <A2>, then A2 (B ∩ H) = H, so |A2| divides |H|), for exact factorizations
# G = A1 A2 A3 with |A2| not dividing |<A2>|. For each such A2 we look for A1 with A1 A2 exact, then complete
# X = A1 A2 to an exact X A3 = G by backtracking. Reports the first witness per group, or none.
import itertools, ast, sys
def search(T):
    N = len(T); e = 0
    def gen(S):
        H = {e} | set(S); fr = list(H)
        while fr:
            x = fr.pop()
            for s in S:
                y = T[x][s]
                if y not in H: H.add(y); fr.append(y)
        return H
    for b in range(2, N):
        if N % b: continue
        for A2 in itertools.combinations(range(N), b):
            H = gen(A2)
            if len(H) % b == 0: continue
            for a in [d for d in range(1, N // b + 1) if (N // b) % d == 0]:
                c = N // b // a
                for A1 in itertools.combinations(range(N), a):
                    X = [T[x][y] for x in A1 for y in A2]
                    if len(set(X)) != a*b: continue
                    def bt(start, used, chosen):
                        if len(chosen) == c: return chosen
                        for z in range(start, N):
                            S = {T[x][z] for x in X}
                            if len(S) < len(X) or (S & used): continue
                            r = bt(z+1, used | S, chosen + [z])
                            if r is not None: return r
                        return None
                    A3 = bt(0, set(), [])
                    if A3 is not None: return (a, b, c), A1, A2, len(H), A3
    return None
for line in open('tables.txt'):
    n, i, rest = line.split(' ', 2); T = ast.literal_eval(rest)
    r = search(T)
    print(f"SmallGroup({n},{i}):", "none" if r is None else f"sizes {r[0]}, A1={r[1]}, A2={r[2]}, |<A2>|={r[3]}, A3={r[4]} (element indices in AsSSortedList)", flush=True)
