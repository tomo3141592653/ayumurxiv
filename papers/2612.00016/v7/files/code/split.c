// D₁ を A で払われる D₁A と B で払われる D₁B に分け、候補の不等式の破れの最大を数える。
//   c1: D₂ − D₀ − D₁B    c2: D₂ − D₀ − D₁A    c3: 2D₂ − 2D₀ − D₁   c4: 2D₂ − 4D₀ − D₁（= 3W − 4D）
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
  int n = atoi(argv[1]);
  int u[64], P[64], cA[64], cB[64];
  char w[65], ex[4][65];
  int best[4] = {-999, -999, -999, -999};
  for (unsigned long long m = 0; m < (1ULL << n); m++) {
    for (int i = 0; i < n; i++) w[i] = (m >> (n - 1 - i)) & 1 ? '-' : '+';
    w[n] = 0; u[0] = 0; P[0] = 0;
    for (int i = 0; i < n; i++) { P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (w[i] == '+' ? 1 : -1); cA[i] = cB[i] = 0; }
    for (int t = 0; t < n; t++) {
      if (w[t] != '+') continue;
      int q = u[t], h = q - 1, smin = -1;
      for (int s = 0; s < t; s++) if (u[s] == h && P[t] - P[s] - (t - s) * h == -1) { smin = s; break; }
      if (smin < 0) continue;
      int a = -1;
      for (int d = t - 1; d >= 0; d--) if (w[d] == '-' && u[d] == q + 1) { a = d; break; }
      if (a >= 0) { cA[a]++; continue; }
      for (int d = smin; d < t; d++) if (w[d] == '-' && u[d] == q - 1) { cB[d]++; break; }
    }
    int D0 = 0, D1A = 0, D1B = 0, D2 = 0;
    for (int i = 0; i < n; i++) if (w[i] == '-') {
      int c = cA[i] + cB[i];
      if (c == 0) D0++; else if (c == 2) D2++; else if (cA[i]) D1A++; else D1B++;
    }
    int v[4] = {D2 - D0 - D1B, D2 - D0 - D1A, 2 * D2 - 2 * D0 - D1A - D1B, 2 * D2 - 4 * D0 - D1A - D1B};
    for (int j = 0; j < 4; j++) if (v[j] > best[j]) { best[j] = v[j]; snprintf(ex[j], 65, "%s", w); }
  }
  const char *name[4] = {"D₂−D₀−D₁B", "D₂−D₀−D₁A", "2D₂−2D₀−D₁", "2D₂−4D₀−D₁"};
  printf("n=%d\n", n);
  for (int j = 0; j < 4; j++) printf("  %s の最大 %d  %s\n", name[j], best[j], ex[j]);
  return 0;
}
