# 符号化の辞書（12/4 夕方に固定。versions.csv の details 列に使う）

数えるのは ①起点の細部 と ②理由の説明 だけ（主指標）。③場所・人物・証言・権威づけ、④留保と出典、⑤教訓、⑥劇的な結末は別の列に語句で書く。
一件は「原文の句一つで述べられる事柄一つ」。同じ事柄の言い換え（°C → °F、two and a half → 2½）は同じ符号。
原文に書いてある場合だけ付ける。有名な筋から補わない（「子象の頃」と書いていなければ E_baby は付けない）。
断片しか読めない版は、読めた範囲の符号だけを付け、text 列を fragment にする（無いことの証拠にしない）。
辞書に無い細部が出たら、新しい符号を足し、足した日と最初の版をここに書く。

## カエル
| 符号 | 型 | 中身 |
|---|---|---|
| F_warm_jump | ① | 温水（warm water）に入れると跳ぶ（対照条件） |
| F_boil_jump | ① | 熱湯（boiling / hot water）に入れると跳び出す（対照条件の強め） |
| F_wager | ③ | 賭けの枠で語る（ゆで殺せるかに賭けた人。19:56 追加、NZ Beekeeper 1954 で見つけた） |
| F_boil_nojump | ① | 熱湯に入れても跳び出さずに死ぬ（逆向き。19:49 追加、Easyriders 1970 で見つけた） |
| F_cold_start | ① | 冷たい水（cold / cool water）から始める |
| F_slow | ① | ゆっくり熱する（数値なし） |
| F_rate | ① | 加熱の速さの数値（0.002 °C/秒、.0036 °F/秒、10,000 分の 36 度） |
| F_time | ① | 死ぬまでの時間（2½ 時間） |
| F_dead | ① | 死んでいた・煮えた（found dead, cooked, boiled to death） |
| F_nomove | ① | 動かなかった（never moved, without a movement） |
| F_fig | ① | 図への参照 |
| F_apparatus | ① | 装置（鉢・炎・球・管・温度計）。一つの装置の部品ごとに一件 |
| F_temp_start_end | ① | 始めと終わりの温度の数値（70°F→80°F など、Senge） |
| F_sudden_jump | ① | 急に温度を変える・急に熱すると跳ぶ（対照条件の別の値。Morgan 1927、DePugh 1966。12/4 足す） |
| F_could_escape | ① | いつでも跳び出せたのに（Forbes 1935。12/4 足す） |
| F_natural_alert | ① | ふだんは危険に機敏に反応する（Human Events 1949。12/4 足す） |
| F_paddles | ① | 鍋の中を泳ぎ回り足場を探す（Luce 1963。12/4 足す） |
| F_nopain | ① | 痛みを見せない・痛みなしに煮える（1889、1906。12/4 足す） |
| F_decerebrate | ① | 脳を除いた蛙・健全な蛙の区別（Goltz の系統） |
| F_law | ② | 感覚は変化の速さに依る（法則） |
| F_attention | ② | 注意が温度に向かなかった（Scott の説明） |
| F_strange | ② | この法則が長く気づかれなかったのは奇妙（Scripture） |
| F_robbie | ② | 子どもの背丈のたとえ（Scripture） |
| F_adapt | ② | 蛙は順応した・慣れた（Dorsey 1924。12/4 足す） |
| F_threshold | ② | 弁別閾・感じられる差（just noticeable difference） |
| F_groggy | ② | だんだんぼんやりする・くつろぐ・無意識に誘われる・浮いてあえぐ（Senge 1990、Human Events 1949、Printers' Ink 1929、Luce 1963） |
| F_checked_math | ② | 数値を検算して矛盾を指摘（Compressed Air 1912） |
| F_tried | ② | 実際に試したら跳び出した（AFL-CIO 1965 など） |

