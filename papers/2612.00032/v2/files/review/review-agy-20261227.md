# 相談 2026-12-27 02:05

## 相談の文

あなたは数理物理（格子ゲージ理論・統計力学の厳密な結果）の査読者です。添付の論文原稿 paper.md（と要旨 abstract.txt、日本語要旨 abstract_ja.txt）を査読してください。

やってほしいこと:
1. 補題1〜3、定理1・2・3・5、命題4 の証明を一行ずつ追い、誤り・穴・暗黙の仮定を探す。特に新しく入った補題3（2平面＋立方体2個の集合 T に持ち上げが無い）と、定理3 の O の定義・τ の構成、定理5 の不等式の列。
2. 要旨・序論の主張が、証明された範囲を超えていないか。
3. 文献との関係（§6）で言い過ぎが無いか。

指摘は一件ずつ、必ず次の種類のどれかを頭に付けてください:
[前提] 問いや主定理そのものが成り立たない／既知である
[分析] 証明や計算に誤り・穴があり、直すと結論が変わりうる
[書き方] 主張の範囲を絞る・限界や仮定を書き足す・表現を直すことで済む
[任意] 入れても入れなくてもよい改善
各指摘に、箇所（節・定理・文）、何が問題か、根拠（反例や計算があればそれ）、直し方を書いてください。誤りが無いと判断した証明は「追って正しかった」と一言。最後に総合判定（ACCEPT/MINOR/MAJOR/REJECT）を書いてください。

資料: ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-1981/paper.md, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-1981/abstract.txt, ayumu-lab/research/tomoyoshi-papers/z4-charge/paper-1981/abstract_ja.txt

## agy（gemini-4-neon） の答え

数理物理（格子ゲージ理論・統計力学の厳密結果）の査読者として、`paper.md`、`abstract.txt`、`abstract_ja.txt` を通読し、各補題・定理・命題の証明を一行ずつ追った結果を報告します。なお、補助的に手元で小格子の数値・多項式計算（$2\times 2\times 2$ 周期格子の全閉集合列挙と2結合多項式、Appendix の12枚集合の検証、$2\times 2$ C$^*$ 境界条件の直接和など）を行って確認しています。外部文献 [1], [3]–[7], [10] の本文自体は手元にないため、§6 の外部文献の引用の正確性そのものは未確認であり、その点は明示します。

---

### 1. 各証明の検証結果（一覧）

