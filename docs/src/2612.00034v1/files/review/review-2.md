# 査読 2（直しの点検）: paper-z6/paper.md と files/（2026-12-26、opus のサブエージェント）

検算のコードは `review_code/check2.py`（1回、30秒、276 MB）。式 (5) の範囲と出力の比較、`classify` に作り物の多項式を入れる試験、強結合の極限、時間の内訳。6×2 と埋め草は対象外。大きい箱は出力を読んだだけで、再計算していない。

## 結論
- **`[前提]` 0 件、`[分析]` 0 件。** 定理1（6×2 を除く）・定理2・命題4 の主張は出力と合い、直しで定理を崩す誤りは入っていない
- 1回目の指摘 11 件は全部に手が入り、7 件（1〜5、9、10）は直っている。6、7、8、11 は一部が残る
- 直しで入った文や残っていた文に、事実と違うものがある（下の 1〜5）。どれも文の直しで済む

## 指摘（重い順）

### 1. `[書き方]` 命題4(b) の証明: r=1/8 ちょうどがどこにも入っていない
場所: 命題4(a) と、(b) の証明の最後「The value r=1/b itself is covered by (a) and Theorem 1」。
根拠: (a) の 4×1 は r=1/32, 1/16 だけ。`all_r.py` が示すのは r>1/8 で、r=1/8 は含まない。結果そのものは `plane_weak.txt` にあり（4×1、r=1/8、24 組とも pos、proved）、主張は正しい。
直し: (a) を「in the $4\times1$ box for $r=\frac1{32},\frac1{16},\frac18$ and in the $3\times2$ box for $r=\frac18,\frac14,\frac12$;」に。証明の最後は「The value $r=1/b$ itself is covered by (a) for $b=8$ and by Theorem 1 for $b=1$.」

### 2. `[書き方]` 「up to six cells … one to four layers」は偽
場所: 5節 Dependence on the depth。
根拠: 6マスの箱（6×1、3×2）の4層は計算されていない。同じ節の上の段落も、3×2 の4層はメモリを超えたと書いている。定理1 の4層は 5×1 まで。
直し: 「For the boxes with up to five cells the result is the same for one to four layers, for six cells for one to three, and for up to four cells also for six.」

### 3. `[書き方]` 「by (5) $D>0$ for sufficiently small β in every box」は、(5) の扱いと矛盾する
場所: 4節、強結合の説明の最後。
根拠: 3.4節は (5) を「出力の記述としてだけ使う」とし、確かめたのは r=1 の 11 個の箱。ここでは r>0 の全部、任意の箱の定理として使っている。導出は査読1 の A にあるが、本文には無い。
直し: 「the degeneracy is lifted, and the leading term of $D$ at small $\beta$ is positive again in all the boxes with $r>0$ that we computed; the derivation in the attached review gives the same for every box.」
序論の「with $e$ between 6 and 30」も (5) に頼っている（a と b の範囲は全部の箱で印字されるが、e は印字されない）。「(Section 3.4)」を「(Section 3.4; the range of $e$ is read from formula (5) there)」にする。

### 4. `[書き方]` $\hat V(F)$ の定数は $6^n$ でなく $6^{nd}$（指摘6 の残り）
場所: (4) の下「it is $6^n$ times the sum of the weights of the upper half over all plaquette fluxes」。
根拠: 本文の $V_l$ は割らない定義なので、上半分の双対スピン nd 個の和から立方体ごとに 6 が付く。z=0 で見ると、h は全部 1 なので $V(s)=6^{n(d-1)}$、$\hat V(0)=6^{nd}$、流束の和は 1。$6^n$ が正しいのは d=1 か、プログラムの規格化（1層ごとに $6^n$ で割る）のとき。3.1節の終わりの「$\hat V_{l+1}$ is $6^n$ times a flux sum」は後者の話で、その規格化では正しい。
直し: (4) の下を「it is $6^{nd}$ times the sum of …」。3.1節の終わりを「(it must not, since with this normalisation $\hat V_{l+1}$ is $6^n$ times a flux sum with integer coefficients)」。3.2節の項目2 の「up to the factor $6^{2n}$ just mentioned」は、前に出てくるのが $6^n$ なので「up to the factor $6^{2n}$, the square of the factor in $\hat V$ for $d=1$」。

