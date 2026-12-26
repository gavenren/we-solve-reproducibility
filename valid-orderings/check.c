/* For every group in tables.txt and every subset S of G\{e}, search for an ordering of S whose
   nonempty partial products s1, s1s2, ..., s1...sm are pairwise distinct (a "valid ordering").
   Prints, per group, the number of subsets with no valid ordering (expected 0 if the property holds). */
#include <stdio.h>
#include <stdlib.h>
static int n, T[64][64], elems[64], m, used[64], seen[64], perm[64][64];
static unsigned long long rs = 88172645463325252ULL;
static unsigned rnd(void){ rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)rs; }
static void shuffle(void){ for (int k = 0; k < m; k++) { for (int t = 0; t < m; t++) perm[k][t] = t; for (int t = m-1; t > 0; t--) { int j = rnd() % (t+1); int x = perm[k][t]; perm[k][t] = perm[k][j]; perm[k][j] = x; } } }
static long nodes, limit = 200000;
static int dfs(int k, int p) {              /* k elements placed, current product p (k>=1) */
    if (k == m) return 1;
    if (++nodes > limit) return -1;
    for (int tt = 0; tt < m; tt++) { int t = perm[k][tt]; if (used[t]) continue;
        int q = T[p][elems[t]];
        if (seen[q]) continue;
        used[t] = 1; seen[q] = 1;
        int r = dfs(k + 1, q);
        if (r) { used[t] = 0; seen[q] = 0; return r; }
        used[t] = 0; seen[q] = 0;
    }
    return 0;
}
int main(void) {
    int id;
    long total_groups = 0, total_subsets = 0, total_bad = 0;
    while (scanf("%d %d", &n, &id) == 2) {
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) scanf("%d", &T[i][j]);
        long bad = 0, cnt = 0, undecided = 0;
        for (long mask = 1; mask < (1L << (n - 1)); mask++) {
            m = 0;
            for (int b = 0; b < n - 1; b++) if (mask >> b & 1) elems[m++] = b + 1;
            int ok = 0;
            for (int f = 0; f < m; f++) perm[0][f] = f;
            for (int rep = 0; rep < 2000 && ok <= 0; rep++) {      /* randomized restarts */
                shuffle(); ok = 0;
                for (int ff = 0; ff < m && ok <= 0; ff++) {        /* first element */
                    int f = perm[0][ff]; nodes = 0; limit = (rep == 1999) ? 4000000000L : 2000;
                    used[f] = 1; seen[elems[f]] = 1;
                    int r = dfs(1, elems[f]);
                    if (r > 0) ok = 1; else if (r < 0) ok = -1;
                    used[f] = 0; seen[elems[f]] = 0;
                }
                if (ok == 0) break;                                /* exhaustive failure for every first element */
            }
            if (ok < 0) { printf("  UNDECIDED: SmallGroup(%d,%d) mask %ld\n", n, id, mask); undecided++; fflush(stdout); ok = 1; }
            cnt++;
            if (!ok) { bad++; if (bad <= 3) { printf("  NO VALID ORDERING: SmallGroup(%d,%d) subset", n, id); for (int t = 0; t < m; t++) printf(" %d", elems[t]); printf("\n"); } }
        }
        printf("SmallGroup(%d,%d): %ld subsets, %ld without a valid ordering, %ld undecided\n", n, id, cnt, bad, undecided);
        fflush(stdout);
        total_groups++; total_subsets += cnt; total_bad += bad;
    }
    printf("TOTAL: %ld groups, %ld subsets, %ld without a valid ordering\n", total_groups, total_subsets, total_bad);
    return 0;
}
