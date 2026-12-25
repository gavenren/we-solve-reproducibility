"""Brute-force check of the stack-capping theorem in ECON-C79-657-A1/A2 (Battle Sheep, normal play).

Theorem claimed: replacing every stack size s by min(s, 2^e) (e = number of empty cells)
preserves the winner. Random small hexagonal boards, random owners and sizes up to 60;
exact minimax with memoization. Also a control: the smaller cap min(s, 2^(e-1)) (and the
cap e+1) should sometimes change the winner, showing the check is sensitive.
"""
import random
from functools import lru_cache
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1)]

def solver(board):
    board = frozenset(board)
    @lru_cache(None)
    def win(stacks, player):
        occ = {c for c, _, _ in stacks}
        for idx, (c, own, s) in enumerate(stacks):
            if own != player or s < 2: continue
            for d in DIRS:
                x = (c[0]+d[0], c[1]+d[1])
                if x not in board or x in occ: continue
                while (x[0]+d[0], x[1]+d[1]) in board and (x[0]+d[0], x[1]+d[1]) not in occ:
                    x = (x[0]+d[0], x[1]+d[1])
                for q in range(1, s):
                    new = list(stacks); new[idx] = (c, own, s-q); new.append((x, own, q))
                    if not win(tuple(sorted(new)), 1-player): return True
        return False
    return win

def random_board(rng, size):
    cells = {(0, 0)}
    while len(cells) < size:
        c = rng.choice(sorted(cells)); d = rng.choice(DIRS); cells.add((c[0]+d[0], c[1]+d[1]))
    return sorted(cells)

rng = random.Random(657)
agree = 0; tests = 0; ctl_half = 0; ctl_lin = 0
for trial in range(1500):
    size = rng.randint(4, 8)
    board = random_board(rng, size)
    k = rng.randint(2, min(4, size-1))
    cells = rng.sample(board, k)
    stacks = tuple(sorted((c, rng.randint(0, 1), rng.randint(1, 60)) for c in cells))
    e = size - k
    win = solver(board)
    w = win(stacks, 0)
    cap = lambda T: tuple(sorted((c, o, min(s, T)) for c, o, s in stacks))
    wc = win(cap(2**e), 0)
    tests += 1; agree += (w == wc)
    if e >= 1 and win(cap(max(1, 2**(e-1))), 0) != w: ctl_half += 1
    if win(cap(e+1), 0) != w: ctl_lin += 1
print(f"capping at 2^e preserved the winner in {agree}/{tests} random positions")
print(f"control: cap 2^(e-1) changed the winner in {ctl_half} positions; cap e+1 changed it in {ctl_lin}")
