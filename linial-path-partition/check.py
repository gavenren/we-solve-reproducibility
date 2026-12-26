"""Exact checks for Lei–Shi–Yang, 'Proof of Linial's conjectures on path partitions and colourings
of digraphs' (arXiv:2612.28170v1), Theorem 1.3 and Lemma 2.4.

For every digraph D (2-cycles allowed) on n <= 4 vertices, and random digraphs on 5..7 vertices,
with pi_s, alpha_s, chi_k, lambda_k computed exactly by bitmask dynamic programming:
  * Linial: pi_s(D) <= alpha_s(D) and chi_k(D) <= lambda_k(D) for all s, k;
  * Theorem 1.3: for a depth-first search forest F (random vertex and arc orders), H = D minus back arcs
    is acyclic and pi_s(D) <= pi_s(H) <= alpha_s(D), chi_k(D) <= lambda_k(H) <= lambda_k(D);
  * Lemma 2.4: for every stable-cut pair (X, T) of H (all pairs, n <= 6), low(X) is stable in D,
    an antichain of F, and |low(X)| >= |X| - |T|.
"""
import itertools, random

def params(n, arcs):
    adj = [[False]*n for _ in range(n)]
    for u, v in arcs: adj[u][v] = True
    N = 1 << n
    und = [0]*n
    for u in range(n):
        for v in range(n):
            if adj[u][v] or adj[v][u]: und[u] |= 1 << v
    stable = [True]*N
    for U in range(1, N):
        low = (U & -U).bit_length() - 1; R = U & ~(1 << low)
        stable[U] = stable[R] and not (und[low] & R)
    # ham[U][v]: path with vertex set U ending at v
    ham = [0]*N   # bitmask of possible end vertices
    for v in range(n): ham[1 << v] = 1 << v
    for U in range(1, N):
        e = ham[U]
        if not e: continue
        for v in range(n):
            if e >> v & 1:
                for w in range(n):
                    if not (U >> w & 1) and adj[v][w]: ham[U | 1 << w] |= 1 << w
    isp = [ham[U] != 0 for U in range(N)]
    pc = [bin(U).count('1') for U in range(N)]
    def submasks_with_low(U):
        low = U & -U; R = U ^ low; S = R
        while True:
            yield S | low
            if S == 0: break
            S = (S - 1) & R
    INF = 10**9
    pi = {}; chi = {}
    for s in range(1, n+1):
        f = [0]*N
        for U in range(1, N):
            f[U] = min(min(s, pc[P]) + f[U ^ P] for P in submasks_with_low(U) if isp[P])
        pi[s] = f[N-1]
        g = [0]*N
        for U in range(1, N):
            g[U] = min(min(s, pc[S]) + g[U ^ S] for S in submasks_with_low(U) if stable[S])
        chi[s] = g[N-1]
    # chromatic number of every subset, then alpha_s = max |U| with chi(U) <= s
    col = [0]*N
    for U in range(1, N):
        col[U] = min(1 + col[U ^ S] for S in submasks_with_low(U) if stable[S])
    alpha = {s: max(pc[U] for U in range(N) if col[U] <= s) for s in range(1, n+1)}
    # lambda_k: max cover by <= k disjoint paths: h_k(U) = can U be partitioned into <= k paths
    minpaths = [0]*N
    for U in range(1, N):
        minpaths[U] = min(1 + minpaths[U ^ P] for P in submasks_with_low(U) if isp[P])
    lam = {k: max(pc[U] for U in range(N) if minpaths[U] <= k) for k in range(1, n+1)}
    return pi, alpha, chi, lam, und

def dfs_forest(n, arcs, rnd):
    out = [[] for _ in range(n)]
    for u, v in arcs: out[u].append(v)
    for l in out: rnd.shuffle(l)
    state = [0]*n; parent = [-1]*n; order = list(range(n)); rnd.shuffle(order)
    def visit(u):
        state[u] = 1
        for v in out[u]:
            if state[v] == 0: parent[v] = u; visit(v)
        state[u] = 2
    for r in order:
        if state[r] == 0: visit(r)
    anc = [set() for _ in range(n)]   # proper ancestors
    for v in range(n):
        u = parent[v]
        while u != -1: anc[v].add(u); u = parent[u]
    back = {(u, v) for (u, v) in arcs if v in anc[u]}
    return parent, anc, [a for a in arcs if a not in back]

