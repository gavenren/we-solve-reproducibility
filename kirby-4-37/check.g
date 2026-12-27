# Independent re-check of Lemma 3.4 in Hughes-Kim-Miller-Nahm, arXiv:2605.12921.
# Knot group of T(3,4): <a1,a2 | a1^3 a2^4>; mu = a1^-1 a2^-1, lambda = (a2 a1)^12 a1^-3 = mu^-12 a1^-3.
F := FreeGroup("a1","a2");; a1 := F.1;; a2 := F.2;;
# abelianization Z: a1 -> 4, a2 -> -3 (solves 3x+4y=0); exponent-sum images:
ev := w -> 4*ExponentSumWord(w, a1) - 3*ExponentSumWord(w, a2);;
Print("image of relator a1^3 a2^4: ", ev(a1^3*a2^4), "; image of mu: ", ev(a1^-1*a2^-1), "; image of lambda: ", ev((a2*a1)^12*a1^-3), "\n");
# a1^3 = a2^-4 in the knot group, so a1^3 commutes with a1 and a2 (central); lambda = mu^-12 * a1^-3 commutes with mu.
G := F / [a1^3*a2^4, (a1^-1*a2^-1)^2, ((a2*a1)^12*a1^-3)^2];;
g1 := G.1;; g2 := G.2;;
m := g1^-1*g2^-1;; l := (g2*g1)^12*g1^-3;;
Print("|G| = ", Size(G), "; orders mu, lambda, mu*lambda: ", Order(m), " ", Order(l), " ", Order(m*l), "; commute: ", m*l = l*m, "\n");
Print("mu, lambda, mu*lambda pairwise distinct and nontrivial: ", Size(Set([m, l, m*l, One(G)])) = 4, "\n");
Print("StructureDescription(G) = ", StructureDescription(G), "\n");
QUIT;
