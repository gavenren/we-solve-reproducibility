# Kourovka 18.77: p-group G, largest irreducible degree p^e with p > e: is the intersection of the
# kernels of the irreducible characters of degree p^e trivial?
# Exhaustive over all p-groups of order p^n <= 1000 except 512 (i.e. 2^n for n<=8, 3^n n<=6, 5^n n<=4, 7^3, 11^2, ...).
ntest := 0; nbad := 0;
for p in Filtered([2..31], IsPrimeInt) do
  for n in [1..20] do
    if p^n > 1000 or p^n = 512 then break; fi;
    for i in [1..NrSmallGroups(p^n)] do
      G := SmallGroup(p^n, i);
      irr := Irr(G); m := Maximum(List(irr, x -> x[1])); e := Log(m, p);
      if p > e and not IsAbelian(G) then
        ntest := ntest + 1;
        K := Intersection(List(Filtered(irr, x -> x[1] = m), KernelOfCharacter));
        if Size(K) > 1 then nbad := nbad + 1; Print("COUNTEREXAMPLE ", [p^n, i], " e=", e, " |K|=", Size(K), "\n"); fi;
      fi;
    od;
    Print("p^n = ", p^n, " done; nonabelian tested ", ntest, "\n");
  od;
od;
Print("DONE nonabelian p-groups tested=", ntest, " counterexamples=", nbad, "\n");
QUIT;
