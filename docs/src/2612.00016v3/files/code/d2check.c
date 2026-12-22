// 定理 D₂ ≤ D₀ + D₁（論文 Prop 7.2 の払い方、B は最も古い証人の窓の中の q−1 からの下りの最初か最後）を、
// 長さ n の全部の語で確かめる。破れた語を出し、最後に数と D₂ − (D₀+D₁) の最大を出す。
//   ./d2check n
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
  int n = atoi(argv[1]);
  int u[64], P[64], cnt[64];
  char w[65];
  long bad = 0, words2 = 0;
  int worst = -1000;
  for (unsigned long long m = 0; m < (1ULL << n); m++) {
    for (int i = 0; i < n; i++) w[i] = (m >> (n - 1 - i)) & 1 ? '-' : '+';
    u[0] = 0; P[0] = 0;
    for (int i = 0; i < n; i++) { P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (w[i] == '+' ? 1 : -1); }
    for (int bp = 0; bp < 2; bp++) {
      for (int i = 0; i < n; i++) cnt[i] = 0;
      for (int t = 0; t < n; t++) {
        if (w[t] != '+') continue;
        int q = u[t], h = q - 1, smin = -1;
        for (int s = 0; s < t; s++) if (u[s] == h && P[t] - P[s] - (t - s) * h == -1) { smin = s; break; }
        if (smin < 0) continue;
        int a = -1;
        for (int d = t - 1; d >= 0; d--) if (w[d] == '-' && u[d] == q + 1) { a = d; break; }
        if (a >= 0) { cnt[a]++; continue; }
        int b = -1;
        if (bp == 0) { for (int d = smin; d < t; d++) if (w[d] == '-' && u[d] == q - 1) { b = d; break; } }
        else { for (int d = t - 1; d >= smin; d--) if (w[d] == '-' && u[d] == q - 1) { b = d; break; } }
        if (b < 0) { printf("B の払い先なし %.*s\n", n, w); return 1; }
        cnt[b]++;
      }
      int D[3] = {0, 0, 0}, over = 0;
      for (int i = 0; i < n; i++) if (w[i] == '-') { if (cnt[i] > 2) over = 1; else D[cnt[i]]++; }
      if (over) { printf("3回以上払う %.*s\n", n, w); return 1; }
      if (D[2]) words2++;
      int v = D[2] - D[0] - D[1];
      if (v > worst) worst = v;
      if (v > 0) { bad++; if (bad <= 5) printf("破れ bp=%d %.*s D=%d,%d,%d\n", bp, n, w, D[0], D[1], D[2]); }
    }
  }
  printf("n=%d 破れ %ld、2回払う下りのある場合 %ld、D₂−(D₀+D₁) の最大 %d\n", n, bad, words2, worst);
  return 0;
}
