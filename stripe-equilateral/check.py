# Stripe colouring chi(x) = floor(<x,u>/h) mod 2, h = 1. A congruent copy of a triangle with vertex projections
# q1,q2,q3 (onto u) can be translated to be monochromatic iff the residues mod 2h fit in an arc of length < h,
# i.e. the largest cyclic gap exceeds h (record's criterion). Equilateral side s at rotation phi: projections are
# 0, s cos(phi), s cos(phi - 60deg). We scan s and phi and report side lengths with NO monochromatic copy.
import numpy as np
h = 1.0
def fits(q):
    r = np.sort(np.mod(q, 2 * h), axis=0)
    gaps = np.stack([r[1] - r[0], r[2] - r[1], r[0] + 2 * h - r[2]])
    return gaps.max(axis=0) > h + 1e-12
phi = np.linspace(0, np.pi, 6001)   # includes phi = 0 exactly; equilateral has 3-fold symmetry, pi covers both orientations
bad = []
S = np.concatenate([np.linspace(0.01, 30, 30000), [2 * (2 * k + 1) / np.sqrt(3) for k in range(0, 15)]])  # odd multiples: phi = 0 alone fails there
for s in S:
    q = np.stack([np.zeros_like(phi), s * np.cos(phi), s * np.cos(phi - np.pi / 3)])
    if not fits(q).any(): bad.append(s)
print("side lengths in the scan with no monochromatic equilateral copy:", [round(b, 6) for b in bad])
print("2h/sqrt3 =", 2 / np.sqrt(3))
# Control: a fixed rotation phi = 0 alone fails on a whole range, showing the scan's rotation search matters
q0 = lambda s: np.array([[0.0], [s], [s / 2]])
print("control (phi=0 only) fails at s = 2.0, 2.2:", [not fits(q0(s))[0] for s in (2.0, 2.2)])
