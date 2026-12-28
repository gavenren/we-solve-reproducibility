# Identify the unique l=5 graph: compare with the icosahedron (canonical labelling via nauty-labelg) and list invariants.
import subprocess, itertools
exec(open('search.py').read().split('l = int')[0])
N, adj = decode('KCpdQiqZeqEk')
print("degrees:", sorted(len(a) for a in adj), "edges:", sum(map(len, adj)) // 2)
# icosahedron: vertices 0 (top), 1-5 upper ring, 6-10 lower ring, 11 bottom
E = [(0, i) for i in range(1, 6)] + [(11, i) for i in range(6, 11)]
E += [(1 + i, 1 + (i + 1) % 5) for i in range(5)] + [(6 + i, 6 + (i + 1) % 5) for i in range(5)]
E += [(1 + i, 6 + i) for i in range(5)] + [(1 + i, 6 + (i + 1) % 5) for i in range(5)]
def g6(n, E):
    bits = []
    S = {frozenset(e) for e in E}
    for j in range(1, n):
        for i in range(j): bits.append(1 if frozenset((i, j)) in S else 0)
    bits += [0] * (-len(bits) % 6)
    return chr(n + 63) + ''.join(chr(63 + int(''.join(map(str, bits[k:k + 6])), 2)) for k in range(0, len(bits), 6))
ico = g6(12, E)
canon = subprocess.run(['nauty-labelg', '-q'], input='KCpdQiqZeqEk\n' + ico + '\n', capture_output=True, text=True).stdout.split()
print("canonical forms equal (graph is the icosahedron):", canon[0] == canon[1])
_, iadj = decode(ico)
print("icosahedron passes l=5:", ok(12, iadj, 5), "| passes l=6:", ok(12, iadj, 6))
