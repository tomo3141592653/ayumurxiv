// 払い先 A∪B（hall.py と同じ定義）で、証人のある上りを下りへ1対1に割り当てられない語のうち、
// 長さ16の核 +-+-+---++++-+++ を含まないものを、長さ n の全部の語から探す。
//   A: t より前で最後の「q+1 からの下り」（q = u_t）
//   B: 最も古い証人 smin からの窓 [smin, t) の中の「q−1 からの下り」
// 使い方: ./abmin n   → 見つかった語を出し、最後に数を出す
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int n;
static int u[64], P[64];
static int ups[64], nup;
static unsigned long long elig[64];   // 上り i が払わせてよい下りの時刻の集合（ビット）
static int matchd[64];                 // 下りの時刻 d に割り当てた上りの番号、−1 は空き
static unsigned long long seen;

static int aug(int i) {
  unsigned long long e = elig[i] & ~seen;
  while (e) {
    int d = __builtin_ctzll(e); e &= e - 1;
    seen |= 1ULL << d;
    if (matchd[d] < 0 || aug(matchd[d])) { matchd[d] = i; return 1; }
  }
  return 0;
}

int main(int argc, char **argv) {
  n = atoi(argv[1]);
  const char *core = "+-+-+---++++-+++";
  long found = 0;
  char w[65];
  for (unsigned long long m = 0; m < (1ULL << n); m++) {
    for (int i = 0; i < n; i++) w[i] = (m >> (n - 1 - i)) & 1 ? '-' : '+';
    w[n] = 0;
    u[0] = 0; P[0] = 0;
    for (int i = 0; i < n; i++) { P[i + 1] = P[i] + u[i]; u[i + 1] = u[i] + (w[i] == '+' ? 1 : -1); }
    nup = 0;
    for (int t = 0; t < n; t++) {
      if (w[t] != '+') continue;
      int h = u[t] - 1, smin = -1;
      for (int s = 0; s < t; s++) if (u[s] == h && P[t] - P[s] - (t - s) * h == -1) { smin = s; break; }
      if (smin < 0) continue;
      unsigned long long e = 0;
      for (int d = t - 1; d >= 0; d--) if (w[d] == '-' && u[d] == u[t] + 1) { e |= 1ULL << d; break; }   // A
      for (int d = smin; d < t; d++) if (w[d] == '-' && u[d] == u[t] - 1) e |= 1ULL << d;               // B
      elig[nup] = e; ups[nup++] = t;
    }
    if (!nup) continue;
    for (int d = 0; d < n; d++) matchd[d] = -1;
    int ok = 1;
    for (int i = 0; i < nup && ok; i++) { seen = 0; ok = aug(i); }
    if (!ok && !strstr(w, core)) { found++; if (found <= 20) printf("%s\n", w); }
  }
  printf("n=%d 核を含まない破れる語 %ld\n", n, found);
  return 0;
}
