// Exact max of U(S) (ordered unit pairs) over S in F_p^2 with |S| = p, for p = 3, 5, 7.
// By translation invariance we may assume 0 in S; enumerate the remaining p-1 points (combinations of p^2-1).
#include <stdio.h>
#include <stdlib.h>
int p, n, A[64][64], best, cnt_best, idx[16];
long long visited;
void rec(int start, int k, int cur) {
    if (k == p) { visited++; if (cur > best) { best = cur; cnt_best = 0; } if (cur == best) { if (cnt_best == 0 && getenv("SHOW")) { printf("example:"); for (int j = 0; j < p; j++) printf(" (%d,%d)", idx[j] / p, idx[j] % p); printf("\n"); } cnt_best++; } return; }
    for (int i = start; i < n; i++) {
        int add = 0;
        for (int j = 0; j < k; j++) add += A[i][idx[j]];
        idx[k] = i; rec(i + 1, k + 1, cur + add); }
}
int main(int argc, char **argv) {
    p = atoi(argv[1]); n = p * p;
    for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) {
        int dx = ((a / p - b / p) % p + p) % p, dy = ((a % p - b % p) % p + p) % p;
        A[a][b] = ((dx * dx + dy * dy) % p) == 1; }
    idx[0] = 0; best = -1;
    rec(1, 1, 0);
    printf("p=%d: subsets containing 0 visited %lld; max unordered unit pairs %d (ordered U = %d); attained by %d of them\n", p, visited, best, 2 * best, cnt_best);
    return 0;
}
