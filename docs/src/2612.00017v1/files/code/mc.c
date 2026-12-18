// 子の数のモンテカルロ: d 桁の乱数 m（b-1 で割った余りが c）について、
// x>=2 で σ_b(m x)=x となる x の個数を全候補で数える（ptree.c と同じ数え方）。
// 使い方: ./mc b c d T seed [logu]（logu=1 なら先頭12桁を対数一様の仮数から取る）  → "b c d T 平均 分散 標準誤差 子0の割合" と、m の先頭の数字ごとの平均
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>

static int B, M;
static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a < 0 ? -a : a; }
static int digits_of(long x) { int k = 0; while (x) { x /= B; k++; } return k; }
static uint64_t rng(uint64_t *s) { *s ^= *s << 13; *s ^= *s >> 7; *s ^= *s << 17; return *s; }

static int count(const uint8_t *g, int d) {
  long sum = 0; for (int i = 0; i < d; i++) sum += g[i];
  int r = sum % M, s = M / gcd(r - 1, M);
  long X = 1; while (X + 1 <= (long)M * (d + digits_of(X + 1))) X++;
  int cap = d + 32; uint8_t y[cap], ms[cap];
  for (int i = 0; i < cap; i++) y[i] = ms[i] = 0;
  int msd = 0; long c = 0;
  for (int i = 0; i < d; i++) { long v = (long)g[i] * s + c; ms[msd++] = v % B; c = v / B; }
  while (c) { ms[msd++] = c % B; c /= B; }
  long mssum = 0; for (int i = 0; i < msd; i++) mssum += ms[i];
  long ysum = 0; int nk = 0;
  for (long x = s; x <= X; x += s) {
    int cc = 0, carries = 0, i;
    for (i = 0; i < msd; i++) { int a = y[i] + ms[i] + cc; if (a >= B) { a -= B; cc = 1; carries++; } else cc = 0; y[i] = a; }
    while (cc) { int a = y[i] + cc; if (a >= B) { a -= B; cc = 1; carries++; } else cc = 0; y[i++] = a; }
    ysum += mssum - (long)M * carries;
    if (x >= 2 && ysum == x) nk++;
  }
  return nk;
}

int main(int argc, char **argv) {
  B = atoi(argv[1]); M = B - 1; int c = atoi(argv[2]), d = atoi(argv[3]); long T = atol(argv[4]); uint64_t seed0 = atol(argv[5]); int logu = argc > 6 ? atoi(argv[6]) : 0;
  double S1 = 0, S2 = 0, Z = 0, L1[64] = {0}, Ln[64] = {0};
  #pragma omp parallel reduction(+:S1,S2,Z)
  {
    uint64_t s = seed0 * 0x9E3779B97F4A7C15ULL + omp_get_thread_num() * 0xBF58476D1CE4E5B9ULL + 1;
    uint8_t g[d];
    double l1[64] = {0}, ln[64] = {0};
    #pragma omp for schedule(dynamic, 16)
    for (long t = 0; t < T; t++) {
      long sum;
      do {  // 一様な d 桁の数で、b-1 で割った余りが c のもの
        sum = 0;
        for (int i = 0; i < d; i++) g[i] = rng(&s) % B;
        if (logu) {  // 仮数 u=b^U (U 一様) の上位の桁
          double u = pow(B, (rng(&s) >> 11) * (1.0 / 9007199254740992.0));
          for (int i = d - 1; i >= 0 && i >= d - 12; i--) { int dg = (int)u; if (dg >= B) dg = B - 1; g[i] = dg; u = (u - dg) * B; }
        }
        for (int i = 0; i < d; i++) sum += g[i];
        if (g[d - 1] == 0) { sum = -1; continue; }
      } while (sum < 0 || sum % M != c);
      int k = count(g, d);
      S1 += k; S2 += (double)k * k; Z += (k == 0);
      l1[g[d - 1]] += k; ln[g[d - 1]] += 1;
    }
    #pragma omp critical
    for (int i = 0; i < B; i++) { L1[i] += l1[i]; Ln[i] += ln[i]; }
  }
  double m = S1 / T, v = S2 / T - m * m;
  printf("%d %d %d %ld %.5f %.4f %.5f %.4f |", B, c, d, T, m, v, sqrt(v / T), Z / T);
  for (int i = 1; i < B; i++) printf(" %.3f", L1[i] / Ln[i]);
  printf("\n");
  return 0;
}
