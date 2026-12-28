# Unit-distance graph on F_p^2, Q(z) = z1^2 + z2^2. Exact checks of the record's formulas for odd primes p <= 43:
#  degree = p - chi(-1); common unit neighbours of u != v with t = Q(u-v): 0 if t = 0, else 1 + chi(t(4-t));
#  full lines a + F_p v: U = 2p if Q(v) is a nonzero square, else 0.
def chi(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1
bad = 0
for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
    unit = [(x, y) for x in range(p) for y in range(p) if (x * x + y * y) % p == 1]
    deg_ok = len(unit) == p - chi(-1, p)
    U = set(unit); cn_ok = True
    for d1 in range(p):
        for d2 in range(p):
            if (d1, d2) == (0, 0): continue
            t = (d1 * d1 + d2 * d2) % p
            c = sum(1 for (a, b) in unit if ((a - d1) % p, (b - d2) % p) in U)   # w-u in U and w-v in U, v-u = d
            want = 0 if t == 0 else 1 + chi(t * (4 - t), p)
            if c != want: cn_ok = False
    line_ok = True
    for v in [(1, 0), (1, 1), (1, 2), (2, 3), (0, 1), (1, p - 1), (3, 5 % p)]:
        if v == (0, 0) or (v[0] % p, v[1] % p) == (0, 0): continue
        S = [((s * v[0]) % p, (s * v[1]) % p) for s in range(p)]
        Uc = sum(1 for a in S for b in S if (((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) % p) == 1)
        q = (v[0] ** 2 + v[1] ** 2) % p
        want = 2 * p if chi(q, p) == 1 else 0
        if Uc != want: line_ok = False
    print(f"p={p:2d} (p mod 4 = {p % 4}): degree ok {deg_ok}, common-neighbour formula ok {cn_ok}, line formula ok {line_ok}")
    bad += (not deg_ok) + (not cn_ok) + (not line_ok)
print("failures:", bad)
# negative control: the wrong formula 1 + chi(t(4+t)) must fail somewhere
wrong = 0
for p in [5, 7, 11, 13]:
    unit = set((x, y) for x in range(p) for y in range(p) if (x * x + y * y) % p == 1)
    for d1 in range(p):
        for d2 in range(p):
            t = (d1 * d1 + d2 * d2) % p
            if t == 0: continue
            c = sum(1 for (a, b) in unit if ((a - d1) % p, (b - d2) % p) in unit)
            wrong += c != 1 + chi(t * (4 + t), p)
print("negative control (wrong formula) mismatches:", wrong)