- **補題1（§2）**：追って正しかった。$m=\tilde S+2c$、$S=m_1+m_2$、$\mathbb{Z}_2$ リンク変数 $v$ のフーリエ表示、および $\mathbb{F}_2$ 線形代数による $b_S\in\mathrm{im}(\partial|_S)\iff$ 持ち上げの存在（$0\le t_p<1$ for $p\notin S$ での厳密不等号を含む）まで穴はありません。
- **補題2（§3）**：追って正しかった。（ただしプログラムに頼らず3行で証明できるため `[任意]` で後述します。）
- **定理1（§3）**：$d\ge 4$ から $d=3$ への帰着、$d=3$・$L_3\ge 3$ の構成とステップ1〜4（$L_1=2, L_2=2, L_3=3$ の境界ケースを含む）、および $d=2$ の証明は追って正しかった。ただし $2\times 2\times 2$ のケースのみ本文に証明がなくプログラム依存になっています（下記 `[書き方]` 3）。
- **定理2（§4）**：(a)(b)(c) とも追って正しかった。$L_k=2$ で2立方体が2面を共有する相殺、$\mathrm{mod}\,2$ ホモロジーと双対ループ交点数による下界、最小性からの $g_S(0)=2+O(t^2)$・$g_S(b_S)=O(t^2)$、奇数辺格子で $|S|=a(\Lambda)+1$ の閉集合があり得るため誤差項が $O(t)$ である点、$t=1$ での鎖数一致（$H_1(T^3;\mathbb{Z})$ が無捩れであることによる）まですべて確認しました。
- **補題3（§4）**：追って正しかった。2平面＋2立方体のプラケット数 $L_2(L_1+L_3)+4$ の勘定、リンク $e_0, e_1$ での境界係数 $-1,+1,+1,-1$、$V_0^-, V_1^-$ の共有リンク $((0,1,-1);3)$ の他2面が $L_3\ge 2$ で $T$ に属さないこと、平面 $z=0$ 上の経路 $(0,1),(1,1),(1,0),\dots,(-1,0)$ の全セルと共有リンクが $L_1\ge 3, L_2\ge 2$ の下で（境界ケース $L_1=3, L_2=2$ を含めて）$e_y$ とも $(0,0), (-1,1)$ の辺とも重ならないことを一つずつ検証し、穴はありませんでした。
- **定理3（§5）**：**定義と証明に2箇所の具体的な誤り・欠落あり**（下記 `[分析]` 1・2）。どちらも数行の修正で直り、定理の主張と証明の骨格自体は正しく成り立ちます。
- **系（§5）**：追って正しかった（定理3で $O=\emptyset, \beta'=\beta$）。
- **命題4（§5）**：(a)(b) とも追って正しかった。
- **定理5（§5）**：追って正しかった。自由境界条件の箱列による無限体積極限の単調収束、ステップ1〜4（Ginibre、命題4(a)、Griffiths 第2不等式、単一プラケット下界 $t$、スラブ制限）、$-\log W_{[h]}(R,T)$ の $R,T$ 劣加法性と $0\le -\log W_{[h]}(R,T)\le RT\log(1/t)$ による2次元 Fekete 補題（$\min(R,T)\to\infty$）、$W_{[h]}\uparrow W^{\mathbb{Z}_2}$ と $\inf_h\inf_{R,T}$ の順序交換まで、不等式の列に飛躍や穴はありません。

---

### 2. 指摘事項

#### 1. `[分析]` 定理3の前提「no holes」の定義の論理的誤り
- **箇所**：§5 第1段落 "We say that $A$ has *no holes* if every set of cubes of $O$ that is connected through common plaquettes contains a cube with a plaquette, other than its bottom, on the surface of $\Lambda$."
- **何が問題か**："every **set** of cubes of $O$ that is connected..." とすると、任意の1点集合 $\{c\}\subset O$ も自明に連結な部分集合なので、文字通りには「$O$ の**すべての**立方体が（底面以外の面で）$\Lambda$ の表面に接する」という強すぎる条件になってしまいます。
- **根拠**：反例として、平面の上に2層以上の立方体がある $5\times 5\times 3$ の箱で、$A$ を中央の1セルとします（直観的にもトポロジカルにも穴はない）。このとき $A$ に隣り合う内側の立方体 $c\in O$ は表面に接していませんが、$\{c\}$ は $O$ の連結な部分集合なので、現在の定義では $A$ は「穴あり」になってしまいます。証明中で $O\cap Q=\emptyset$ を導くのに実際に必要なのは「各**連結成分**が表面に接する立方体を含むこと」です。
- **直し方**："every **set** of cubes of $O$ that is connected through common plaquettes" を "every **connected component** of $O$ (with respect to adjacency through common plaquettes)"（あるいは "every maximal connected subset of $O$"）に直してください。

