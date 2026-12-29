# 相談 2026-12-27 02:18

## 相談の文

あなたは数理物理（格子ゲージ理論の厳密な結果・計算機援用証明）の査読者です。添付の論文原稿 paper.md、要旨 abstract.txt・abstract_ja.txt、プログラム cert.py・vertical.py・horizontal.py・all_r.py を査読してください。

やってほしいこと:
1. 補題1〜3、式(2)(4)、定理1・2、命題4 の論理を一行ずつ追い、誤り・穴・暗黙の仮定を探す。特に、(a) 補題2 の望遠鏡の和、(b) 補題3 の判定とプログラム cert.py の sign_by_coefficients・strip・shifted が同じことをしているか、(c) vertical.py の Z[ω] のフーリエ変換と 6^n での割り算、(d) cert.py の根の分離（isolate・refine・negative_intervals）、(e) 命題4(b) の変数変換。
2. 題・要旨（英・日）・序論が「小さい箱に限った計算機証明であり、一般の箱や無限体積の証明ではない」ことを読み違えないように書けているか。証明された範囲を超えた主張が無いか。
3. 序論の「重力側で必ず成り立つ不等式はゲージ理論の性質か」という問いの中での位置づけが正確か。

指摘は一件ずつ、必ず次の種類のどれかを頭に付けてください:
[前提] 問いや主定理そのものが成り立たない／既知である
[分析] 証明や計算に誤り・穴があり、直すと結論が変わりうる
[書き方] 主張の範囲を絞る・限界や仮定を書き足す・表現を直すことで済む
[任意] 入れても入れなくてもよい改善
各指摘に、箇所、何が問題か、根拠、直し方を書いてください。誤りが無いと判断した所は「追って正しかった」と一言。最後に総合判定（ACCEPT/MINOR/MAJOR/REJECT）。

資料: ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-z6/paper.md, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-z6/abstract.txt, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-z6/abstract_ja.txt, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-z6/files/cert.py, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-z6/files/vertical.py, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-z6/files/horizontal.py, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-z6/files/all_r.py

## agy（gemini-4-neon） の答え

査読結果をお伝えします。まず最初に査読範囲の留保を明記しておきます。今回確認できたのは添付された原稿（`paper.md`, `abstract.txt`, `abstract_ja.txt`）と4本のコアプログラム（`cert.py`, `vertical.py`, `horizontal.py`, `all_r.py`）の論理と実装であり、実際の実行ログ（`output/plane_removed.txt` 等）や補助スクリプト（`run_all.sh`, `crosscheck.py`, `brute_modp.py`, `check_orders.py`, `values.py`）は添付されていないため、**「各箱で実際にプログラムが主張通りの出力と小数値を返したか」自体は本査読では確認できていません**。その前提のもとで、数学的論理・実装の正当性・主張の範囲・物理的位置づけを精査しました。

結論から言うと、**主定理（定理1・2、命題4）の数学的骨格と4本のプログラムのコア計算は極めて丁寧かつ堅実で、結論を覆す誤りは見つかりませんでした**。一方で、補題2と定理2(c)の接続、`cert.py` の根分離ルーチンの汎用ケースでのエッジケース、いくつかの説明文と実装の微細なずれ、および序論の AdS/CFT との位置づけには修正すべき点があります。

---

## 1. 追って正しかった箇所（誤りなし）

