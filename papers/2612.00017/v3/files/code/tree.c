// T_b(1) を段ごとに作る。子は m*x で、x>=2 かつ σ_b(m*x)=x。
// 候補 x は s=(b-1)/gcd(m-1,b-1) の倍数で、x <= (b-1)*(d(m)+d(x))（Peet ほか Lemma 3.4）。
// m*x は m*s を足していくだけで作り、桁和は足し算の繰り上がりの数から更新する。
// 使い方: ./tree b maxlevel [dumpdir]
// 出力: 段ごとに「L n 個数 最大桁数 類ごとの個数(b-1 で割った余り c が c^2=c のもの)」
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct { int d; uint8_t *g; } Num;   // 下の桁から
static int B;

static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a < 0 ? -a : a; }

static int digits_of(long x) { int k = 0; while (x) { x /= B; k++; } return k; }

// m mod (B-1) = 桁和 mod (B-1)
static int mod_bm1(const Num *m) { long s = 0; for (int i = 0; i < m->d; i++) s += m->g[i]; return (int)(s % (B - 1)); }

// out = m * k（k は小さい整数）
static void mul_small(const Num *m, long k, uint8_t *out, int *outd) {
  long c = 0; int i;
  for (i = 0; i < m->d; i++) { long v = (long)m->g[i] * k + c; out[i] = v % B; c = v / B; }
  while (c) { out[i++] = c % B; c /= B; }
  *outd = i;
}

static Num *cur, *nxt; static long ncur, nnxt, capnxt;

static void push(uint8_t *g, int d) {
  if (nnxt == capnxt) { capnxt = capnxt ? capnxt * 2 : 1024; nxt = realloc(nxt, capnxt * sizeof(Num)); }
  nxt[nnxt].d = d; nxt[nnxt].g = malloc(d); memcpy(nxt[nnxt].g, g, d); nnxt++;
}

int main(int argc, char **argv) {
  B = atoi(argv[1]); int maxL = atoi(argv[2]);
  int M = B - 1;
  cur = malloc(sizeof(Num)); cur[0].d = 1; cur[0].g = malloc(1); cur[0].g[0] = 1; ncur = 1;
  long total = 1;
  int idem[64], ni = 0; for (int c = 0; c < M; c++) if ((long)c * c % M == c) idem[ni++] = c;
  for (int L = 0; L < maxL && ncur; L++) {
    nnxt = 0;
    for (long v = 0; v < ncur; v++) {
      Num *m = &cur[v];
      int r = mod_bm1(m);
      int s = M / gcd(r - 1, M);
      long X = 1; while (X + 1 <= (long)M * (m->d + digits_of(X + 1))) X++;  // x の上限
      // 速くするため X を桁数で直接求める
      int cap = m->d + 24;
      uint8_t *y = calloc(cap, 1), *ms = calloc(cap, 1); int yd = 0, msd;
      mul_small(m, s, ms, &msd);
      long ysum = 0; long mssum = 0; for (int i = 0; i < msd; i++) mssum += ms[i];
      for (long x = s; x <= X; x += s) {
        // y += ms
        int c = 0, carries = 0, i, n = msd > yd ? msd : yd;
        for (i = 0; i < n; i++) {
          int a = (i < yd ? y[i] : 0) + (i < msd ? ms[i] : 0) + c;
          if (a >= B) { a -= B; c = 1; carries++; } else c = 0;
          y[i] = a;
        }
        while (c) { int a = (i < yd ? y[i] : 0) + c; if (a >= B) { a -= B; c = 1; carries++; } else c = 0; y[i++] = a; }
        if (i > yd) yd = i;
        ysum = ysum + mssum - (long)M * carries;
        if (x >= 2 && ysum == x) push(y, yd);
      }
      free(y); free(ms);
    }
    for (long v = 0; v < ncur; v++) free(cur[v].g);
    free(cur); cur = nxt; ncur = nnxt; nxt = NULL; capnxt = 0;
    total += ncur;
    int maxd = 0; long cls[64] = {0};
    for (long v = 0; v < ncur; v++) {
      if (cur[v].d > maxd) maxd = cur[v].d;
      int r = mod_bm1(&cur[v]); for (int k = 0; k < ni; k++) if (idem[k] == r) cls[k]++;
    }
    printf("L %d n %ld total %ld maxd %d", L + 1, ncur, total, maxd);
    for (int k = 0; k < ni; k++) printf(" c%d:%ld", idem[k], cls[k]);
    printf("\n"); fflush(stdout);
  }
  printf("END total %ld\n", total);
  return 0;
}
