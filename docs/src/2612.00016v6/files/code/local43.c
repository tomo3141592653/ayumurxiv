// W ≤ (4/3)D ⇔ 2D₂ ≤ 4D₀ + D₁（Prop 7.2 の払い方、B は窓の中の q−1 からの最初の下り）。
// 2回払う下り1本ごとに2単位を、高さの差 k 以内の下りへ配る（払われない下りは4、1回払う下りは1まで受ける）。
// 配れない語を数える（高さの区間ごとの Hall 条件）。比べるために、D₂ → D₀ の1対1（W ≤ D の局所版）も数える。
//   ./local43 n   → k = 0..KMAX の失敗の数と、最初の例
#include <stdio.h>
#include <stdlib.h>
#define KMAX 5
int main(int argc, char **argv) {
  int n = atoi(argv[1]);
  int u[64], P[64], cnt[64];
  char w[65];
  long f43[KMAX + 1] = {0}, f1[KMAX + 1] = {0}, words2 = 0;
  char ex43[KMAX + 1][65] = {{0}}, ex1[KMAX + 1][65] = {{0}};
  for (unsigned long long m = 0; m < (1ULL << n); m++) {
    for (int i = 0; i < n; i++) w[i] = (m >> (n - 1 - i)) & 1 ? '-' : '+';
    w[n] = 0;
    u[0] = 0; P[0] = 0;
    for (int i = 0; i < n; i++) { P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (w[i] == '+' ? 1 : -1); }
    for (int i = 0; i < n; i++) cnt[i] = 0;
    for (int t = 0; t < n; t++) {
      if (w[t] != '+') continue;
      int q = u[t], h = q - 1, smin = -1;
      for (int s = 0; s < t; s++) if (u[s] == h && P[t] - P[s] - (t - s) * h == -1) { smin = s; break; }
      if (smin < 0) continue;
      int a = -1;
      for (int d = t - 1; d >= 0; d--) if (w[d] == '-' && u[d] == q + 1) { a = d; break; }
      if (a >= 0) { cnt[a]++; continue; }
      for (int d = smin; d < t; d++) if (w[d] == '-' && u[d] == q - 1) { cnt[d]++; break; }
    }
    // 高さごとの数（高さは −n..n、+n でずらす）
    int D0[130] = {0}, D1[130] = {0}, D2[130] = {0}, any2 = 0;
    for (int i = 0; i < n; i++) if (w[i] == '-') {
      int hh = u[i] + n;
      if (cnt[i] == 0) D0[hh]++; else if (cnt[i] == 1) D1[hh]++; else { D2[hh]++; any2 = 1; }
    }
    if (!any2) continue;
    words2++;
    int lo = 0, hi = 2 * n;
    for (int k = 0; k <= KMAX; k++) {
      int bad43 = 0, bad1 = 0;
      for (int a = lo; a <= hi && !(bad43 && bad1); a++) {
        if (!D2[a]) continue;
        int need = 0;
        for (int b = a; b <= hi; b++) {
          need += D2[b];
          if (!D2[b]) continue;
          int c43 = 0, c1 = 0;
          for (int h = a - k; h <= b + k; h++) if (h >= 0 && h < 130) { c43 += 4 * D0[h] + D1[h]; c1 += D0[h]; }
          if (2 * need > c43) bad43 = 1;
          if (need > c1) bad1 = 1;
        }
      }
      if (bad43) { if (!f43[k]++) snprintf(ex43[k], 65, "%s", w); }
      if (bad1) { if (!f1[k]++) snprintf(ex1[k], 65, "%s", w); }
    }
  }
  printf("n=%d 2回払う下りのある語 %ld\n", n, words2);
  for (int k = 0; k <= KMAX; k++)
    printf("  k=%d  4/3の局所版の失敗 %ld %s | D₂→D₀ の失敗 %ld %s\n", k, f43[k], ex43[k], f1[k], ex1[k]);
  return 0;
}
