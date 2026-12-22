// 局所版の破れ幅を最大にする焼きなまし。
//   mode 43: max over 高さの区間 [a,b] of 2·D₂[a,b] − (4·D₀ + D₁)[a−k, b+k]
//   mode 1 : max over [a,b] of D₂[a,b] − D₀[a−k, b+k]
//   ./anneal43 mode k maxlen iters seed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 1000
static int u[MAXN + 1], cnt[MAXN];
static int D0[2 * MAXN + 3], D1[2 * MAXN + 3], D2[2 * MAXN + 3], gH;
static int lastdef(int K);
static long long P[MAXN + 1];
static int mode, K;
static int defk(const char *w, int n);
static int score(const char *w, int n) {
  if (mode == 101 || mode == 143) {
    int sv = mode; mode = (sv == 101) ? 1 : 43; int r = 0;
    defk(w, n);
    for (r = 0; r < 60; r++) { K = r; if (lastdef(r) <= 0) break; }
    int extra = 0; if (r > 0) { K = r - 1; extra = lastdef(r - 1); }
    mode = sv; return r * 100 + extra;
  }
  return defk(w, n);
}
static int defk(const char *w, int n) {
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
  int H = 2 * n + 2;
  for (int i = 0; i <= H; i++) D0[i] = D1[i] = D2[i] = 0;
  for (int i = 0; i < n; i++) if (w[i] == '-') {
    int hh = u[i] + n + 1;
    if (cnt[i] == 0) D0[hh]++; else if (cnt[i] == 1) D1[hh]++; else D2[hh]++;
  }
  gH = H;
  return lastdef(K);
}
static int lastdef(int K) {
  int H = gH;
  int best = -1000000;
  for (int a = 0; a <= H; a++) {
    if (!D2[a]) continue;
    int need = 0;
    for (int b = a; b <= H; b++) {
      need += D2[b];
      if (!D2[b]) continue;
      int cap = 0;
      for (int h = a - K; h <= b + K; h++) if (h >= 0 && h <= H) cap += mode == 43 ? 4 * D0[h] + D1[h] : D0[h];
      int v = (mode == 43 ? 2 * need : need) - cap;
      if (v > best) best = v;
    }
  }
  return best;
}
int main(int argc, char **argv) {
  mode = atoi(argv[1]); K = atoi(argv[2]);
  int maxlen = atoi(argv[3]); long iters = atol(argv[4]); srand(atoi(argv[5]));
  const char *seeds[] = {"+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+----+-++-+-+++++-+-+---++++-+++",
                         "+++++++-+---++++-+++--++++-+++", "--++++-+++-+++--++++-+++", "++++-+--++++--++++-+++"};
  char w[MAXN + 1], c[MAXN + 1], best[MAXN + 1];
  int sd = rand() % 4; strcpy(w, seeds[sd]);
  if (getenv("SEED_WORD")) strncpy(w, getenv("SEED_WORD"), MAXN), w[MAXN] = 0; int n = strlen(w);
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
  printf("mode=%d k=%d 最大の破れ幅 %d 長さ %d %s\n", mode, K, bs, (int)strlen(best), best);
  return 0;
}
