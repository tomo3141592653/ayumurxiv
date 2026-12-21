// T_b(1) を段ごとに作る（OpenMP で頂点ごとに並列、途中から再開できる）。
// 子は m*x で x>=2 かつ σ_b(m*x)=x。候補 x は s=(b-1)/gcd(m-1,b-1) の倍数、
// x <= (b-1)*(d(m)+d(x))（Peet ほか Lemma 3.4）。m*x は m*s を足して作り、
// 桁和は繰り上がりの数から更新する（σ(y+z)=σ(y)+σ(z)-(b-1)*繰り上がり数）。
// founders.c: ptree_tag.c から、類0 に入った子を数えるだけにして展開しない版（創始頂点の数 F を数える）。
// 類0 の子孫はみな類0 なので、創始頂点を数えるにはこれで足りる。使い方: ./founders b maxlevel outprefix
// 使い方: [A0=根] ./ptree_tag b maxlevel outprefix   → outprefix.tag に段ごとの「入った段」の分布
//   outprefix.log に段ごとの行、outprefix.kids に段ごとの子の数の分布、
//   outprefix.ckpt に最後に書いた段の頂点（再開用、CKPT 段ごと）
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>

typedef struct { int d; int tag; uint8_t *g; } Num;
static int B, M;
#define CKPT 25
#define KMAX 32

static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a < 0 ? -a : a; }
static int digits_of(long x) { int k = 0; while (x) { x /= B; k++; } return k; }
static int mod_m(const Num *m) { long s = 0; for (int i = 0; i < m->d; i++) s += m->g[i]; return (int)(s % M); }

typedef struct { Num *v; long n, cap; } Vec;
static int CURTAG;
static long FOUND[256];   // スレッドごとの、その段で見つけた創始頂点の数
static void vpush(Vec *a, const uint8_t *g, int d) {
  if (a->n == a->cap) { a->cap = a->cap ? a->cap * 2 : 256; a->v = realloc(a->v, a->cap * sizeof(Num)); }
  a->v[a->n].d = d; a->v[a->n].tag = CURTAG; a->v[a->n].g = malloc(d); memcpy(a->v[a->n].g, g, d); a->n++;
}

// m の子を out に足し、子の数を返す
static int LEV;
static int children(const Num *m, Vec *out) {
  int r = mod_m(m), s = M / gcd(r - 1, M);
  long X = 1; while (X + 1 <= (long)M * (m->d + digits_of(X + 1))) X++;
  int cap = m->d + 32;
  uint8_t *y = calloc(cap, 1), *ms = calloc(cap, 1);
  int yd = 0, msd = 0; long c = 0;
  for (int i = 0; i < m->d; i++) { long v = (long)m->g[i] * s + c; ms[msd++] = v % B; c = v / B; }
  while (c) { ms[msd++] = c % B; c /= B; }
  long mssum = 0; for (int i = 0; i < msd; i++) mssum += ms[i];
  long ysum = 0; int nk = 0;
  for (long x = s; x <= X; x += s) {
    int cc = 0, carries = 0, i;
    for (i = 0; i < msd; i++) {
      int a = y[i] + ms[i] + cc;
      if (a >= B) { a -= B; cc = 1; carries++; } else cc = 0;
      y[i] = a;
    }
    while (cc) { int a = y[i] + cc; if (a >= B) { a -= B; cc = 1; carries++; } else cc = 0; y[i++] = a; }
    if (i > yd) yd = i;
    ysum += mssum - (long)M * carries;
    if (x >= 2 && ysum == x) {
      vpush(out, y, yd); nk++;
      Num *ch = &out->v[out->n - 1];
      if (mod_m(ch) == 0) { FOUND[omp_get_thread_num()]++; free(ch->g); out->n--; }
    }
  }
  free(y); free(ms);
  return nk;
}

static void save(const char *pre, int L, long total, Vec *cur) {
  char fn[512], tmp[520]; snprintf(fn, sizeof fn, "%s.ckpt", pre); snprintf(tmp, sizeof tmp, "%s.tmp", fn);
  FILE *f = fopen(tmp, "wb");
  fwrite(&B, 4, 1, f); fwrite(&L, 4, 1, f); fwrite(&total, 8, 1, f); fwrite(&cur->n, 8, 1, f);
  for (long i = 0; i < cur->n; i++) { fwrite(&cur->v[i].d, 4, 1, f); fwrite(cur->v[i].g, 1, cur->v[i].d, f); }
  fclose(f); rename(tmp, fn);
}