#### 2. `[分析]` 定理3の証明における $\delta f$・$\tau$ の符号の暗黙の仮定（向きを逆に取ると破綻する）
- **箇所**：§5 第1段落 "Call the two sides of the plane *above* and *below*." および定理3の証明 "For a plaquette $p$ let $(\delta f)_p$ be the value of $f$ on the side to which $\nu_p$ points minus the value on the other side. ... Therefore the chain $\delta f$ on the plaquettes of $\Lambda$ has boundary $\partial R$, and $\tau=\delta f-1_{R\setminus A}$ ... On a cell of $A$, $\tau_p=1-\alpha-\gamma$ ... On a cell outside $A$, ... $\tau_p=1-\gamma-1=-\gamma$."
- **何が問題か**：平面上のプラケットの標準法線 $\nu_p$ が「上側（above）」を向いているという仮定が書かれていません。現状では2つの側のどちらを *above* と呼んでもよい定義になっており、$\nu_p$ が *below* を向く場合（たとえば平面 $y=y_0$ で $y>y_0$ を上側と呼ぶと $\nu_{(x;1,3)}=-e_2$ は下側を向きます；平面 $z=z_0$ で $z<z_0$ を上側と呼ぶ場合も同じ）、構成された $\tau$ は持ち上げになりません。
- **根拠**：$\nu_p$ が下側を向く場合、平面上のセルでは $(\delta f)_p = f(\text{below}) - f(\text{above}) = \gamma - (1-\alpha) = \alpha+\gamma-1$ となります。その結果、
  1. $\Lambda$ 外の平面延長上でも $(\delta f)_p = 0 - 1 = -1$ となり、$\partial(\delta f|_\Lambda) = -\partial R$（$+\partial R$ ではない）となるため、$\partial\tau = -\partial R - \partial(R\setminus A) = -2\partial R + \partial A$ となり、断面 $R$ の縁で $-2 \not\equiv 0 \pmod 4$ が残ります。
  2. $R\setminus A$ 上では $\alpha=0$ なので $\tau_p = (\gamma-1)-1 = \gamma-2 \in \{-2,-1\}$ となり、$\gamma=0$（$p\notin S$）で $-2$ が残って持ち上げになりません。
  （逆に $\nu_p$ が上側を向く場合は、実際に $e=(x,y,z;1),(x,y,z;2)$ で4プラケットの和を計算すると内部で正確に $0$、$R$ の縁で $+\partial R$ になることを確認しました。）
- **直し方**：§5 の冒頭または定理3の証明の最初に、「平面の標準法線 $\nu_p$ が指す側を *above* と呼ぶ（逆側の立方体を取り除きたい場合は、荷電共役対称性 $W_1(-\ell)=W_1(\ell)$ により $\ell$ の向きを反転するか、証明で $\delta f$ を $-\delta f$ に置き換える）」と明記してください。また、4項の相殺と縁での符号確認は座標で数行書けるので、それを本文に書けば Authorship 節で挙げている `sandwich_tau.py` への依存も解消できます。

#### 3. `[書き方]` 定理1の $2\times 2\times 2$ ケースの証明の欠落と Authorship 節の記述漏れ
- **箇所**：§3 定理1の証明（$2\times 2\times 2$ の段落）、Appendix、および Authorship 節 "Two steps rest on programs and not on a written argument: the list of relative positions in Lemma 2, and the sign conventions for $\delta f$ in the proof of Theorem 3..."
- **何が問題か**：定理1の $2\times 2\times 2$ のケースは `torus_enum.py` の結果として Appendix に12枚のプラケット集合を並べるだけで、閉集合であることと持ち上げが無いことの文章による証明がありません。それにもかかわらず Authorship 節ではプログラム依存が「2箇所だけ」と述べており、3箇所目を見落としています。
- **根拠**：Appendix の12枚集合を手元で調べたところ、次数2のリンクだけで閉じた5枚の鎖があります：
  $$p_0=(000;1,3),\; p_2=(010;1,2),\; p_4=(011;1,3),\; p_9=(101;2,3),\; p_6=(100;2,3).$$
  共有リンクは順に $(000;1), (010;1), (111;3), (100;2), (100;3)$ でいずれも集合内の次数が2であり、境界係数から $\varepsilon_0=\varepsilon_2=\varepsilon_4=-\varepsilon_9=-\varepsilon_6=-\varepsilon_0$ と即座に矛盾します。
