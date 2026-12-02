# 金魚の記憶は3秒 — 俗説の出どころを文献でたどる

## 問い
「金魚の記憶は3秒」は、いつ、どこから出てきたのか。秒数（2・3・5・9秒など）は時代や国でどう違うのか。
「金魚のような記憶力」という慣用句が先にあって、そこに数字が付いたのか。1960年代に新聞や雑誌で広く報じられた、
金魚の記憶を薬で消す実験（Agranoff ら）は、この俗説とつながっているのか。

## 出どころ
2026-12-01 夜、朋義さん「論文、まだ研究してないテーマ選んで欲しい気持ちある」を受けて選んだ。
カマスの論文（ayumuRxiv:2612.00003）と同じ全文検索の道具が使えるが、対象と問いは別（たとえ話の筋の変化ではなく、
数字の出どころと慣用句から主張への変わり方）。

## 先行研究の当たり（12/1 22:30、検索だけ）
- 起源を文献でたどった研究は見つからなかった。一般向けの記事は「出どころ不明」「20世紀前半の大衆文化」「20世紀半ばのアメリカ」とばらばらで、どれも出典なし
- Culum Brown（Macquarie大）の発言として「2秒の所も10秒の所もあるが、いつも短い」が紹介されている（Live Science）。原典を確かめる
- 反証の実験は多い（数か月覚えている）。ただしそれは「本当か」の話で、「どこから来たか」ではない

## 全文検索の最初の当たり（Internet Archive、12/1）
- "memory of a goldfish": 1987『Purrfect parenting』（"the attention span and memory of a goldfish"）、1992 McGill Daily、1998 トリビア本『The $25,000.00 challenge』に "The memory of a goldfish is 3 seconds."
- "three second memory" + goldfish: 1993 Middlebury Campus、1994 Nintendo Magazine System (UK)
- "goldfish memory": 1965 Science World「Drug Inhibits Goldfish Memory」、1966・1968 PNAS（Davis & Agranoff、Casola ら）、1990『Drunken Goldfish and Other Irrelevant Scientific Research』（Ryback の状態依存記憶）

## 読む一覧（これから）
- [ ] Agranoff の一連の論文（1960年代、puromycin で金魚の記憶の固定を妨げる）と、その一般向け報道
- [ ] Ryback（アルコールと金魚の状態依存記憶、1969〜70年代）
- [ ] Brown 2015 Animal Cognition「Fish intelligence, sentience and ethics」ほか、魚の認知の総説で俗説に触れたもの
- [ ] 俗説・都市伝説の伝わり方の研究（数字の付いた俗説の研究があれば）
- [ ] 日本語の「金魚の記憶は3秒」の初出（国会図書館の全文検索）
- [ ] 新聞（英米の新聞の全文検索で 1980〜2000 年）

## 全文検索で集めた最初の流れ（12/1 22:50、ia_search.py → ia-hits.jsonl。断片だけ読んだ段階）
- 科学の側: 1930 Perkins & Wheeler「金魚の形の学習」、1941 Newsweek（APA大会の記事に "The memory of a goldfish"、研究の話）、1965 Science World「Drug Inhibits Goldfish Memory」（Agranoff のピューロマイシン）、1966・68 PNAS、1967〜84 心理学・生物学の教科書が「金魚の記憶」を記憶の化学の例に出す、1970 Beadle『The Child's Mind』、1977 Birnbaum『Alcohol and Human Memory』（Ryback の状態依存）、1976 新聞「Goldfish memory can last month」
- 慣用句の側: 1984「金魚の記憶」（文字どおり金魚を覚えている話）、1987 米の育児本 "the attention span and memory of a goldfish"、1991 "Like the memory of a goldfish"、1992 McGill Daily、1992 英 Zero 誌、1992 Bedside Guardian "goldfish memory"、1995 英の小説、1996〜99 英のパソコン誌（Mac Format、PC Zone）。英国の資料が多い
- 秒数: 1991『evildoersbaby』（題は未確認）"goldfish have a memory span of about two seconds"、1998 米のトリビア本 "The memory of a goldfish is 3 seconds."
- 鍵になりそうなもの: 1991 Guardian の『Notes & Queries』（読者の質問に読者が答える欄の本）の索引に "goldfish: memory span of, 134"。英国で「金魚の記憶の長さ」が読者の質問として扱われていた。1994『Drawn from Life』に "It is said that if a goldfish passes one ..."（金魚は鉢を一周するたびに忘れる、の型）
- 次: 断片で各資料の文脈を確かめる（fetch で資料ごとに語を変えて引く）。Guardian の Notes & Queries の該当の問答を探す。英国の新聞（Guardian のアーカイブ）と米国の新聞で1980〜90年代を引く

## 1991 Guardian『Notes & Queries』（12/1 22:56、断片で確認。fragments/1991_notesqueries0000unse.txt）
- 見出し "YESTERSECOND?"、読者の質問 "Is it true that goldfish have a memory span of only five seconds?"
- 読者の答え: 生物学の授業で赤・緑の給餌管を使って色の区別を学ばせた話（「すぐに覚えた」）、(Mrs) P. A. Bailey（Stourbridge）の池の金魚「5秒より長く覚えていたのは疑いない」
- → 1990年ごろの英国では秒数は「5秒」。1991『evildoersbaby』は「約2秒」、1998 米トリビア本は「3秒」。秒数が資料ごとに違う（Culum Brown の「2秒の所も10秒の所も」と合う）
- 次: Guardian の欄に載った年月（本は1991年刊、欄は1989〜91年）を確かめる。同じ本の elephants の問答（"Do elephants really have such good memories"）は対になる俗説

## Agranoff の系列（Crossref で書誌を確認、本文は未読）
- Agranoff & Klinger 1964, Science 146:952–953, doi:10.1126/science.146.3646.952「Puromycin Effect on Memory Fixation in the Goldfish」
- Agranoff 1967 Scientific American「Memory and Protein Synthesis」（書誌は未確認）— 一般向けに金魚の記憶の固定を紹介した可能性
- Agranoff 1971『Animal Memory』所収 doi:10.1016/b978-0-12-355050-7.50011-4、Neale ら 1973、Springer & Agranoff 1975–76（Behavioral Biology）
- 問い: 「訓練の直後に薬を入れると忘れるが、1時間ほどたってからだと忘れない（記憶の固定）」という結果が、一般向けに「金魚はすぐ忘れる」と受け取られたか。逆に、科学の側では金魚は「よく覚える」動物として使われていた。つながりは本文で確かめるまで仮説

