# Semidegree thresholds for directed C_l, 3 | l (Grzesik-Volec 2102.12830 Thm 1.4): table of k and the threshold,
# and a brute-force check that the balanced blow-up of C_k (parts of size b) has no directed C_l when k does not
# divide l, and does contain one when k | l (small cases).
from fractions import Fraction as Fr
def kof(l):
    k = 3
    while l % k == 0: k += 1
    return k
print("l : k : threshold on delta0 (n/k + c)")
for l in range(6, 61, 3):
    k = kof(l); c = Fr(1, 4) if l % 12 == 3 else Fr(k - 1, 2 * k)
    print(f"{l} : {k} : n/{k} + {c}")
def has_cycle(n, out, L):
    # directed cycle of length exactly L (simple) by DFS from each start (smallest vertex = start)
    for s in range(n):
        stack = [(s, 1 << s, 0)]
        while stack:
            v, m, d = stack.pop()
            for w in out[v]:
                if w == s and d + 1 == L: return True
                if w > s and not m >> w & 1 and d + 1 < L: stack.append((w, m | 1 << w, d + 1))
    return False
bad = 0
for k in range(3, 7):
    b = 2 if k * 2 <= 12 else 1
    for b in (1, 2):
        n = k * b; out = [[((v // b + 1) % k) * b + j for j in range(b)] for v in range(n)]
        for L in range(3, n + 1):
            if has_cycle(n, out, L) != (L % k == 0): bad += 1
print("blow-ups of C_k (k=3..6, b=1,2): C_L present iff k | L, mismatches:", bad)
