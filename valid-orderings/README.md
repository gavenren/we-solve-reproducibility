# Valid orderings of subsets of finite groups (exhaustive check, |G| <= 24)

`tables.g` (GAP 4 with the SmallGroups library) writes the Cayley tables of all groups of order 2..MAXN
(run once with MAXN := 20 and once for orders 21..24; tables not committed, regenerate them).
`check.c` tests, for every group and every subset S of G \ {e}, whether some ordering has pairwise
distinct nonempty partial products s1, s1 s2, ..., s1...sm. Depth-first search with randomized restarts;
a "yes" is only reported when an explicit ordering is constructed, and a "no" only after an exhaustive search.

Result (`output.txt`): all 73 groups of order <= 24 (every subset, about 1.4e8 subsets in total):
0 subsets without a valid ordering, 0 undecided.

    gap -q tables.g && gcc -O2 -o check check.c && ./check < tables.txt