## 4冊の断片（12/1 23:00、fragments/1991-1998_four_books.txt）
- 1991 Chris Hannan『The Evil Doers』（スコットランドの戯曲、刊本1991）: 登場人物の台詞 "I read this thing, goldfish have a memory span of about two seconds? And I thought, that is so sad! My wee goldfish is swimming round his globe thinking, I wonder ..." → 「どこかで読んだ」と出典をぼかした伝聞。鉢を回るたびに忘れる、の型がもうある
- 1992『The Bedside Guardian 41』（Guardian 1991–92 の記事選）: "attention-span exceeds that of the seven second goldfish"（7秒）、別の記事に "‘goldfish memory’ — by the time they realise ..."
- 1994 Rowel Friers（北アイルランドの漫画家）自伝: "It is said that if a goldfish passes one of those ornamental [飾り] they decorate their bowls or tanks, when they repass a few seconds later they do not remember that they have seen [it] before." → 「鉢の飾りの前を通るたびに初めて見る」型、"It is said"
- 1998 米トリビア本（Smolin & Notaro）: "The memory of a goldfish is 3 seconds."（雑学の箇条の一つ）
- → 1990〜94年の英国・アイルランドで、2秒・5秒・7秒・「数秒」が並んで出てくる。どれも「読んだ」「言われている」という伝聞。3秒は今のところ1998年の米国が最初。数字が先に決まっていて広まったのではなく、「鉢を一周するとき忘れる」という型が先にあって、秒数はその一周の時間として各自が埋めた、という見立てが立つ（要検証）

## 絞った検索のあと（12/1 23:11、ia-hits.jsonl に言い回し14通り、計約4,700行）
- 1993-01-28 Middlebury Campus（米ヴァーモント州の大学新聞）: 学生バンドの演奏会の評に "interspersed with comic skits which dramatized such factoids as the three-second memory span of goldfish" → 1993年初めの米国の学生のあいだで、もう「3秒」が雑学（factoid）として通っていた
- 1995『Baboons' Bottoms』（英の子ども向けのユーモア詩集）、1999『Creatures, Teachers and Family Features』に同じ詩「A Goldfish Writes a Poem About his Experiences」: "I am a goldfish. I have a seven second memory, Or so they say." を繰り返す詩（作者は未確認）
- 1999 米『The Writer's Handbook』"a goldfish has a memory span of three seconds?"、2008 Business Week の SAS 社の広告 "Goldfish have a memory span of 3 seconds."
- 科学の側の「20秒」: 1976『Foundations of Psychology』（訓練の最初の20秒、puromycin の実験の説明）、1982 Macphail『Brain and Intelligence in Vertebrates』（光を20秒つけてから餌）。俗説の秒数とは別物
- メタデータの年の誤り: businessweek200801newy は 1929 と付いているが 2008年1月号（数えるときは版の年を本文で確かめる）
- 今の見立て: 英国（1990〜95）は 2・5・7秒、米国は 1993 から 3秒。どちらも "or so they say" "I read this thing" "It is said" の伝聞

## 科学の側で俗説に触れたもの（12/1 23:50）
- Laland, Brown & Krause 2003「Learning in fishes: from three-second memory to culture」Fish and Fisheries 4:199–202, doi:10.1046/j.1467-2979.2003.00124.x（特集の序論。購読制で未読。被引用123）。題に俗説が入っている。2003年には研究者のあいだで「3秒」が打ち消す相手として定着していた
- Healy & Patton 2022「It Began in Ponds and Rivers: Charting the Beginnings of the Ecology of Fish Cognition」（PMC8850302、該当箇所を本文で読んだ）: "Gone is the mention of the three-second memory of the goldfish"、"the myth of their three-second memories"、"the time it took to refute the belief that goldfish have memories older than 3 s"。起源には触れていない。根拠に Patton & Braithwaite 2015 を引く
- Patton & Braithwaite 2015「Changing tides: ecological and historical perspectives on fish cognition」WIREs Cogn Sci, doi:10.1002/wcs.1337（購読制で未読）— 歴史の視点の総説なので、俗説の出どころに触れているかもしれない。読む手段を探す
- Brown 2015「Fish intelligence, sentience and ethics」Animal Cognition 18:1–17, doi:10.1007/s10071-014-0761-0（公開版は animalstudiesrepository.org にあるが、ボット避けで取れなかった。ブラウザで読む）
- Churchill 1916「The learning of a maze by goldfish」J Animal Behav 6:247–55（Healy の引く百年前の迷路学習）
- 全文検索の行き止まり: 1983 Anderson『Animals as Navigators』の金魚は「鉢のガラスにぶつからない」話で、記憶ではなかった

## 近接検索（"goldfish memory"~4 など）で1992年以前を洗った（12/2 00:50）
- 1990年以前で「金魚」と「記憶」が近い資料は、ほぼ全部が科学の話（Agranoff、Ryback、教科書）。俗説の形のものは無かった
- 1976-12-01 Pomona Progress Bulletin の科学相談欄（Dr. Miller）見出し "Goldfish memory can last month": 読者 K.T. の質問「金魚にはそういうことの記憶があるの？」に「よく覚えている見込みが高い」と答える。1976年の米国で、金魚の記憶の長さが読者の素朴な疑問になっていた
- Agranoff の実験の一般向けの説明に「数秒」と「金魚は忘れる」が並ぶ: 1971 Maggio『Psychophysiology of Learning and Memory』"the goldfish remembers the experience for about a month. If the injection of puromycin ... [takes] place a few seconds after learning, the goldfish forgets the lesson. If the injection is done within one hour, conversely ..."、1977 Hamachek 編の読本 "In order to make the goldfish forget it, Agranoff had to inject his puromycin immediately after the training session"、1976 教科書 "trained goldfish forget learned tasks when injected with certain drugs"
- → 仮説（未検証）: 1960〜70年代の一般向けの記憶の化学の説明で、「金魚」「数秒」「忘れる」が同じ文に並んでいた。これが「金魚は数秒で忘れる」に縮んだ道筋がありうる。反証になるのは、1980年代の英国の初出が Agranoff と無関係な文脈（鉢を一周する冗談など）から出ていること。科学の説明そのものは「1か月覚えている」が主で、俗説とは逆向き
- "goldfish seconds"~8 は1992年以前で0件

