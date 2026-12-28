# Verify the order-12 witnesses found by minimal.py (indices are 0-based positions in AsSSortedList(SmallGroup(12,i))).
check := function(i, I1, I2, I3)
  local G, el, A1, A2, A3, prods, H;
  G := SmallGroup(12, i); el := AsSSortedList(G);
  A1 := el{I1 + 1}; A2 := el{I2 + 1}; A3 := el{I3 + 1};
  prods := Concatenation(List(A1, a -> Concatenation(List(A2, b -> List(A3, c -> a*b*c)))));
  H := Group(A2);
  Print("SmallGroup(12,", i, ") = ", StructureDescription(G), ": |A1|,|A2|,|A3| = ", [Size(A1), Size(A2), Size(A3)],
        "; products distinct and = G: ", Length(Set(prods)) = 12 and Set(prods) = el,
        "; <A2> = ", StructureDescription(H), " of order ", Size(H), "; orders of A2 elements: ", List(A2, Order), "\n");
end;
check(3, [0, 2], [0, 1], [0, 5, 11]);
check(4, [0, 5], [0, 1, 2], [0, 11]);
# explicit permutation form of the A4 witness
G := SmallGroup(12, 3); el := AsSSortedList(G); iso := IsomorphismPermGroup(G);
Print("A4 witness as permutations (via ", Image(iso), "): A1 = ", List(el{[1,3]}, x -> x^iso), ", A2 = ", List(el{[1,2]}, x -> x^iso), ", A3 = ", List(el{[1,6,12]}, x -> x^iso), "\n");

# natural A4 witness (GAP multiplies left to right: x*y applies x first)
A1 := [(), (1,2)(3,4)]; A2 := [(), (1,2,3)]; A3 := [(), (2,3,4), (2,4,3)];
prods := Concatenation(List(A1, a -> Concatenation(List(A2, b -> List(A3, c -> a*b*c)))));
Print("natural A4 witness: exact = ", Length(Set(prods)) = 12 and Set(prods) = AsSSortedList(AlternatingGroup(4)), ", |<A2>| = ", Size(Group(A2)), "\n");
QUIT;
