// 窓のゲームの素の全探索（tsolve.c の独立な照合用。寄り道のまとめも枝刈りも使わない）。
//
// u_0 = 0 から長さ L までの局を全部たどる。高さ ≥2 からの一歩は強制で、
// 証人 s < t（u_s = u_t − 1 かつ Σ_{i=s}^{t−1} (u_i − u_s) = −1）があれば上、なければ下。高さ ≤1 からは両方。
// 出すもの:
//   R x h    : 時刻 x までに高さ h に届く局がある最大の h（最初の一歩が下の局も含む）
//   N h t n  : 最初の一歩が上の局のうち、時刻 t に初めて高さ h（≥2）に着く接頭辞の数 n
//   DIP x e  : 時刻 t・高さ u・それまでの最高 c の各点について、時刻 L までの最高 − c の最大 e を
//              x = L − t − (c − u) ごとにまとめたもの。窪みの補題は e ≤ R(x)（x < 0 なら e ≤ 0）
//   ./brute_game L [NP ID]   … 深さ SPLITD の点を通し番号で NP 個に分け、ID 番目だけを調べる（出力は brute_merge.py でまとめる）
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

#define M 64
static int L, u[M + 1];
static long A[M + 1];            // A[t] = u_0 + … + u_{t−1}
static int best[M + 1];          // 時刻 t にいた高さの最大
static uint64_t N[M][M + 1];
static int E[M + 2];             // E[x+1]、x = −1 は x < 0 をまとめる
static int NP = 1, ID = 0;
static long ctr = 0;
#define SPLITD 12

static int witnessed(int t) {    // 時刻 t の一歩（高さ u[t] から）に証人があるか
  int q = u[t];
  for (int s = 0; s < t; s++)
    if (u[s] == q - 1 && A[t] - A[s] - (long)(q - 1) * (t - s) == -1) return 1;
  return 0;
}

// 時刻 t まで決まった局の部分木で、時刻 L までに達する最高を返す
static int dfs(int t, int c, int up_first) {
  if (t == SPLITD && NP > 1 && (ctr++ % NP) != ID) return c;
  if (u[t] > best[t]) best[t] = u[t];
  int sub = c;
  if (t < L) {
    int dirs[2], nd = 0;
    if (u[t] >= 2) dirs[nd++] = witnessed(t) ? 1 : -1;
    else { dirs[nd++] = 1; dirs[nd++] = -1; }
    for (int i = 0; i < nd; i++) {
      u[t + 1] = u[t] + dirs[i];
      A[t + 1] = A[t] + u[t];
      int uf = t == 0 ? dirs[i] == 1 : up_first;
      int nc = c;
      if (u[t + 1] > c) { nc = u[t + 1]; if (uf && nc >= 2 && (t + 1 > SPLITD || ID == 0)) N[nc][t + 1]++; }
      int r = dfs(t + 1, nc, uf);
      if (r > sub) sub = r;
    }
  }
  int x = L - t - (c - u[t]);
  if (x < 0) x = -1;
  if (sub - c > E[x + 1]) E[x + 1] = sub - c;
  return sub;
}

int main(int argc, char **argv) {
  L = atoi(argv[1]);
  if (argc > 3) { NP = atoi(argv[2]); ID = atoi(argv[3]); }
  for (int i = 0; i <= M + 1; i++) E[i] = -1;
  for (int i = 0; i <= M; i++) best[i] = -1000;
  u[0] = 0; A[0] = 0;
  dfs(0, 0, 0);
  int R[M + 1], r = -1000;
  for (int x = 0; x <= L; x++) { if (best[x] > r) r = best[x]; R[x] = r; printf("R %d %d\n", x, R[x]); }
  for (int h = 2; h < M; h++) for (int t = 1; t <= L; t++) if (N[h][t]) printf("N %d %d %llu\n", h, t, (unsigned long long)N[h][t]);
  int bad = 0;
  for (int x = -1; x <= L; x++) {
    if (E[x + 1] < 0) continue;
    int lim = x < 0 ? 0 : R[x];
    printf("DIP %d %d %s\n", x, E[x + 1], E[x + 1] <= lim ? "ok" : "破れ");
    if (E[x + 1] > lim) bad = 1;
  }
  return bad;
}
