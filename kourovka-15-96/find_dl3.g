for n in [7,8] do
  G := OneSmallGroup(2^n, Exponent, 4, DerivedLength, 3);
  Print("order 2^", n, ": ", G, "\n");
  if G <> fail then Print("id ", IdGroup(G), "\n"); break; fi;
od;
QUIT;