### 5. `[書き方]` 3.3節の表の時間が、付けてある出力と合わない
| 箱 | 本文 | 出力 |
|---|---|---|
| 3×2, d=2 | 55 s | 45.58 s |
| 5×1, d=4 | 94 s | 69.63 s |
| 4×1, d=6 | 27 s | 17.35 s |
| 2×1, d=8 | 1 s | 0.26 s |

直し: 順に 46 s、70 s、17 s、0.3 s。ほかの行の時間と、全部の行のメモリ・組の数・次数は合う。
同じ所の「Almost all of the time goes into the polynomials $Z(S)$」も、表の1行目では偽と見られる。実測で 6×1・d=1 は Z が 0.64 s、判定が 1.94 s（1組 8 ms）。8×1・d=1 は組が 1792 あり、28 s の大半は判定のはず（8×1 は測っていない）。3×2・d=1 は Z 8.8 s、判定 1.8 s。
直し: 「For the larger state spaces most of the time goes into the polynomials $Z(S)$; for the strips with one layer the certificates dominate, at some 10 ms per triple.」

### 6. `[書き方]` Open (iii): z と z^{√2} では多項式にならず、要る正値性の言い方も強すぎる
根拠: $z^{2-\sqrt2}=z^2\,(z^{\sqrt2})^{-1}$ なので、z と $z^{\sqrt2}$ ではローラン多項式。$p=z^{2-\sqrt2}$, $q=z^{\sqrt2}$ なら指数は 0, p, pq, pq², p²q² で多項式になる。また要るのは2次元の領域の中の曲線の上での正値性で、領域全体での正値性は十分条件。N=8, 10, 12 が2変数、一般に φ(N)/2 変数、という数は正しい。
直し: 「The flux sums (4) are then Laurent polynomials with integer coefficients in $\varphi(N)/2$ independent powers of $z$ (two for $N=8,10,12$, for example $z$ and $z^{\sqrt2}$ for $N=8$), and the dual weights $h_s$ have irrational coefficients. Positivity is needed on a curve in the domain of these variables; one could try to prove it on a two-dimensional domain, as in the proof of Proposition 4(b).」

### 7. `[書き方]` 要旨
- 「Two independent transfer-matrix programs and a third computation give identical polynomials」は、全部の箱で照合したように読める。照合は二つのプログラムで 11 個の箱、三つ目は1層の 4 個だけで、定数倍を除く。直し: 「On the smaller boxes two independent transfer-matrix programs, and for one layer a third computation, give the same polynomials up to a known constant.」日本語: 「小さい方の箱では、別々に書いたプログラムが（決まった定数倍を除いて）同じ多項式を出すことも確かめた。」
- 「for all β below 1.7026」「1.5678 < β < 3.9941」は、丸めた端を不等号に入れているので字義どおりには偽（β₁=1.7025829、β₂=1.5678084、β₃=3.9940581）。直し: 「for all β below β₁ ≈ 1.7026」「for β between about 1.5678 and 3.9941」。「these intervals are determined exactly」は「the end points are isolated exactly, as roots of integer polynomials」
- r=0 と 1/8 の話は1層の箱。「in the 4×1 box」を「in the 4×1 box with one layer」にする。日本語も「（上下1層）」を足す

### 8. `[書き方]` `plane_weak.txt` は今のプログラムの出力ではない
根拠: 先頭の 6 件に `P = y^a (1-y)^b R` の行が無い。最初にコミットした版の `cert.py` も今の版もこの行を必ず印字するので、もっと前の版の出力が混ざっている（ファイルは 12/25 23:41、`cert.py` は 12/26 00:57）。判定の中身は変わっていないので結論には響かないが、「All programs and their outputs are attached」と合わない。
直し: `bash run_all.sh "" weak` をかけ直す（出力の合計で約 3 分、最大 306 MB）。走っている 6×2 も 00:31 開始なので、直す前の `cert.py` で動いている。pos の行と RESULT の文は同じなので、かけ直しは要らない。

