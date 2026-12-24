// anneal_b1case: anneal_p8c に (B₁) の場合の絞り込み（CASE=a: s′<d かつ m(x)≥2、b: s′<d, m(x)=1, f_x<d、c: s′<d, m(x)=1, f_x=d、主順序、[x−7,x+1] に Type II なし）を足したもの。
// 元 anneal_p8c: Type II を許し c′ で、（仕掛けの部品の差し込みつき）。元 anneal_p8: Type II なしで、組 (p, p+G)（G=0 なら連続三つ p..p+2）の和集合 [p+SA, max+SB] の Σc を小さくする（PAIRG=G、NEED − 最小 を最大化）。
// 元 anneal_sub: Type I の部分窓の容量の下限 NEED を壊しにいく焼きなまし（anneal_bd.c から）。
// 元 anneal_bd: 有界な赤字 S(a,b) = Σ_{h=a}^{b} (2 t1(h) − c′(h)) の最大を最大にする焼きなまし（anneal_pair.c から）。
// 元: Type I の鎖（隣り合う高さに続く Type I）を長くし、その和集合 [a−5, b−1] の容量を小さくする焼きなまし（100×長さ − 容量 を最大化）。Type I の窓は [P+A1, P+B1]、Type II は P+1 から 2 を先に取る。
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
static int T1h[2 * MAXN + 20], T2h[2 * MAXN + 20], T1t[2 * MAXN + 20], firstT[2 * MAXN + 20], mx[2 * MAXN + 20];
static char casec = 0;
static int tq = 99, nol = 0;   // TQ: Type II の位置 q − x、NOL: x−1 ∉ T₁
static int grp[8], ngrp = 0; static int pairg = 3, kmin = 0, pairj = -4, sa = -5, sb = -2, need = 4, t2m1 = 0;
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
  for (int i = 0; i <= H; i++) { capH[i] = 0; T1h[i] = 0; T2h[i] = 0; firstT[i] = -1; mx[i] = 0; }
  for (int t = 0; t <= n; t++) if (firstT[u[t] + off] < 0) firstT[u[t] + off] = t;
  for (int d = 0; d < n; d++) if (w[d] == '-') {
    int hh = u[d] + off;
    mx[hh]++;
    if (cnt[d] == 0) capH[hh] += 4; else if (cnt[d] == 1) capH[hh] += 1;
    else { if (d + 1 < n && w[d + 1] == '+') { T1h[hh] = 1; T1t[hh] = d; } else T2h[hh] = 1; }
  }
  double worst = -100;   // SUB: Type I（p）の部分窓 [p+SA, p+SB] の Σ c′ が NEED より小さい分の最大（NEED − 最小の和）
  for (int p = 8; p < H - 6; p++) if (T1h[p]) {
    int top;
    if (ngrp) { int ok = 1; top = p; for (int k = 0; k < ngrp; k++) { if (!T1h[p + grp[k]]) ok = 0; if (p + grp[k] > top) top = p + grp[k]; } if (!ok) continue; }
    else if (pairg < 0) top = p;
    else if (pairg > 0) { if (!T1h[p + pairg]) continue; top = p + pairg; }
    else { if (!T1h[p + 1] || !T1h[p + 2]) continue; top = p + 2; }
    if (casec) {
      int dx = T1t[p], dy = T1t[p + 1], tau = firstT[p + 2] < 0 ? 1 << 30 : firstT[p + 2] - 1;
      if (casec == 't') { }
      else if (casec == 'o' || casec == 'O') { if (!(dx < dy && dy < tau)) continue; }        // 順 d < d′ < τ
      else if (casec == 'r' || casec == 'R') { if (!(dy < dx)) continue; }                // 逆順 d′ < d
      else if (!(dx < tau && tau < dy)) continue;
      int bad = 0; for (int h = p - 7; h <= p + 1; h++) if (T2h[h]) bad = 1;
      if (casec == 't') { if (!bad) continue; if (tq != 99 && !T2h[p + tq]) continue; if (nol && T1h[p - 1]) continue; goto counted; }   // Type II が [x−7, x+1] にある（順序は問わない）
      if (bad) continue;
      int t = dy + 1, hh = (p - off) - 1, sp = -1;
      for (int s2 = 0; s2 < t; s2++) if (u[s2] == hh && P[t] - P[s2] - (long long)(t - s2) * hh == -1) { sp = s2; break; }
      if (casec == 'R') {   // 逆順で e₀（s′ からの L₁ の下り）が払われている
        int t3 = dy + 1, h3 = (p - off) - 1, sp3 = -1;
        for (int s2 = 0; s2 < t3; s2++) if (u[s2] == h3 && P[t3] - P[s2] - (long long)(t3 - s2) * h3 == -1) { sp3 = s2; break; }
        if (sp3 < 0 || !(w[sp3] == '-' && cnt[sp3] >= 1)) continue;
        goto counted;
      }
      if (casec == 'O') { if (sp < 0 || sp < dx) continue; goto counted; }   // 順 d<d′<τ で s′ > d
      if (casec == 'o' || casec == 'r') goto counted;
      if (sp < 0) continue;
      if (casec == 'A' || casec == 'g' || casec == 'h') {   // Case A2: τ < s′ < d′、g はさらに G1（f_x < d、d より前に x の下りなし）
        if (!(sp > tau)) continue;
        if (casec == 'g' || casec == 'h') {
          if (casec == 'h' && !(w[sp] == '-' && cnt[sp] >= 1)) continue;   // e₀（s′ からの L₁ の下り）が払われている
          if (!(firstT[p] < dx)) continue;
          int xdown = 0; for (int d2 = 0; d2 < dx; d2++) if (w[d2] == '-' && u[d2] == p - off) xdown = 1;
          if (xdown) continue;
        }
      } else if (sp > dx) continue;
      if (casec == 'a' && mx[p] < 2) continue;
      if (casec == 'b' && !(mx[p] == 1 && firstT[p] < dx)) continue;
      if (casec == 'c' && !(mx[p] == 1 && firstT[p] == dx)) continue;
      counted: ;
    }
    int s = 0;
    for (int h = p + sa; h <= top + sb; h++) s += capH[h] - 2 * T2h[h - 1];
    if (need - s > worst) worst = need - s;
  }
  return worst;
}
int main(int argc, char **argv) {
  
  if (getenv("CASE")) casec = getenv("CASE")[0];
  if (getenv("TQ")) tq = atoi(getenv("TQ")); if (getenv("NOL")) nol = 1;
  if (getenv("SA")) sa = atoi(getenv("SA")); if (getenv("SB")) sb = atoi(getenv("SB")); if (getenv("NEED")) need = atoi(getenv("NEED")); if (getenv("T2M1")) t2m1 = 1; if (getenv("PAIRG")) pairg = atoi(getenv("PAIRG"));
  if (getenv("GRP")) { char buf[64]; strncpy(buf, getenv("GRP"), 63); buf[63] = 0; for (char *t = strtok(buf, ","); t && ngrp < 8; t = strtok(0, ",")) grp[ngrp++] = atoi(t); }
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
    int op = rand() % 6, p = rand() % (m ? m : 1);
    static const char *gad[] = {"+-+---+++-+", "--++", "-+-+", "+-+-", "---+++", "+++---", "-++-", "+--+"};
    if (op >= 4) {   // 仕掛けの部品を差し込む（op 4）か、区間を消す（op 5）
      if (op == 4) { const char *g = gad[rand() % 8]; int L = strlen(g); if (m + L <= maxlen) { memmove(c + p + L, c + p, m - p + 1); memcpy(c + p, g, L); m += L; } }
      else { int L = 1 + rand() % 11; if (p + L <= m && m - L > 4) { memmove(c + p, c + p + L, m - p - L + 1); m -= L; } }
    }
    else if (op == 0 && m) c[p] = c[p] == '+' ? '-' : '+';
    else if (op == 1 && m < maxlen) { memmove(c + p + 1, c + p, m - p + 1); c[p] = rand() % 2 ? '+' : '-'; m++; }
    else if (op == 2 && m > 4) { memmove(c + p, c + p + 1, m - p); m--; }
    else if (m < maxlen - 1) { memmove(c + p + 2, c + p, m - p + 1); c[p] = rand() % 2 ? '+' : '-'; c[p + 1] = c[p] == '+' ? '-' : '+'; m += 2; }
    double s = score(c, m);
    if (s >= cur || exp((s - cur) / T) * RAND_MAX > rand()) { memcpy(w, c, m + 1); n = m; cur = s; }
    if (cur > bs) { bs = cur; strcpy(best, w); }
  }
  printf("B1CASE %c G=%d [p%+d,top%+d] NEED %d 不足の最大 %.0f 長さ %d %s\n", casec ? casec : '-', pairg, sa, sb, need, bs, (int)strlen(best), best);
  return 0;
}