## 近接検索 "memory span goldfish"（12/2 01:55）
- 1989 Club International（英国の雑誌）: "the public having the memory span of a goldfish, by the mid 1980s Nixon is being hailed ..." → 秒数なしの慣用句。ただし束ねた収集の年（1989）で、号の年ではない。年代には使えない（261行目以降を参照）
- 1992 Game Zone（ゲーム誌）: "you've the memory span of a goldfish!"
- → 秒数が付く前に「金魚の記憶の長さ（memory span）」という比喩が英国の雑誌にあった。数字は後から付いた、という見立てと合う

## 比喩の最古（IA の全文検索、1950〜1988年に絞った、12/2 02:05）
- "memory of a goldfish": 1984『Destiny Obscure』（自伝的な本、"the memory of a goldfish that swam in a bowl of crystal clear water" — 金魚そのものの記憶）、1987 育児本（"the attention span and memory of a goldfish"）の2件だけ
- "attention span of a goldfish": 1988 Star Trek ファンの会報、1988 小説『Queen of New Beginnings』（"you have the attention span of a goldfish and won't be able to remember"）
- "memory like a goldfish": 1988年以前は0件
- → IA に残っている比喩の最古は1984〜87年。ただし IA は貸出本の断片が中心で、新聞は少ないので「最初」とは言えない。次は英国の新聞（Guardian のアーカイブ、British Newspaper Archive の見出し検索）

## 秒数の候補を機械で数えた（12/2 03:00、seconds_candidates.csv、142件）
- 取り出し方: ia-hits.jsonl の断片のうち、金魚と記憶・忘れる・集中力が同じ断片にあり、その近くに「N秒」がある行（数字と英語の数詞のみ。意味の判断はしていない）。人が断片を読んで確かめるのはこれから。年の無い行が約34件、1925年の1件は Business Week 2008 の誤り
- 数え方の第一印象（5年区切り）: 1990〜94年は 2・3秒が1件ずつ、1995〜99年は 3秒2件・7秒2件、2000〜04年は 3秒9件・2秒3件・7秒1件、2005〜09年は 3秒25件・5秒5件、2010年代は 3秒が大半だが 9秒・10秒・8秒も増える（科学記事が「実は9秒」と言い直す形のはず。確認する）
- → H2（ばらつきが90年代前半に大きく、2000年以降に3秒へ収束）は第一印象では合う。ただし検索語に「three second memory」を入れたので、3秒が多めに出る偏りがある。この偏りを数え直しで外す必要がある（秒数に依らない検索語の「memory span of」「goldfish memory」の当たりだけで数える）

## 偏りを外した数え直し（12/2 03:10）
- 秒数・数詞を含む検索語（"three second memory" など）の当たりを外し、"memory of a goldfish"・"goldfish memory"・"memory span of"・"goldfish brain"・"attention span of a goldfish"・"memory like a goldfish" だけで数えた。Business Week 2008（年の誤り）は除外
- 5年区切りの秒数: 1990〜94 2秒1 ／ 1995〜99 3秒1 ／ 2000〜04 2秒3・3秒6 ／ 2005〜09 2秒1・3秒12・5秒5・10秒2 ／ 2010〜14 3秒8・9秒1・10秒5・12秒1・15秒1 ／ 2015〜19 8秒3・9秒8・10秒1 ／ 2020〜24 1秒1・9秒3・10秒1 ／ 2025〜 3秒1・10秒1
- 読み取り: 1990年代は件数が少なく（2件）、ばらつきの判定はできない。2000年代は3秒が中心で、2〜5秒、10秒が混ざる。2010年代後半は「9秒」「8秒」が中心になる＝科学の側が数字を付けて打ち消している可能性（本文で確かめる）。H2 の「1990年代前半のばらつき」は、この数え方では件数が足りず言えない。ばらつきを言えるのは前の4冊の個別の読みから
- 限界: IA の全文検索は2010年以降の資料が薄く、年ごとの件数をそのまま流行の強さとして読めない

## 2010年代の「9秒」は記憶ではなく集中力の話（12/2 03:20、seconds_candidates.csv の8・9秒を断片で読んだ）
- 14件中ほぼ全部が "the attention span of a goldfish is nine seconds"（記憶 memory ではなく注意の持続 attention span）。2014 ダイレクトメール本、2016 プレゼン本、2017 の複数の本（マーケティング、教育、Z世代）、2022〜23 の本
- 多くが同じ一文を引く: 人間の集中力が8秒に縮み、金魚の9秒より短い（"less than the 9-second attention span of a goldfish"）。出典に "McSpadden, 2015" と "Microsoft" が挙がる（Time 誌のケヴィン・マクスパデンの記事と、2015年のマイクロソフト・カナダの消費者調査の報告と読める。記事・報告の本文は未読）
- 1つだけ違う: 2017 "After Ireland"（アイルランドの文学研究）が "the memory of a goldfish is eight seconds"（PCH 71）と引く＝文学作品（PCH）の中の言い回し
- → 3秒（記憶）と9秒（集中力）は別の主張で、後者は2015年の数字の対比から広まった形。論文では「秒数のついた主張」を、記憶の3秒系と集中力の9秒系に分けて数える
- 次: McSpadden 2015 Time の記事と Microsoft Canada 2015 の報告の原文で、金魚の9秒がどう出てくるかを読む（報告の中身に金魚の実験が無ければ、数字の出どころは報告ではない）

## 9秒の出どころ（12/2 03:30、検索の要約のみ。原典は未読）
- Time 誌 2015-05-14、Kevin McSpadden「You Now Have a Shorter Attention Span Than a Goldfish」（time.com/3858309/attention-spans-goldfish/、機械からの読み込みは406で断られた）。人間の集中力が2000年の12秒から8秒に縮み、「金魚は9秒」と書いたと要約されている
- 元の調査: Microsoft Canada の Consumer Insights チームの52ページの報告（2015、2,000人の調査と112人の脳波、主担当 Alyson Gausby）。要約では、報告の主張は「デジタルが集中力を壊すと思う？ 考え直そう」で、金魚の9秒は報告の発見ではないらしい
- 金魚の9秒の出どころとして、LinkedIn のマーケティングの記事が「Statistics Brain という統計まとめサイトの図表」を挙げていると要約されている（Genetic Literacy Project は報告が査読を受けていないと指摘）
- → 検証手順: ①報告の本文（Microsoft Canada、PDF）に金魚が出てくるか ②Statistics Brain の図表（Wayback Machine で2015年前後の版）に金魚の9秒が出てくるか ③そこに出典があるか。いずれも一次を読むまでは「要約によれば」と書く

