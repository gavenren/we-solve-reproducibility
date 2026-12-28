/* Lev's restricted Scherk conjecture: if A ∩ (-B) = {0} in a finite abelian group G, then
   |A +' B| >= |A| + |B| - 3, where A +' B = {a+b : a in A, b in B, a != b}.
   By the source's reduction (A ∪ B, A ∩ B) it suffices to check nested pairs B ⊆ A, 0 ∈ B.
   Exhaustive search over all such pairs in G = Z_m1 x ... x Z_mk, with incremental sumset counts.
   Usage: ./lev m1 [m2 ...]   Prints number of pairs checked, violations, and the minimum slack. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, k, mods[8], add[64][64], neg[64], st[64]; /* st: 0 out, 1 A only, 2 A and B */
static int cnt[64], nonzero, sizeA, sizeB; static long long pairs, viol; static int minslack = 1000;
static void elem(int e, int *c) { for (int i = k - 1; i >= 0; i--) { c[i] = e % mods[i]; e /= mods[i]; } }
static int idx(int *c) { int e = 0; for (int i = 0; i < k; i++) e = e * mods[i] + c[i]; return e; }
static void inc(int s, int d) { if (d > 0) { if (cnt[s]++ == 0) nonzero++; } else { if (--cnt[s] == 0) nonzero--; } }
/* toggle membership of x with status t (1 = A only, 2 = A and B); sign d = +1 add, -1 remove */
static void apply(int x, int t, int d) {
  /* new pairs: x in A with every b in B (b != x); and if x in B, every a in A (a != x) with x */
  for (int y = 0; y < n; y++) {
    if (y == x || st[y] == 0) continue;
    if (st[y] == 2) inc(add[x][y], d);        /* a = x, b = y */
    if (t == 2) inc(add[y][x], d);            /* a = y, b = x */
  }
}
static void rec(int x) {
  if (x == n) {
    pairs++; int slack = nonzero - (sizeA + sizeB - 3);
    if (slack < minslack) minslack = slack;
    if (slack < 0) { viol++; if (viol <= 5) { printf("VIOLATION A="); for (int y = 0; y < n; y++) if (st[y]) printf("%d ", y); printf(" B="); for (int y = 0; y < n; y++) if (st[y] == 2) printf("%d ", y); printf("\n"); } }
    return;
  }
  st[x] = 0; rec(x + 1);
  /* x in A: forbidden if -x in B (unless x = 0); x in B: forbidden if -x in A. Elements processed in order, so
     also check later: when adding y, test both directions against already-placed elements. */
  for (int t = 1; t <= 2; t++) {
    int nx = neg[x], ok = 1;
    if (nx < x || nx == x) {  /* -x already decided (or x is an involution) */
      int s = (nx == x) ? t : st[nx];
      if (t >= 1 && s == 2) ok = 0;   /* x in A, -x in B */
      if (t == 2 && s >= 1) ok = 0;   /* x in B, -x in A */
    }
    if (!ok) continue;
    st[x] = t; sizeA++; if (t == 2) sizeB++; apply(x, t, +1);
    rec(x + 1);
    apply(x, t, -1); sizeA--; if (t == 2) sizeB--; st[x] = 0;
  }
}
int main(int argc, char **argv) {
  k = argc - 1; n = 1; for (int i = 0; i < k; i++) { mods[i] = atoi(argv[i + 1]); n *= mods[i]; }
  for (int a = 0; a < n; a++) { int ca[8], cb[8], cc[8]; elem(a, ca); for (int i = 0; i < k; i++) cc[i] = (mods[i] - ca[i]) % mods[i]; neg[a] = idx(cc);
    for (int b = 0; b < n; b++) { elem(b, cb); for (int i = 0; i < k; i++) cc[i] = (ca[i] + cb[i]) % mods[i]; add[a][b] = idx(cc); } }
  /* 0 (index 0) is in both A and B */
  st[0] = 2; sizeA = sizeB = 1; nonzero = 0; memset(cnt, 0, sizeof cnt);
  rec(1);
  printf("G = Z"); for (int i = 0; i < k; i++) printf("%s%d", i ? " x Z" : "", mods[i]);
  printf(": nested pairs %lld, violations %lld, min slack %d\n", pairs, viol, minslack);
  return 0;
}
