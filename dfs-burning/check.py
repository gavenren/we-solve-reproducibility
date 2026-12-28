# Exhaustive check of the Perkinson-Yang-Yu DFS-burning bijection (arXiv 1309.2201, Algorithms 1-2):
# for every labelled connected simple graph on {0..n} (root 0), phi: PF(G) -> SPT(G) is a bijection with
# deg P = g(G) - kappa(G, phi(P)).  Also checks the record's explicit Hamilton-path formula.
import itertools, random, sys
sys.setrecursionlimit(10000)
def adj_of(V, E):
    A = {v: set() for v in V}
    for u, v in E: A[u].add(v); A[v].add(u)
    return A
def is_pf(A, n, P):
    for r in range(1, n + 1):
        for U in itertools.combinations(range(1, n + 1), r):
            Us = set(U)
            if not any(P[v] < len(A[v] - Us) for v in U): return False
    return True
def parking_functions(A, n):
    ranges = [range(len(A[v])) for v in range(1, n + 1)]
    for t in itertools.product(*ranges):
        P = dict(zip(range(1, n + 1), t))
        if is_pf(A, n, P): yield P
def dfs_burn(A, P):
    P = dict(P); burnt = {0}; tree = []
    def go(i):
        for j in sorted(A[i], reverse=True):
            if j not in burnt:
                if P[j] == 0: burnt.add(j); tree.append((i, j)); go(j)
                else: P[j] -= 1
    go(0); return burnt, frozenset(tree)
def tree_to_pf(A, T, n):
    P = {v: 0 for v in range(1, n + 1)}; burnt = {0}
    def go(i):
        for j in sorted(A[i], reverse=True):
            if j not in burnt:
                if (i, j) in T: burnt.add(j); go(j)
                else: P[j] += 1
    go(0); return P
def spanning_trees(A, n, E):
    for S in itertools.combinations(E, n):
        par = {}; adj = adj_of(range(n + 1), S); seen = {0}; st = [0]; out = []
        while st:
            u = st.pop()
            for w in adj[u]:
                if w not in seen: seen.add(w); out.append((u, w)); st.append(w)
        if len(seen) == n + 1: yield frozenset(out)
def kappa(A, T):
    parent = {w: u for u, w in T}
    def anc(v):
        while v in parent: v = parent[v]; yield v
    k = 0
    for v in parent:
        for u in anc(v):
            if u > v and u in parent and v in A[parent[u]]: k += 1
    return k
def check_graph(n, E):
    A = adj_of(range(n + 1), E); g = len(E) - (n + 1) + 1
    PF = list(parking_functions(A, n)); trees = set(spanning_trees(A, n, E))
    imgs = []
    for P in PF:
        burnt, T = dfs_burn(A, P)
        if len(burnt) != n + 1 or T not in trees: return "not a tree"
        if sum(P.values()) != g - kappa(A, T): return "degree identity fails"
        if tree_to_pf(A, T, n) != P: return "inverse fails"
        imgs.append(T)
    if len(set(imgs)) != len(imgs) or set(imgs) != trees: return "not bijective"
    # record's Hamilton-path formula
    for T in trees:
        parent = {w: u for u, w in T}; ch = {}
        for u, w in T: ch.setdefault(u, []).append(w)
        if all(len(c) == 1 for c in ch.values()):
            a = [0]
            while a[-1] in ch: a.append(ch[a[-1]][0])
            Pf = {a[k]: sum(1 for j in range(0, k - 1) if a[j] in A[a[k]] and a[k] > a[j + 1]) for k in range(1, n + 1)}
            if Pf != tree_to_pf(A, T, n): return "Hamilton formula fails"
    return None, len(PF)
tot = 0; graphs = 0; fails = []
for N in range(2, 6):                       # all labelled connected graphs on 2..5 vertices
    n = N - 1; allE = list(itertools.combinations(range(N), 2))
    for mask in range(1, 1 << len(allE)):
        E = [e for i, e in enumerate(allE) if mask >> i & 1]
        A = adj_of(range(N), E); seen = {0}; st = [0]
        while st:
            u = st.pop()
            for w in A[u]:
                if w not in seen: seen.add(w); st.append(w)
        if len(seen) < N: continue
        r = check_graph(n, E); graphs += 1
        if isinstance(r, str): fails.append((N, E, r))
        else: tot += r[1]
print(f"all labelled connected graphs on 2..5 vertices: {graphs} graphs, {tot} parking functions, failures: {len(fails)}")
random.seed(3); g6 = 0
for N in (6, 7):
    allE = list(itertools.combinations(range(N), 2)); c = 0
    while c < (300 if N == 6 else 60):
        E = [e for e in allE if random.random() < random.choice([0.4, 0.6, 0.8])]
        A = adj_of(range(N), E); seen = {0}; st = [0]
        while st:
            u = st.pop()
            for w in A[u]:
                if w not in seen: seen.add(w); st.append(w)
        if len(seen) < N: continue
        r = check_graph(N - 1, E); c += 1; g6 += 1
        if isinstance(r, str): fails.append((N, E, r))
        else: tot += r[1]
print(f"plus {g6} random labelled connected graphs on 6-7 vertices; total failures: {len(fails)}", fails[:3])
# negative control: break the neighbour order (smallest first) -> degree identity should fail somewhere
def dfs_bad(A, P):
    P = dict(P); burnt = {0}; tree = []
    def go(i):
        for j in sorted(A[i]):
            if j not in burnt:
                if P[j] == 0: burnt.add(j); tree.append((i, j)); go(j)
                else: P[j] -= 1
    go(0); return burnt, frozenset(tree)
A = adj_of(range(5), list(itertools.combinations(range(5), 2)))
badcount = sum(1 for P in parking_functions(A, 4) if sum(P.values()) != 6 - kappa(A, dfs_bad(A, P)[1]))
print("negative control (ascending neighbour order on K5): parking functions violating deg = g - kappa:", badcount)