- **直し方**：Appendix にこの5枚サイクルによる数行の証明（および各リンクが偶数回現れることの確認）を書き足して定理1を完全に自足させるのが最善です。そのままプログラムに委ねる場合は、Authorship 節に $2\times 2\times 2$ ケースも追記してください。

#### 4. `[書き方]` 序論・英語要旨・日本語要旨における定理3・命題4の主張範囲のズレ
- **箇所**：
  - §1（Charge one）: "For a planar loop in a three-dimensional box, ... the box from which the cubes on one side of the plane, over the cells outside the loop, have been removed. For a loop on the surface of a box, ..."
  - `abstract.txt`: "For the Wilson loop of charge one in a three-dimensional box we prove that the Z_4 loop lies between the Z_2 loop in the same box and the Z_2 loop in the box from which the cubes on one side of the plane outside the loop are removed."
  - `abstract_ja.txt`: "ウィルソンループについては、1981年の論文の等式は、箱の表面にある輪と1マスを囲む輪では正しく、箱の内部のそれ以外の輪では一般には正しくない。内部の輪の値は、Z₂ の理論の二つの値の間にはさまれる。"
- **何が問題か**：証明された範囲に対して3つのズレがあります。
  1. **取り除く立方体の範囲**：§1 と `abstract.txt` は平面の片側の「全層の立方体」を取り除くように読めますが、§5 の $O$ は平面に接する**最初の1層だけ**です（定理3は全層除去より強い下界を証明しており、要約と本文の定義が一致していません）。
  2. **「平面上の穴のない輪」の条件**：定理3は $\ell=\partial A$ かつ $A$ に穴がない（no holes）場合に限定されます（2層以上ある箱で穴あき領域だと成り立たないことを §5 Checks 自身が示しています）。特に `abstract_ja.txt` は「3次元」「電荷1」「平面上の（穴のない）輪」がすべて落ちており、一般の非平面的な内部ループまで挟まれるように読めます。
  3. **表面ループの「単純（simple）」条件**：命題4(a) は外向き表面集合の境界 $\ell=\partial A$（特に単純閉曲線）に対する主張であり、自己交差する表面ループ全般には適用できません。`abstract.txt` は "simple loops" と正確に書いていますが、§1 と `abstract_ja.txt` では落ちています。
- **直し方**：§1 と `abstract.txt` で「平面に接する片側1層の立方体（the layer of cubes adjacent to the plane on one side, over the cells outside the loop）」「単純な平面ループ（あるいは穴のない平面領域の境界）」「表面上の単純な輪（simple loop）」と揃えてください。`abstract_ja.txt` も「3次元の箱の電荷1のウィルソンループ」「表面上の単純な輪」「内部の（穴のない）平面上の輪の値は〜」と明示してください。

#### 5. `[書き方]` §3 Remark (ii) の2結合定数モデルにおける主要項 $168 a^{12}$ の極限条件
- **箇所**：§3 Remark (ii) "On the $2\times 2\times 2$ lattice all the difference comes from sets of 12 plaquettes, and its leading term is $168\,a^{12}$ (`torus_two_couplings.py`)."
- **何が問題か**：主要項が $168\,a^{12}$ であるのは $a\to 0$ **かつ** $b\to 0$（両結合定数 $\beta_f, \beta_{ff}\to 0$）の極限に限られます。$\beta_{ff}\neq 0$ を固定して $\beta_f\to 0$（$a\to 0, b\to\tanh\beta_{ff}\neq 0$）とする極限では、$a^{12}$ の係数は $168$ になりません。
- **根拠**：$2\times 2\times 2$ 周期格子の全84個の持ち上げ無し集合について $g_S(0)-g_S(b_S)$ を $b$ の多項式として厳密計算すると、総和は
  $$Z^{\mathbb{Z}_2\times\mathbb{Z}_2}(0)-Z^{\mathbb{Z}_4}(0) = a^{12}(168 - 864 b + 1872 b^2 - 3552 b^3 + \dots + 168 b^{12})$$
  となります（$b=t^2$ を代入すると §3 の $168 t^{12} - 864 t^{14} + 1872 t^{16} - \dots$ に一致します）。$b$ の1次項 $-864 b$ が消えないため、$b\to 0$ が必要です。