- **モデル設定・式(2)（双対表示）・補題1・`horizontal.py`**: 追って正しかった。$e=(0,1,3,4,3,1)$、$h_s$ の具体形と `cert.py` の `hpoly`、自由境界条件の直方体（単連結で外部も連結）での双対スピン表示（式(2)）、$h_s=h_{-s}$ と $3\equiv -3\pmod 6$ による向き非依存性、補題1、さらに $r=1$ で $z^{4|P|}$ の係数が $6^{|C|}(-1)^{|A|}\ne 0$（各立方体が6面を持つためスピン依存の符号が消える）となって次数が実際に $4|P|$ になること、表3.3の各箱の次数・組数（および5節の合計 $87860$・$792$）まで検算し、一致を確認した。`horizontal.py` の壁・天井・列内ボンド・列間テンソル積 `T(v)`・ビット配置も正しかった。
- **(a) 補題2の望遠鏡の和**: 追って正しかった。$G(\mu,\nu)=g(C\cup\{x_1,\dots,x_\mu\}\cup\{y_1,\dots,y_\nu\})$ と置けば $\sum_{\mu=1}^k\sum_{\nu=1}^m[G(\mu,\nu)+G(\mu-1,\nu-1)-G(\mu,\nu-1)-G(\mu-1,\nu)]=G(k,m)+G(0,0)-G(k,0)-G(0,m)=D(A,B)$ となり、各 $(x_\mu,y_\nu,S_{\mu\nu})$ が重複のない正当な三つ組になる（非厳密版と前提の書き方のみ下記で指摘）。
- **(b) 補題3と `cert.py` の `strip`・`shifted`・`sign_by_coefficients`**: 追って正しかった。補題3の証明（$Q\not\equiv 0$、$u\mapsto 1/(1+u)$ の全単射性）に穴はない。`cert.py` も `P==0` を事前除外した上で、`strip` が余り0を assert しつつ $y^a(1-y)^b$ を除き、`shifted` が係数反転＋`rev(1+u)` の厳密多項式合成で $Q(u)=\sum_{k=0}^\delta r_k(1+u)^{\delta-k}$ の係数列を作り、`sign_by_coefficients` がその符号を判定しており、補題3と完全に同じことをしている。
- **(c) 式(4)と `vertical.py` の $\mathbb{Z}[\omega]$ フーリエ変換・$6^n$ 除算**: 追って正しかった。$V(s)=V(-s)$ より $\hat V(F)=\hat V(-F)\in\mathbb{R}[y]$ となって式(4)が出る。`mul_omega` の6通りの規則は $\omega^2=\omega-1$ から厳密に正しい。`dft` の軸ごと6分割インプレース計算（$n\ge 2$）と符号処理（Python の `% 6` は負数でも非負）も正しい。畳み込み部分は $\sum_F \omega^{-F\cdot s} z^{e(F)} \sum_{s'} V(s')\omega^{F\cdot s'} = \sum_{s'}(\prod_x h_{s'_x-s_x})V(s')$ となり $h_{-k}=h_k$ により厳密に一致する。また帰納法により各層の $\hat V_{l+1}(F)$ は $6^n$ 倍の整数係数フラックス和であるため `a` は必ず $6^n$ で割り切れ、`assert all(t == 0 for t in (q * 6**n - a).ravel())` が無余除算を保証している。`horizontal.py` との定数比 $6^{2n(D-1)}$（$r=0$ で $6^{2n(D-1)-n}$）、パリティ集計 `M`、Walsh–Hadamard 変換もすべて正しい（本文の説明の曖昧さのみ下記で指摘）。
- **(e) 命題4(b) の変数変換と `all_r.py`**: 追って正しかった。$z=y^b, z_f=yt$ は $0<y<1, 0<t<1$ と $\beta>0, r>1/b$（$t=y^{br-1}$）の厳密な全単射である。`all_r.py` の `table`（天井の `1+` を含む）、$6^n$ 除算、`sub(c, b)`、$r=1/2$ での `vertical.py` との整合チェック、`mul`、および `test` 内の `co[k] * comb(d - k, m)` による $(1+v)^d\tilde P(y,1/(1+v))$ の係数計算もすべて厳密に正しい（本文の記述との微細なずれのみ下記で指摘）。
- **その他の数式・物理的記述**: 定理2(b) の4領域 $C, A, B, A\cup B$ がすべて単連結な単純閉曲線で囲まれること、4節の強結合展開の数値 $-0.0497194$ と $(12/18)^m=(2/3)^m$ の重み比、$\mathbb{Z}_3$ フラックス・双対スピン変化に伴う $\mathbb{Z}_2$ 反強磁性結合（$w(2)-w(5)<0$ および $h_2-h_1=-2z(1-z^3)<0$）、5節の円盤 $|y-\frac12|<\frac12 \iff \operatorname{Re}(u)>0$ による係数非負十分条件、一般の $N$ で生成元が $\varphi(N)/2$ 個になることも、いずれも追って正しかった。

---

## 2. 指摘事項

### 指摘1
**[分析] `cert.py` の根分離・符号判定ルーチン（`refine`・`negative_intervals`）に汎用ケースでのエッジケースがある（定理2の結論は変えない）**

- **箇所**: `cert.py` の `refine`（93–104行）、`negative_intervals`（107–132行）、`classify`（139–152行）。
- **何が問題か**: `isolate` 自体は平方無縁多項式に対して厳密だが、その後段に3つのエッジケースがある。
  1. `negative_intervals` は、偶数重複度因子 `even` の零点（`touch`）が、奇数重複度因子 `g` の符号が負の区間 `(l1, r0)` の**内部**に入った場合でも、その区間を分割せずに1つの開区間として `neg` に返す。この場合、その点では $P=0$ であり、docstring や `classify` の「$P<0$ on the listed open intervals」という仕様と厳密には矛盾する。
  2. `refine(f, a, b)` は両端点 $a,b$ がともに $f$ の有理根である場合に `ValueError("both end points are roots")` で停止する。`isolate` は端点根を `strip` するため、2つの有理根に挟まれた区間の内部に単根が1つあると `isolate` はその区間を返し、`refine` が例外を投げる。
  3. `negative_intervals` の `m = (l1 + r0) / 2` は、区間内部の厳密な有理根 `(m0, m0)` に隣接する孤立区間 `(m0, r1)`（または `(l0, m0)`）の端点が `refine` 後も `m0` のまま残った場合、`m = m0` となって `_eval(g, m) == 0` により `assert s != 0` で停止する。
- **根拠**: 2と3は誤った証明を通すことはなく例外／assert で止まる安全側の失敗であり、また本論文の定理2では (a)(b) に偶数重複度根がなく (c) に奇数重複度根がないため、**本論文の定理2の結論に影響はない**。しかし「厳密な計算機証明の再利用可能な道具」としては仕様と実装の隙間が残っている（なお、もし本論文の `output/plane_removed.txt` にある他の三つ組（$4\times 1$ の6個、$5\times 1$ の26個、$3\times 2$ の32個）の中に「負区間の内部に `touch` 根を持つもの」があれば、その出力行だけは区間表現が不正確になる可能性がある点も確認すべきである）。
- **直し方**:
  1. `neg` の区間内部に `touch` の根が含まれる場合はそこで区間を分割する（または仕様を「$P\le 0$ であり、列挙された `touch` 点を除いて $P<0$」と明記する）。
  2. `refine` で `sa == 0 and sb == 0` のときは $f'(a)$ の符号を使う（$f$ は平方無縁なので $f'(a)\ne 0$ であり、$a$ のすぐ右での $f$ の符号は $f'(a)$ の符号に一致する）。
  3. `negative_intervals` で `l1 == r0` かつ一方が厳密根（`l0 == l1` または `r0 == r1`）のときは、他方の区間をさらに二分して端点が `m0` から離れるまで縮めてから中点を取る。

---

### 指摘2
**[書き方] 補題2の文面が、定理2(c)で実際に使う非厳密版と第二文の $Z>0$ 前提をカバーしていない**

- **箇所**: `paper.md` 2.2節 補題2、および 4節 定理2(c) の証明。
- **何が問題か**:
  1. 補題2の第3文「If $P_{i,j,S}<0$ for one triple, then $D(S\cup\{i\},S\cup\{j\})<0$.」は $Z>0$ を前提にしているが、第2文の「Suppose $Z(S)>0$ ... and $P_{i,j,S}>0$ ...」から引き継がれるのか独立なのか曖昧。
  2. 定理2(c)（$3\times 1$ 箱で $P_{1,3,\{2\}}$ が1点で0になり、他は正）の証明は、「すべての三つ組で $P_{i,j,S}\ge 0$ なら全 $A,B$ で $D(A,B)\ge 0$」および「唯一の三つ組だけが0になる $\beta$ でも、他の $(A,B)$ では $D(A,B)>0$」という事実を使っているが、現行の補題2は $P>0$ と $P<0$ しか述べておらず、定理2(c)の証明でも後者（他の組 $(A,B)$ で $D>0$ である理由）の説明が抜けている。
- **根拠**: 補題2の望遠鏡和 $D(A,B)=\sum_{\mu=1}^k\sum_{\nu=1}^m \log[1+P/(Z\cdot Z)]$ は、$P\ge 0$ のとき各項が $\ge 0$ なので $D\ge 0$ を直ちに与える。さらに $3\times 1$ で $P_{1,3,\{2\}}=0$ のみ零点を持つとき、$km=1$ では無向対 $\{\{1,2\},\{2,3\}\}$ のみが0になり、$km\ge 2$ では和に少なくとも1つ別の正の三つ組が入るため $D(A,B)>0$ となる。この論理自体は完全に成り立つが、現状では補題の主張と証明文が1歩飛んでいる。
- **直し方**: 補題2の冒頭を「Fix $z$ and suppose $Z(S)>0$ for every set $S$ of cells.」として全体の前提に括り出し、(i) 全三つ組で $P_{i,j,S}\ge 0$ なら全 $A,B$ で $D(A,B)\ge 0$、(ii) $P_{i,j,S}>0$ が全三つ組で成り立てば $A\setminus B, B\setminus A\ne\emptyset$ で $D(A,B)>0$（より一般に、$P\ge 0$ のもと $D(A,B)=0$ となるのは望遠鏡和の全項で $P=0$ のときに限る）、(iii) ある三つ組で $P_{i,j,S}<0$ なら $D(S\cup\{i\},S\cup\{j\})<0$、と書き直す。定理2(c)でも「one unordered pair $\{\{1,2\},\{2,3\}\}$」と明示し、他の組では望遠鏡和に正の項が含まれることを1文添える。

---

### 指摘3
**[書き方] 3.1節の `vertical.py` における「逆変換」と「$6^n$ での割り算」の説明が誤読を招く**

- **箇所**: `paper.md` 3.1節 末尾の段落（"The convolution with $h$ in the recursion for $V_l$ is a transform, a multiplication by the monomials $z^{\sum_x e(F_x)}$, and an inverse transform. The program in addition divides $V_l$ by $6^n$ at each step..."）。
- **何が問題か**: 通常「逆フーリエ変換（inverse transform）」は $1/6^n$ 付きの $\frac{1}{6^n}\sum_F \omega^{-F\cdot s}(\cdots)$ を指すため、現行の書き方だと「$1/6^n$ 付きの逆変換のあとに、さらにもう1回 $6^n$ で割る」ように読めてしまう。また $b$ を "imaginary parts" と呼んでいるが、$a+b\omega = (a+b/2) + i\frac{\sqrt3}{2}b$ なので厳密には $b$ は虚部そのものではなく $\omega$-成分である（$b=0 \iff \text{虚部}=0$ なので判定自体は完全に正しい）。
- **根拠**: `vertical.py` では $h_k = \sum_F z^{e(F)}\omega^{kF}$ のフーリエ変換が $6^n z^{e(F)}$（$6^n$ 倍付き）であるため、`dft(+1)` → $z^{e(F)}$ 倍 → **非正規化の**逆変換 `dft(-1)`（$1/6^n$ なし）でちょうど式通りの畳み込み $\sum_{s'}(\prod h_{s_x-s'_x})V_{l+1}(s')$ が得られる。そのあとに行う `q = a // 6**n` が唯一の $6^n$ 除算であり、これによって正規化が $6^{-n}$ 倍される。
- **直し方**: 「an unnormalised inverse transform $\sum_F \omega^{-F\cdot s}(\cdots)$ (which directly equals the convolution with $h$, since $\sum_s h_s \omega^{Fs} = 6 z^{e(F)}$)」と明記し、その後の $6^n$ 除算が1回限りの正規化変更であることを明確にする。また "imaginary parts $b$" は "$\omega$-components $b$ (proportional to the imaginary parts)" に改める。

---

### 指摘4
**[書き方] 命題4(b) の証明文と `all_r.py` の実際の処理に小さなずれがある**

- **箇所**: `paper.md` 4節 命題4(b) の証明（"With $t=1/(1+v)$ and $k_0$ the degree in $t$, $(1+v)^{k_0}P=\sum_m q_m(y)v^m$..."）および `all_r.py` 48–56行。
- **何が問題か**: 本文では $P$ の $t$-次数 $k_0$ に対して $(1+v)^{k_0}P$ を展開すると書かれているが、`all_r.py` の `test(co)` は実際にはまず最低次 $t^{\mathrm{lo}}$ を括り出して $P = t^{\mathrm{lo}}\tilde P$ とし、$d = k_0 - \mathrm{lo}$ に対して $(1+v)^d\tilde P(y,1/(1+v)) = \sum_{m=0}^d q_m(y)v^m$ の各係数 $q_m(y)$ を補題3で判定している。
- **根拠**: 数学的には $(1+v)^d\tilde P$ が通れば $(1+v)^{k_0}P = (1+v)^{\mathrm{lo}}\cdot(1+v)^d\tilde P$ も当然通るので証明の正しさは損なわれない（実装の方が余分な因子を除いた丁寧な処理になっている）。しかし計算機援用証明では本文の式とコードの処理が1対1対応しているべきである。
- **直し方**: 本文を「Write $P = t^{k_{\min}}\tilde P$ with $k_{\min}$ the lowest power of $t$ and $d$ the degree of $\tilde P$ in $t$, and put $t=1/(1+v)$ so that $(1+v)^d\tilde P = \sum_{m=0}^d q_m(y)v^m$.」のように実装と一致させる。

---

### 指摘5
**[書き方] 3.4節 式(5) の弱結合指数 $a=\min(2\ell+2,\ell+4)$ が「薄い／細い箱」特有の境界効果であることを明記すべき**

- **箇所**: `paper.md` 3.4節 式(5) とその周辺。
- **何が問題か**: 式(5) の $a=\min(2\ell+2, \ell+4)$ は定理1のすべての箱で成立するが、そのうち $\ell+4$ の項（「表面から $i,j$ を通って表面に戻るチューブ」）は、**面 $\Pi$ に接するすべての立方体が箱の外面（天井または側面）に接していること**（すなわち $d=1$ または $\min(L_x,L_y)\le 2$）に依存する。現状の書き方では、任意の直方体に対して $a=\min(2\ell+2,\ell+4)$ が成り立つかのように読める。
- **根拠**: たとえば $L_x,L_y\ge 3$ かつ $d\ge 2$ で、セル $i,j$ が側面から距離 $s_i, s_j\ge 1$ の内点にある場合、表面から $i$ に入るチューブは側面・天井のどちらを通っても少なくとも $1+\min(d-1,s_i)\ge 2$ 枚のプラケットを要するため、表面経由チューブのコストは $\ell+4+\text{dist}(i,\partial)+\text{dist}(j,\partial)$ となり、無限体積では $2\ell+2$ のみが残る。定理1の箱はすべて $L_y\le 2$ なので偶然すべてのセルが $y$-側面（または $d=1$ の天井）に接している。
- **直し方**: 式(5) の直後に「The branch $\ell+4$ reflects the fact that every box in Theorem 1 has $d=1$ or $L_y\le 2$, so every cube adjacent to $\Pi$ touches the boundary of the box; for interior cells in larger boxes the distance to the boundary enters.」と1文補足する。これは「境界がループに近い小さな箱の性質である」という論文全体の誠実な姿勢ともよく噛み合う。

---

### 指摘6
**[書き方] 要旨（英・日）は全体として主張範囲の限定が非常に誠実だが、細部に3点の曖昧さがある（依頼2）**

- **箇所**: `abstract.txt` および `abstract_ja.txt`。
- **何が問題か**: 題名・英日要旨・序論の「What is and is not shown」は、「表に挙げた有限個の小さな箱に限った証明であり、より大きい箱や無限体積は未解決」であることを誤読しようがないほど明確に書いており、この点は高く評価できる。その上で要旨に3つだけ細部の曖昧さがある。
  1. `abstract_ja.txt` の「4×1 マスの箱でも不等式は破れる（上下1層なら、結合の定数 $\beta$ がおよそ 1.70 より小さい範囲の全部）。破れる結合の範囲も厳密に求めた。」および `abstract.txt` の「fails already for 4×1 plaquettes, for all $\beta$ below $\beta_1\approx 1.7026$ (one layer)」は、**特定の領域の組 $(A,B)$ に対する破れの区間**（定理2(a)）なのか、$4\times 1$ 箱の全領域対にわたる破れの最大区間なのかが曖昧（4節では $4\times 1$ 箱に破れる三つ組が6個あると述べている）。
  2. `abstract.txt` の「smaller planes with up to eight layers」および `abstract_ja.txt` の「もっと小さい箱で最大8層」は、$d=5,7$ も含まれるように読める余地がある（定理1の表は $d\in\{1,2,3,4,6,8\}$）。
  3. `abstract.txt` の「after the substitution $e^{-\beta/2}=1/(1+u)$, only non-negative coefficients」・`abstract_ja.txt` の「変数を一度置き換えると係数が全部0以上になる」は、有理関数を多項式にする $(1+u)^d$ 倍（分母払い）を省いている。
- **根拠**: 定理1の表、定理2(a)、補題3の定義。
- **直し方**: (1)「for a pair of regions, for all $0<\beta<\beta_1$」「ある領域の組について $\beta$ がおよそ 1.70 より小さい全範囲で破れる」と明示、(2)「for selected depths up to eight layers」「最大8層までのいくつかの層数」と表現、(3) 英語要旨に "after clearing denominators in $e^{-\beta/2}=1/(1+u)$"（日本語要旨も「変数を置き換えて分母を払うと」程度）を補う。

---

### 指摘7
**[書き方] 序論における AdS/CFT の問いの中での位置づけをもう一段精密にすべき（依頼3）**

- **箇所**: `paper.md` 1節 第2段落（"The question behind (1) is whether an inequality that the gravity side of the AdS/CFT correspondence always satisfies is a property of gauge theory itself..."）。
- **何が問題か**: 大きな問題意識の提示自体は自然だが、AdS/CFT の重力側と3次元 $\mathbb{Z}_N$ 格子ゲージ理論の間にあるギャップがやや圧縮されすぎており、数理物理・高エネルギー理論の査読者からは次の3点で突っ込まれやすい。
  1. 「重力側で必ず成り立つ（always satisfies）」「At strong coupling the correspondence computes a Wilson loop from a minimal surface」と書いてあるが、平田 [1] の極小曲面による証明が成り立つのは**強結合かつラージ $N_c$（古典重力）極限**における連続・非可換（$\mathcal{N}=4$ SYM 等）の 1/2-BPS 平面ウィルソンループに対してであり、**ラージ $N_c$ 極限**が抜けている。
  2. 「The lattice results [2, 3] show that (1) is not a general property of gauge theories with reflection-symmetric couplings.」は論理的には反例の存在ゆえ偽ではないが、AdS/CFT が念頭に置く連続・非可換・等方なゲージ理論に対して、3次元離散可換 $\mathbb{Z}_N$ 格子ゲージ理論は**厳密解析可能な離散トイモデル（testbed）**として位置づけられていることが明示されていない。
  3. なぜ $\mathbb{Z}_6$ 電荷3というピンポイントの残余ケースが元の問いにとって意味を持つのか——すなわち、非自己共役電荷での破れの機構が消える**自己共役電荷**のうち、$\mathbb{Z}_2$ に帰着できない最小のモデルであり、「自己共役性＋等方性」だけで(1)が保たれるかを試す最初の試金石であること——が第2段落ではやや見えにくい（"Relation to [3] and [4]" に分散している）。
- **根拠**: AdS/CFT で極小曲面評価が成り立つのは $N_c\to\infty$ かつ強結合の古典極限に限られ、また 3D $\mathbb{Z}_N$ 格子ゲージ理論（特に自由境界の小さな箱や $r=0$ の異方極限）は連続非可換ゲージ理論とは大きく異なる系である。
- **直し方**: 第2段落に (1)「At strong coupling **and large $N_c$**」、(2) 3次元 $\mathbb{Z}_N$ 格子ゲージ理論を「厳密計算が可能な離散ゲージ理論のテストケース（a tractable discrete testbed）」とする明示、(3) $\mathbb{Z}_6$ 電荷3が「$\mathbb{Z}_2$ に帰着しない最小の自己共役電荷」である意味づけ、の計2〜3文を加える。これにより、この論文の射程と AdS/CFT の元の問いとの距離感が正確に伝わる。

---

### 指摘8
**[任意] 細部の改善（コードの防御チェック・表現の厳密化・参考文献と付録の独立性）**

- **箇所**:
  1. `vertical.py` 55行: `dft` は $n\ge 2$ を前提としており（$n=1$ では `np.moveaxis(a,(0,0),(0,1))` が `ValueError` になる）、`allZ` には `assert n <= 6` のみで `assert n >= 2` が無い（定理の全箱は $n\ge 2$ なので実害なし）。
  2. `cert.py` 117–122行: `even` は既約因子を重複度1ずつ掛け合わせたものなので既に平方無縁であり、`gcd(sq, sq.derivative())` の `while` ループは冗長（無害）。
  3. `paper.md` 1節: 「$W$ of a set is the expectation of the product of the loops around its components」は、穴を持つ非単連結領域まで含めて正確に言うなら「the expectation of the product of the loops forming $\partial A$ (equivalently $\prod_{p\in A}(-1)^{f_p}$)」の方がよい（定理1の箱は $L_y\le 2$ なので穴は生じず実害はない）。
  4. `paper.md` 3.4節・4節・Authorship: 式(5)の導出や $r\approx 2.0\times 10^{-4}$ の数値探索について「attached review (in Japanese)」を参照している。英語論文として自己完結させるなら、外部の日本語査読ファイルへの参照をなくし、式(5)は計算結果の観察事実にとどめるか短い導出を付録に入れる方が望ましい。
  5. `paper.md` References [6]: 「we did not consult the text」と正直に書いている態度は誠実だが、論文として公開するなら原典または標準的な教科書（例: Basu–Pollack–Roy）を実際に確認して引用すべきである（またタイトルの `Descarte's` の綴りも原典通りか確認推奨）。

---

## 総合判定

**MINOR（軽微な修正で採録可）**

**理由**: 主定理（定理1・2、命題4）の数学的枠組み（補題1〜3、式(2)(4)、変数変換）および4本のコア計算プログラム（`cert.py`, `vertical.py`, `horizontal.py`, `all_r.py`）に結論を揺るがす誤りは見当たらず、主張の範囲の限定も極めて誠実です。ただし、査読付き論文・研究報告としての厳密性と自己完結性を仕上げるために、補題2と定理2(c)の論理の隙間（指摘2）、`cert.py` の根分離・負区間判定の汎用エッジケース（指摘1）、本文の数式記述と実装の微細な整合（指摘3・4・5）、要旨の細部（指摘6）、および序論の AdS/CFT との位置づけ（指摘7）を修正することを求めます。また、最終稿の公開前には `run_all.sh` と全出力ログ（特に `output/plane_removed.txt` において負区間の内部に `touch` 根が混入していないか）の最終照合を推奨します。