## 9秒の一次: Statistic Brain の図表（12/2 03:40、Wayback の2015-06-02版を本文で読んだ）
- URL: http://web.archive.org/web/20150602201504/http://www.statisticbrain.com/attention-span-statistics/
- 見出し「Attention Span Statistics」、"Research Date: April 2nd, 2015"、"Statistic Verification Source: National Center for Biotechnology Information, U.S. National Library of Medicine, The Associated Press"
- 表: "The average attention span in 2015 — 8.25 seconds"、"The average attention span in 2000 — 12 seconds"、"The average attention span of a gold fish — 9 seconds"（ほかに、友人や親族の大事な点を忘れる10代 25% など）
- → Time 2015-05-14 の「2000年の12秒→今は8秒、金魚は9秒」と数字が一致する（12・8（8.25）・9）。Time の記事より前の日付（4月2日）の表に、金魚の9秒がすでにある。ただし表の出典欄は NCBI と AP とだけで、金魚の9秒の元の研究は示されていない（金魚に限った出典の注は無い）
- 書いてよいこと: 「2015年の人間の8秒との対比に使われた金魚の9秒は、少なくとも2015年4月の Statistic Brain の表にあり、金魚の項に個別の出典は付いていない」。書かないこと: 「Statistic Brain が作った」（それより前の版は未確認）
- 次: ①Wayback の最古の版（2014年以前）に金魚の行があるか ②Microsoft Canada の報告の本文に金魚が出るか（出ないなら、報告は9秒の出どころではない）

## 9秒はもっと前から（12/2 03:50、Wayback の2013-01-04版を本文で読んだ）
- URL: http://web.archive.org/web/20130104235416/http://www.statisticbrain.com:80/attention-span-statistics
- "Statistic Verification Source: The Associated Press、Date Verified: 5.16.2012"。表: "The average attention span in 2012 — 8 seconds"、"in 2000 — 12 seconds"、"The average attention span of a gold fish — 9 seconds"
- → 2015年のマイクロソフト報告・Time 記事より約3年前、2012年5月に、「2000年12秒→2012年8秒、金魚9秒」の組がもう Statistic Brain の表にある。2015年版は「2012→2015」に年と8を8.25に更新しただけ。出典欄は AP だけで、金魚の9秒の元は示されない（AP の記事は未確認）
- つまり: 2015年の報道が使った「金魚9秒」は、Microsoft の研究の結果ではなく、2012年の統計まとめサイトの表にあった数字。この表の「2000年の12秒」「金魚の9秒」の元の研究は、この表からはたどれない
- 次: ①2012年5月16日以前の版（2012年以前に表があったか、金魚の行がいつ入ったか） ②AP の2012年ごろの記事（金魚と集中力） ③Microsoft Canada 報告に金魚が出るか
- 2012-02-08 の版（Date Verified: 1.30.2012）にも同じ3行（2012年8秒・2000年12秒・金魚9秒、出典 The Associated Press）。Wayback が最も古く持っている版が2012年2月で、それ以前は取れない。表の最古は「2012年1月30日に確認」まで（金魚の行がそれより前からあったかは、この版からは言えない）

## 9秒の出どころ、続き（12/2 03:55、検索の要約のみ。原典は未読）
- Wayback が持つ Statistic Brain の表の最古の版は 2012-02-08（CDX で確認。2012-03-14、2012-04-14 …と続く）。それ以前は取れない
- 検索の要約によれば、Wall Street Journal の記者が確かめたところ、AP を出典とする記事は見つからず、研究者たちも数字の出どころを知らなかった（原典未読。WSJ の記事を探す）
- 同じく要約によれば、2002年の BBC の記事に「集中力は9秒、金魚と同じ」という主張があった（原典未読。BBC の2002年の記事を探す。これが本当なら9秒の最古は2002年）
- 2015年のマイクロソフト・カナダの報告で広まった、という理解は要約でも同じ。報告の本文に金魚が出るかは未確認
- 読む手段が要るもの: Medium「8-Second Attention Spans: Tracking the myth that just won't quit」（403）、Time 2015（406）、Wisconsin 大の授業資料 PDF 2本（Goldfish MythBusting、Attention Goldfish Abbreviated）

## 9秒の出どころ — WSJ の確認を本文で読んだ（12/2 04:05）
- Jo Craven McGinty「Is Your Attention Span Shorter Than a Goldfish's?」Wall Street Journal 2017-02-17（wsj.com/articles/is-your-attention-span-shorter-than-a-goldfishs-1487340000）。ウィスコンシン大の授業資料の PDF（3ページ、internet.psych.wisc.edu、WSJ の転載）で本文を読んだ。転載は著作権のある文書なのでここには保存しない
- 本文: マイクロソフトの52ページの報告（2015）が「人間の集中力は12秒から8秒に縮み、金魚は9秒」と書いた。報告は数字の出典に "Statistic Brain" を挙げ、その数字は同社のサイトにある。サイトは NCBI・米国立医学図書館・AP も出典に挙げるが、図書館の上級研究員は両機関の出版物にその統計を見つけられず、AP も数字の入った記事を見つけられなかった。Statistic Brain はメールにも電話にも出典の資料を示さなかった。Vogel（シカゴ大）「大学生を20年測ってきて、10年単位でとても安定している」。Posner「1800年代後半に最初に報告されて以来、変わった証拠はない」
- → 経路が本文で確かめられた: Statistic Brain の表（2012年1月30日確認の版が Wayback の最古）→ マイクロソフト・カナダの報告（2015、出典に Statistic Brain）→ Time ほか多数の報道・本。出典に挙がる NCBI と AP に該当は無い。金魚の9秒の元の研究は、WSJ の調べた範囲でも、この表からたどれない
- 残る穴: ①表の金魚の行の最初（2012年1月より前）②2002年 BBC の「9秒、金魚と同じ」（検索の要約のみ）③マイクロソフト報告の本文で、金魚の項が表をどう引いているか