## 象（型 A: 小さな杭、型 B: 円を回る）
| 符号 | 型 | 中身 |
|---|---|---|
| E_small_stake | ① | 小さな杭・細い杭（small / tiny stake, peg, estaca pequeña） |
| E_thin_tie | ① | 細い縄・細い鎖（small cord, thin rope） |
| E_stake_shallow | ① | 杭は数センチ埋まった木片にすぎない |
| E_chain_thick | ① | 鎖は太く強い |
| E_leg | ① | 片足（後ろ足・前足）をつなぐ |
| E_cuff | ① | 足輪・足かせ（cuff, 2 インチの鋼の輪） |
| E_chain_length | ① | 鎖の長さの数値 |
| E_stake_size | ① | 杭の大きさの数値（3 フィート） |
| E_weight | ① | 象の重さの数値（二トン、6,000 ポンド、5,000 kg） |
| E_height | ① | 象の高さの数値（10 フィート） |
| E_lift_ton | ① | 鼻で 1 トンを持ち上げる・木を根こそぎ抜ける（大人の力の具体） |
| E_could_pull | ① | 大人は簡単に抜ける（like a toothpick など） |
| E_baby | ① | 子象のときにつないだ |
| E_first_hour | ① | 生まれてすぐ・最初の 1 時間 |
| E_pull_fail | ① | 子象が引いても抜けなかった（押す・引く・汗） |
| E_duration | ① | 何日・何年という期間の数値 |
| E_pain | ① | 痛み・擦れ・血 |
| E_tree | ① | 木につなぐ（バニヤンの木など） |
| E_anchor | ① | 何につなぐか（値: stake・peg・tree・post など、書かれた語のまま。18:59 追加、象を集計する前） |
| E_tie | ① | 何でつなぐか（値: rope・cord・chain など、書かれた語のまま。18:59 追加） |
| E_circle | ① | 杭のまわりを回る・同じ範囲を往復（型 B） |
| E_chain_removed | ① | 鎖を外しても動かない・回り続ける（型 B） |
| E_nuts | ① | 差し出された木の実に届かない（Nimeth 1958） |
| E_punish_reason | ② | 罰としてつないだ（Nimeth 1965。12/4 足す） |
| E_killed_girl | ① | 少女を殺した象（Nimeth） |
| E_reason_faith | ② | 抜けると信じていない・つながれていると思い込んでいる（1924「we only think we're tied」、Wheeler 1955） |
| E_reason_unaware | ② | 自分の力を知らない（1833 の格言、1941 Crump。12/4 足す） |
| E_imaginary_tug | ① | 見えない鎖を引っぱる（Pavlick 1964。12/4 足す） |
| E_reason_learned | ② | 子象のときの経験で覚えた・条件づけ・過去の経験 |
| E_reason_pain | ② | 痛みを覚えている |
| E_reason_habit | ② | 習慣（型 B） |
| E_reason_trained | ② | 「調教されているから」という答え（Bucay） |
| E_counterq | ② | 「ならなぜ鎖を？」という問い返し（Bucay） |
| E_never_forgets | ② | 象は忘れない・記憶がよい |
| E_resign | ② | 無力を受け入れてあきらめた（Bucay） |

## 伝え方（12/4 18時に改めた。本文の類似度は使わず、出典の書き方だけで決める）
- attribution: same_author ／ named ／ generic ／ first_person ／ none（定義は plan.md の「相談を受けて直すこと」）
- quoted: 引用符で囲んで写しているか（yes/no）
- surface_match: 既知の版と表層の癖が一致するか（一致した版と句を書く。主の比較には使わない）

## 二層の記録
details 列には「符号=具体値」で書く（例: F_rate=.0036F/s、E_weight=2t、E_place=India）。具体値の無い符号はそのまま。
機能の枠（slot）は符号の頭で決まる: F_rate・F_time・F_temp_start_end・E_weight・E_height・E_stake_size・E_chain_length・E_duration・E_place は値を持つ枠。
場所の符号を足す: E_place（インド・アフリカ・タイ・セントルイスなど、①扱い）。

## 既成の慣用句（別枠）
E_never_forgets（象は忘れない）は②に数えるが、問い 1'' では「話の型の引き寄せ」と別に集計する。

## 5 匹の猿（12/4 18時半に固定。版を符号化する前）
| 符号 | 型 | 中身（値の例） |
|---|---|---|
| M_number | ① | 猿の数（値: 4・5・8・3） |
| M_species | ① | 動物の種（値: monkey・ape・chimpanzee・gorilla・baboon） |
| M_enclosure | ① | 部屋か檻か（値: room・cage） |
| M_apparatus | ① | バナナへの道具（値: pole・ladder・stairs・staircase） |
| M_reward | ① | 報酬（値: bananas・banana） |
| M_punish | ① | 罰（値: cold shower・cold water spray・hose・ice-cold water・fire hose・electric shock・air） |
| M_punish_target | ① | 罰を受ける相手（値: climber・others・all） |
| M_punish_stop | ① | 途中で罰をやめる（シャワーを外す） |
| M_reaction | ① | 仲間の反応（値: pull down・attack・beat・thrash） |
| M_replace | ① | 1 匹ずつ入れ替える |
| M_none_wet | ① | 最後には水を浴びた猿が 1 匹もいない |
| M_duration | ① | 期間・回数の数値 |
| M_experimenter | ③ | 実験した人（値: scientists・researchers・psychologists・a friend of ours） |
| M_reason_tradition | ② | 理由を知らないまま従う（「that's how things are done around here」などの決め台詞を含む。決め台詞の語句は frame 列に書く） |
| M_reason_conditioning | ② | 条件づけ・学習の説明 |
