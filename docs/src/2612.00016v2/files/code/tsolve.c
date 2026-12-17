// 窓のゲーム（Chardine 2612.03291, Def. 3.1）で、高さ H に時刻 L までに届く局があるかを調べ、T(H) を求める。
//
// 局: u_0 = 0 から ±1 で歩く。高さ ≥2 からの一歩は強制（証人があれば上、なければ下）、高さ ≤1 からは自由。
// 証人: s < t で u_s = u_t − 1 かつ A_t − A_s = u_s (t − s) − 1（A_t = u_0 + … + u_{t−1}）。
// 高さ ≤0 の時刻は証人として読まれない（読まれるのは高さ ≥2 からの一歩が見る u_t − 1 ≥ 1 の時刻だけ）。
// そこで高さ 1 からの「下への寄り道」（1 → 0 → … → 1 に初めて戻るまで）を、長さ 2k と A の増分だけでまとめる:
//   寄り道の内側 2k−1 点は高さ ≤0 の負の Dyck 路で、深さの和を a とすると（m = k−1）a ∈ {m, m+2, …, m²}。
//   時刻は 2k 進み、A は 1 − a 増える（出発点の高さ 1 と、内側の高さの和 −a）。
// 最初の高さ 1 への到着は u_0=0 → 1 の一歩とする（それより前の寄り道は何も残さない）。
// 時刻の偶奇: 高さ h にいる時刻は h と偶奇がそろうので、T(H) の候補の L は H と同じ偶奇だけを調べる。
// 刈り込み（論文 Lemma 4.1 の窪みの補題）: いままでの最高を c、今の高さを u とすると、
//   時刻 t からの到達高は c + R(L − t − (c − u)) 以下。R は前に求めた T から R(x) = max{h : T(h) ≤ x}。
//
//   ./tsolve Hmax Lmax   → T(2), T(3), … を順に求めて出す
//
// -DCOUNT でコンパイルすると照合用（tsolve_count）: 刈り込みを外し、寄り道 (k, a) を
// 内側の負の Dyck 路の本数 W[k][a] で重みづけして、最初の一歩が上の局のうち時刻 t に初めて高さ h に着く
// 接頭辞の数を数える（./tsolve_count L）。brute_game.c の N 行と同じものになるはず。
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define HS (1 << 20)
static uint64_t hk[HS];
static int hc[HS];
static uint64_t stackk[1 << 16];
static int sp = 0;
static long nodes = 0;
static int T[64];   // T[h]、未知は 0
static int H, L;

static inline uint64_t mix(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; x ^= x >> 33; return x; }
static inline uint64_t key(long h, long v) { return ((uint64_t)(h + 1000) << 40) ^ (uint64_t)(v + (1LL << 39)); }
static int find(uint64_t k) {
  uint64_t i = mix(k) & (HS - 1);
  while (hc[i] != 0 || hk[i] != 0) { if (hk[i] == k) return (int)i; i = (i + 1) & (HS - 1); }
  return -(int)i - 1;
}
static inline int has(uint64_t k) { int i = find(k); return i >= 0 && hc[i] > 0; }
static inline void push(uint64_t k) {
  int i = find(k);
  if (i < 0) { i = -i - 1; hk[i] = k; }
  hc[i]++;
  stackk[sp++] = k;
}
static inline void popto(int s) { while (sp > s) { uint64_t k = stackk[--sp]; hc[find(k)]--; } }

// 長さ x で届く最高（既知の T から）。x に対して T(h) ≤ x となる最大の h
static int R(int x) {
  if (x < 0) return -1000;
  int h = 0;
  for (int g = 1; g < 64 && T[g]; g++) if (T[g] <= x) h = g;
  // T[g] が未知の高さは、今調べている H 未満なら x < L の範囲では届かない（反復深化で確かめ済み）
  return h;
}

static int found;
#ifdef COUNT
static uint64_t NC[64][256], W[128][4096];
static int werr = 0;
#endif
static int NP = 1, ID = 0, SPLIT = 6;   // 並列: 深さ SPLIT の枝を通し番号で NP 個に分け、ID 番目だけを調べる
static long splitctr = 0;
static int HMAXG;
static char path[4096];
static int plen;

