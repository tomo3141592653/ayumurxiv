// 型ごとの送り先での 4/3 の配分（Type I: p+A1..p+B1、Type II: p+A2..p+B2 へ 2 単位、受け手は 払われない下り 4・1 回払う下り 1）
// の破れ幅（区間 [x,y] ごとの「送り先が収まる送り手の需要 − 容量」の最大）を最大にする焼きなまし。
//   ./anneal_type A1 B1 A2 B2 maxlen iters seed      （SEED_WORD で始めの語を渡せる）
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 1200
static int A1, B1, A2, B2;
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
    for (int s = 0; s < t; s++) if (u[s] == h && P[t] - P[s] - (long long)(t - s) * h == -1) { smin = s; break; }
    if (smin < 0) continue;
    int a = -1;
    for (int d = t - 1; d >= 0; d--) if (w[d] == '-' && u[d] == q + 1) { a = d; break; }
    if (a >= 0) { cnt[a]++; continue; }
    for (int d = smin; d < t; d++) if (w[d] == '-' && u[d] == q - 1) { cnt[d]++; break; }
  }
  int off = n + 8, H = 2 * n + 16, any = 0;
  static int D0[2 * MAXN + 20], D1[2 * MAXN + 20], Tt[2 * MAXN + 20], Ns[2 * MAXN + 20];
  for (int i = 0; i <= H; i++) D0[i] = D1[i] = Tt[i] = Ns[i] = 0;
  for (int d = 0; d < n; d++) if (w[d] == '-') {
    int hh = u[d] + off;
    if (cnt[d] == 0) D0[hh]++; else if (cnt[d] == 1) D1[hh]++;
  }
  #define C(h) (((h) >= 0 && (h) <= H) ? 4 * D0[h] + D1[h] : 0)
  for (int d = 0; d < n; d++) if (w[d] == '-' && cnt[d] == 2) {
    int p = u[d] + off; any = 1;
    if (!(d + 1 < n && w[d + 1] == '+')) { Tt[p + 1] += 2; Ns[p + 1]++; continue; }
    #define ADD(h, k) { Tt[h] += (k); Ns[h]++; }
    if (D0[p - 2]) ADD(p - 2, 2) else if (D0[p - 3]) ADD(p - 3, 2) else if (D0[p - 4]) ADD(p - 4, 2)
    else if (C(p - 2) >= 2) ADD(p - 2, 2)
    else if (C(p - 2) == 1) {
      ADD(p - 2, 1)
      if (D0[p - 3]) ADD(p - 3, 1) else if (D0[p - 4]) ADD(p - 4, 1) else if (C(p - 3) >= 1) ADD(p - 3, 1) else if (C(p - 4) >= 1) ADD(p - 4, 1) else ADD(p - 1, 1)
    } else {
      if (D0[p - 3]) ADD(p - 3, 2) else if (D0[p - 4]) ADD(p - 4, 2) else if (C(p - 3) >= 1 && C(p - 4) >= 1) { ADD(p - 3, 1) ADD(p - 4, 1) } else ADD(p - 3, 2)
    }
  }
  if (!any) return -1000;
  int best = -1000;
  int ov = getenv("OVERLAP") != 0;
  const char *ns = getenv("NSMODE");   // "0": D₀(h)=0 の高さの送り手の人数を最大に、"1": D₀(h)≥1 の高さで（人数 − 容量/2）を最大に
  if (ns) {
    for (int h = 0; h <= H; h++) if (Ns[h]) {
      int v;
      if (ns[0] == '0') { if (D0[h]) continue; v = 100 * Ns[h] + (Tt[h] - C(h)); }
      else if (ns[0] == '3') { if (Ns[h] < 3) continue; v = Tt[h] - C(h); }
      else { if (!D0[h]) continue; v = 100 * Ns[h] - C(h); }
      if (v > best) best = v;
    }
    return best;
  }
  for (int h = 0; h <= H; h++) if (Tt[h] && (!ov || Ns[h] >= 2) && Tt[h] - C(h) > best) best = Tt[h] - C(h);
  return best;
}
int main(int argc, char **argv) {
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
  printf("決定的な規則 最大の(受け取り−容量) %d 長さ %d %s\n", bs, (int)strlen(best), best);
  return 0;
}
