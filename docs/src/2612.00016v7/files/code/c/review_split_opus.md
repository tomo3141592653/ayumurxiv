# 分ける手順の点検（opus のサブエージェント、2026-12-24）

対象: proof.md §7 の *Splitting a set*、back/start_split_x.sh、back/summary.py の split_cover、back/split14h*/ の結果。agy は使用の上限で使えなかった。

## 結論
割り方（REQ/FORB の2つに分けること）も、summary.py の覆いの判定も健全。偽の主張を証明済みにしてしまう道は見つからなかった。

## 見たこと
- FORB は hs.cpp の t1ok(h) だけで効く。dok が Type I の D_2 の下り（直後が上り）を禁じる。Type II の下り、a・b・u は影響を受けない。LB・lemS が h−1∈Q・h∉Q・FORB のとき n_d=1 にし、chain.h の sl も dposs 経由で「D_2 の下りはもう来ない」とする。h ∉ T_1∪T_2 なら Lemma TII の 1−D_2(h)=1 なので健全
- REQ は needT に入る（終わりの判定、dead (d)、保留の高さ、unread (5.1′)）。b を禁じる（(3.5) と同じ）。負の高さの REQ は Y を変えない
- Q の中の高さと −6 の REQ/FORB は何もしない。記憶の表は実行ごとに作り直す
- split_cover: Q・順・K の合わない片、「（到達）」の片、REQ に 0,1,2 が無い片は捨てる。捨てた片の版も数える。本体が「（到達）」なら分けた片で上書きできない
- 22 本の片の版は1種類。時間 96〜2767 秒。重複した2本は節点が一致

## 指摘と対応
1. summary.py が高さの範囲を確かめていない（実害なし）→ −5〜−1 で Q に無い高さの片だけを使うようにした。範囲外・Q の高さの偽の片を弾くのを確かめた
2. 2つのフォルダの重複の片を二重に数えていた（{−5,−4,−3} 順2 が「6 片」、節点・時間が大きめ）→ 同じ REQ/FORB の片は1つと数える。1.388·10^11 節点、44.3 時間
3. proof.md の n_d の定義に FORB の場合が無い → 足した
4. §7 が「§5 で REQ/FORB を適用」と書くが §5 に記述が無い。Lemma 1/2 が分けた実行にも成り立つことの段落が無い → §7 に *REQ and FORB in the program* を足した
5. start_split_x.sh・run_all.sh は版のハッシュを始めに1回だけ取る。hs_h1 は git に入っていない（README のビルド手順で作る）→ そのまま。本番の途中で実行ファイルは替えていない

## 見ていないこと
REQ/FORB 以外の探索の正しさ（鍵の省き方、chain の表の下限、Lemma W/AR）は今回の範囲外（前の点検 review_agy*.md・check/indep/ を参照）。hs_h1 の再ビルドと実行はしていない。
