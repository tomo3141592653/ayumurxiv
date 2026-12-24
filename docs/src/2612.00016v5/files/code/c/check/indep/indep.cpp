// Independent re-implementation of the relaxed backward search of c/proof.md §1–§4
// (written from proof.md and paper/v4_paper.md only, without reading back/*.cpp, *.h).
//
// Differences in technique (on purpose): no variables. Every part of the walk is concrete:
// explicit heights in [LO, Y+1], deep blocks as moves with concrete (j, b), the yf number f
// concrete. Values are bounded by VMAX/JMAX/BMAX/FMAX; the search is a uniform-cost search
// (buckets by cost) over concrete states with a visited set. No lower bounds of §5, no memory
// of §5.3, no table overflows of (3.8).
//
// Usage: indep REQ FORB Q ORDER [KMAX=12] [VMAX=30] [JMAX=6] [BMAX=25] [FMAX=12] [flags]
//   REQ, FORB, Q: comma lists relative to x, "-" for empty.  ORDER 1 or 2.
//   flags: string of letters: p = yg unit also counted in p (variant), t = print path
// Output: "値 n" (least value < KMAX) or "値 KMAX 以上".
#include <bits/stdc++.h>
using namespace std;

static const int OFF = 8, NH = 16, LO = -5;
static const int16_t UNK = -30000, BIG = 30001;  // BIG: |P| left the bound VMAX (clamped)
static int Y, ORDER, KMAX = 12, VMAX = 30, JMAX = 6, BMAX = 25, FMAX = 12;
static bool inREQ[NH], inFORB[NH], inQ[NH];
static bool Q6;  // -6 in Q
static bool flagYGP = false, flagTrace = false, flagYB = false, flagDy2 = false, flagNoJ2 = false;
static long long cntUnknownA = 0, cntCut = 0;

static inline int I(int h) { return h + OFF; }
static inline bool inInt(int h) { return h >= LO && h <= Y - 1; }
static inline bool isQ(int h) { return h >= -8 && h <= 7 && inQ[I(h)]; }
static inline bool isREQ(int h) { return h >= -8 && h <= 7 && inREQ[I(h)]; }
static inline bool isFORB(int h) { return h >= -8 && h <= 7 && inFORB[I(h)]; }
// P_h is needed for h in [-3, Y+1] (A-charges at h with h-2 >= LO, B-charges at h-2 >= LO)
static inline bool needP(int h) { return h >= LO + 2 && h <= Y + 1; }
// AR is used for q in Q, q >= LO, q+1 <= Y-1
static inline bool arQ(int q) { return isQ(q) && q >= LO && q + 1 <= Y - 1; }

struct Req {
  int8_t L; int16_t V; int8_t B;
  bool operator<(const Req& o) const { return tie(L, V, B) < tie(o.L, o.V, o.B); }
  bool operator==(const Req& o) const { return L == o.L && V == o.V && B == o.B; }
};

struct St {
  int8_t u = 0, H = 0; uint8_t sd = 0;  // current height, step at current time is a down, bound H
  int16_t P[NH]; uint8_t zc[NH];        // P_h (UNK unknown), zero candidate for r_h
  int16_t S[NH]; int8_t W[NH];          // AR: running sum (q - u)^+ since r_{q+2}; W after d_q read (-1: not read)
  uint16_t Bused = 0, D2 = 0;
  uint8_t c[NH], m0[NH], np[NH], p[NH], nd[NH];
  uint8_t nblk = 0, bj[4], bb[4];       // unmarked j>=1 blocks after downs from -5 (only if -6 in Q)
  uint8_t yg = 0, bfree = 0;
  vector<Req> R;
  string path;                          // for tracing only (not in key)
  int16_t gi = 0;                       // guided mode: index into the guide (in key)
  int8_t mk = 0, mv = 0, ml = 0, mj = 0; // last move: kind 0 time / 1 block, height, label (-1 up), j (not in key)
  St() {
    for (int i = 0; i < NH; i++) { P[i] = UNK; zc[i] = 0; S[i] = UNK; W[i] = -1; c[i] = m0[i] = np[i] = p[i] = nd[i] = 0; }
    for (int i = 0; i < 4; i++) bj[i] = bb[i] = 0;
  }
};

