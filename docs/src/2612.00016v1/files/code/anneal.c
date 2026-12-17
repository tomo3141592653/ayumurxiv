// 長さ N の ±1 語で W − c·D を焼きなましで最大化する。W, D の数え方は wd.py と同じ（O(N)、ハッシュ表）。
// 使い方: ./anneal N iters seed c   → 最良の語と W, D を出す
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define HS (1 << 16)
static uint64_t hk[HS];
static int hg[HS];
static int gen = 1;
static inline uint64_t mix(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static inline int has(uint64_t k) { uint64_t i = mix(k) & (HS - 1); while (hg[i] == gen) { if (hk[i] == k) return 1; i = (i + 1) & (HS - 1); } return 0; }
static inline void put(uint64_t k) { uint64_t i = mix(k) & (HS - 1); while (hg[i] == gen) { if (hk[i] == k) return; i = (i + 1) & (HS - 1); } hg[i] = gen; hk[i] = k; }
static inline uint64_t key(long h, long v) { return ((uint64_t)(h + 100000) << 44) ^ (uint64_t)(v + (1LL << 43)); }
static void count(const signed char *w, int n, int *W, int *D) {
  gen++;
  long u = 0, P = 0;
  int ww = 0, dd = 0;
  for (int t = 0; t < n; t++) {
    if (w[t] > 0) { long h = u - 1; if (has(key(h, P - (long)t * h + 1))) ww++; }
    else dd++;
    put(key(u, P - (long)t * u));
    P += u;
    u += w[t];
  }
  *W = ww; *D = dd;
}
static uint64_t rs;
static inline uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double ur(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
int main(int argc, char **argv) {
  int n = atoi(argv[1]); long it = atol(argv[2]);
  rs = atoll(argv[3]) * 2654435761ULL + 1; double c = atof(argv[4]);
  signed char *w = malloc(n), *b = malloc(n), *best = malloc(n);
  for (int i = 0; i < n; i++) w[i] = (rnd() & 1) ? 1 : -1;
  int W, D; count(w, n, &W, &D);
  double cur = W - c * D, bestv = cur; memcpy(best, w, n); int bW = W, bD = D;
  double T0 = 2.0, T1 = 0.02;
  for (long k = 0; k < it; k++) {
    double T = T0 * pow(T1 / T0, (double)k / it);
    memcpy(b, w, n);
    int m = rnd() % 4;
    if (m == 0) { int i = rnd() % n; b[i] = -b[i]; }
    else if (m == 1) { int i = rnd() % n, j = rnd() % n; signed char x = b[i]; b[i] = b[j]; b[j] = x; }
    else if (m == 2) { int i = rnd() % (n - 1); signed char x = b[i]; b[i] = b[i + 1]; b[i + 1] = x; }
    else { // 長さ1〜8のかたまりを別の場所へ移す
      int i = rnd() % n, l = 1 + rnd() % 8, j = rnd() % n;
      if (i + l > n) l = n - i;
      signed char tmp[8]; memcpy(tmp, b + i, l); memmove(b + i, b + i + l, n - i - l);
      int jj = j % (n - l + 1); memmove(b + jj + l, b + jj, n - l - jj); memcpy(b + jj, tmp, l);
    }
    int W2, D2; count(b, n, &W2, &D2);
    double v = W2 - c * D2;
    if (v >= cur || ur() < exp((v - cur) / T)) {
      memcpy(w, b, n); cur = v;
      if (v > bestv || (v == bestv && W2 > bW)) { bestv = v; memcpy(best, w, n); bW = W2; bD = D2; }
    }
  }
  printf("N=%d c=%.3f best W=%d D=%d W-D=%d W/D=%.4f\n", n, c, bW, bD, bW - bD, bD ? (double)bW / bD : 0.0);
  for (int i = 0; i < n; i++) putchar(best[i] > 0 ? '+' : '-');
  putchar('\n');
  return 0;
}
