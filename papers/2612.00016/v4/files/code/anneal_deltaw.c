// 局所版の破れ幅を最大にする焼きなまし。
//   mode 43: max over 高さの区間 [a,b] of 2·D₂[a,b] − (4·D₀ + D₁)[a−k, b+k]
//   mode 1 : max over [a,b] of D₂[a,b] − D₀[a−k, b+k]
//   ./anneal43 mode k maxlen iters seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 4000
static int u[MAXN + 1], cnt[MAXN];
static long long P[MAXN + 1];
static int mode, K, w2 = 2, w0 = 4, w1 = 1;
static int score(const char *w, int n) {
  u[0] = 0; P[0] = 0;
  for (int i = 0; i < n; i++) { P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (w[i] == '+' ? 1 : -1); }
  for (int i = 0; i < n; i++) cnt[i] = 0;
  for (int t = 0; t < n; t++) {
    if (w[t] != '+') continue;
    int q = u[t], h = q - 1, smin = -1;
    for (int s = 0; s < t; s++) if (u[s] == h && P[t] - P[s] - (long long)(t - s) * h == -1) { smin = s; break; }
    if (smin < 0) continue;
    int a = -1;
    for (int d = t - 1; d >= 0; d--) if (w[d] == '-' && u[d] == q + 1) { a = d; break; }
    if (a >= 0) { cnt[a]++; continue; }
    for (int d = smin; d < t; d++) if (w[d] == '-' && u[d] == q - 1) { cnt[d]++; break; }
  }
  static int D0[2 * MAXN + 3], D1[2 * MAXN + 3], D2[2 * MAXN + 3];
  int H = 2 * n + 2;
  for (int i = 0; i <= H; i++) D0[i] = D1[i] = D2[i] = 0;
  for (int i = 0; i < n; i++) if (w[i] == '-') {
    int hh = u[i] + n + 1;
    if (cnt[i] == 0) D0[hh]++; else if (cnt[i] == 1) D1[hh]++; else D2[hh]++;
  }
  // 上から高さ h₀ までの和 Δ(w, h₀) = Σ_{h ≥ h₀} (2D₂ − 4D₀ − D₁) の最大（mode 2 は下から: Σ_{h ≤ h₀}）
  int best = -1000000, run = 0;
  if (mode == 2) { for (int h = 0; h <= H; h++) { run += w2 * D2[h] - w0 * D0[h] - w1 * D1[h]; if (run > best) best = run; } }
  else { for (int h = H; h >= 0; h--) { run += w2 * D2[h] - w0 * D0[h] - w1 * D1[h]; if (run > best) best = run; } }
  return best;
}
int main(int argc, char **argv) {
  mode = atoi(argv[1]); K = atoi(argv[2]);
  if (getenv("WEIGHTS")) sscanf(getenv("WEIGHTS"), "%d,%d,%d", &w2, &w0, &w1);
  int maxlen = atoi(argv[3]); long iters = atol(argv[4]); srand(atoi(argv[5]));
  const char *seeds[] = {"+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+----+-++-+-+++++-+-+---++++-+++",
                         "+++++++-+---++++-+++--++++-+++", "--++++-+++-+++--++++-+++", "++++-+--++++--++++-+++"};
  char w[MAXN + 1], c[MAXN + 1], best[MAXN + 1];
  int sd = rand() % 4; strcpy(w, seeds[sd]);
  if (getenv("SEED_WORD")) { strncpy(w, getenv("SEED_WORD"), MAXN); w[MAXN] = 0; } int n = strlen(w);
  int cur = score(w, n), bs = cur; strcpy(best, w);
  for (long it = 0; it < iters; it++) {
    double T = 2.0 * (1.0 - (double)it / iters) + 0.05;
    int m = n; memcpy(c, w, n + 1);
    int op = rand() % 4, p = rand() % (m ? m : 1);
    if (op == 0 && m) c[p] = c[p] == '+' ? '-' : '+';
    else if (op == 1 && m < maxlen) { memmove(c + p + 1, c + p, m - p + 1); c[p] = rand() % 2 ? '+' : '-'; m++; }
    else if (op == 2 && m > 4) { memmove(c + p, c + p + 1, m - p); m--; }
    else if (m < maxlen - 1) { memmove(c + p + 2, c + p, m - p + 1); c[p] = '+'; c[p + 1] = '-'; if (rand() % 2) { c[p] = '-'; c[p + 1] = '+'; } m += 2; }
    int s = score(c, m);
    if (s >= cur || exp((s - cur) / T) * RAND_MAX > rand()) { memcpy(w, c, m + 1); n = m; cur = s; }
    if (cur > bs) { bs = cur; strcpy(best, w); }
  }
  printf("mode=%d k=%d 最大の Δ %d 長さ %d %s\n", mode, K, bs, (int)strlen(best), best);
  return 0;
}
