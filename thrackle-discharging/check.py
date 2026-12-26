"""Exhaustive check of the face-charge bound (Lemma 4.8) in Filkovic,
arXiv:2612.39642v1, from the constraints stated in its Proposition 4.6 and
Lemma 4.7 only. For each even face length d, enumerate all integer label
configurations (k6,k8,k10 distinct short faces; h,o,t sides opposite them)
and compute the maximum charge L = h + o/2 + t/5 sent. Claim: L <= d - 12.
Also recompute the sharpness grid counts of Proposition 4.10."""
from fractions import Fraction as Fr

def cap(d, s):
    # max number of sides of a d-face opposite a single s-face (Prop 4.6)
    if d + s < 24:          # faces across an edge have lengths summing to >= 24
        return 0
    table = {(14, 10): 5, (16, 8): 4, (16, 10): 6, (18, 6): 3}
    return min(s, table.get((d, s), s), d)

worst = {}
for d in range(14, 81, 2):
    best = (Fr(-1), None)
    c6, c8, c10 = cap(d, 6), cap(d, 8), cap(d, 10)
    for k6 in range(0, d // 1 + 1 if c6 else 1):
        for k8 in range(0, d + 1 if c8 else 1):
            for k10 in range(0, d + 1 if c10 else 1):
                K = k6 + k8 + k10
                if K == 0:
                    continue
                B = 6 * k6 + 4 * k8 + 2 * k10
                if K >= 2 and K + B > d:      # each label >=1 side, Lemma 4.7
                    continue
                if K == 1 and K > d:
                    continue
                for h in range(k6, k6 * c6 + 1):
                    for o in range(k8, k8 * c8 + 1):
                        rem = d - h - o - (B if K >= 2 else 0)
                        if rem < 0:
                            break
                        tmax = min(k10 * c10, d - h - o if K == 1 else rem)
                        if tmax < k10:
                            continue
                        L = h + Fr(o, 2) + Fr(tmax, 5)
                        if L > best[0]:
                            best = (L, (k6, k8, k10, h, o, tmax))
    worst[d] = best
    flag = "OK" if best[0] <= d - 12 else "VIOLATION"
    print(f"d={d:2d} max L={str(best[0]):>6} (config k6,k8,k10,h,o,t={best[1]})  d-12={d-12}  {flag}")
assert all(v[0] <= d - 12 for d, v in worst.items())

# Proposition 4.10: once-subdivided k x k hexagonal rhombus
for k in range(2, 9):
    V0 = 2 * k * k + 4 * k
    E0 = 3 * k * k + 4 * k - 1
    n, m, f = V0 + E0, 2 * E0, k * k + 1
    assert (n, m) == (5 * k * k + 8 * k - 1, 6 * k * k + 8 * k - 2)
    assert n - m + f == 2 and V0 - E0 + f == 2
    print(f"k={k}: n={n} m={m} f={f} m/n={m/n:.4f}")
print("all checks passed")
