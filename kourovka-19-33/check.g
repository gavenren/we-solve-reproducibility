# Kourovka 19.33 (Giannelli): if p | chi(1) and chi|_P has a linear constituent,
# then chi|_P has at least p distinct linear constituents.
CheckGroup := function(G, name)
  local p, P, linP, chi, res, cnt, bad, minc, ntest;
  bad := [];
  for p in Set(Factors(Size(G))) do
    P := SylowSubgroup(G, p);
    linP := Filtered(Irr(P), l -> l[1] = 1);
    minc := infinity; ntest := 0;
    for chi in Irr(G) do
      if chi[1] mod p = 0 then
        res := RestrictedClassFunction(chi, P);
        cnt := Number(linP, l -> ScalarProduct(res, l) > 0);
        if cnt > 0 then
          ntest := ntest + 1;
          minc := Minimum(minc, cnt);
          if cnt < p then Add(bad, [p, chi[1], cnt]); fi;
        fi;
      fi;
    od;
    Print(name, " p=", p, " chars_tested=", ntest, " min_count=", minc, "\n");
  od;
  if bad <> [] then Print("COUNTEREXAMPLE ", name, " ", bad, "\n"); fi;
  return bad;
end;
