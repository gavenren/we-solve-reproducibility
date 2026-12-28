// Graham: for every graph G and bijective edge labelling, S = sum_v t(v) >= |E|, where t(v) is the longest increasing
// path (distinct vertices) starting at v. Reads graphs as lines "n m u1 v1 ... um vm"; tries all m! labellings
// (Heap's algorithm), reports min S - |E| per graph and overall. Also, for complete graphs, min over labellings of max_v t(v).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n, m, eu[32], ev[32], lab[32], adjE[16][16], best;
int dfs(int v, int last, int used) {
    int b = 0;
    for (int w = 0; w < n; w++) {
        int e = adjE[v][w];
        if (e >= 0 && !(used >> w & 1) && lab[e] > last) {
            int r = 1 + dfs(w, lab[e], used | 1 << w);
            if (r > b) b = r;
        }
    }
    return b;
}
int main() {
    long long graphs = 0, labellings = 0; int global_min = 1 << 30;
    while (scanf("%d %d", &n, &m) == 2) {
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) adjE[i][j] = -1;
        for (int i = 0; i < m; i++) { scanf("%d %d", &eu[i], &ev[i]); adjE[eu[i]][ev[i]] = adjE[ev[i]][eu[i]] = i; }
        for (int i = 0; i < m; i++) lab[i] = i;
        int c[32]; memset(c, 0, sizeof c);
        int gmin = 1 << 30, minmax = 1 << 30;
        // Heap's algorithm over lab[]
        int i = 0; int first = 1;
        while (1) {
            if (first) first = 0;
            else {
                while (i < m && c[i] >= i) { c[i] = 0; i++; }
                if (i >= m) break;
                if (i % 2 == 0) { int t = lab[0]; lab[0] = lab[i]; lab[i] = t; }
                else { int t = lab[c[i]]; lab[c[i]] = lab[i]; lab[i] = t; }
                c[i]++; i = 0;
            }
            int S = 0, mx = 0;
            for (int v = 0; v < n; v++) { int t = dfs(v, -1, 1 << v); S += t; if (t > mx) mx = t; }
            labellings++;
            if (S - m < gmin) gmin = S - m;
            if (mx < minmax) minmax = mx;
        }
        graphs++;
        if (gmin < global_min) global_min = gmin;
        if (gmin < 0) printf("VIOLATION n=%d m=%d slack=%d\n", n, m, gmin);
        if (m == n * (n - 1) / 2) printf("K_%d: min over labellings of max_v t(v) = %d; min S-|E| = %d\n", n, minmax, gmin);
    }
    printf("graphs %lld, labellings %lld, minimum of S - |E| over everything = %d\n", graphs, labellings, global_min);
    return 0;
}
