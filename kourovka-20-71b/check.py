"""Kourovka 20.71(b): check of the Bhattacharjee-Bhattacharya example (Zenodo 23541144), written from the
abstract's description only. Suzuki 2-group on F8 x F8 with (a,b)(c,d) = (a+c, b+d+a c^2), connection set
{(a,0),(a,a^3): a != 0}; delete the identity vertex. Count card isomorphism types and Aut-orbits.
Uses networkx (isomorphism, WL hashes as a filter) and nauty's dreadnaut (orbits)."""
import itertools, subprocess, networkx as nx
def mul(a, b):                     # GF(8) = GF(2)[x]/(x^3+x+1)
    r = 0
    for i in range(3):
        if (b >> i) & 1: r ^= a << i
    for i in (4, 3):
        if (r >> i) & 1: r ^= 0b1011 << (i - 3)
    return r
assert all(mul(a, 1) == a for a in range(8)) and len({mul(2, a) for a in range(1, 8)}) == 7
sq = lambda a: mul(a, a); cube = lambda a: mul(a, sq(a))
els = [(a, b) for a in range(8) for b in range(8)]
op = lambda x, y: (x[0] ^ y[0], x[1] ^ y[1] ^ mul(x[0], sq(y[0])))
# group axioms
assert all(op(op(x, y), z) == op(x, op(y, z)) for x in els for y in els for z in els)
inv = {x: next(y for y in els if op(x, y) == (0, 0)) for x in els}
S = {(a, 0) for a in range(1, 8)} | {(a, cube(a)) for a in range(1, 8)}
assert len(S) == 14 and all(inv[s] in S for s in S)
print("group non-abelian:", any(op(x, y) != op(y, x) for x in els for y in els),
      "; exponent 4:", all(op(op(x, x), op(x, x)) == (0, 0) for x in els))
C = nx.Graph(); C.add_nodes_from(els)
C.add_edges_from((x, op(x, s)) for x in els for s in S)
G = C.copy(); G.remove_node((0, 0))
print("vertices", G.number_of_nodes(), "edges", G.number_of_edges(), "connected", nx.is_connected(G),
      "degrees", sorted(set(d for _, d in G.degree())))
# card types
cards = {v: G.subgraph([u for u in G if u != v]).copy() for v in G}
classes = []
for v, H in cards.items():
    h = nx.weisfeiler_lehman_graph_hash(H, iterations=5)
    for cl in classes:
        if cl[0] == h and nx.is_isomorphic(cl[1], H):
            cl[2].append(v); break
    else:
        classes.append([h, H, [v]])
print("card isomorphism types:", len(classes), "sizes", sorted(len(c[2]) for c in classes))
# orbits via dreadnaut
idx = {v: i for i, v in enumerate(G)}
lines = ["n=%d g" % len(idx)]
for v in G:
    lines.append(" ".join(str(idx[u]) for u in G[v] if idx[u] > idx[v]) + ";")
inp = "\n".join(lines) + "\nx o q\n"
out = subprocess.run(["dreadnaut"], input=inp, capture_output=True, text=True).stdout
orb_text = out[out.rfind("grpsize"):]
print("dreadnaut:", " ".join(orb_text.split()[:4]))
orbits = [o for o in out.split("\n")[-6:] if o.strip()]
print("orbit line(s):", " | ".join(orbits))
