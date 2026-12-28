src = open('prove_k606_n3.py').read().split("# ---- weight pass (a symbolic) ----")[0]
src = src.replace("WEIGHT = (5, 0, 2, 1, 0, 1)", "WEIGHT = (1, 1, 0, 0, 1, 0)")
src = src.replace("    assert wa(val) <= 2*WEIGHT[i], (nm, wa(val))", "    pass")
exec(src)
AVAL = av
D_, An_, Bn_, x_, y_, REL_ = symbolic_atoms(av)
for (i, val), nm in zip(REL_, ('S', 'Y', 'dl', 'c')): print(nm, wa(val), 2*WEIGHT[i])
ATOMS = (D_, An_, Bn_, x_, y_)
lw, rw, _, _, _ = build(Wt, lambda p: Wt(wa(p), 0), Wt(0, 0))
print("X-weight bound Wx =", max(lw.wn + rw.wd, rw.wn + lw.wd))