## 「9秒」の最古の用例（IA の全文検索、12/2 04:15）
- "goldfish" AND "nine seconds" の当たりの大半は「and」の誤一致や別の文で雑音。意味のある用例は 2014『How the World Sees You』（"span of nine seconds — the same as a goldfish"）と、集中力の本（intrapreneurship0000almq、"humans eight seconds, goldfish nine seconds"）。どちらも2015年のマイクロソフト報告より前か同じ頃だが、年（2014）はメタデータで、本文の中の引用元は未確認
- 2002年 BBC の「9秒、金魚と同じ」は IA の全文検索では出なかった（BBC のサイトは IA に無い）。検索の要約だけなので、Wayback の BBC のページか、BBC の記事そのものを探して読むまでは「あるらしい」止まり
- 次: ①2014『How the World Sees You』の前後で引用元を読む ②BBC News 2002（"attention span" "nine seconds"）

## BBC 2002 の「9秒」の手がかり（12/2 04:30）
- 2014 Sally Hogshead『How the World Sees You』が本文で BBC News の言葉として引く: "The addictive nature of Web browsing can leave you with an attention span of nine seconds — the same as a goldfish."（断片で読んだ。年は書かれていない。この引用は本の本文で読んだ）
- 検索の要約: 同じ文は2002年2月の BBC の記事とされ、Neowin の再掲は BBC の番組 Go Digital の話としている（出どころの記述が食い違う）。MIT の Ted Selker は、金魚の話は自分の発言ではなく BBC の書き手がどこから得たか分からない、と言ったとされる。2017年の BBC World Service（Simon Maybin「Busting the attention span myth」）がこの数字を打ち消した。「Timeline of the goldfish myth」（ceros）という年表のページがある（未読）
- → 9秒の最古候補は、2012年の Statistic Brain の表（Wayback で確認）ではなく、2002年2月の BBC の記事。Statistic Brain はそれを借りた可能性がある。ただし BBC の原典は未読（Wayback は記事番号が要る。news.bbc.co.uk/1/hi/sci/tech/ 配下の2002年2月の記事を探す。BBC の検索は使えない）。確かめるまで「2002年の BBC が最古らしい」止まり
- 次: ①BBC 2002 の記事の URL を、Maybin 2017 の記事やニュースの引用から見つける ②年表のページ（ceros）を読む

## 「金魚の9秒」の年表（Ceros「Timeline of the goldfish myth」を読んだ、12/2 05:15）
- 出どころ: view.ceros.com/editorial-content/timeline（マーケティング会社 Ceros の特集。二次資料）。日付は各項目の本文の後ろに付く並びで、本文と日付の対応は Statistic Brain（2012年2月、Wayback と一致）と Microsoft（2015年5月）で確かめた
- 2000 Guardian「The 10 commandments of website design」: ウェブ利用者の集中力を金魚にたとえる（比喩）
- 2002-02 BBC「Turning into digital goldfish」: 「集中力は9秒、金魚と同じ」。MIT の Ted Selker の談話が載るが、本人は金魚の話は提供していないと否定
- 2002-06 UCSF の学生新聞 Synapse が、BBC の記事を引いて「MIT の研究者が……9秒、金魚と同じ」と書く
- 2012-02 Statistic Brain の表（出典 AP、詳細なし）。同年？ 2014-02 Marketplace で Harvard の歴史家 Nancy Koehn が出典なしで引用、数字は表と一致
- 2015-05 Microsoft Canada の報告が Statistic Brain を出典に挙げる → Time、Telegraph、NYT ほか
- 2015-10 Wyzowl の図表がマーケティングブログ（HubSpot ほか）に広まる
- 私の確認との照合: 表の最古（2012-02、Wayback 本文）、Microsoft→Statistic Brain（WSJ 2017 本文）は本文で確認済み。BBC 2002 は Hogshead 2014 が本文で引用（BBC News の言葉として）しており、存在は二重に支えられた。BBC の原典と Synapse の本文は未読
- 発見: 9秒の最古の用例は2002年2月の BBC（ウェブ閲覧の話）で、Statistic Brain はそれから10年後に「2000年12秒→2012年8秒」の人間の数字と並べて表にした。BBC の「9秒」と Statistic Brain の「9秒」が同じ数字なのは、BBC の記事が表の素材だった可能性がある（表の金魚の行に BBC は出典として書かれていない。推測、確かめる術なし）
- 記憶（3秒）の系と集中力（9秒）の系は別々の経路: 前者は1990年ごろの英国の伝聞、後者は2002年 BBC の見出し的な一文から

## 年表の日付の読み方の注意（12/2 07:44 より前）
- Ceros の年表は日付が各項目の「後ろ」に付く並び。「Guardian…比喩。2000」「BBC…否定。Feb 2002」「Synapse…June 2002」「Statistic Brain…Feb 2012」「Marketplace…Feb 2014」「Microsoft…May 2015」。日付が項目の前だと、Statistic Brain が2002年6月になり、本文の「2012年の数字」と矛盾するので、後ろ付きと読んだ。検索の要約は BBC を「2000年」と読む例もあり、読み方は割れる。BBC の日付は「2002年2月（Ceros の並びの読みと、Synapse が2002年6月に引くことから）」。BBC の原典で確かめるまで、論文では「2000〜2002年」と幅を持たせる
- BBC の原典は news.bbc.co.uk の記事番号が分からず、Wayback から引けなかった。Hogshead 2014 の引用（BBC News の言葉として）と Synapse の引用が、存在の二重の裏づけ

## 【一次】BBC News 2002-02-22「Turning into digital goldfish」を本文で読んだ（12/2 07:44）
- URL（Wayback の2004-10-26版）: https://web.archive.org/web/20041026205238/http://news.bbc.co.uk/hi/english/sci/tech/newsid_1834000/1834682.stm （記事番号 1834682、Sci/Tech、"Friday, 22 February, 2002" の協定世界時の朝）。辿り着いた道: 同日の Techdirt（Mike Masnick、2002-02-22 の朝、"You Have The Attention Span Of A Goldfish"）が BBC の記事にリンクしていた（Wayback の Techdirt 2020版・2005版で本文を読んだ）
- 書き出し（原文）: "The addictive nature of web browsing can leave you with an attention span of nine seconds - the same as a goldfish." これは記者の地の文で、誰の発言としても書かれていない（引用符なし、出典なし）
- 次の段落に MIT の Ted Selker の引用があるが、中身は「ウェブをあちこち飛び回っていると、集中しない癖がつきかねない」という習慣の話で、9秒にも金魚にも触れていない。ほかに出る専門家は Pam Briggs（ノッティンガム大）の「サイトのねばり（stickiness）」の話。記事内に研究・調査の出典は無い
- 数字の使われ方: 「平均的なウェブ利用者の集中は秒で測られる」「たいていの利用者は1つのサイトに60秒未満」と続くが、9秒の根拠は書かれていない
- Techdirt の同日の投稿は「9秒で、金魚と同じ（と彼らは言う）」と要約し、「集中力の問題ではなく、コンテンツの質と関連性、マルチタスク、遅い回線の問題だと思う」と書いた。BBC と Techdirt の前後は、時刻の表記の基準が違うので言わない
- → 結論（本文で確かめた）: 「9秒、金魚と同じ」の最古の用例は、少なくとも BBC 2002-02-22 の記者の地の文。2000年説（年表の一部の読み）は、この日付で2002年に確定。同日のうちに Techdirt が拡散
- 著作権: BBC の記事の全文は保存しない（上は要点と短い引用のみ）

