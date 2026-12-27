# Kourovka 20.83: check of Henriksson's counterexample (Zenodo 24906927)

`gap -q -o 8g check.g < /dev/null` (GAP 4.12, under a minute). Output in `out.txt`.

Rebuilds, from the definitions in the note, the 3-dimensional representation rho of PSL(2,7) over F_11,
an outer involutory automorphism delta, the 6x6 matrices l^, t1, t2, s, and the groups L^, L^xT1,
L^xT1xT2, M, K0. Confirms the orders, that K0 = PGL(2,7), that a Sylow 2-subgroup P of K0 (order 16) is
maximal, that H = P meet (L^xT1) = P meet L^ has order 8 and lies in an S4 of L^, that Z(L^xT1) = T1 with
fixed space V2, that rho o delta is not equivalent to rho, and that the normaliser of rho(L) in GL(3,11)
has order 1680. The step "a Sylow 2-subgroup of V x| L is not {2,3}-submaximal" is Revin-Zavarnitsine's
Lemma 6 (SEMI 17 (2020)); only its finite inputs are checked here.
