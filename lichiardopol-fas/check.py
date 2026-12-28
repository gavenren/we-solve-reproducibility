# Lichiardopol (AIM 6.29): does every digraph D have an inclusion-minimal feedback arc set F such that (V,F) contains a
# directed path of length delta^+(D)?  Every inclusion-minimal FAS is the backward-arc set of some vertex order
# (a topological order of the acyclic D-F makes every arc of F backward), so we enumerate all n! orders and keep the
# inclusion-minimal backward sets (each arc of F must close a cycle in D-F+e, i.e. D-F has a path head -> tail).
# Also checks the structural lemma: internal vertices of paths in a minimal FAS have in- and out-degree >= 2 in D.
import itertools, subprocess, sys
def reach(n, arcs, s, t):
    out = [[] for _ in range(n)]
    for a, b in arcs: out[a].append(b)
    seen = {s}; st = [s]
    while st:
        v = st.pop()
        if v == t: return True
        for w in out[v]:
            if w not in seen: seen.add(w); st.append(w)
    return False
def longest_path(n, arcs):
    out = [[] for _ in range(n)]
    for a, b in arcs: out[a].append(b)
    best = 0
    def dfs(v, seen, L):
        nonlocal best; best = max(best, L)
        for w in out[v]:
            if w not in seen: seen.add(w); dfs(w, seen, L + 1); seen.discard(w)
    for v in range(n): dfs(v, {v}, 0)
    return best
def minimal_fas(n, arcs):
    res = set()
    for order in itertools.permutations(range(n)):
        pos = {v: i for i, v in enumerate(order)}
        F = frozenset(e for e in arcs if pos[e[0]] > pos[e[1]])
        if F in res: continue
        rest = [e for e in arcs if e not in F]
        if all(reach(n, rest, b, a) for a, b in F): res.add(F)
    return res
def analyse(n, arcs):
    indeg = [0]*n; outdeg = [0]*n
    for a, b in arcs: outdeg[a] += 1; indeg[b] += 1
    d = min(outdeg); best = 0; lemma_ok = True
    for F in minimal_fas(n, arcs):
        best = max(best, longest_path(n, F))
        # lemma: any v with an F-arc in and an F-arc out must have indeg, outdeg >= 2
        fin = {b for a, b in F}; fout = {a for a, b in F}
        for v in fin & fout:
            if indeg[v] < 2 or outdeg[v] < 2: lemma_ok = False
    return d, best, lemma_ok
def parse_digraph(line):
    # directg -T output: n m  a b  a b ...
    xs = list(map(int, line.split())); n, m = xs[0], xs[1]
    return n, [(xs[2 + 2 * i], xs[3 + 2 * i]) for i in range(m)]
mode = sys.argv[1]
if mode == 'tour':
    n = int(sys.argv[2])
    lines = subprocess.run(['nauty-gentourng', '-q', '-d' + str((n - 1) // 2), str(n)], capture_output=True, text=True).stdout.split()
    # gentourng default output: one ascii 0/1 string per tournament
    from itertools import combinations
    res = []
    for s in lines:
        bits = s  # default gentourng output: upper triangle row by row in ascii 0/1 (1 means i -> j)
        arcs = []; k = 0
        for i in range(n):
            for j in range(i + 1, n):
                arcs.append((i, j) if bits[k] == '1' else (j, i)); k += 1
        res.append(analyse(n, arcs))
    print(f"tournaments on {n} vertices with min outdegree >= {(n-1)//2}: {len(res)}; (delta+, longest path in best minimal FAS, lemma ok) = {res}")
else:
    n = int(sys.argv[2]); k = int(sys.argv[3])
    # all oriented graphs (no digons) on n vertices from all graphs via directg -o, keep delta^+ >= k
    g = subprocess.run(['nauty-geng', '-cq', '-d' + str(2 * k), str(n)], capture_output=True, text=True).stdout
    out = subprocess.run(['nauty-directg', '-o', '-T', '-q'], input=g, capture_output=True, text=True).stdout.splitlines()
    tot = 0; fails = []; lemma_bad = 0; hist = {}
    for line in out:
        nn, arcs = parse_digraph(line)
        outdeg = [0]*nn
        for a, b in arcs: outdeg[a] += 1
        if min(outdeg) < k: continue
        tot += 1; d, best, lem = analyse(nn, arcs)
        hist[(d, best)] = hist.get((d, best), 0) + 1
        lemma_bad += not lem
        if best < d: fails.append(arcs)
    print(f"oriented graphs on {n} vertices with delta+ >= {k}: {tot}; histogram (delta+, best path length) {hist}; "
          f"counterexamples {len(fails)}; lemma violations {lemma_bad}; first counterexample {fails[:1]}")
