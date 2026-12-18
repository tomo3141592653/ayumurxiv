// ptree.c の速い版: 数を基数 P=b^k の 64 ビットの語の列で持ち、語の桁和を表引き（b^j ごと）で出す。
// 子は m*x で x>=2 かつ σ_b(m*x)=x。候補 x は s=(b-1)/gcd(m-1,b-1) の倍数、x <= (b-1)*(d(m)+d(x))。
// m*x は m*s を足して作り、毎回すべての語の桁和を足し直す。
// 使い方: [A0=根] ./ptree2 b maxlevel outprefix [resume]  出力は ptree.c と同じ形（.log .kids .ckpt）
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>

typedef struct { int n; uint64_t *w; } Num;   // 下の語から。n 語
#ifdef BB   // 基数ごとに定数で組むと割り算が掛け算になって速い: -DBB=7 -DJJ=6 -DRR=3
#define B BB
#define M (BB - 1)
#define J JJ
#define R RR
static const uint64_t Q = QQ, P = PP;
static int K = JJ * RR;
#else
static int B, M, J, R, K;          // 表は b^J ごと、1語は R 個の表の単位 = K=J*R 桁
static uint64_t Q, P;              // Q=b^J, P=b^K
#endif
static uint8_t *TAB;               // TAB[v] = v (< Q) の桁和
#define CKPT 25
#define KMAX 32

static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a < 0 ? -a : a; }
static int digits_of(long x) { int k = 0; while (x) { x /= B; k++; } return k; }

static inline int wsum(uint64_t v) { int s = 0; for (int r = 0; r < R; r++) { s += TAB[v % Q]; v /= Q; } return s; }
static int ndig(const Num *m) { return (m->n - 1) * K + digits_of((long)m->w[m->n - 1]); }
static int mod_m(const Num *m) { uint64_t s = 0; for (int i = 0; i < m->n; i++) s += m->w[i] % M; return (int)(s % M); }  // P≡1 (mod b-1)

typedef struct { Num *v; long n, cap; } Vec;
static void vpush(Vec *a, const uint64_t *w, int n) {
  if (a->n == a->cap) { a->cap = a->cap ? a->cap * 2 : 256; a->v = realloc(a->v, a->cap * sizeof(Num)); }
  a->v[a->n].n = n; a->v[a->n].w = malloc(n * 8); memcpy(a->v[a->n].w, w, n * 8); a->n++;
}

static int children(const Num *m, Vec *out) {
  int r = mod_m(m), s = M / gcd(r - 1, M), d = ndig(m);
  long X = 1; while (X + 1 <= (long)M * (d + digits_of(X + 1))) X++;
  int cap = m->n + 3;
  uint64_t *y = calloc(cap, 8), *ms = calloc(cap, 8);
  int msn = 0; unsigned __int128 c = 0;
  for (int i = 0; i < m->n; i++) { unsigned __int128 v = (unsigned __int128)m->w[i] * s + c; ms[msn++] = (uint64_t)(v % P); c = v / P; }
  while (c) { ms[msn++] = (uint64_t)(c % P); c /= P; }
  int yn = 0, nk = 0;
  for (long x = s; x <= X; x += s) {
    uint64_t cc = 0; long sum = 0; int i;
    for (i = 0; i < msn; i++) { uint64_t a = y[i] + ms[i] + cc; if (a >= P) { a -= P; cc = 1; } else cc = 0; y[i] = a; sum += wsum(a); }
    while (cc) { uint64_t a = y[i] + cc; if (a >= P) { a -= P; cc = 1; } else cc = 0; y[i++] = a; }
    if (i > yn) yn = i;
    for (int k = msn; k < yn; k++) sum += wsum(y[k]);
    if (x >= 2 && sum == x) { int n = yn; while (n > 1 && y[n - 1] == 0) n--; vpush(out, y, n); nk++; }
  }
  free(y); free(ms);
  return nk;
}

static void save(const char *pre, int L, long total, Vec *cur) {
  char fn[512], tmp[520]; snprintf(fn, sizeof fn, "%s.ckpt2", pre); snprintf(tmp, sizeof tmp, "%s.tmp", fn);
  FILE *f = fopen(tmp, "wb");
  int bb0 = B; fwrite(&bb0, 4, 1, f); fwrite(&L, 4, 1, f); fwrite(&total, 8, 1, f); fwrite(&cur->n, 8, 1, f);
  for (long i = 0; i < cur->n; i++) { fwrite(&cur->v[i].n, 4, 1, f); fwrite(cur->v[i].w, 8, cur->v[i].n, f); }
  fclose(f); rename(tmp, fn);
}