// 高さ 1 に時刻 t で着いた（鍵は登録済み）。A は A_t、c はここまでの最高
#ifdef COUNT
static void at1(int t, long A, int c, int depth, uint64_t wt) {
  if (t >= L) return;
#else
static void at1(int t, long A, int c, int depth) {
#endif
  if (found) return;
  if (depth == SPLIT && NP > 1 && H == HMAXG && (splitctr++ % NP) != ID) return;   // 分担は調べたい高さだけ（低い T は全部調べて正しく出す）
  nodes++;
#ifndef COUNT
  if (c + R(L - t - (c - 1)) < H) return;   // 窪みの補題
  if (t + (H - 1) > L) return;
#endif
  // (a) 上る: 2 へ。そこから強制で動き、1 に戻るか H に届くか時間切れまで
  {
    int s0 = sp, pl0 = plen;
    int tt = t + 1, u = 2; long AA = A + 1; int cc = c > 2 ? c : 2;
    path[plen++] = '+';
#ifdef COUNT
    if (2 > c) NC[2][tt] += wt;
#endif
    for (;;) {
#ifdef COUNT
      if (tt >= L) break;
#else
      if (u >= H) { found = 1; return; }
      if (tt + (H - u) > L) break;
      // 窪みの補題を途中でも使う
      if (cc + R(L - tt - (cc - u)) < H) break;
#endif
      push(key(u, AA - (long)tt * u));
      int up = has(key(u - 1, AA - (long)tt * (u - 1) + 1));
      AA += u; tt++;
#ifdef COUNT
      if (up) { u++; path[plen++] = '+'; if (u > cc) { cc = u; NC[u][tt] += wt; } }
#else
      if (up) { u++; path[plen++] = '+'; if (u > cc) cc = u; }
#endif
      else { u--; path[plen++] = '-'; }
      if (u == 1) {
        push(key(1, AA - (long)tt));
#ifdef COUNT
        at1(tt, AA, cc, depth + 1, wt);
#else
        at1(tt, AA, cc, depth + 1);
#endif
        break;
      }
    }
    if (found) return;
    popto(s0); plen = pl0;
  }
  // (b) 下への寄り道: 長さ 2k、内側の深さの和 a
#ifdef COUNT
  for (int k = 1; t + 2 * k <= L; k++) {
#else
  for (int k = 1; t + 2 * k + (H - 1) <= L; k++) {
#endif
    int m = k - 1;
    for (int a = m; a <= m * m || (m == 0 && a == 0); a += 2) {
      int s0 = sp, pl0 = plen;
      int tt = t + 2 * k; long AA = A + 1 - a;
      int n = snprintf(path + plen, 64, "[%d,%d]", k, a); plen += n;
      push(key(1, AA - (long)tt));
#ifdef COUNT
      if (W[k][a] == 0) werr = 1;
      at1(tt, AA, c, depth + 1, wt * W[k][a]);
#else
      at1(tt, AA, c, depth + 1);
#endif
      if (found) return;
      popto(s0); plen = pl0;
      if (m == 0) break;
    }
  }
}

#ifdef COUNT
// W[k][a]: 高さ 1 からの寄り道（1 → 0 → … → 0 → 1、内側 2k−1 点は高さ ≤0）で、内側の深さの和が a の本数。
// 区間 {m, m+2, …, m²}（m = k−1）の外に本数が残れば、探索がその寄り道を落としている
int main(int argc, char **argv) {
  L = atoi(argv[1]); H = 1000; HMAXG = 1000;
  static uint64_t P[128][64][4096];   // P[j][d][a]: 0 から j 歩、深さ d、ここまでの深さの和 a（出発点を含む）
  P[0][0][0] = 1;
  for (int j = 0; j < L; j++) for (int d = 0; d < 64; d++) for (int a = 0; a < 4096; a++) {
    uint64_t v = P[j][d][a]; if (!v) continue;
    if (d + 1 < 64 && a + d + 1 < 4096) P[j + 1][d + 1][a + d + 1] += v;
    if (d > 0) P[j + 1][d - 1][a + d - 1] += v;
  }
  for (int k = 1; 2 * k <= L; k++) {
    int m = k - 1; uint64_t all = 0, in = 0;
    for (int a = 0; a < 4096; a++) { W[k][a] = P[2 * m][0][a]; all += W[k][a]; }
    for (int a = m; a <= m * m || (m == 0 && a == 0); a += 2) { in += W[k][a]; if (m == 0) break; }
    if (all != in) printf("範囲の外に寄り道: k=%d 全部 %llu 区間内 %llu\n", k, (unsigned long long)all, (unsigned long long)in);
  }
  sp = 0; plen = 0;
  push(key(1, 0 - 1));
  path[plen++] = '+';
  at1(1, 0, 1, 0, 1);
  if (werr) printf("本数 0 の寄り道を探索した\n");
  for (int h = 2; h < 64; h++) for (int t = 1; t <= L; t++) if (NC[h][t]) printf("N %d %d %llu\n", h, t, (unsigned long long)NC[h][t]);
  return 0;
}
#else
int main(int argc, char **argv) {
  int Hmax = atoi(argv[1]), Lmax = atoi(argv[2]);
  HMAXG = Hmax;
  int Lfrom = 0;   // 5番目の引数: この L から調べる（既知の T を引数で渡すとき）
  if (argc > 4) { NP = atoi(argv[3]); ID = atoi(argv[4]); }
  if (argc > 5) Lfrom = atoi(argv[5]);
  T[0] = 0; T[1] = 1;
  for (H = 2; H <= Hmax; H++) {
    int start = T[H - 1] + 1;
    for (L = start; L <= Lmax; L++) {
      if ((L - H) % 2) continue;
      if (H == Hmax && L < Lfrom) continue;   // 高さ H に届く時刻は H と偶奇がそろう（u_0 = 0 から ±1）
      found = 0; nodes = 0; sp = 0; plen = 0;
      memset(hc, 0, sizeof hc); memset(hk, 0, sizeof hk);
      // u_0 = 0 → 1（時刻 1、A_1 = 0）
      push(key(1, 0 - 1));
      path[plen++] = '+';
      splitctr = 0;
      at1(1, 0, 1, 0);
      fprintf(stderr, "H=%d L=%d %s nodes=%ld\n", H, L, found ? "届く" : "届かない", nodes);
      if (found) { T[H] = L; path[plen] = 0; printf("T(%d) = %d  局（[k,a] は高さ1からの寄り道）: %s\n", H, L, path); fflush(stdout); break; }
    }
    if (!T[H]) { printf("T(%d) > %d\n", H, Lmax); break; }
  }
  return 0;
}
#endif
