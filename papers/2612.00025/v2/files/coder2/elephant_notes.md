# ゾウ 101版の「同じ文」のまとめ（独立の二人目）

版 101 → 文 89。2版以上のかたまり 9（計21版）、単独 80。候補は全組の最長連続一致語数（cand.py）と、珍しい4語組の共有数（multi.py）で拾い、全版の文を読んで決めた。

## (a) 2版以上のかたまり
| ラベル | 版 | 根拠（一致した語） |
|---|---|---|
| E002 | E002 E029 E053 E054 E077 | Bucay「El elefante encadenado」。「por una cadena que aprisionaba una de sus patas a una」11、「en la tierra y aunque la cadena era gruesa y poderosa me」12、E053–E054 は43。E077 は少し言い換えてあるが「recién nacido sujeto a la estaca. Estoy seguro de que en aquel」などが一致 |
| E005 | E005 E099 | 「truth: that you are like an elephant tethered to a tiny stake. There is within every normal」17 |
| E012 | E012 E052 | John-Roger の2冊。「pound it into the ground and tether the elephant to」10 |
| E018 | E018 E043 | 「elephant's foot and the elephant is chained to a large tree. The elephant」13 |
| E020 | E020 E066 | 「In India elephant keepers train baby elephants to stay put by tying a rope, with a stake」17（E066 は詩の行分け） |
| E022 | E022 E100 | McCormack の寓話。51（断片の重なりを含む）。E100 は引用 |
| E035 | E035 E040 | Nimeth の2つ。「the chain was removed. Now [he] could move freely」9。E035 は左端の字が欠けた OCR で、he を補って数えた |
| E071 | E038 E071 | 「rope, but he doesn't know he can. As a baby, the elephant was」13 |
| E094 | E079 E094 | 「believing them? When did we drive an elephant stake into our subconscious mind? As adult women」16 |

## (b) 迷った組
1. E021 と E018・E043 → **分けた**。タイで捕まえる・大きな木・足を上げて引く・「the tree, but nothing ever happens」・「day after day, until it finally」・「taken out to work and is tied」と順に並び、同じ元の文を軽く直したものに見える。ただし見えている連続一致は E018 と6語、E043 と7語で、8語の条件を満たさない。入れるなら文は 88。
2. E035 と E040 → **まとめた**。機械の値は5語。OCR で消えた he を補うと9語で、著者も同じ。補わないなら文は 90。
3. E061 と E095 → 分けた。「cannot break the chain or move」6語で、E095 の断片がそこで切れる。次が the stake なら8語になるが見えない。
4. E055 と E012・E052 → 分けた。「tether the elephant to it with a」7語。前後は違う。
5. E078 と E079・E094 → 分けた。10トンのゾウと「the same size stake that」5語。語り方は違う。
6. E019 と E078、E041 と E098（バンヤンの木）→ 分けた。話の部品は同じだが文は違う。

8語一致しても決まった言い方としてまとめなかったもの: 「attached to a small stake in the ground」「to a small stake in the ground the」（E019 E028 E042 E043 E068 E070 E085 E086 の間。E043–E068 は9語「to a small stake in the ground. The elephant」）、「a baby elephant is tied to a small」（E001–E017）。

## (c) 規則のあいまいだった点
- 8語に1〜2語足りないが、短い一致が同じ順に何か所も並ぶ「軽い書き直し」をどうするか書いていない（E021）。8語を必ず要る条件と読んで分けた。
- 「OCR の崩れをならした」に、欠けた語を補うことまで含むか分からない（E035–E040）。含むと読んだ。
- 「決まり文句」の範囲が、主張の一文についてしか書いていない。寓話では場面の描写（small stake in the ground）が決まり文句になり、8語を超えることもある。
- 断片の切れ目で一致が切れたとき（E061–E095）、短すぎる一致として分けてよいかは「決まり文句の範囲だけ」の行から推した。
- 言い換えの混じる再録（E077）や要約（E029）は、一部が8語以上一致すればよいと読んだ。

## (d) 見たもの
読んだのは rules.md・elephant_input.tsv・textsim.py と、自分で作ったファイルだけ。リポジトリの中・記憶・ウェブは見ていない。起動時に自動で読み込まれた文脈（CLAUDE.md、git の状態、工房への頼みの文）には「一人目のまとめがある」ことと置き場の名は書いてあったが、まとめの結果は無かった。
著者名は題の欄か断片に書かれたものだけを使った（E038 と E071 が同じ著者かは確かめず、文の一致だけで決めた）。
