# TasakiThermo — 断熱操作とエントロピー原理の Lean 4 形式化

田崎晴明『熱力学』が土台にする「断熱操作でつながる状態の順序からエントロピーが決まる」という主張を、
Lieb–Yngvason（*The physics and mathematics of the second law of thermodynamics*, 1999）の公理系で
Lean 4 + Mathlib に形式化したもの。`sorry` なし、使う公理は `propext` / `Classical.choice` / `Quot.sound` だけ。

## 何を証明したか

| ファイル | 内容 | 原論文 |
|---|---|---|
| `Basic.lean` | 公理 A1–A4, A6 と比較仮説 CH（`LYSpace`）、安定性からキャンセル則 `cancel` | Thm 2.1 |
| `Extend.lean` | 状態の差への順序の拡張 `Le`（全順序性・アルキメデス性まで） | |
| `Entropy.lean` | 基準点 `a ≺≺ b` から `φ(h) = sup {λ ∣ λ(b−a) ≼ h}` を作り、線型・単調を示す | Lemma 2.1–2.3 |
| `Principle.lean` | **`exists_entropy`**: 加法的・斉次で `X ≺ Y ↔ 大きさ同じ ∧ S X ≤ S Y` を満たす `S` が存在 | Thm 2.2 |
| `Unique.lean` | **`IsEntropy.unique`**: 基準点があれば `S' = α S + β·size`（`α > 0`） | Thm 2.3 |
| `Mixing.lean` | **`MixingSystem.concave_entropy`**: 混合公理 A7 からエントロピーの凹性を導く | Thm 2.8 |
| `Carnot.lean` | **`IsEntropy.carnot_efficiency_le`**: 二つの熱浴を使うサイクルの効率は `1 − Tc/Th` 以下 | §V.A と比較 |
| `Temperature.lean` | **`Reservoir.existsUnique_temperature`**: エントロピーの微分可能性と厳密増加から正温度の存在・一意性を示す。**`Reservoir.isThermalEquilibrium_iff_temperature_eq`**: 温度の一致と熱平衡の同値性 | Thm 4.3、§V.A と比較 |
| `CarnotEquality.lean` | **`IsEntropy.carnot_efficiency_eq_iff`**: カルノー上限の等号条件。**`IsEntropy.carnot_efficiency_eq_iff_reversible`**: 熱浴が定温の場合は両段階の可逆性と同値 | §V.A と比較 |
| `Example.lean` | 断熱操作の公理を満たす `toy`、有限熱浴の温度と平衡、終了時の温度を使った上限への反例、任意の二つの正温度で上限に達する可逆サイクル | |

## モデル化

- 状態の全体を実ベクトル空間 `V` の凸錐 `C` とする。複合系 `(X, Y)` は `X + Y`、スケール `tX` は `t • X`。
  分割・再結合の公理 A5 は分配則から自動的に出る（物理的な状態空間 `Γ` の上の有限サポート測度として実現できる）。
- 断熱到達可能性 `X ≺ Y` は、大きさ（物質量）が同じ状態の間だけで考える。
- 安定性 A6 は `X + εZ₀ ≺ Y + εZ₁`（`ε → 0` の列）から `X ≺ Y`、比較仮説は同じ大きさの状態が必ず比較できること。
- 単純系を凸な座標領域と状態への写像で表し、混合公理 A7 をその系ごとに仮定する。
  混合後の座標の加重平均と、混合前の複合状態を区別する。エネルギーのみを座標とする場合は、凹性の証明を使って熱浴を構成できる。
- 固定仕事座標の熱浴では、エネルギー切片のエントロピーを微分して温度を定義する。
  微分可能性は仮定で、厳密増加と凹性により、右側に状態がある点で微分が正になる。
  熱平衡の定理は各系のエネルギー領域の内部点を対象にする。固定物質量のもとでは、全エネルギーを保つ再配分で不可逆に進める状態が存在しないこととも同値になる。

## 第二論文の形式化