### 9. `[書き方]` 細かい文の直し
- 5節 Reach: 「(67584 triples) $8\times1$ cells」の間にコンマが無い。「exceeded the 3 GB we allowed」と「exceeded the memory we allowed」が続く。3×3 と 3×2 の4層が超えた記録は files/ に無い（`horizontal.py` は 3×3 を assert で止める）。3×3 を実際に試していなければ「would exceed」にする
- 5節 Reach: 「by a factor of up to eight」は正方形の 2×2 だけ。長方形は最大 4、n×1 の帯は最大 2。「by a factor of up to four for rectangles (two for strips)」にする
- 5節 Certificate: 「the three smallest boxes」を「the boxes with $2\times1$, $3\times1$ and $2\times2$ cells and one layer」にする
- 5節 Open (ii): 「below $\frac18$ for $4\times1$ cells」に「and one layer」を足す
- 5節 Dependence: 「wide planes, where the violations for a weakened plane occur [3]」。[3] の例は 46×2 の細長い帯なので「large planes」にする
- 指摘8 の残り: Vincent–Collins–Akritas の名前はあるが文献が無い。例: G. E. Collins, A. G. Akritas, Polynomial real root isolation using Descartes' rule of signs, SYMSAC '76, 272–275 (1976)。僕の記憶からなので、書く前に書誌を確かめる
- README は 6×2 を「a few hours」、`run_all.sh` は「about two hours」。結果が出たら揃える
- 付属の査読は日本語。「the derivation is in the attached review」に「(in Japanese)」を足す

### 10. `[任意]`
- `check_all`: 多項式が恒等的に 0 の組（'zero'）も `bad` に入り、「P<0 somewhere」と数えられる。今の出力には 'zero' は無い
- `negative_intervals` の docstring「maximal open sub-intervals on which P<0」は、区間の中に重複度が偶数の根があるときは P≤0。根は `touch` で別に返るので、「P<0 except at the points of touch」とする
- `LARGE`: 定理1 の組の数の合計は、6×2 込みで 87860、除くと 20276。命題4(a) は、指摘1 の直しで r=1/8 の 4×1 を入れると 792（入れないと 768）。命題4(b) で判定するのは P でなく q_m なので、この数には足さず、文も「of Theorem 1 and Proposition 4(a)」にする

## 1回目の指摘 1〜11 の判定
| 指摘 | 判定 |
|---|---|
| 1 照合 (c) | 直った。`c*36^n == b` で 4 箱とも identical、最後は ALL IDENTICAL |
| 2 偽の「proved」 | 直った。3×1・r=0 は「D>=0 … D=0 at isolated beta for 1 triple」。'neg' のときも偶数重複度の根を印字する。作り物の多項式 7 本（負の区間の中・外に偶数の根、3乗と4乗の混在、無理数の根、全体が負）で区間も `touch` も正しい |
| 3 r の閾値 | 直った。推定値は「証明でない」と書いてある（指摘1 の穴は別） |
| 4 b と D の指数 | 直った。範囲は下の照合のとおり正しい。使い方の矛盾が1か所（上の3） |
| 5 β=0 で P=0 | 直った |
| 6 V_l の規格化 | プログラムの説明は正しい。(4) の下の定数が d≥2 で違う（上の4） |
| 7 N=8, 10, 12 | 変数の数は直った。多項式という言い方が残る（上の6） |
| 8 既知の部分と出典 | Ginibre と Bernstein は入った。二分法の文献が無い（上の9） |
| 9 円板の説明 | 直った |
| 10 README | 直った。必要な指定と GNU time も書いてある。時間の食い違いが1つ（上の9） |
| 11 任意 | 「≈1.702583」と補題1の理由は入った。要旨の丸めが残る（上の7） |