static vector<int> required;  // heights whose D_2-down has to be read

static void canon(St& s) {
  for (int h = -8; h <= 7; h++) {
    if (h <= s.u || !needP(h)) { s.P[I(h)] = UNK; s.zc[I(h)] = 0; }
    if (h <= s.u - 2 || !arQ(h) || (s.D2 >> I(h) & 1)) s.S[I(h)] = UNK;  // S_q only while q+2 > u and d_q unread
    if (!inInt(h)) { s.c[I(h)] = s.m0[I(h)] = s.np[I(h)] = s.p[I(h)] = s.nd[I(h)] = 0; }
    else if (!isQ(h - 1)) { s.m0[I(h)] = s.np[I(h)] = s.p[I(h)] = s.nd[I(h)] = 0; }
  }
  if (!Q6) { s.nblk = 0; }
  for (int i = min<int>(s.nblk, 3); i < 4; i++) s.bj[i] = s.bb[i] = 0;
  sort(s.R.begin(), s.R.end());
  s.R.erase(unique(s.R.begin(), s.R.end()), s.R.end());
}

static string key(const St& s) {
  string k;
  k.reserve(256);
  auto put = [&](const void* p, size_t n) { k.append((const char*)p, n); };
  put(&s.u, 1); put(&s.H, 1); put(&s.sd, 1);
  put(s.P, sizeof s.P); put(s.zc, sizeof s.zc); put(s.S, sizeof s.S); put(s.W, sizeof s.W);
  put(&s.Bused, 2); put(&s.D2, 2);
  put(s.c, NH); put(s.m0, NH); put(s.np, NH); put(s.p, NH); put(s.nd, NH);
  put(&s.nblk, 1); put(s.bj, 4); put(s.bb, 4); put(&s.yg, 1); put(&s.bfree, 1);
  for (auto& r : s.R) { put(&r.L, 1); put(&r.V, 2); put(&r.B, 1); }
  put(&s.gi, 2);
  return k;
}

static int boundAt(const St& s, int h, int* sOut = nullptr) {
  int cc = s.c[I(h)] + ((s.yg && h == Y - 1) ? 1 : 0);
  if (!isQ(h - 1)) { if (sOut) *sOut = cc; return cc; }
  int pp = s.p[I(h)] + ((flagYGP && s.yg && h == Y - 1) ? 1 : 0);
  int base = pp + 3 * s.m0[I(h)] + s.nd[I(h)];
  int E = 0;
  if (h == LO && Q6) {  // Lemma W
    int n = s.np[I(h)], g = s.nblk;
    E = max({0, n - 3, g - 1});
  }
  if (arQ(h - 1) && (s.D2 >> I(h - 1) & 1)) {  // Lemma AR
    int Wq = s.W[I(h - 1)];
    E = max(E, max(0, Wq - 4));
  }
  if (sOut) *sOut = base;
  return max(cc - 2, base + E);
}

static int cost(const St& s) {
  int t = 0;
  for (int h = LO; h <= Y - 1; h++) t += boundAt(s, h);
  return t;
}

// Test W (proof.md §4): least number of units for c'(-5) beyond p + 3m_0 + n_d
static int testWUnits(const St& s) {
  int n = s.np[I(LO)], nb = s.nblk, n0 = n - nb;
  int best = INT_MAX;
  // each j>=1 block: 0 out, 1 in, 2 in+valley
  int tot = 1; for (int i = 0; i < nb; i++) tot *= 3;
  for (int code = 0; code < tot; code++) {
    int cc = code, out = 0, nin = 0, inunits = 0, nv = 0; bool ok = true;
    for (int i = 0; i < nb; i++) {
      int ch = cc % 3; cc /= 3;
      if (ch == 0) out++;
      else if (ch == 1) { nin++; inunits += s.bb[i]; }
      else { if (s.bj[i] < 2 || s.bb[i] < 4) ok = false; nv++; nin++; inunits += s.bb[i] - 4; }
    }
    if (!ok || nv > 1) continue;
    for (int k = 0; k <= n0; k++) {  // k single blocks inside
      int units = out + (n0 - k) + max({0, inunits, nin + k - 3});
      best = min(best, units);
    }
  }
  return best;
}