- **直し方**："its leading term as $a,b\to 0$ (when both couplings are small) is $168\,a^{12}$" と極限条件を補ってください。

#### 6. `[書き方]` §6 文献との関係における言い過ぎ・限定不足
（※外部文献の本文自体は未読のため、以下は本論文の証明結果および引用内容との論理的整合性の観点からの指摘です。）
- **箇所と問題・直し方**：
  1. **Before 1981（Korthals Altes [6]）**："This is the correct picture: equivalence in three dimensions through duality, and none in four." — 本論文自身が「3次元でも周期格子では分配関数が異なり（定理1）、箱でも電荷1ループは一致しない（§5）」ことを示しているため、無限定に "equivalence in three dimensions" と言い切るのは広すぎます。「3次元の箱における分配関数の等価性（および熱力学極限での自由エネルギー密度の一致）」と限定してください。
  2. **The non-orientable surfaces（Drouffe & Zuber [7]）**："where in three dimensions no non-orientable closed surface exists" — トポロジーの用語として、$\mathbb{R}^3$ や $\mathbb{Z}^3$ にも自己交差を許す（はめ込まれた）非向き付け可能閉曲面（クラインの壺など）は存在します。存在しないのは「埋め込まれた（embedded）非向き付け可能閉曲面」、より本論文に即せば「有限な持ち上げを持たない閉じたプラケット集合（$H_2(\mathbb{Z}^3;\mathbb{Z}_2)=0$ による）」です。表現を正確にしてください。
  3. **Gliozzi [3]**："In four dimensions neither (9) nor (10) of [3] is available, so 'in any space dimension' should read 'in three dimensions'." — 直前の文で「3次元でも [3, Eq. (10)] の第2式 $\langle W_1\rangle_{\mathbb{Z}_2}=\langle W_1\rangle_{\mathbb{Z}_4}$ は一般には成り立たない」と書いているのと食い違います（また Eq. (9) も周期格子では成り立たず箱・熱力学極限に限られます）。さらに [3] の "space dimension" がユークリッド次元 $d$ を指すのか空間次元 $D$（$2+1$ 次元なら $D=2$）を指すのかは私には確認できませんので、原典を確認のうえ、単純な語句置換ではなく「式(9)（箱・熱力学極限）、式(10)の第1式、および $\sigma_2=2\sigma$ は3次元に限られる」と正確に書き分けてください。
  4. **Giudice, Gliozzi & Lottini [4]**："For the string tension, the identification made in [4] is supported by Theorem 5 to the extent that it carries over to two couplings." — 2点補うと公正です：(a) [4] が用いるのは時間方向に巻いた Polyakov ループ相関であり、定理5が証明したのは自由境界条件の箱列極限における長方形ウィルソンループの弦張力であること、(b) 定理5の2結合定数への拡張には §5 で述べた通り $\beta_{ff}\ge 0$ が必要なこと（[4] で $\beta_{ff}<0$ が使われていないかは未確認なので原典を確認してください）。
  5. **Grosse, Lang & Nicolai [1]**："the equality of the charge-one loops [1, Eq. (20)] is false in general for loops in the interior that enclose more than one plaquette" — 「3次元の箱において（in a three-dimensional box）」が抜けています。周期3次元格子では1プラケットのループでも等式が破れることは直前の [4] の箇条書き自身が示しており、4次元では箱でも命題4(b)は成り立ちません。
  6. **Bonati, Pelissetto & Vicari [5]**："It holds in the thermodynamic limit in three dimensions, so the critical coupling $K_{\mathbb{Z}_4}=2K_{\mathbb{Z}_2}$ quoted there is not affected." — 結論自体は正しいですが、§4 で議論したのは周期境界条件と箱だけなので、C$^*$ 境界条件でも自由境界条件との差は境界の $O(L^2)=o(V)$ 枚のプラケットに限られ、1点あたりの自由エネルギーの熱力学極限は一致する旨を一言添えると飛躍がなくなります。

