# ゆでガエル L2 まとめ（二人目）

96版 → 79文。2版以上のかたまり8つ（25版）、単独71。

## (a) 2版以上のかたまり
- F069（11版）: F069 F048 F055 F018 F012 F050 F044 F023 F095 F077 F043。Scripture 1895 の系統。
  中心は "although a frog jumps readily when put in warm water yet a frog can be boiled without a movement if the water is heated slowly enough" と "of a degree fahrenheit per second the frog never moved and at the end of two and one half hours was found dead"。
  F023 は10語と、結びの "to awaken a community to its needs or its dangers"（F055 と一致）。
  F095・F077・F043 は互いに31〜38語、F012/F018 と13〜16語。
- F002（2版）: F002 F007。全文一致（同じ手紙）
- F068（2版）: F068 F071。全文一致（同じ引用）
- F061（2版）: F061 F051。"the frog that can be slowly boiled alive if the temperature of the water in which he is placed is raised by slight degrees" 24語
- F042（2版）: F042 F016。"him in hot water he'll jump out to boil a frog you put him in cold water and slowly" 19語
- F092（2版）: F092 F004。"nostrils eventually the boiling frog will pass on to his reward having succumbed"
- F065（2版）: F065 F006。"frog in cold water and then warm it up gradually he doesn't" 12語
- F057（2版）: F057 F079。"immediately jump out but if you put him in cool water"、"increase the temperature you can cook him before he"、結びの serious trouble

## (b) 迷った組
1. {F043 F077 F095} と Scripture/Scott の系統: 書き直しだが、話の中身を含む13語（"a moment before that the attention of the frog was never attracted to"）と16語（"heated at the rate of .0036 … the frog never moved"）が一致。8語の条件を満たすので**まとめた**。分けるなら80文。
2. F039–F066: "if you put a frog in boiling water it will jump out but if you" 15語。語数は足りるが全部が誰でも書く出だしで、直後が put / heat に分かれる。**分けた**。
3. F006–F065: 12語。前の言い方（If, however / On the other hand）と a / the が違い、断片はその先が見えない。"warm it up gradually, he doesn't" は決まった言い方ではないと見て**まとめた**。
4. F059–F083: "frog into boiling water of course the frog jumped" 9語。前後（a live frog / a frog、out / immediately）がどちらもすぐ違うので**分けた**。
5. F022–Scripture 系統: "at the rate of .0036 of a degree" 8語。数値の句だけで話の中身を含まず、残りは別の文。元は同じ実験だが**分けた**。
6. F057/F079–F070（10語）・F091（"old saying that if you drop a frog" 8語）: 出だしだけ。**分けた**。
7. F038–F089 "that a frog may be boiled alive without" 8語、続きが違う。F008–F015 9語、F045–F081 9語、F009–F062 10語も決まった言い方だけ。**分けた**。

## (c) rules.md のあいまいな所
- 8語以上の一致でも、全部が決まった言い方のとき（F039–F066 の15語、F057–F070 の10語）。規則の例外は「主張の文が8語前後」のときだけで、長い決まり文句をどうするか書いていない。
- 書き直した文に元の言い回しが13〜16語残るとき（F043・F077・F095）、同じ文か別の文か。
- 鎖でつなぐか。F043 と F069 は直接には6語で、F012/F018 を通してつながる。つながりをたどってよいか書いていない。
- 「主張を含む」の幅。数値の句（F022 の8語）、話のあとの結び（F023 の "to awaken a community…"）を数えるか。
- 語が少し入れ替わって一致が切れるとき（F057–F079 の then / and）と、OCR で語が割れるときの数え方。

## (d) 見たもの
開いたのは rules.md・textsim.py・frog_input.tsv だけ。リポジトリ・記憶・ウェブは見ていない。CLAUDE.md などの指示と、頼んだ窓への依頼文は起動時に自動で文脈に入っていた（ほかの人のまとめの結果は含まれていない）。