static bool terminal(const St& s) {
  if (!s.R.empty()) return false;
  for (int h : required) if (!(s.D2 >> I(h) & 1)) return false;
  return true;
}

static int terminalValue(const St& s) {
  int cst = cost(s);
  if (!Q6 || s.nblk > 3) return cst;
  int b5;
  boundAt(s, LO, &b5);
  int B0 = cst - boundAt(s, LO) + b5;
  int U = testWUnits(s);
  return max(cst, B0 + min(U, 5));
}

static bool dead(const St& s) {
  for (auto& r : s.R) {
    if (r.L > s.H) return true;
    if (r.V < 0 && s.H <= r.L) return true;
    if (r.B && r.V > 0) return true;
    if (abs(r.V) > VMAX) { cntCut++; return true; }
  }
  for (int h : required) if (!(s.D2 >> I(h) & 1) && h > s.H) return true;
  return false;
}

// contribution of one explicit time at height v prepended before the current time
static void contrib(St& s, int v) {
  vector<Req> nr;
  for (auto r : s.R) {
    r.V += v - r.L;
    if (v == r.L && r.V == 0) continue;  // closed (3.6)
    nr.push_back(r);
  }
  // W of AR grows while the B-request of q is open (t' = closing time, included)
  for (int q = -8; q <= 7; q++) if (arQ(q) && (s.D2 >> I(q) & 1) && s.W[I(q)] >= 0) {
    bool open = false; for (auto& r : s.R) if (r.B && r.L == q) open = true;
    if (open) s.W[I(q)] = min(20, s.W[I(q)] + max(0, q - v));
  }
  s.R = nr;
  for (int h = s.u + 1; h <= 7; h++) if (needP(h) && s.P[I(h)] != UNK && s.P[I(h)] != BIG) {
    s.P[I(h)] += v - (h - 2);
    if (v == h - 2 && s.P[I(h)] == 0) s.zc[I(h)] = 1;
    if (abs(s.P[I(h)]) > VMAX) s.P[I(h)] = BIG;
  }
  for (int q = -8; q <= 7; q++) if (s.S[I(q)] != UNK) s.S[I(q)] = min(60, s.S[I(q)] + max(0, q - v));
  // marking: a time at v gives p to the downs read so far from heights <= v-1
  for (int h = LO; h <= v - 1 && h <= Y - 1; h++) {
    s.p[I(h)] += s.np[I(h)]; s.np[I(h)] = 0;
    if (h == LO) s.nblk = 0;
  }
}