int main(int argc, char **argv) {
  int maxL = atoi(argv[2]); const char *pre = argv[3];
#ifdef BB
  if (atoi(argv[1]) != BB) { fprintf(stderr, "この実行ファイルは基数 %d 用\n", BB); return 1; }
#else
  B = atoi(argv[1]); M = B - 1;
  J = 0; Q = 1; while (Q * B <= (1u << 17)) { Q *= B; J++; }
  R = 0; P = 1; while (1) { unsigned __int128 t = (unsigned __int128)P * Q; if (t >= ((unsigned __int128)1 << 62)) break; P = (uint64_t)t; R++; }
  K = J * R;
#endif
  TAB = malloc(Q); for (uint64_t v = 0; v < Q; v++) { int s = 0; uint64_t t = v; while (t) { s += t % B; t /= B; } TAB[v] = s; }
  Vec cur = {0}; int L0 = 0; long total = 1; char fn[512];
  if (argc > 4) {
    snprintf(fn, sizeof fn, "%s.ckpt2", pre); FILE *f = fopen(fn, "rb"); int bb; long n;
    if (!f || fread(&bb, 4, 1, f) != 1 || bb != B) { fprintf(stderr, "再開用のファイル %s が読めないか基数が違う\n", fn); return 1; }
    if (fread(&L0, 4, 1, f) != 1 || fread(&total, 8, 1, f) != 1 || fread(&n, 8, 1, f) != 1) { fprintf(stderr, "再開用のファイルの頭が壊れている\n"); return 1; }
    for (long i = 0; i < n; i++) { int k; if (fread(&k, 4, 1, f) != 1) return 1; uint64_t *w = malloc(k * 8); if (fread(w, 8, k, f) != (size_t)k) return 1; vpush(&cur, w, k); free(w); }
    fclose(f);
  } else if (getenv("FROM_CKPT")) {  // ptree.c の .ckpt（1桁1バイト）から移る
    FILE *f = fopen(getenv("FROM_CKPT"), "rb"); int bb; long n;
    if (!f || fread(&bb, 4, 1, f) != 1 || bb != B) { fprintf(stderr, "FROM_CKPT が読めないか基数が違う\n"); return 1; }
    if (fread(&L0, 4, 1, f) != 1 || fread(&total, 8, 1, f) != 1 || fread(&n, 8, 1, f) != 1) return 1;
    for (long i = 0; i < n; i++) {
      int d; if (fread(&d, 4, 1, f) != 1) return 1; uint8_t *g = malloc(d); if (fread(g, 1, d, f) != (size_t)d) return 1;
      int nw = (d + K - 1) / K; uint64_t *w = calloc(nw, 8);
      for (int k = 0; k < nw; k++) { uint64_t v = 0; for (int t = K - 1; t >= 0; t--) { int idx = k * K + t; v = v * B + (idx < d ? g[idx] : 0); } w[k] = v; }
      vpush(&cur, w, nw); free(w); free(g);
    }
    fclose(f);
  } else {
    long a0 = getenv("A0") ? atol(getenv("A0")) : 1; uint64_t w[4]; int n = 0;
    while (a0) { w[n++] = a0 % P; a0 /= P; }
    vpush(&cur, w, n);
  }
  int app = argc > 4 || getenv("FROM_CKPT");
  snprintf(fn, sizeof fn, "%s.log", pre); FILE *lg = fopen(fn, app ? "a" : "w");
  snprintf(fn, sizeof fn, "%s.kids", pre); FILE *kd = fopen(fn, app ? "a" : "w");
  int nth = omp_get_max_threads(); Vec *loc = calloc(nth, sizeof(Vec));
  int L;
  for (L = L0; L < maxL && cur.n; L++) {
    long hist[KMAX + 1] = {0}; double t0 = omp_get_wtime();
    #pragma omp parallel
    {
      int t = omp_get_thread_num(); long h[KMAX + 1] = {0};
      #pragma omp for schedule(dynamic, 1)
      for (long v = 0; v < cur.n; v++) { int k = children(&cur.v[v], &loc[t]); h[k > KMAX ? KMAX : k]++; }
      #pragma omp critical
      for (int k = 0; k <= KMAX; k++) hist[k] += h[k];
    }
    for (long v = 0; v < cur.n; v++) free(cur.v[v].w);
    cur.n = 0;
    for (int t = 0; t < nth; t++) { for (long i = 0; i < loc[t].n; i++) { vpush(&cur, loc[t].v[i].w, loc[t].v[i].n); free(loc[t].v[i].w); } loc[t].n = 0; }
    total += cur.n;
    int maxd = 0, mind = 1 << 30; long cls[64] = {0};
    for (long v = 0; v < cur.n; v++) { int d = ndig(&cur.v[v]); if (d > maxd) maxd = d; if (d < mind) mind = d; cls[mod_m(&cur.v[v])]++; }
    fprintf(lg, "L %d n %ld total %ld mind %d maxd %d sec %.1f cls", L + 1, cur.n, total, cur.n ? mind : 0, maxd, omp_get_wtime() - t0);
    for (int c = 0; c < M; c++) if (cls[c]) fprintf(lg, " %d:%ld", c, cls[c]);
    fprintf(lg, "\n"); fflush(lg);
    fprintf(kd, "%d", L); for (int k = 0; k <= KMAX; k++) fprintf(kd, " %ld", hist[k]); fprintf(kd, "\n"); fflush(kd);
    if ((L + 1) % CKPT == 0) save(pre, L + 1, total, &cur);
    if (getenv("KEEP") && L + 1 >= atoi(getenv("KEEP")) && (L + 1) % CKPT == 0) {  // 番号付きの控えも残す
      char kp[600]; snprintf(kp, sizeof kp, "%s.L%d", pre, L + 1); save(kp, L + 1, total, &cur); }
  }
  fprintf(lg, "END total %ld\n", total); fclose(lg); fclose(kd);
  save(pre, L, total, &cur);
  return 0;
}
