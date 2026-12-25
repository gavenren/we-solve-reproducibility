"""Independent check of ECON-C78-554-A1/A2: every admissible size-labelled tree is the exact
containment tree of all input blocks of the recursively constructed instance.

My own implementation of the construction, with all "arbitrary" choices randomized
(subset placement, cyclic order of atoms, choice of r*_j in each child, pairing of free
players, and every order the construction leaves free), repeated several times per shape.
Blocks are enumerated exhaustively: for each nonempty proposer subset A of size k, B is
forced to be the top-k set of one member, then all top-k conditions are tested.
Also counts admissible shapes by root size.
"""
import itertools, random
from functools import lru_cache

@lru_cache(None)
def shapes(n):
    """admissible shapes with root label n, as canonical nested tuples (n, (child, ...))"""
    subs = [t for k in range(1, n) for t in shapes(k)]
    out = []
    def rec(start, remaining, acc):
        out.append((n, tuple(acc)))
        for i in range(start, len(subs)):
            if subs[i][0] <= remaining:
                rec(i, remaining - subs[i][0], acc + [subs[i]])
    rec(0, n, [])
    return tuple(out)

def build(tree, rng):
    n = tree[0]
    prefP = {}; prefR = {}
    nodes = []  # list of (Pset, Rset)
    def construct(t, Ps, Rs):
        s, children = t
        nodes.append((frozenset(Ps), frozenset(Rs)))
        Ps = list(Ps); Rs = list(Rs)
        rng.shuffle(Ps); rng.shuffle(Rs)
        atoms = []
        i = 0
        for c in children:
            cP, cR = Ps[i:i+c[0]], Rs[i:i+c[0]]
            construct(c, cP, cR)
            atoms.append(('child', cP, cR, rng.choice(cR)))
            i += c[0]
        freeP, freeR = Ps[i:], Rs[i:]
        for p, r in zip(freeP, freeR):
            atoms.append(('free', [p], [r], r))
        rng.shuffle(atoms)
        m = len(atoms)
        if s == 1:
            p, r = Ps[0], Rs[0]
            prefP.setdefault(p, []); prefR.setdefault(r, [])
            prefP[p] = [r]; prefR[r] = [p]
            return
        assert m >= 2
        for j, (kind, aP, aR, rstar) in enumerate(atoms):
            nxt = atoms[(j+1) % m][3]
            outsideR = [r for r in Rs if r not in aR and r != nxt]
            rng.shuffle(outsideR)
            if kind == 'child':
                for p in aP:
                    prefP[p] = prefP[p] + [nxt] + outsideR[:]   # keep child list, then r*_{j+1}
                    rng.shuffle(outsideR)
                outsideP = [q for q in Ps if q not in aP]
                for r in aR:
                    o = outsideP[:]; rng.shuffle(o); prefR[r] = prefR[r] + o
            else:
                p, r = aP[0], aR[0]
                rest = [x for x in Rs if x != nxt]; rng.shuffle(rest)
                prefP[p] = [nxt] + rest
                restP = [q for q in Ps if q != p]; rng.shuffle(restP)
                prefR[r] = [p] + restP
    construct(tree, list(range(n)), list(range(n)))
    return prefP, prefR, set(nodes)

def blocks(prefP, prefR, n):
    out = set()
    for k in range(1, n+1):
        for A in itertools.combinations(range(n), k):
            B = frozenset(prefP[A[0]][:k])
            if all(frozenset(prefP[p][:k]) == B for p in A) and all(frozenset(prefR[r][:k]) == frozenset(A) for r in B):
                out.add((frozenset(A), B))
    return out

rng = random.Random(554)
counts = []
for n in range(1, 8):
    S = shapes(n); counts.append(len(S))
    reps = 6 if n <= 6 else 2
    bad = 0
    for t in S:
        for _ in range(reps):
            pP, pR, nodes = build(t, rng)
            assert all(sorted(pP[p]) == list(range(n)) for p in range(n)) and all(sorted(pR[r]) == list(range(n)) for r in range(n))
            if blocks(pP, pR, n) != nodes: bad += 1
    print(f"n={n}: {len(S)} admissible shapes, {reps} randomized constructions each, mismatches: {bad}")
print("shape counts:", counts, "total", sum(counts))

# control: break the successor cycle (each free proposer ranks its own free receiver first).
# The checker should now find extra blocks for shapes with two or more free pairs at a node.
src = open(__file__).read()
import types
ctl = types.ModuleType('ctl')
code = src.split('# control:')[0].replace("prefP[p] = [nxt] + rest", "prefP[p] = [r] + [x for x in Rs if x != r]")
code = code.split("rng = random.Random(554)")[0]
exec(code, ctl.__dict__)
rng2 = random.Random(1); extra = 0; tot = 0
for n in range(2, 6):
    for t in ctl.shapes(n):
        pP, pR, nodes = ctl.build(t, rng2); tot += 1
        if ctl.blocks(pP, pR, n) != nodes: extra += 1
print(f"control (cycle removed): {extra} of {tot} shapes with n=2..5 now have extra blocks")