def acyclic(n, arcs):
    indeg = [0]*n; out = [[] for _ in range(n)]
    for u, v in arcs: out[u].append(v); indeg[v] += 1
    q = [v for v in range(n) if indeg[v] == 0]; seen = 0
    while q:
        u = q.pop(); seen += 1
        for v in out[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return seen == n

def stable_cut_pairs_ok(n, arcsD, arcsH, anc, und):
    adjH = [[] for _ in range(n)]
    for u, v in arcsH: adjH[u].append(v)
    # reach_avoid[x][T] : vertices reachable from x by a path whose internal vertices avoid T
    cnt = 0
    for lab in itertools.product((0, 1, 2), repeat=n):     # 1 = X, 2 = T
        X = [v for v in range(n) if lab[v] == 1]; T = {v for v in range(n) if lab[v] == 2}
        if len(X) < 1: continue
        ok = True
        for x in X:
            # BFS from x through internal vertices not in T; reaching another X vertex = violation
            seen = {x}; stack = [x]
            while stack and ok:
                u = stack.pop()
                for w in adjH[u]:
                    if w in seen: continue
                    if lab[w] == 1: ok = False; break
                    seen.add(w)
                    if w not in T: stack.append(w)
            if not ok: break
        if not ok: continue
        low = [v for v in X if not any(v in anc[w] for w in X if w != v)]
        assert all(not (und[a] >> b & 1) for a in low for b in low if a != b)      # stable in D
        assert all(a not in anc[b] for a in low for b in low if a != b)           # antichain
        assert len(low) >= len(X) - len(T)
        cnt += 1
    return cnt

rnd = random.Random(11)
def run(n, arcs, check_pairs):
    pi, al, chi, lam, und = params(n, arcs)
    for s in range(1, n+1):
        assert pi[s] <= al[s] and chi[s] <= lam[s]
    parent, anc, arcsH = dfs_forest(n, arcs, rnd)
    assert acyclic(n, arcsH)
    piH, _, _, lamH, _ = params(n, arcsH)
    for s in range(1, n+1):
        assert pi[s] <= piH[s] <= al[s], (n, arcs, s)
        assert chi[s] <= lamH[s] <= lam[s], (n, arcs, s)
    return stable_cut_pairs_ok(n, arcs, arcsH, anc, und) if check_pairs else 0

tot = 0; pairs = 0; strict = 0
for n in range(1, 5):
    P = list(itertools.combinations(range(n), 2))
    for states in itertools.product(range(4), repeat=len(P)):
        arcs = []
        for (u, v), st in zip(P, states):
            if st & 1: arcs.append((u, v))
            if st & 2: arcs.append((v, u))
        pairs += run(n, arcs, True); tot += 1
print(f"all {tot} labelled digraphs on 1..4 vertices: Linial inequalities, Theorem 1.3 chain and"
      f" Lemma 2.4 ({pairs} stable-cut pairs) hold")
for n, trials, cp in [(5, 3000, True), (6, 600, True), (7, 300, False)]:
    pr = 0
    for _ in range(trials):
        dens = rnd.choice([0.2, 0.35, 0.5, 0.7])
        arcs = [(u, v) for u in range(n) for v in range(n) if u != v and rnd.random() < dens]
        pr += run(n, arcs, cp)
    print(f"{trials} random digraphs on {n} vertices: all checks hold" + (f" ({pr} stable-cut pairs)" if cp else ""))
# control: the reverse inequalities fail in general (path xyz)
pi, al, chi, lam, _ = params(3, [(0, 1), (1, 2)])
assert pi[1] < al[1] and chi[1] < lam[1]
print("control: for the path xyz, pi_1 = 1 < 2 = alpha_1 and chi_1 = 2 < 3 = lambda_1 (equality fails, as stated)")
