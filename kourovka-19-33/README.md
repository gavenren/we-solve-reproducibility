# Kourovka 19.33 (Giannelli): computational check

Conjecture: if p divides chi(1) for chi in Irr(G) and the restriction of chi to a Sylow
p-subgroup P has a linear constituent, then it has at least p distinct linear constituents.

- `check.g`: `CheckGroup(G, name)` tests every prime p dividing |G| and every chi in Irr(G)
  with p | chi(1); it computes <chi|_P, lambda> for every linear lambda of P and counts the
  distinct constituents. Any count in 1..p-1 is reported as a counterexample.
- `run_small.g` / `run_small_out.txt`: all 208 nonsolvable groups of order <= 1000 in the
  SmallGroups library (the installed library stops at 1000). No counterexample.
- `run_lie.g` / `run_lie_out.txt`: 51 Lie-type, quasisimple and almost simple groups
  (PSL(2,q) for 25 values of q up to 64, PSL(3,q) q<=5, PSU(3,q) q<=5, PSL(4,2), PSL(4,3),
  PSp(4,3), PSU(4,2), Sp(6,2), PSU(4,3), Sz(8), SL(2,5), SL(2,7), SL(2,9), SL(3,4), S5,
  Aut(PSL(3,4)), PGL(2,9), PGammaL(2,8), PGammaL(2,9), PGL(2,25), PGammaL(2,27), PGL(3,4)). No counterexample.
  (Sz(32) was tried but its character table did not finish in about 25 minutes.)
- `control.g` / `control_out.txt`: negative control. Without the hypothesis p | chi(1) the
  trivial character of PSL(2,7) has 1 < p linear constituents, so the test can fail.

Run with GAP 4.12 (Debian package, CTblLib and SmallGrp): `gap -q run_small.g` etc.