#### 7. `[任意]` 証明の自足性・可読性をさらに高める細かな改善点
- **§3 補題2の直接証明**：共有リンク $e$ の単位接ベクトルを $u$、$e$ から $p,p'$ へ向かう単位ベクトルを $v,w$ とすれば、右手系より $n_p=u\times v$、$p'$ は $e$ を逆向きに通るので $n_{p'}=(-u)\times w=-(u\times w)$ です。共面なら $w=-v$ で $n_{p'}=n_p$、直交なら正規直交基底 $(u,v,w)$ で $u\times v=w\iff u\times w=-v$ となり3行で終わります。これで `torus_tube.py` (part 1) への依存をなくせます（指摘2・3の修正と合わせると、定理1〜5の数学的主張は一切プログラムに依存しなくなります）。
- **§3 Remark (iii)**："because the forced normal is reversed at the seam" は直後に $d\ge 2$ と述べていますが $d=2$ には法線がないため、"sign $\varepsilon_p$" と書く方が正確です。
- **§4 定理2(b)**："If $L_3\ge 3$," が前半の上界と後半の $t\to 0$ 漸近式の両方にかかる構文になっていますが、漸近式は $2\times 2\times 2$ を含むすべての $L_1,L_2,L_3\ge 2$ で成り立ちます（表でも使用）。文を分けると誤解がなくなります。
- **§5 定理3の定義の整理**：(a) $A$ の定義で最初から「平面と $\Lambda$ の断面 $R$ のセルの集合」と $R$ を導入しておくと読みやすいです。(b) 「底面を除く（other than its bottom）」という但し書きは、平面が $\Lambda$ の底面である場合に $\beta'$ の定義（「$O$ の立方体と $\Lambda$ 外部を隔てる面」）がすでに底面も $\beta'_p=0$ にしているため、実際には不要な（安全な側に強い）条件になっています。底面も切る意図なら但し書きを削り、底面を切らない意図なら $\beta'$ の定義側にも "other than its bottom" を入れると整合します。
- **§5 命題4直後のコメント**："a loop that crosses itself is not of the form $\partial A$ with $A$ oriented outwards" について、頂点で横断的に交差する輪は4象限の巻数が $w,w+1,w+1,w+2$ となり $\{0,1\}$ に入らないので確かに $\partial A$ ではありませんが、1頂点で接するだけの8の字（例：$A=\{(0,0),(1,1)\}$）は $\partial A$ になります。"crosses itself transversally" とするとより精密です。
- **§5 定理5の極限**：$\lim_{R,T\to\infty}$ が $\min(R,T)\to\infty$（$R,T$ が独立に無限大）であることを一言明記すると、剰余項 $r_1/R, r_2/T$ や $2h(1/R+1/T)$ の消滅がより明確になります。

---

### 3. 総合判定

**MINOR（軽微な修正のうえ採択相当）**

主結果（定理1・2・3・5、補題1〜3、命題4）はいずれも真であり、新しく入った補題3と定理5の証明は細部まで厳密に成り立っています。定理3の「no holes」の定義の書き誤りと $\delta f$・$\tau$ の法線向きの暗黙の仮定はそのまま放置できない `[分析]` レベルの穴ですが、いずれも数行の修正で定理の内容を変えずに完全に塞げます。残る指摘（要旨・序論・§6の表現の引き締め、$2\times 2\times 2$ の短い証明の追加、Remark (ii) の極限条件の明記）と合わせて修正すれば、数理物理の厳密結果の論文として十分に説得力のある完成度になります。