## 照合して合っていたもの
- **定理1 の表**: 6×2 を除く全部の箱（1層 11、2層 9、3層 7、4層 5、6層 4、8層 1）に「RESULT: D>0 … (proved)」があり、Z(S)>0 も全領域、内訳は全部 `pos coefficients`
- **3.3節の表**: 組の数、deg Z、deg P、メモリの全部。時間は上の5 の 4 行以外。「6×1 の2層だけは片方のプログラム」も正しい。deg Z の範囲 80〜832、組の数 240・1792・11520・67584 も正しい
- **定理2**: (a) 1.702583、1.396341、1.311260、1.305732、1.305386。1, 2, 3, 4, 6 層とも負の区間は (0, β₁) の1つで、'neg' の行に「without change of sign」は1つも無い。(b) i=0, j=5, S=001110 が (1.567808, 3.994058)。(c) 3×1 の i=0, j=2, S=010 だけが nonneg で 1.702583、2×1・2×2・2×2 の2層は全部 pos。3×1 で D=0 になるのが A={1,2}, B={2,3} だけなのも、ほかの A, B の和には正の項が必ず入るので正しい
- **4節の数**: 6/24、26/80、32/240、2層で 2 と 12。2層の負の区間は全部 β=0 から
- **命題4**: (a) の 5 件と 4×1 の r=1/8, 1/4, 1/2 は全部 proved。(b) の 4 箱は 1/1、6/6、24/24、24/24
- **3.2節**: 照合した箱と r の一覧が `crosscheck.txt` と一致
- **3.4節**: 11 箱、合計 693 組、全部 True。式 (5) から組合せだけで a, b の範囲を出すと、1層の 2×1〜8×1、2×2〜5×2 で印字と全部一致し、2〜8層の印字もマスの形ごとに同じ値。e は 6〜30、a は 4〜11（最大は 8×1）。6×2 も (5) からは e≤26、a≤10、b≤82 なので範囲は変わらず、BMAX は 6×2 込みで 82、除けば 68
- **z=3/5**: −1.224237×10⁻⁴、β=1.0217
- **要旨**: 箱の範囲（6×2 は結果待ち）、8分の1、4×1 と 3×2 の区間の値（丸めの書き方は上の7）

## 自分で追った導出
- **強結合の説明**は正しい。h₀h₃≈12ε³、h₁h₂≈18ε³。成分の外に面するプラケットの組は（天井 1 + 側面）で「マスの数 + 周長」になり、{1} と {3} は 5、{3,4} は 8。間のマスの σ=±1 は自分の天井と y の壁で ε⁶、A のマスとの境では |a₂−a|+|a₂−a+3|=3 で次数が増えない。比の平均は (3x+10/3)/(2x+4)=φ(m)。式の値 −0.04971942、厳密な多項式は ε=10⁻³, 10⁻⁵, 10⁻⁷ で −0.0498685, −0.0497209, −0.0497194
- **命題4(b)**: z_f=y^{br}=y·t から t=y^{br−1} なので、0<t<1 と r>1/b は同値で、どの t も取れる。`test()` は最低次の t^{lo} を先に外すが、t^{lo}(1+v)^{lo}=1 なので本文の (1+v)^δ P と同じ多項式になる。v^m の係数 Σ_k c_k C(d−k, m) も正しい。合格の条件（全部が 0 か正、1つは正）も本文どおり
- **積の零点** 6|S|+6 と、z=0 で零点が無いこと。P の符号が正なので、一般の A, B でも指数は 6〜30、4〜11 に入る
- **V_l の割り切り**: 逆変換を割らずに使うと本文の畳み込みになり、プログラムの $6^{-n}$ は定数だけを変える

## 読んだプログラム
- `check_orders.py`: 隣の判定、連結の探索、周長（マスごとに 4−中の隣の数、穴の縁も数える）、T が i と j を含む条件、T∖(S∪{i,j}) の数え方、最小化、R(0), R(1)>0 の判定、どれも正しい
- `all_r.py`: 流束の表、$6^n$ の割り切りの確認、r=1/2 での照合、`test()`、どれも正しい
- `run_all.sh`: 定理1・2、命題4 の全部の箱が、どれかの節に入っている

## Authorship の節
もとの点検（`z6q3/review-2.md`）が判定の論理を確かめ、流束による独立な計算（`review2_poly.py`）を書いたことは記録と合う。査読1 の「four errors」は `[分析]` 4 件と合い、寄与の3つも合う。「(5) の導出は出力と比べただけ」と書くなら、上の3 の直しが要る。

## 確かめられなかったもの
- 6×2 の結果。大きい箱（4×2 以上、5×1 以上の2層、3層以上の等方の箱）の再計算
- 3.2節の項目3（[3] のプログラムとの 10⁻¹⁴ の一致）。もとの記録（`proof-notes.md` 76 行）とは合う
- r の閾値 2×10⁻⁴（査読1 の表を読んだだけ）、[1]・[2]・[4] の中身
- 第二著者についての記述（提案の経緯、まだ確かめていないこと）