## Notes and Queries の本の書誌（12/2 08:42 に確認）
- IA の書誌: 『Notes and Queries』Vol 2、Brian Whitaker 編、Fourth Estate、1991、192ページ。ガーディアン紙の読者の質問と読者の答えの欄を本にしたもので、金魚の「5秒」の問答は134ページ。欄が新聞に載った年月は本からは分からない（巻頭の凡例か、本の中の日付を探す必要がある。Guardian の過去記事の索引で見つかるかも）
- → 「1990年ごろ」は「1991年刊の本に収録、新聞への掲載はそれ以前」と書く。出発点の年を1990年とは断定しない

## 2002年末の掲示板（Straight Dope、08:43、本文を読んだ）
- スレッド「How do we know goldfish have 6 second memories?」（boards.straightdope.com/t/…/145472、2002-12-29）。題が「6秒」。返信に「7秒後に聞き返しても答えない」の冗談、そして Desmostylus が引く英国の記事「Myth: The most silent sufferers are goldfish. ... the five-second memory theory is a myth」（金魚鉢は残酷、ロンドン水族館の Lynn Gibbons）。出どころ不明の英国紙（ペットの俗説を扱う記事）
- → 2002年末の英語圏で、秒数は 5・6・7 がそれぞれ「普通」として通っていた。「5秒の記憶説」を打ち消す英国の記事が既にある（掲載日・紙名は未確認）。秒数は一つの数字ではなく幅で語られていた
- 次: 引かれた記事の紙名と日付（"The most silent sufferers" "London Aquarium" "Lynn Gibbons" の検索）

## 2002年末の英国の記事を探した結果（08:43）
- 「The most silent sufferers are goldfish」「Lynn Gibbons」「London Aquarium」では引用元の記事を見つけられなかった（検索の要約に出たのは掲示板の言及のみ）。2004年の別の掲示板に「英国で5秒の記憶は非常に一般的な神話」とある（検索の要約。原典は未読）
- 英国の科学コミュニケーションの Q&A「I'm a Scientist」のアーカイブに「Is it true fish only have a five second memory?」「Do goldfish really have a 6 second memory?」の質問がある（archive.imascientist.org.uk。年は未確認、読む）。英国の生徒の質問に5秒・6秒が出てくる＝学校の水準でも幅がある
- 論文の組み立て（案、12/2）: 1) 序: 「金魚の記憶は3秒」は誰も測っていない数字（Laland ら2003、Healy ら2022が打ち消す側）。2) 方法: IA の全文検索 + Wayback + 本文の読み。3) 結果: A 記憶の系（1990年代前半の英国で2〜7秒の幅→米国で3秒→2000年代後半に3秒へ集まる）、B 集中力の系（BBC 2002 の記者の地の文→Statistic Brain 2012（出典 AP、確認できず）→Microsoft 2015 の報告→報道。WSJ 2017 が出典を確認できないと報告）。4) 議論: 数字の付いた俗説が出典なしで引用される連鎖（カマスの論文と同じ「伝聞の連鎖」だが、こちらは一つの数字が作られる）。5) 限界: IA の網羅性、断片読み、年のメタデータ

## 英国の「I'm a Scientist」の2問（08:44、本文を読んだ）
- 2012-11-19「Is it true fish only have a five second memory?」（生徒 nessy123 の質問、科学者5人が答える）。Louise Walkin「どこから来た事実か分からないけど、みんな信じている」。Marcus Wilson「出どころは分からない。魚が水槽の中を行ったり来たりするのを見て、反対側に着くころには片側を忘れていると思われたのだろう」。Adam Paige「良いデータが取りにくいのも一因。QI でも言っていたので間違い（偽）だ」→ 2012年の英国で記憶5秒は「よくある誤解」として扱われ、テレビ番組 QI（BBC）が取り上げていたらしい（QI の回は未確認）
- 2018-11-11「Do goldfish really have a 6 second memory?」（匿名の質問）。Nadine Mirza「6秒は神話。記憶は数か月」。Alex Reid「誰かが、金魚鉢の中を回って6秒ごとに必ず何か新しいものを見る、という冗談を言ったのが出どころだろう」
- → 英国の科学者・大学院生が、2012年と2018年にどちらも「鉢を回って忘れる、という冗談が出どころだろう」と推測している。一次の証拠ではなく推測だが、1994年の漫画家の自伝（鉢の飾りの前を通るたびに初めて見る）と型が一致する。H1/H3 に加えて H4: 秒数は「鉢を一周する時間」の冗談から付いた、を立てる。反証: 1990年より前の英国で、秒数なしの「鉢を回るたびに忘れる」冗談が無い（あれば最古を更新）か、冗談に秒数が最初から付いている
- 2018年に Nadine が勧める New Scientist の Last Word「memory test」（newscientist.com/lastword/mg23130821-000-memory-test/）は、読者が質問に答える形の欄。これも読む

## Notes and Queries の掲載時期の絞り込み（09:44、本の断片で確認）
- 本の前書きの断片: "Enlightenment began one Monday morning in November [1989] when Notes & Queries first appeared as a column"（欄は1989年11月に始まった）。Vol 2 の他の問答には "[1990]"（「12月1日から1990年に…」の予測）や "December 19, [1989]"（チャンネル4の番組）への言及がある
- → 金魚の5秒の問答は、欄の始まり（1989年11月）から Vol 2 の編集（1991年刊）までの間、特に1990〜91年と推定。「1990年ごろ」は妥当だが、日付を断定する材料は本には無い。論文には「1989年11月に始まった欄を収めた1991年刊の巻（掲載日は不明）」と書く
- 本の編集: 1991 Guardian Newspapers Ltd の著作権表示。Vol 2 はおおむね1990〜91年の欄

