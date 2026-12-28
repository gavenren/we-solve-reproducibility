# Kourovka 15.3: can a finite solvable group have two faithful irreducible characters chi, psi of
# degree > 1 whose product chi*psi is irreducible? Exhaustive over solvable groups of order <= 1000
# except 512 and 768. A group with a faithful irreducible character has cyclic centre (filter).
ntest := 0; nfound := 0;
for n in Difference([1..1000], [512, 768]) do
  for i in [1..NrSmallGroups(n)] do
    G := SmallGroup(n, i);
    if not IsAbelian(G) and IsSolvableGroup(G) and IsCyclic(Centre(G)) then
      F := Filtered(Irr(G), x -> x[1] > 1 and Size(KernelOfCharacter(x)) = 1);
      if Length(F) > 0 then
        ntest := ntest + 1;
        for a in [1..Length(F)] do for b in [a..Length(F)] do
          if F[a][1] * F[b][1] < n and ScalarProduct(F[a]*F[b], F[a]*F[b]) = 1 then
            nfound := nfound + 1; Print("EXAMPLE ", [n, i], " degrees ", F[a][1], " ", F[b][1], "\n");
          fi;
        od; od;
      fi;
    fi;
  od;
  if n mod 100 = 0 then Print("order ", n, " done; groups with a faithful nonlinear irreducible: ", ntest, "\n"); fi;
od;
Print("DONE groups tested=", ntest, " examples=", nfound, "\n");
QUIT;
