# Thomasse Conjecture 6.36 record: (1) certify G0 = Cay(Z15,{1,2,4,8}): 3-free, arc-maximal 3-free, prime (no
# nontrivial directed module), delta+ = 4 = 4n/15; (2) search all circulant digraphs Cay(Z_n,S), n <= NMAX, for
# arc-maximal 3-free prime examples with delta+ >= 4n/15 (printed) and > 4n/15 (strict) that are not isomorphic to
# Cay(Z_{3k+1},{1..k}).
import sys, itertools
def arcs_of(n, S): return [[(x + s) % n for s in S] for x in range(n)]
def is_3free(n, adj):
    A = [set(a) for a in adj]
    for x in range(n):
        for y in A[x]:
            if x in A[y]: return False
            for z in A[y]:
                if x in A[z]: return False
    return True
def arc_maximal(n, adj):
    A = [set(a) for a in adj]
    for x in range(n):
        for y in range(n):
            if x == y or y in A[x]: continue
            # adding x->y must create a cycle of length <= 3: y->x, or y->z->x
            if x in A[y] or any(x in A[z] for z in A[y]): continue
            return False
    return True
def module_closure(n, A, R, M):
    M = set(M)
    while True:
        add = set()
        for v in range(n):
            if v in M: continue
            outs = {u in A[v] for u in M}; ins = {v in A[u] for u in M}
            if len(outs) > 1 or len(ins) > 1: add.add(v)
        if not add: return M
        M |= add
def is_prime(n, adj):
    A = [set(a) for a in adj]
    for u, v in itertools.combinations(range(n), 2):
        if len(module_closure(n, A, None, {u, v})) < n: return False
    return True
n = 15; S = [1, 2, 4, 8]; adj = arcs_of(n, S)
print(f"G0 = Cay(Z15,{{1,2,4,8}}): 3-free {is_3free(n, adj)}, arc-maximal {arc_maximal(n, adj)}, prime {is_prime(n, adj)}, delta+ = {len(S)}, 4n/15 = {4*n/15}, n = 3k+1 possible: {(n-1) % 3 == 0}")
# negative controls: a non-maximal 3-free circulant, and a graph with a module
print("control Cay(Z15,{1,2,4}) arc-maximal:", arc_maximal(15, arcs_of(15, [1, 2, 4])), "| Cay(Z13,{1,2,3,4}) prime:", is_prime(13, arcs_of(13, [1, 2, 3, 4])))
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
import subprocess
def canon(n, adj):
    # canonical form via nauty labelg on a directed graph in digraph6
    import io
    edges = [(x, y) for x in range(n) for y in adj[x]]
    # digraph6
    bits = [0] * (n * n)
    for x, y in edges: bits[x * n + y] = 1
    s = '&' + chr(63 + n)
    for i in range(0, len(bits), 6):
        chunk = bits[i:i + 6] + [0] * (6 - len(bits[i:i + 6]))
        s += chr(63 + int(''.join(map(str, chunk)), 2))
    return subprocess.run(['nauty-labelg', '-q'], input=s + '\n', capture_output=True, text=True).stdout.strip()
found = []
for n in range(4, NMAX + 1):
    dmin_printed = -(-4 * n // 15)
    ref = canon(n, arcs_of(n, list(range(1, (n - 1) // 3 + 1)))) if (n - 1) % 3 == 0 else None
    elems = list(range(1, n))
    res = []
    def bt(i, S):
        if i == len(elems):
            if len(S) >= dmin_printed and S: res.append(tuple(S))
            return
        if len(S) + (len(elems) - i) < dmin_printed: return
        s = elems[i]
        ok = (2 * s) % n != 0 and all((s + t) % n != 0 for t in S) and (3 * s) % n != 0 and \
             all((2 * s + t) % n != 0 and (s + 2 * t) % n != 0 for t in S) and \
             all((s + t + u) % n != 0 for t, u in itertools.combinations(S, 2))
        if ok: bt(i + 1, S + [s])
        bt(i + 1, S)
    bt(0, [])
    seen = set()
    for S in res:
        adj = arcs_of(n, S)
        if not arc_maximal(n, adj) or not is_prime(n, adj): continue
        c = canon(n, adj)
        if c in seen: continue
        seen.add(c)
        if c != ref:
            strict = len(S) > 4 * n / 15
            found.append((n, S, strict)); print(f"  n={n} S={S} delta+={len(S)} 4n/15={4*n/15:.2f} {'STRICT counterexample' if strict else 'boundary (printed only)'}", flush=True)
print(f"circulant search n<=4..{NMAX}: {len(found)} non-cyclic-power examples; strict: {sum(f[2] for f in found)}")
