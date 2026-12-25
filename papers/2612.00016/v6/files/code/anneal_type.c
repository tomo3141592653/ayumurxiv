// 型ごとの送り先での 4/3 の配分（Type I: p+A1..p+B1、Type II: p+A2..p+B2 へ 2 単位、受け手は 払われない下り 4・1 回払う下り 1）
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
int score(const char *w, int n) {
  u[0] = 0; P[0] = 0;
  for (int i = 0; i < n; i++) { P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (w[i] == '+' ? 1 : -1); }
  for (int i = 0; i < n; i++) cnt[i] = 0;
  for (int t = 0; t < n; t++) {
    if (w[t] != '+') continue;
    int q = u[t], h = q - 1, smin = -1;
    if (freebot_on && q <= freebot) smin = 0;   // 自由底の模型
    else for (int s = 0; s < t; s++) if (u[s] == h && P[t] - P[s] - (long long)(t - s) * h == -1) { smin = s; break; }
    if (smin < 0) continue;
    int a = -1;
    for (int d = t - 1; d >= 0; d--) if (w[d] == '-' && u[d] == q + 1) { a = d; break; }
    if (a >= 0) { cnt[a]++; continue; }
    for (int d = smin; d < t; d++) if (w[d] == '-' && u[d] == q - 1) { cnt[d]++; break; }
  }
  int off = n + 8, H = 2 * n + 16, ns = 0;
  for (int i = 0; i <= H; i++) capH[i] = 0;
  for (int d = 0; d < n; d++) if (w[d] == '-') {
    int hh = u[d] + off;
    if (cnt[d] == 0) capH[hh] += 4; else if (cnt[d] == 1) capH[hh] += 1;
    else {
      int typ1 = d + 1 < n && w[d + 1] == '+';
      lo_[ns] = hh + (typ1 ? A1 : A2); hi_[ns] = hh + (typ1 ? B1 : B2);
      if (freebot_on && lo_[ns] - off <= freebot + 1) continue;
      ns++;
    }
  }
  if (!ns) return -100;
  int best = -100;
  for (int k = 0; k < ns; k++) {          // 区間の左端は送り手の lo、右端は送り手の hi だけ見ればよい
    int x = lo_[k];
    for (int j = 0; j < ns; j++) {
      int y = hi_[j]; if (y < x) continue;
      int need = 0, cap = 0;
      for (int m = 0; m < ns; m++) if (lo_[m] >= x && hi_[m] <= y) need += 2;
      for (int h = x; h <= y; h++) cap += capH[h];
      if (need - cap > best) best = need - cap;
    }
  }
  return best;
}
int main(int argc, char **argv) {
  if (getenv("FREEBOT")) { freebot_on = 1; freebot = atoi(getenv("FREEBOT")); }
  A1 = atoi(argv[1]); B1 = atoi(argv[2]); A2 = atoi(argv[3]); B2 = atoi(argv[4]);
  int maxlen = atoi(argv[5]); long iters = atol(argv[6]); srand(atoi(argv[7]));
  static char w[MAXN + 2], c[MAXN + 2], best[MAXN + 2];
  const char *seeds[] = {"+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+----+-++-+-+++++-+-+---++++-+++",
                         "+++++++-+---++++-+++--++++-+++", "--++++-+++-+++--++++-+++", "++++-+--++++--++++-+++"};
  strcpy(w, seeds[rand() % 4]);
  if (getenv("SEED_WORD")) { strncpy(w, getenv("SEED_WORD"), MAXN); w[MAXN] = 0; }
  int n = strlen(w), cur = score(w, n), bs = cur; strcpy(best, w);
  for (long it = 0; it < iters; it++) {
    double T = 2.0 * (1.0 - (double)it / iters) + 0.05;
    int m = n; memcpy(c, w, n + 1);
    int op = rand() % 4, p = rand() % (m ? m : 1);
    if (op == 0 && m) c[p] = c[p] == '+' ? '-' : '+';
    else if (op == 1 && m < maxlen) { memmove(c + p + 1, c + p, m - p + 1); c[p] = rand() % 2 ? '+' : '-'; m++; }
    else if (op == 2 && m > 4) { memmove(c + p, c + p + 1, m - p); m--; }
    else if (m < maxlen - 1) { memmove(c + p + 2, c + p, m - p + 1); c[p] = rand() % 2 ? '+' : '-'; c[p + 1] = c[p] == '+' ? '-' : '+'; m += 2; }
    int s = score(c, m);
    if (s >= cur || exp((s - cur) / T) * RAND_MAX > rand()) { memcpy(w, c, m + 1); n = m; cur = s; }
    if (cur > bs) { bs = cur; strcpy(best, w); }
  }
  printf("規則 I:[%d,%d] II:[%d,%d] 最大の破れ幅 %d 長さ %d %s\n", A1, B1, A2, B2, bs, (int)strlen(best), best);
  return 0;
}