// charge labels: 0 none, 1 A, 2 B, 3 both
static bool applyDown(St& s, int v, int lab, bool followedByDown, int blkJ, int blkB) {
  bool A = lab & 1, B = lab & 2;
  bool D = (lab == 3);
  if (!inInt(v)) {
    // heights above the interval (and below, inside blocks) carry no units: only required D_2-downs
    if (lab != 0 && !(D && isREQ(v))) return false;
  }
  if (B) {
    if (s.Bused >> I(v) & 1) return false;
    if (!D && (isQ(v) || isREQ(v))) return false;  // (3.5)
  }
  if (D) {
    if (s.D2 >> I(v) & 1) return false;
    if (isQ(v)) { if (!followedByDown) return false; }
    else {
      if (followedByDown && !(flagDy2 && ORDER == 2 && v == Y)) return false;  // flag S (variant, as hs): in order 2 d_y may be followed by a down
      if (!isREQ(v) && isFORB(v)) return false;
    }
  }
  // A-charge (3.1)
  if (A && v - 2 >= LO) {
    if (!s.zc[I(v)]) {
      if (s.P[I(v)] == UNK && flagDy2 && ORDER == 2 && v == Y) s.P[I(v)] = 3;  // flag S: as hs, request (y-2, 1) at d_y+1 even when d_y+1 is the start
      if (s.P[I(v)] == UNK) { cntUnknownA++; return false; }
      if (s.P[I(v)] == BIG) { cntCut++; return false; }
      s.R.push_back({(int8_t)(v - 2), s.P[I(v)], 0});
    }
  }
  // B-charge (3.2)
  if (B) {
    int16_t pv = (v + 2 <= 7) ? s.P[I(v + 2)] : UNK;
    if (pv == BIG) { cntCut++; return false; }
    if (pv == UNK) {
      bool ok = (s.bfree && v == Y - 1) || (D && isREQ(v) && v >= Y);  // (1.5) yg / order 2; window of d_y never used
      if (!ok) return false;
    } else if (pv != 0) {
      s.R.push_back({(int8_t)v, pv, 1});
    }  // pv == 0: the down itself is the witness
    s.H = min<int>(s.H, v + 1);
    s.Bused |= 1 << I(v);
  }
  if (D) {
    s.D2 |= 1 << I(v);
    if (arQ(v)) s.W[I(v)] = min<int>(20, s.S[I(v)] == UNK ? 0 : s.S[I(v)]);
  }
  if (inInt(v)) {
    static const int units[4] = {4, 1, 1, 0};
    s.c[I(v)] += units[lab];
    if (lab == 0) s.m0[I(v)]++;
    s.np[I(v)]++;
    if (lab == 2) s.nd[I(v)] = 1;
    if (v == LO && Q6 && blkJ >= 1) {
      if (s.nblk < 3) { s.bj[s.nblk] = blkJ; s.bb[s.nblk] = blkB; }
      if (s.nblk < 200) s.nblk++;  // exact count; (j, b) kept for the first 3 (Test W needs no more)
    }
  }
  return true;
}

static bool openB(const St& s, int& L) {
  for (auto& r : s.R) if (r.B) { L = r.L; return true; }
  return false;
}

static void succ(const St& s, vector<St>& out) {
  int L;
  bool hasB = openB(s, L);
  int u = s.u;
  // up move: prepend a time at u-1 (step up into u)
  if (u - 1 >= LO && (!hasB || (u == L + 1))) {
    St t = s;
    contrib(t, u - 1);
    if (needP(u)) { t.P[I(u)] = 1; t.zc[I(u)] = 0; }
    if (arQ(u - 2) && !(t.D2 >> I(u - 2) & 1)) t.S[I(u - 2)] = 0;
    t.u = u - 1; t.sd = 0; t.mk = 0; t.mv = u - 1; t.ml = -1;
    if (flagTrace) t.path += " " + to_string(u - 1);
    canon(t);
    if (!dead(t)) out.push_back(move(t));
  }
  // down move: prepend a time at u+1 (down from u+1)
  if (u + 1 <= s.H && (!hasB || u == L)) {
    for (int lab = 0; lab < 4; lab++) {
      St t = s;
      contrib(t, u + 1);
      if (!applyDown(t, u + 1, lab, s.sd, 0, 0)) continue;
      t.u = u + 1; t.sd = 1; t.mk = 0; t.mv = u + 1; t.ml = lab;
      if (flagTrace) t.path += " " + to_string(u + 1) + "nabd"[lab];
      canon(t);
      if (!dead(t)) out.push_back(move(t));
    }
  }
  // deep block + the down from -5 before it
  if (u == LO && !hasB) {
    for (int j = 0; j <= JMAX; j++) for (int b = j; b <= (flagNoJ2 && j >= 2 ? BMAX : min(j * j, BMAX)); b += 2) {
      if (j == 1 && b != 1) continue;
      St t0 = s;
      int n = 2 * j + 1;
      for (auto& r : t0.R) r.V += n * (-6 - r.L) - b;
      for (int q = -8; q <= 7; q++) if (arQ(q) && (t0.D2 >> I(q) & 1) && t0.W[I(q)] >= 0) {
        bool open = false; for (auto& r : t0.R) if (r.B && r.L == q) open = true;
        if (open) t0.W[I(q)] = min(20, t0.W[I(q)] + n * (q + 6) + b);
      }
      for (int h = LO + 1; h <= 7; h++) if (needP(h) && t0.P[I(h)] != UNK && t0.P[I(h)] != BIG) {
        t0.P[I(h)] += n * (-6 - (h - 2)) - b;
        if (abs(t0.P[I(h)]) > VMAX) t0.P[I(h)] = BIG;
      }
      for (int q = -8; q <= 7; q++) if (t0.S[I(q)] != UNK) t0.S[I(q)] = min(60, t0.S[I(q)] + n * (q + 6) + b);
      bool fd = (j >= 1);
      for (int lab = 0; lab < 4; lab++) {
        St t = t0;
        t.u = -6;
        contrib(t, LO);
        if (!applyDown(t, LO, lab, fd, j, b)) continue;
        t.u = LO; t.sd = 1; t.mk = 1; t.mv = LO; t.ml = lab; t.mj = j;
        if (flagTrace) t.path += " [" + to_string(j) + "," + to_string(b) + "] -5" + "nabd"[lab];
        canon(t);
        if (!dead(t)) out.push_back(move(t));
      }
    }
  }
}