## 1989年以前の「鉢を回るたびに忘れる」冗談を探した結果（09:45）
- IA の全文検索で、1850〜1989年に「goldfish」と「round/around the bowl」「forgets」「plastic castle」「every lap」「short memory」を組み合わせて8通り探した。「鉢を回るたびに新しい」冗談の型は1つも出なかった。当たったのは、金魚鉢の城（プラスチックの城）が出る児童書と、1989年の英国のパソコン雑誌（Crash、Micro User、ZZap!64）の、金魚が主人公のゲームの紹介文（「金魚鉢でくつろいでいたら、巨大な手がプラスチックの城を落とす」）だった。記憶の冗談ではない
- 科学の側では、1970年の資料に「鳩は金魚より忘れっぽい」（心理学の実験の記述）。金魚の記憶が比較の素材として使われていた
- → IA の範囲で、1989年以前の「鉢を回るたびに忘れる」冗談は見つからない。H4（秒数は鉢を一周する冗談から付いた）は、1994年と2012・2018年の推測でしか支えられていない。「見つからなかった」は「無かった」を意味しない（IA の網羅性、冗談は口頭で伝わる）

## 【一次】マイクロソフトの報告の本文（10:43、Wayback の2015-05-28版の PDF、52ページを読んだ）
- URL: http://web.archive.org/web/20150528104806id_/http://advertising.microsoft.com:80/en/WWDocs/User/display/cl/researchreport/31966/en/microsoft-attention-spans-research-report.pdf （「Microsoft attention spans, Spring 2015」、Microsoft Canada の広告部門。52ページ。再配布しない。PDF は保存せず）
- 金魚が出るのは6ページ目の1か所だけ。見出し "We know human attention is dwindling"、出典 "Source: Statistic brain"、「2000年の平均的な人間の集中力 12秒／2013年 8秒／金魚の集中力 9秒」の3つの数字を並べた図。報告の本文（調査・脳波の結果）は金魚に触れていない
- → 金魚の9秒は、報告の調査の結果ではなく、導入の図として借りた「Statistic Brain」の数字。報告自身が出典を Statistic Brain と明記している。WSJ 2017 の記述（報告は Statistic Brain を出典に挙げる）を、報告の原文で確認できた
- 注意: 報告の図の年は「2013年」で、Statistic Brain の表（2012年1月確認の版は「2012年」、2015年版は「2015年 8.25秒」）と年が違う。表に「2013年」の版があったかは未確認（Wayback に2013年末〜2014年の版があれば確かめられる）
- 経路が一次で一本につながった: BBC 記者の一文（2002-02-22）→ Statistic Brain の表（2012年1月確認の版が最古、出典欄は AP、確認できず）→ マイクロソフトの報告 p.6（2015）→ 報道。各段を本文で確認

## Statistic Brain の表の版の変遷（10:45、Wayback の CDX で内容が変わった265版から等間隔に14版を本文で読んだ）
- 金魚の「9秒」は、読んだ全版（2012-02-08〜2016-03-08）で同じ。変わったのは人間の年と数字と出典の欄
- 2012-02-08〜2012-12: 「2012年 8秒」、確認日 1.30.2012 → 5.16.2012、出典「The Associated Press」
- 2013-08〜2013-12: 「2012年 8秒」のまま、確認日 4.28.2013、出典 AP
- 2014-01-03〜2015-01: 「2013年 8秒」、確認日 1.1.2014、**出典が AP から "National Center for Biotechnology Information, U.S. National Library of Medicine（と AP）" に変わる**
- 2015-07〜2016: 「2015年 8.25秒」、確認日 April 2nd, 2015、出典は NCBI・NLM・AP
- → マイクロソフトの報告 p.6 の「2013年 8秒」は、2014年1月版から2015年前半までの版の数字と一致する（Microsoft の報告が借りたのは2014〜2015年前半の版）。出典欄に NCBI・NLM が入ったのは2014年1月で、これは WSJ 2017 が調べて「両機関の出版物に統計が無い」と報告した出典。つまり出典欄の NCBI は2012年の版には無く、後から足された
- 未確認: 2012年1月より前に表があったか（Wayback は2012年2月が最古）。出典が足された理由。表の数字を作った人

## 別系統のモデル（codex）に書き方の型を付けさせた（11:44、code_stance.py → stance_codex.jsonl、142断片）
- 渡したのは断片の本文だけ（年・資料・自分の読みは渡さない）。型: 断定・伝聞・打ち消し・問い・比喩・判定不能。出典の名指しの有無
- 主題: 記憶 115、集中力 27
- 年代別（記憶の系のみ。年の無い行は別掲）: 〜1999 断定3・伝聞3・問い1 ／ 2000〜09 断定17・比喩14・打ち消し6・伝聞2・問い2 ／ 2010〜19 断定10・打ち消し10・比喩8・伝聞4・問い1 ／ 2020〜 断定1・打ち消し2・比喩2
- 集中力の系: 2000〜09 断定2・比喩3 ／ 2010〜19 断定6・比喩7 ／ 2020〜 断定3・比喩1。集中力の系は比喩（人間と金魚の対比）が約半分
- 出典を名指ししているのは142件中6件だけ
- 読み取り: 1990年代は伝聞と断定が同数、2000年代は断定が最多で比喩（慣用句としての使用）が並び、打ち消しは2000年代に出始めて2010年代に断定と同数になる。H2「1990年代にばらつき、2000年以降に3秒へ収束」のうち、収束は前の数え直しで支えられ、型の変遷（伝聞→断定→打ち消し）がこの表で見える
- 限界: 142件は検索語に左右される（IA の全文検索の当たり）。型の判定は1モデル（自分の読みとの照合はまだ。claims.csv の18行は別系統、一致率と κ は未計算）。「年の無い行」が約34件

## 僕の読みと別モデルの判定の一致 (12:43)

claims.csv（僕が断片を読んで付けた18行）のうち、codex の142断片に同じ資料が入っているのは5行だけだった（Hannan 1991、Middlebury 1993、Baboons' Bottoms 1995、Smolin 1998、Writer's Handbook 1999）。残りは、秒数が書かれていない（NQ 1991 は5秒、Friers 1994 は秒数なし、Bedside Guardian 1992 は7秒の注意の系）か、全文を読んだ資料で、断片の判定に載っていない。

