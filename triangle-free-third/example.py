"""List the 4-chromatic triangle-free graphs on 12 vertices with minimum degree 4 (= n/3)."""
import subprocess, networkx as nx
from check import chi
out = subprocess.run(['nauty-geng', '-tq', '-d4', '12'], capture_output=True, text=True).stdout.split()
for g6 in out:
    G = nx.from_graph6_bytes(g6.encode())
    if chi(G) == 4:
        degs = sorted(d for _, d in G.degree())
        print(g6, 'edges', G.number_of_edges(), 'degrees', degs, 'regular' if degs[0] == degs[-1] else '')