int main(int argc, char **argv) {
  B = atoi(argv[1]); M = B - 1; int maxL = atoi(argv[2]); const char *pre = argv[3];
  Vec cur = {0}; int L0 = 0; long total = 1;
  char fn[512];
  if (argc > 4) {  // 再開
    snprintf(fn, sizeof fn, "%s.ckpt", pre); FILE *f = fopen(fn, "rb"); int bb; long n;
    if (!f || fread(&bb, 4, 1, f) != 1 || bb != B) { fprintf(stderr, "再開用のファイル %s が読めないか基数が違う\n", fn); return 1; }
    if (fread(&L0, 4, 1, f) != 1 || fread(&total, 8, 1, f) != 1 || fread(&n, 8, 1, f) != 1) { fprintf(stderr, "再開用のファイルの頭が壊れている\n"); return 1; }
    for (long i = 0; i < n; i++) { int d; if (fread(&d, 4, 1, f) != 1) return 1; uint8_t *g = malloc(d); if (fread(g, 1, d, f) != (size_t)d) return 1; CURTAG = -1; vpush(&cur, g, d); free(g); }
    fclose(f);
  } else {  // 根は環境変数 A0（既定 1）
    long a0 = getenv("A0") ? atol(getenv("A0")) : 1; uint8_t g[64]; int d = 0;
    while (a0) { g[d++] = a0 % B; a0 /= B; }
    CURTAG = -1; vpush(&cur, g, d); if (mod_m(&cur.v[0]) == 0) cur.v[0].tag = 0;
  }
  snprintf(fn, sizeof fn, "%s.log", pre); FILE *lg = fopen(fn, argc > 4 ? "a" : "w");
  snprintf(fn, sizeof fn, "%s.kids", pre); FILE *kd = fopen(fn, argc > 4 ? "a" : "w");
  snprintf(fn, sizeof fn, "%s.tag", pre); FILE *tg = fopen(fn, "w");
  int nth = omp_get_max_threads();
  Vec *loc = calloc(nth, sizeof(Vec));
  int L;
  for (L = L0; L < maxL && cur.n; L++) {
    long hist[KMAX + 1] = {0}; LEV = L + 1;
    double t0 = omp_get_wtime(); memset(FOUND, 0, sizeof FOUND);
    #pragma omp parallel
    {
      int t = omp_get_thread_num(); long h[KMAX + 1] = {0};
      #pragma omp for schedule(dynamic, 1)
      
      for (long v = 0; v < cur.n; v++) { int k = children(&cur.v[v], &loc[t]); h[k > KMAX ? KMAX : k]++; }
      #pragma omp critical
      for (int k = 0; k <= KMAX; k++) hist[k] += h[k];
    }
    for (long v = 0; v < cur.n; v++) free(cur.v[v].g);
    cur.n = 0;
    for (int t = 0; t < nth; t++) { for (long i = 0; i < loc[t].n; i++) { CURTAG = loc[t].v[i].tag; vpush(&cur, loc[t].v[i].g, loc[t].v[i].d); free(loc[t].v[i].g); } loc[t].n = 0; }
    total += cur.n;
    int maxd = 0, mind = 1 << 30; long cls[64] = {0};
    for (long v = 0; v < cur.n; v++) { if (cur.v[v].d > maxd) maxd = cur.v[v].d; if (cur.v[v].d < mind) mind = cur.v[v].d; cls[mod_m(&cur.v[v])]++; }
    long fl = 0; for (int t = 0; t < 256; t++) fl += FOUND[t]; static long FC = 0; FC += fl;
    fprintf(lg, "L %d founders %ld cum %ld nonzero %ld mind %d maxd %d sec %.1f cls", L + 1, fl, FC, cur.n, cur.n ? mind : 0, maxd, omp_get_wtime() - t0);
    for (int c = 0; c < M; c++) if (cls[c]) fprintf(lg, " %d:%ld", c, cls[c]);
    fprintf(lg, "\n"); fflush(lg);
    fprintf(kd, "%d", L); for (int k = 0; k <= KMAX; k++) fprintf(kd, " %ld", hist[k]); fprintf(kd, "\n"); fflush(kd);
    { static long th[100001]; memset(th, 0, sizeof th); long neg = 0;
      for (long v = 0; v < cur.n; v++) { if (cur.v[v].tag < 0) neg++; else th[cur.v[v].tag]++; }
      fprintf(tg, "%d %ld", L + 1, neg); for (int k = 0; k <= L + 1; k++) if (th[k]) fprintf(tg, " %d:%ld", k, th[k]); fprintf(tg, "\n"); fflush(tg); }
  }
  fprintf(lg, "END total %ld\n", total); fclose(lg); fclose(kd);
  save(pre, L, total, &cur);
  return 0;
}