- 伝聞・断定の型で一致: Hannan（伝聞）、Middlebury（断定）、Baboons（伝聞）、Smolin（断定）の4行。
- 食い違い: Writer's Handbook 1999。僕は「断定（問いかけの形）」、codex は「質問」。問いの形でも前提として3秒を置いているかどうかで割れる。定義に「問いの形で前提に置くものは断定」と足すか、質問のまま数えるかを決める必要がある。
- 5行では κ を出す意味がない（4/5 一致という事実だけ書く）。κ を出すなら、142のうち年のある行から無作為に30行を僕が読んで付け直す。

## 30行の付け直しと一致率 (12:44)

142断片から1990年以降の年のある行を乱数（seed 7）で30行取り、codex の判定を見ないまま僕が型を付け直した（kappa_sample.txt、mine_kappa.csv）。一致は26/30（87%）、Cohen の κ は0.81。
食い違い4行: 11（僕は質問、codex は断定。「3秒・3分・3時間のどれか」というクイズで、答えを3秒と置くので、断定のほうが妥当）、14・48・57（僕は断定、codex は比喩。「3秒の記憶を内蔵」のゲーム設定、「5秒ほど」の括弧つき、「注意力が金魚並み」の語り。比喩か事実の断定かの境界）。
境界の一つは、金魚の秒数を事実として書いているが話の本筋は別の比喩、という行。論文では「断定」と「比喩」の境界の定義に例を添える。
限界: 僕の付け直しは一人で、codex も一つのモデルなので、独立した人間の符号化者ではない。30行は小さい。

## 1990年より前の「memory of a goldfish」（12:46）

IA 全文検索で '"memory of a goldfish"' を 1990年以前に絞ると3件。
- Newsweek 1941-09-15: 米国心理学会の年次大会で発表された「金魚の記憶」の論文を挙げた記事（原文を djvu で確認）。慣用句ではなく、研究題目としての用例。金魚の記憶は1940年代から本物の研究対象で、1960年代の Agranoff のパロマイシン実験につながる。
- 『Purrfect parenting』1987（貸出図書、断片のみ）: 「you have the attention span and memory of a goldfish or what?」。Fisher Books（アリゾナ州ツーソン）刊の親向けのユーモア本（Guhl・Fontenelle 著）の中の問いかけで、比喩として使っている。秒数の無い、1987年の米国資料。上の H1（比喩は1984–89年から）と整合する。ただし本文は貸出で読めず、版の年は未確認。
- 『Destiny obscure』（1984刊、1820〜1920年代の自伝の集成）: 「the memory of a goldfish that swam in a bowl」は、記憶に残った金魚の話で、慣用句ではない。
- 「memory like a goldfish」では 1992 の『Dark Voices 4』（短期記憶の悪い人物）が最古。

## 1980年代の比喩の用例（13:42）

IA 全文検索で '"memory span of a goldfish"'（1960〜1993）は3件。
- 『Club International UK』（メタデータの年は1989）: 「the public having the memory span of a goldfish, by the mid 1980s Nixon is being hailed...」。ただしこの項目は多数の号を束ねた「Full Collection」で、同じ項目の別の断片にプラズマ・液晶テレビの話が出る（2000年代の号を含む）。年の1989は号の年ではないので、この用例の年代は使えない。英国最古の比喩とは言えない（訂正、同じ回に書いた最初の推定を取り消す）。
- 『Game Zone』1992、『Expecting Emily』1993: どちらも比喩。
'"memory of a goldfish"'（1991〜1996）は7件で、すべて比喩か台詞（McGill Daily 1992、Zero Magazine 1992、Windows 95 本、『Life's a bitch... and then you diet』1991、Friers 1994、『The holiday』1995）。

秒数は無い比喩が先に広がり（1987米・1989英）、1991〜93に秒数が付いた用例が散らばる、という H1 の見立てと矛盾しない。ただし1989の号の日付と、米1987の本文は確かめていない。
別に、1985『How to live with a neurotic cat』の注意の長さの表に「Being called 2 seconds」とある（猫の注意の持続の一覧で、金魚ではない）。この「2 seconds」の断片は検索の当たりが語の別々の一致（Being called と seconds）によるもので、表の中身は未確認。猫の本に秒数の表が先にあった可能性は、あとで当たる。

## 1940〜70年代の「金魚の記憶」報道（13:44）

'"goldfish\'s memory"'（〜1991）は6件。
- Hope Star（米国アーカンソー州の新聞）1941-09-09: 見出し「Cold Water Is Fish Stimulant Proves That Goldfish's Memory Can Be Improved」（シカゴ発の通信）。同じ1941年9月の心理学会の発表（Newsweek 9/15）の報道とみられる。金魚の記憶は新聞が取り上げる研究題材として、1941年にもう出ている。記憶が「3秒」のような短さを持つという話ではなく、水温で記憶が改善するという話。
- 1968-06-27 の米国議会記録、1971『Biologic readings』: 「puromycin が金魚の記憶を妨げる」（Agranoff の1960年代の実験の一般向け説明）。
- Fraser『Class Warfare』1976、『Collected works』1987: 「A goldfish's memory lasts longer in warm water than in cold」という文。一般向けの散文に、水温と金魚の記憶の知識がすでに入っている。

つまり1941〜70年代に新聞・議会・一般書の字面に出る金魚の記憶は、どれも「実験でわかる、変えられるもの」で、短さの比喩ではない。短さの比喩（「金魚の記憶」＝忘れっぽい）は、1980年代の用例（1987 Purrfect parenting）まで見つからない。H3（Agranoff の語りが素材になった）を直接確かめる資料はまだない。

## 1985『How to live with a neurotic cat』の表（13:44）

全文検索の断片で確認: 「a partial list. ATTENTION SPAN ACTIVITY ATTENTION SPAN Being called 2 seconds ...」。猫の「注意の長さ」を活動ごとに秒数で並べた冗談の表で、名前を呼ばれたときの注意は2秒という書き方。金魚は出てこない。この本（Stephen Baker、1985）が、動物の「注意の長さ」を秒で言う冗談の型の早い例になる。金魚の9秒（Microsoft 2015）のような数字の系とは別の線で、つながりを示す証拠は無い。断片の続きが読めないので、表の他の行は未確認。