static vector<int> parseList(const string& a) {
  vector<int> v;
  if (a == "-") return v;
  stringstream ss(a); string x;
  while (getline(ss, x, ',')) v.push_back(stoi(x));
  return v;
}

// ---- iterative deepening with a table of visited states (128-bit hashes) ----
struct HT {
  vector<uint64_t> a, b; size_t mask = 0, n = 0;
  void init(int lg) { a.assign((size_t)1 << lg, 0); b.assign((size_t)1 << lg, 0); mask = ((size_t)1 << lg) - 1; n = 0; }
  void clear() { fill(a.begin(), a.end(), 0); fill(b.begin(), b.end(), 0); n = 0; }
  bool insert(uint64_t x, uint64_t y) {  // true if new
    if (x == 0) x = 1;
    size_t i = x & mask;
    while (a[i]) { if (a[i] == x && b[i] == y) return false; i = (i + 1) & mask; }
    if (++n > mask * 7 / 10) { fprintf(stderr, "table full\n"); exit(4); }
    a[i] = x; b[i] = y; return true;
  }
} ht;
static inline uint64_t mix(uint64_t z) { z += 0x9e3779b97f4a7c15ULL; z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
struct Tok { int kind, h, lab, j; };  // kind 0 time (lab -1: up step), 1 block (j 0, 1, 2 = any >= 2)
static vector<Tok> guide; static bool guided = false;
static bool flagR = false;
static string reqStr(const St& t) { string r = "{"; for (auto& q : t.R) r += "(" + to_string(q.L) + "," + to_string(q.V) + (q.B ? "B" : "") + ")"; return r + "}"; }
static bool guideStep(const St& s, St& t) {  // false: move not allowed by the guide
  if (!guided) return true;
  if (flagR) t.path += reqStr(t);
  int gi = s.gi;
  if (gi < (int)guide.size()) {
    const Tok& g = guide[gi];
    if (g.kind == 0 && t.mk == 0 && t.mv == g.h && t.ml == g.lab) { t.gi = gi + 1; return true; }
    if (g.kind == 1 && t.mk == 1 && gi + 1 < (int)guide.size() && (g.j == 2 ? t.mj >= 2 : t.mj == g.j) && t.ml == guide[gi + 1].lab) { t.gi = gi + 2; return true; }
  }
  // free part at the start: walk in the high region (heights >= Y-1), downs there uncharged
  if (gi == 0 && t.mk == 0 && t.mv >= Y - 1 && (t.ml == -1 || (t.ml == 0 && t.mv >= Y) || (t.ml == 3 && t.mv == Y && ORDER == 2))) { t.gi = 0; return true; }
  return false;
}
static int K, foundVal, maxGi = -1; static string maxGiDump; static string foundPath; static long long nodes; static bool verbose = false;
static bool dfs(St& s) {
  string k = key(s);
  uint64_t x = 0x12345, y = 0x6789a;
  for (size_t i = 0; i < k.size(); i += 8) {
    uint64_t w = 0; memcpy(&w, k.data() + i, min<size_t>(8, k.size() - i));
    x = mix(x ^ w); y = mix(y + w * 0x9fb21c651e98df25ULL + i);
  }
  if (!ht.insert(x, y)) return false;
  nodes++;
  if (guided && s.gi > maxGi) { maxGi = s.gi; maxGiDump = s.path + " | u=" + to_string(s.u) + " H=" + to_string(s.H) + " R:";
    for (auto& r : s.R) maxGiDump += " (" + to_string(r.L) + "," + to_string(r.V) + (r.B ? ",B)" : ",A)");
    maxGiDump += " P:"; for (int h = -3; h <= Y + 1; h++) maxGiDump += " " + (s.P[I(h)] == UNK ? string("?") : s.P[I(h)] == BIG ? string("big") : to_string(s.P[I(h)]));
    maxGiDump += " zc:"; for (int h = -3; h <= Y + 1; h++) maxGiDump += to_string(s.zc[I(h)]);
    maxGiDump += " cost " + to_string(cost(s)); }
  if (terminal(s)) {
    int v = terminalValue(s);
    if (v < K) { foundVal = v; foundPath = s.path + (guided ? " [guide " + to_string(s.gi) + "/" + to_string(guide.size()) + "]" : ""); return true; }
    return false;
  }
  vector<St> out;
  succ(s, out);
  int c0 = cost(s);
  for (auto& t : out) {
    if (!guideStep(s, t)) continue;
    int c = cost(t);
    if (c < c0) { fprintf(stderr, "cost decreased %d -> %d\n", c0, c); exit(2); }
    if (c < K && dfs(t)) return true;
  }
  return false;
}

int main(int argc, char** argv) {
  if (argc < 5) { fprintf(stderr, "usage: indep REQ FORB Q ORDER [KMAX VMAX JMAX BMAX FMAX flags]\n"); return 1; }
  auto req = parseList(argv[1]), forb = parseList(argv[2]), q = parseList(argv[3]);
  ORDER = atoi(argv[4]);
  if (argc > 5) KMAX = atoi(argv[5]);
  if (argc > 6) VMAX = atoi(argv[6]);
  if (argc > 7) JMAX = atoi(argv[7]);
  if (argc > 8) BMAX = atoi(argv[8]);
  if (argc > 9) FMAX = atoi(argv[9]);
  int lg = 24;
  if (argc > 10) { string f = argv[10]; flagYGP = f.find('p') != string::npos; flagYB = f.find('B') != string::npos; flagDy2 = f.find('S') != string::npos; flagTrace = f.find('t') != string::npos; verbose = f.find('v') != string::npos; flagR = f.find('r') != string::npos; flagNoJ2 = f.find('J') != string::npos; }
  if (argc > 11) lg = atoi(argv[11]);
  int KMIN = 1;
  if (argc > 12) KMIN = atoi(argv[12]);  // first target tried (a failure at K=KMIN shows value >= KMIN only within the bounds)
  ht.init(lg);
  string initCase;
  if (getenv("GUIDE")) {  // GUIDE="y -2 -3 -4 -3d ... [~] -5a" as printed by hs (labels u/a/b/d)
    guided = true; stringstream gs(getenv("GUIDE")); string w;
    gs >> initCase;
    while (gs >> w) {
      if (w[0] == '^') {  // only the first high block of order 2 (the one that ends with the start) is supported
        if (!guide.empty() || ORDER != 2) { fprintf(stderr, "guide: high block token %s not supported here\n", w.c_str()); return 5; }
        continue;
      }
      if (w == ".") guide.push_back({1, 0, 0, 0});
      else if (w == "[1]") guide.push_back({1, 0, 0, 1});
      else if (w == "[~]") guide.push_back({1, 0, 0, 2});
      else {
        int lab = -1; char c = w.back();
        if (strchr("uabd", c)) { lab = string("uabd").find(c); w.pop_back(); }
        guide.push_back({0, stoi(w), lab, 0});
      }
    }
  }
  Y = *max_element(req.begin(), req.end());
  for (int h : req) inREQ[I(h)] = 1;
  for (int h : forb) inFORB[I(h)] = 1;
  for (int h : q) inQ[I(h)] = 1;
  Q6 = isQ(-6);
  for (int h : q) if (h >= LO) required.push_back(h);
  for (int h : req) required.push_back(h);

  vector<St> init;
  if (ORDER == 1) {
    St s; s.u = Y; s.sd = 1; s.D2 |= 1 << I(Y); s.Bused |= 1 << I(Y);
    s.R.push_back({(int8_t)(Y - 2), 3, 0});
    { St t = s; t.H = Y + 1; t.path = "y"; t.bfree = flagYB; init.push_back(t); }  // r = f_{y+1}-1 before the start (flag B: B at y-1 with unknown P_{y+1} unconditioned, variant)
    { St t = s; t.H = Y; t.yg = 1; t.bfree = 1; t.path = "yg"; init.push_back(t); }  // (1.5) yg
    for (int f = 0; f <= FMAX; f++) { St t = s; t.H = Y; t.P[I(Y + 1)] = f + 2; t.path = "yf" + to_string(f); init.push_back(t); }
  } else {
    int a = Y - 1;
    if (!isQ(a) && (isREQ(a) || !isFORB(a))) {
      St s; s.u = a; s.sd = 1; s.H = Y; s.D2 |= 1 << I(a); s.Bused |= 1 << I(a); s.bfree = 1;
      s.R.push_back({(int8_t)(a - 2), 3, 0});  // A-charge of the start
      if (inInt(a)) { s.np[I(a)]++; }
      if (find(required.begin(), required.end(), a) == required.end()) required.push_back(a);
      s.path = "y'";
      init.push_back(s);
    }
  }
  if (guided) {
    vector<St> keep;
    for (auto& s : init) if (s.path == initCase || (initCase == "yf" && s.path.rfind("yf", 0) == 0)) keep.push_back(s);
    init = keep;
  }
  for (auto& s : init) canon(s);
  long long nodesAll = 0;
  int found = -1;
  for (K = KMIN; K <= KMAX; K++) {
    ht.clear(); nodes = 0;
    bool ok = false;
    for (auto& s : init) {
      if (dead(s) || cost(s) >= K) continue;
      St t = s;
      if (dfs(t)) { ok = true; break; }
    }
    nodesAll += nodes;
    if (verbose) fprintf(stderr, "  K=%d 節点 %lld\n", K, nodes);
    if (ok) { found = foundVal; break; }
  }
  if (found >= 0)
    printf("REQ=%s FORB=%s Q=%s 順%d 値 %d 節点 %lld A不明 %lld 打切 %lld%s%s\n", argv[1], argv[2], argv[3], ORDER, found, nodesAll, cntUnknownA, cntCut,
           flagTrace ? " 道 " : "", flagTrace ? foundPath.c_str() : "");
  else
    printf("REQ=%s FORB=%s Q=%s 順%d 値 %d 以上 節点 %lld A不明 %lld 打切 %lld\n", argv[1], argv[2], argv[3], ORDER, KMAX, nodesAll, cntUnknownA, cntCut);
  if (guided) fprintf(stderr, "guide: furthest %d/%zu: %s\n", maxGi, guide.size(), maxGiDump.c_str());
  if (found >= 0 && found != K - 1 && K > KMIN) { fprintf(stderr, "inconsistent: value %d found at K=%d\n", found, K); return 3; }
  return 0;
}