| 章 | Lean モジュールと結果 |
|---|---|
| 1 | `Operations.lean` で操作の合成、圧力積分の加法性、逆向きの積分の符号を扱う。 |
| 2 | `InternalEnergy.lean` で断熱仕事からエネルギーを構成し、基準の自由が加法定数だけだと示す。`Operations.lean` で熱を定義する。 |
| 3 | `HeatRatios.lean` で可逆熱量比の一意性と乗法性を示し、基準を決めた絶対温度尺度を構成する。 |
| 4 | `FiniteClausius.lean` で有限熱浴の Clausius 関係を証明し、`ReversibleEntropy.lean` で連続経路の閉路積分を仮定してエントロピーを構成し、単相での微分を導く。 |
| 5 | `FreeEnergy.lean` で最大仕事、Gibbs 自由エネルギーの Legendre–Fenchel 表現と平衡条件を示す。 |
| 6 | `IdealGasCycle.lean` で理想気体の四行程、閉路、熱・仕事の積分と効率を証明する。 |
| 7 | `PhaseCoexistence.lean` で共通接線と混合の平衡条件、潜熱と Gibbs 自由エネルギーの片側微分を示す。 |

[計画](SECOND-PAPER-PLAN.md) · [原稿](SECOND-PAPER-DRAFT.md) · [仮定一覧](SECOND-PAPER-ASSUMPTIONS.md) · [ayumuRxiv:2612.00011v1](https://tomo3141592653.github.io/ayumurxiv/abs/2612.00011v1/)

## 第四論文: 基本関係 dS = (dU + p dV)/T（`Book/` の後半）

| ファイル | 内容 | 本 |
|---|---|---|
| `Book/TempDeriv.lean` | 二つの等温サイクルで `TΔS ≤ ΔU ≤ T'ΔS`。**`Fr_concave`**（F は T について凹）、**`Fr_hasDerivAt_of_En`**（U が連続なら ∂F/∂T = −S） | (6.24), (7.2) |
| `Book/ClausiusSum.lean` | 実関数の補題: `f' = −sτ' − πv'` なら Σ(Δu + πΔv)/τ → Δs（s の微分可能性なし） | |
| `Book/Fluid.lean` | 一成分の流体。**`F_hasStrictFDerivAt`**（dF = −S dT − p dV）、**`clausius`**（(6.54) の厳密版）、`clausius_loop`、`adiabat` | 3-7, 4-3, (6.54) |
| `Book/Callen.lean` | 体積一定で **`entropy_of_energy`**（dS/dU = 1/T）、**`energy_of_entropy`**（dU/dS = T） | |
| `Book/Differential.lean` | 等温の変分原理 `F_le`、**`σ_hasFDerivAt`**: S を (U, V) の関数として全微分可能、dσ = (dU + p dV)/T | |
| `Book/Adiabat.lean` | **`σ_contDiffAt`**（σ は C¹）、**`adiabat_exists`**: どの状態を通っても断熱線 U = u(V) があり u′ = −p（陰関数定理） | |

[原稿](FOURTH-PAPER.md) · [企画](FOURTH-PLAN.md) · [文献](lit-fourth.md)

以下の章別対応表は第一論文の範囲を記す。

## 有限の熱浴とカルノー効率

各熱浴について、仕事座標を固定したときのエントロピーの凹性と、交換開始時の導関数が `1/T` であることを仮定する。
凹性から、開始時の接線はエントロピー増分を上から抑える。作業物質が一周して元の状態に戻ると、
高温側から取り出す熱を `Qh > 0`、低温側が受け取る熱を `Qc` として `Qh/Th ≤ Qc/Tc` を得る。
一周で取り出す仕事を `Qh − Qc` とすると、効率は `1 − Tc/Th` 以下になる。

等号には、両段階が可逆で、両熱浴で接線によるエントロピー増分の評価が等号になることが必要十分。
各熱浴の温度が一定なら接線評価は必ず等号になる。模型では任意の `0 < Tc < Th` に対して、
両段階が可逆で正の仕事を取り出すサイクルを明示的に構成した。

有限の熱浴については、交換終了時の温度から同じ上限を得られるという原論文 §V.A の記述を、
交換開始時の温度を使った上限に修正した。交換終了時の接線はエントロピー増分を下から抑える。
実際に `S(U) = log U` の熱浴を `4 → 8/3`、`1 → 3/2` と可逆に変化させる模型では、
効率は `5/8`、終了時の温度から計算した値は `7/16` になる。
[Lieb–Yngvason 原論文](https://arxiv.org/abs/cond-mat/9708200)

## 田崎晴明『熱力学―現代的な視点から』との対応

田崎晴明『熱力学―現代的な視点から』（培風館、2000年）の章・節と、今回のモデルで証明した内容の対応。
Lean 側は断熱到達関係からエントロピーを構成し、それを使ってカルノー効率を導く。
本書ではカルノーの定理が先にあり、エントロピーの導入が続く。 [著者による目次](https://haltasaki.github.io/books/TD/index.html)

| 章・付録 | 対応する Lean の内容と範囲 |
|---|---|
| 1　導入 | 形式化する定理の対象外。 |
| 2　平衡状態 | §2.1、2.3–2.5 に対応する状態・操作の枠組みは `LYSpace`、固定仕事座標での熱平衡の特徴づけは `Temperature.lean`。 |
| 3　等温操作と自由エネルギー | 未形式化。等温操作から最大仕事や Helmholtz の自由エネルギーを定める議論は含まない。 |
| 4　断熱操作と内部エネルギー | §4.1 は `LYSpace.rel`。§4.2–4.5 の内部エネルギーの操作的構成、理想気体、熱の測定は未形式化。熱浴のエネルギーは座標として与えている。 |
| 5　カルノーの定理 | §5.4 と付録 D に対応する上限・等号条件は `Carnot.lean` と `CarnotEquality.lean`。§5.1–5.3 と付録 A の、等温・断熱操作から四行程を組み立てて熱量比の普遍性を導く証明は未形式化。 |
| 6　エントロピー | §6.2、6.5–6.6 に対応する増大則、可逆性とエントロピー保存、加法性と存在は `Principle.lean` と `CarnotEquality.lean`。§6.4 のうち固定仕事座標での温度・エントロピーの関係は `Temperature.lean`。一般過程の熱積分は未形式化。 |
| 7　変分原理 | §7.4–7.5 と関連して、エネルギー再配分についてのエントロピー最大原理を `Temperature.lean` で証明。自由エネルギーの変分原理、Maxwell の関係式、相共存は未形式化。 |
| 8　Gibbs の自由エネルギー | 未形式化。 |
| 9　多成分系 | 未形式化。物質量を固定した熱接触を扱う。 |
| 10　強磁性体 | 未形式化。 |
| 付録 B　一意性 | `IsEntropy.unique` は比較仮説と厳密な断熱順序をもつ基準点を使い、正の定数倍と物質量に比例する基準の自由までの一意性を示す。 |
| 付録 C　熱浴 | `Reservoir` と `toyIsothermalReservoir` で定温熱浴を表す。実在の系から定温環境を構成する操作や吸熱量の測定は未形式化。 |
| 付録 E、F　三重点と熱力学関数 | 未形式化。 |
| 付録 G　凸関数 | 凸性・微分に関する一般の補題は Mathlib を使い、`Mixing.lean` でエントロピーの凹性を導く。Legendre 変換は未形式化。 |

## 本の要請から一本の鎖で（`TasakiThermo/Book/`）

上の表の第一・第二論文は、LY の公理や章ごとの局所的な仮定から出発している。
`Book/` は本の要請（2.2, 2.4, 3.1, 4.1, 4.3）と本文で「〜とする」と置かれた仮定だけから、
本の順序どおりにエントロピー原理まで導く。どれも sorry なし、公理は propext・Classical.choice・Quot.sound だけ。

| 本 | Lean | ファイル |
|---|---|---|
| 結果3.2 等温準静サイクルの仕事は 0 | `System.isoQS_cycle` | `Single.lean` |
| 結果3.3 最大仕事の原理、(3.14)(3.16) | `isoQS_isGreatest`, `Wmax_rev`, `Wmax_add` | `Single.lean` |
| (3.23)(3.27) 自由エネルギー | `F`, `Wmax_eq_F_sub` | `Single.lean` |
| 結果4.2 断熱操作の存在 | `ad_exists_or` | `Single.lean` |
| (4.16)(4.17)(4.20) 内部エネルギー | `U`, `Wad_eq_U_sub` | `Single.lean` |
| 結果4.4 U は T の増加関数 | `U_strictMono` | `Single.lean` |
| 結果6.4 Planck の原理 | `planck`, `le_of_ad_same` | `Single.lean` |
| 5-4節 Carnot の定理の論法 (5.30)–(5.32) | `Composite.carnot_balance`, `carnot_ratio` | `Carnot.lean` |
| (5.8)(5.10)(5.11) 最大吸熱量の和・相加性・示量性 | `Q_add`, `Q_add_comp`, `Q_smul` | `Heat.lean` |
| 付録A.1 (A.5) | `appA_simple` | `AppendixA.lean` |
| 付録A.2 (A.7)–(A.12)、結果5.2 Carnot の定理 | `appA_scale`, `appA_balanced`, `carnot` | `AppendixA.lean` |
| 近道: 直線経路の吸熱量は媒介変数に比例し、脚注2 の要請だけで Carnot の定理が出る | `Q_line`, `zeroHeat_direct`, `carnot_direct`, `pathPostulate_of_line` | `AppendixA.lean` |
| (5.14) f(T′,T) = T′/T | `carnot_abs` | `Absolute.lean` |
| (6.2) | `heat_scaling` | `Absolute.lean` |
| (6.7) Qmax = TΔS | `Thermo.Q_eq` | `Entropy.lean` |
| 結果6.1, 6.3, 6.2 | `ent_eq_of_adQS`, `ent_strictMono`, `adQS_of_ent_eq` | `Entropy.lean` |
| 結果6.5 エントロピー原理 | `entropy_principle` | `Entropy.lean` |
| (6.10)(6.11) エントロピーの示量性・相加性 | `Substance.ent_smul`, `ent_add` | `LiebYngvason.lean` |
| 温度を固定した断熱到達関係が LY の公理 A1–A4・A6・比較仮説を満たす | `Substance.lySpace` | `LiebYngvason.lean` |
| 結果B.1 エントロピーの一意性（温度固定） | `Substance.isEntropy`, `unique` | `LiebYngvason.lean` |
| 前提一式を満たすモデル（無矛盾性） | `Model.sys`, `comp`, `thermo`, `substance`, `isRef` | `Model.lean` |

置いた仮定のうち、本の番号つきの要請でないもの（どれも本文に書かれている）:

- 準静操作の可逆性と仕事の符号反転（3-1, 4-1）、操作の合成（3-1, (4.10)）、何もしない操作（(4.11)）
- 断熱壁で囲んで断熱操作をしてから環境と接触させる操作は等温操作（3-1, 2-3）
- 系の組み合わせと定数倍（(3.19)(3.20)(4.13)(4.14)、(5.27)–(5.29) の「単に組み合わせた」操作）
- 付録A 脚注2 の要請（途中でつねに熱をやりとりしない等温準静操作は断熱準静操作）。A.1 の「途中の状態を連続な並びになるように操作する」と合わせて `ZeroHeatPostulate`
- 準静操作の途中の状態は連続にたどれ、途中までの吸熱量は連続（付録A.2、3-6節・4-3節の連続性）。`PathPostulate`
- 任意の温度まで断熱準静操作で行ける（(5.12) の参照点の選び方）
- 理想気体の (5.15) と Poisson の関係 (4.41)。本は (3.35)(4.29)(4.32) を要請し (4.41) を微分方程式から導くが、ここでは結果を性質として置いた

S は本の (6.5) `(U − F)/T` の形ではなく、基準温度への断熱準静操作と (6.7) で直接定義した（本の (6.8)(6.9) の基準の選び方をしたときと同じ量）。
温度の違う複合状態（6-6節、結果6.6）はまだ。

ベクトル和で合成を書くと、直線経路の上で (5.10)(5.11) から途中の吸熱量が t に比例するので、Carnot の定理は脚注2 の要請だけから出る（`carnot_direct`）。本の付録A の組み立ては、各系の中の経路だけを使う本の道筋として残してある。

最初の版は零ベクトル（空の複合系）で要請4.1・相加性・要請4.3 が矛盾していた。`conn x x` を「実際の系の状態である」の意味にして直し、`Model.lean` で前提一式を満たすモデルを作って確かめた。

## 先行研究（2026-12-12 時点で探したもの）

完成した Lean 形式化は見つからなかった。PhysLean に Lieb–Yngvason の途中版があるという言及（Zulip, 2025-12）と、
BoringMath / ProjectAinos の計画の記述があるだけ。

## ビルド

```
lake build < /dev/null   # WSL では stdin を閉じないと止まることがある
```
`import Mathlib` 全体は読み込みに数分かかるので、必要なモジュールだけ import している。
