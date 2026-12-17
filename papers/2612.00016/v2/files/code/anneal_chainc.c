// Type I の鎖（隣り合う高さに続く Type I）を長くし、その和集合 [a−5, b−1] の容量を小さくする焼きなまし（100×長さ − 容量 を最大化）。Type I の窓は [P+A1, P+B1]、Type II は P+1 から 2 を先に取る。
//   ./anneal_fs A1 B1 0 0 maxlen iters seed （SEED_WORD）
// 元: 型ごとの送り先での 4/3 の配分（Type I: p+A1..p+B1、Type II: p+A2..p+B2 へ 2 単位、受け手は 払われない下り 4・1 回払う下り 1）
// の破れ幅（区間 [x,y] ごとの「送り先が収まる送り手の需要 − 容量」の最大）を最大にする焼きなまし。
//   ./anneal_type A1 B1 A2 B2 maxlen iters seed      （SEED_WORD で始めの語を渡せる）
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 1200
static int A1, B1, A2, B2, freebot_on = 0, freebot = 0;
static int u[MAXN + 1], cnt[MAXN];
static long long P[MAXN + 1];
static int capH[2 * MAXN + 20], lo_[MAXN], hi_[MAXN];
static int T1h[2 * MAXN + 20], T2h[2 * MAXN + 20];
static int kmin = 0;
double score(const char *w, int n) {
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
  int off = n + 8, H = 2 * n + 16;
  for (int i = 0; i <= H; i++) { capH[i] = 0; T1h[i] = 0; T2h[i] = 0; }
  for (int d = 0; d < n; d++) if (w[d] == '-') {
    int hh = u[d] + off;
    if (cnt[d] == 0) capH[hh] += 4; else if (cnt[d] == 1) capH[hh] += 1;
    else { if (d + 1 < n && w[d + 1] == '+') T1h[hh] = 1; else T2h[hh] = 1; }
  }
  double worst = -100; int any = 0;
  for (int a2 = 1; a2 < H; a2++) if (T1h[a2] && !T1h[a2 - 1]) {
    int b2 = a2; while (b2 + 1 <= H && T1h[b2 + 1]) b2++;
    if (kmin > 0) {   // 鎖の中の長さ kmin 以上の部分鎖ごとに 2k − 容量（Hall の破れ幅）
      for (int x = a2; x <= b2; x++) for (int y = x + kmin - 1; y <= b2; y++) {
        int k = y - x + 1, cap = 0;
        for (int h = x - 5; h <= y - 1; h++) if (h >= 0) cap += capH[h];
        double sc = 2.0 * k - cap; any = 1;
        if (sc > worst) worst = sc;
      }
      continue;
    }
    int k = b2 - a2 + 1, cap = 0;
    for (int h = a2 - 5; h <= b2 - 1; h++) if (h >= 0) cap += capH[h];
    double sc = 100.0 * k - cap; any = 1;
    if (sc > worst) worst = sc;
  }
  return any ? worst : -100;
}
int main(int argc, char **argv) {
  
  if (getenv("KMIN")) kmin = atoi(getenv("KMIN"));
  A1 = atoi(argv[1]); B1 = atoi(argv[2]); A2 = atoi(argv[3]); B2 = atoi(argv[4]);
  int maxlen = atoi(argv[5]); long iters = atol(argv[6]); srand(atoi(argv[7]));
  static char w[MAXN + 2], c[MAXN + 2], best[MAXN + 2];
  const char *seeds[] = {"+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+----+-++-+-+++++-+-+---++++-+++",
                         "+++++++-+---++++-+++--++++-+++", "--++++-+++-+++--++++-+++", "++++-+--++++--++++-+++"};
  strcpy(w, seeds[rand() % 4]);
  if (getenv("SEED_WORD") && *getenv("SEED_WORD")) { strncpy(w, getenv("SEED_WORD"), MAXN); w[MAXN] = 0; }
  int n = strlen(w); double cur = score(w, n), bs = cur; strcpy(best, w);
  for (long it = 0; it < iters; it++) {
    double T = 2.0 * (1.0 - (double)it / iters) + 0.05;
    int m = n; memcpy(c, w, n + 1);
    int op = rand() % 4, p = rand() % (m ? m : 1);
    if (op == 0 && m) c[p] = c[p] == '+' ? '-' : '+';
    else if (op == 1 && m < maxlen) { memmove(c + p + 1, c + p, m - p + 1); c[p] = rand() % 2 ? '+' : '-'; m++; }
    else if (op == 2 && m > 4) { memmove(c + p, c + p + 1, m - p); m--; }
    else if (m < maxlen - 1) { memmove(c + p + 2, c + p, m - p + 1); c[p] = rand() % 2 ? '+' : '-'; c[p + 1] = c[p] == '+' ? '-' : '+'; m += 2; }
    double s = score(c, m);
    if (s >= cur || exp((s - cur) / T) * RAND_MAX > rand()) { memcpy(w, c, m + 1); n = m; cur = s; }
    if (cur > bs) { bs = cur; strcpy(best, w); }
  }
  if (kmin) printf("KMIN=%d 2k−容量 の最大 %.0f 長さ %d %s\n", kmin, bs, (int)strlen(best), best);
  else printf("100×鎖の長さ − 容量 の最大 %.0f 長さ %d %s\n", bs, (int)strlen(best), best);
  return 0;
}
