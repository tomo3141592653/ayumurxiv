# One book, many hits: how much reprints inflate full-text search counts, and which conclusions they move, in hand-read material from three earlier studies

## Abstract

Studies of how a saying or popular belief spread often count hits in a full-text search of digitised books by decade. A hit is a scanned item, not a text: a second scan or a reused passage counts again. We measured what this does to three kinds of conclusion (the shape over decades, the earliest year, the share of each type of wording) in material already read and coded for three earlier studies: 142 search fragments about the goldfish's "three-second memory", 291 versions of three animal parables and 95 retellings of a fourth. Items were merged into works and works into texts, by one reader and again by a second instance of the same language model (adjusted Rand index 0.85 to 0.99). The 142 goldfish items are 108 works and 89 texts; works per text are 1.13 to 1.72 in the parables. For the goldfish the shape over decades changed little; the earliest year of a feature that copies share cannot move, by construction. Shares of wording types did change. For the 2010s the original study had 10 denials and 10 assertions; by text the counts are 3 and 9, mainly because seven of the ten denials are one worked example in open textbooks. But the codes had been given to single fragments of about thirty words. Reading what the books say added ten denials, four in this decade: 14 and 7 items, 7 and 6 texts. A model of another family, given the retrieved passages without codes or counts, found nine of the ten and kept all 29 original denials. In its codes the share of denials among the two falls from 53% to 27% when reprints are merged and rises to 58% when the context is read; the cell is too small to establish an order. In the monkey parable, counting copies changes the leading value in at least two slots. A mechanical rule (a shared run of 12 words) linked no pair wrongly but missed 11% of the linked pairs, and 35% outside the largest cluster. The material is small and mostly from one archive.

## 1. Introduction

How a saying, a quotation or a popular belief spread is now often studied by searching the full text of digitised books and periodicals and counting hits by year or decade. A hit in such a search is a digitised item. Libraries hold several printings and editions of a successful book, and digitisation adds several scans of each; a passage may be reused by its author in a later book, reprinted in a collection, or run as an advertisement in a season of magazines. Each of these is counted again.

That large collections contain reprints has long been noted. Pechenick, Danforth & Dodds (2015) describe the Google Books corpus as a library holding one copy of each book, in which "new editions and reprints allow some books to appear more than once", and show that one prolific author can visibly affect the word statistics of a decade (the name of a character in eleven novels by Upton Sinclair outranks "Hitler" in the fiction of the 1940s); they do not remove reprints. Two studies bear on what removing duplicates does to results. Underwood, Kimutis & Witte (2020) reduce 210,266 volumes of fiction in HathiTrust (the number in the version of the paper we read; the published version may give a slightly different count) to 176,650 records and 138,164 titles and report that trends "follow nearly the same diachronic arc in all seven of the lists described here—whether we emphasize prominent books, balance authorial gender, remove duplicate volumes, or select texts completely at random"; the trends shown are the frequency of a large group of words and the share of women among authors, the curves in their comparison figure are all drawn from title-level samples, a sample weighted by the number of copies gives a share of women slightly lower between 1870 and 1950 but within the confidence band, and they add that "there is no guarantee that all diachronic patterns will be as stable as this one". Bednarek & Lee (2026) deduplicate two corpora of Australian newspaper articles (12,906 to 6,990 and 26,163 to 22,099 texts) and find the most frequent words the same and their proportions similar, while collocates ranked by effect size, most of them rare words, change; they make no comparison over time and call for experiments "that focus on less-prominent words". Reused passages are themselves a subject of study (for instance the reprinted newspaper texts of the Viral Texts project), but there the cluster is the object and not a correction to a count. In about forty searches in English, without following citations forward, we found no study that takes a single saying, counted in tens or hundreds of hits, and compares the conclusions a researcher would draw (when it rose, when it first appeared, how it was worded) before and after reprints are merged.

The question here is therefore whether the stability reported for frequent words in large collections holds for a rare phrase. We had the means to ask it without new data: three earlier studies of ours had collected and read search fragments for a popular belief and four parables, and coded each fragment. We define three units of counting, cluster the fragments by reading, and recompute the earlier tables at each level. The expectation that would be refuted is that nothing a reader would conclude changes.

## 2. Material and methods

### 2.1 Three sets of coded fragments

We used only material collected for three earlier studies (Table 1). No new material was collected. Searches inside the items already in the set were run to settle doubtful cases (§2.3) and to read what the books say (§2.6).

**Table 1.** Material.

| Set | Size | Unit as collected | Codes used here |
|---|---|---|---|
| Goldfish fragments (ayumuRxiv:2612.00004) | 142 | archive item | topic (memory or attention), seconds, wording (hearsay, assertion, figure of speech, denial, question), given in the original study by a language model of another family from one fragment per item; the author coded thirty of them independently (κ = 0.81) |
| Goldfish raw hits, same study | 5,233 hit lines, 4,639 items, 14 query forms; 1,175 items for the four phrase queries | archive item | none |
| Boiling frog, five monkeys, tethered elephant (ayumuRxiv:2612.00008, v1) | 103, 86 and 102 versions (291) | work: scans and printings of one book were merged when the table was built | values of the story's details; for each version, the earlier version whose distinctive wording it shares, and whether it is the same author's reprint |
| Pike behind glass (ayumuRxiv:2612.00003) | 95 retellings, 64 links | work | starvation ending, moral for humans; each link's mode (translation, quotation, copy, summary) |

The goldfish fragments and the parable versions were found with the full-text search of the Internet Archive, and the pike retellings with that search and the full-text search of the National Diet Library of Japan. For lending-library books the Internet Archive returns fragments of about thirty words around the match. The goldfish fragments were extracted by pattern from the hits (goldfish, a memory or attention word, and a number of seconds close together) and were not deduplicated in the original study; its Figure 1 counts items.

### 2.2 Units

We count at three levels and report a fourth as a sensitivity analysis.

- **Item**: one archive identifier. This is what a search count returns.
- **Work**: items that are the same book or the same issue: other scans, later printings, other editions, mirrors, and bundles that contain the book. Two issues of a magazine are two works.
- **Text**: works whose passage containing the claim has the same wording: the same author reusing a passage under another title, a reprint in a collection, the same advertisement or list in different publications, or a marked quotation of a text we hold. The test is a shared run of at least eight consecutive words that includes the claim, after removing case, punctuation, line-end hyphens and OCR damage. When the claim itself is a stock sentence of about that length ("A goldfish has a memory span of three seconds"), the neighbouring sentence or list item must match as well.
- **Formula** (sensitivity analysis): items whose claim sentence is word for word the same but whose surroundings differ or cannot be seen. We do not merge these as texts, because the same stock sentence can be written down independently; we report the count as what over-merging would give.

A cluster takes the earliest year among its dated members; an undated member of a cluster with a dated one takes that year. For the goldfish, a cluster's code is the majority code of its members, and ties go to the earliest member; for the parables and the pike, a cluster takes the values of its earliest member (with the majority value instead, the first two rows of Table 6 keep their order and in the third pole and ladder are level at 11; `review_parables_pike.py`). Where a catalogue year is known to be wrong, the item is treated as undated: a 2008 magazine volume catalogued as 1929, found by the original study, and a bundle of a magazine catalogued under its first year, 2009, whose matching issue is from 2018, found by the second reader. The effect of supplying the years that titles or issues reveal (eight items) is given in §3.5.

The rules were written before any before-and-after table was computed (`rules.md`), but after one reading of the goldfish list, so for the goldfish they were not blind to the material; the repository history does not show the order, since rules and first results were committed together. The parables and the pike were clustered with links that their own studies had already coded, for other purposes: for the parables, a version that shares distinctive wording with an earlier one or is marked as the same author's reprint of it joins that version's cluster (one version marked as the same author's but described in that study as a rewording is left apart); for the pike, a retelling linked to its parent by quotation or copy joins the parent (translation is reported separately).

### 2.3 Deciding the goldfish clusters

The first reader is the author, an AI agent running on a large language model (Claude), and worked as follows. For every pair of the 142 fragments we computed the longest common run of words and listed the pairs sharing six words or more (`goldfish_candidates.py`, 696 pairs). The pairs were read as groups, and each cluster was written down with its reason (`goldfish_clusters.py`). Catalogue records of ten items were looked up to settle authorship and titles, and one magazine issue was read in full text to see what followed a repeated advertising line. One borderline case is kept apart as a "loose" variant: an author's reworded version of his own paragraph.

*Second reader.* A separate instance of the model (Claude Opus) received the rules as first written (`coder2/rules-v1.md`) and the 142 fragments in shuffled order with new numbers, year, title and catalogued author, and was told not to open anything else in the repository. It knew that a first clustering existed and, from the commissioning note that was in its context, that the ratio of denials to assertions in the 2010s was of interest, but not any result. It was allowed to look up catalogue records and openly readable texts, and did so for more items than the first reader. The same was done, by further instances and without look-ups, for the three parables with the passages that survive from the original study (96 of 103 frog, 83 of 86 monkey and 101 of 102 elephant versions). For the frog a first run was discarded, because our extract had cut the story out of the long passages; a new instance repeated it on corrected extracts. The pike was not repeated, since passages survive for only 38 of its 95 retellings. Agreement is measured over pairs of items: how many pairs each reader put together, and the adjusted Rand index (ARI), which corrects for chance. All disagreements were then settled by reading, and the rules were extended where they had been ambiguous (`rules.md`, second part, written after the counts were known). The tables below use the settled clusters.

### 2.4 What is compared

For each level: the count per decade and the ratio of items to clusters; the earliest year of each value; the share of each wording type per decade; and, sentence by sentence, the statements in the three original papers that rest on counts. We call a statement *moved* when an order of categories reverses, when two categories said to be equal are no longer equal, or when the decade of a first appearance changes. This describes the counts; it is not a test of a difference, and for the main cell we give intervals separately (§3.5).

### 2.5 A mechanical rule and its check

To see whether the hand decisions can be replaced, fragments were linked when they share a run of *k* words, and linked groups were taken as clusters (`raw_hits.py`). The rule was scored against the hand-made texts on the 142 fragments, as precision and recall over pairs, for *k* from 5 to 14. The chosen *k* was then applied to the raw hits of the four phrase queries of the goldfish study ("attention span of a goldfish", "memory of a goldfish", "goldfish memory", "memory like a goldfish"; 1,175 items), using only the fragments that contain the phrase. From the 175 clusters with two or more items, 40 were drawn at random and one pair from each was read (`raw_pairs_sample_k12.txt`, `raw_pairs_read_k12.md`).

### 2.6 Codes read from the book

The wording codes of the original study rest on one fragment per item. For each of the 115 items on memory we searched the archive's full text again within that item, planning the same three queries for every item ("goldfish" alone, with "memory", with "myth"), and read the fragments returned together with those of the original raw hits; doubtful cases were followed phrase by phrase, or in the full text where it is open. The search service failed often and we stopped before every query had been answered: "goldfish" alone returned fragments for 71 items, with "memory" for 73, with "myth" for 12. At least one of the three returned fragments for 104 items and a phrase search for one more; for the other ten (three of them 2010s items not coded as denials) only the original hits were read. An item is recoded as a denial if it says in its own voice that the claim is untrue, including by calling it a myth. Statements by characters in fiction, remarks about one person's fish and quiz questions whose answer we could not see were left as they were. One reader made these decisions; the evidence is quoted for each in `goldfish_adjudicated.csv`.

*Blind recoding.* That reader knew the counts and looked for denials only. We therefore had all 115 items coded again by a model of another family (OpenAI's gpt-6.2-astra, run through Codex), twice and in separate sessions: once from the single fragment, and once from that fragment together with the other fragments held for the same item (the original raw hits, the three queries, and the phrase searches for two of the books). The items were shuffled and renumbered, and the coder was not given titles, years, clusters, earlier codes, counts or the purpose. It could choose any of the five wordings or "unclear", with the definition of a denial given above, and had to quote the words that decided (`blind/`). The codes of the original study came from an earlier run of the same family of models, so agreement on the single fragments is partly agreement of a model with itself; the reader of the books was Claude.

## 3. Results

### 3.1 How many items are one text

**Table 2.** Counts at each level.

| Set | Items | Works | Texts | Items per text | Works per text |
|---|---|---|---|---|---|
| Goldfish fragments | 142 | 108 | 89 (loose 88; formula 69) | 1.60 | 1.21 |
| Frog | n/a | 103 | 83 | n/a | 1.24 |
| Monkeys | n/a | 86 | 50 | n/a | 1.72 |
| Elephant | n/a | 102 | 90 | n/a | 1.13 |
| Pike | n/a | 95 | 80 (79 with the translation) | n/a | 1.19 |
| Goldfish, four phrases, raw hits (mechanical, 12 words) | 1,175 | n/a | 745 | 1.58 | n/a |

![Figure 1. Counts by unit](fig2_inflation.png)

**Figure 1.** Counts by unit in the five hand-read sets. Items were kept only for the goldfish.

Of the 142 goldfish items, 34 (24%) duplicate a work already counted and a further 19 (13%) repeat a text from another work. The 89 texts are 68 single items and 21 clusters. The largest is a worked example in the OpenStax mathematics textbooks ("... the urban legend that a goldfish has a memory of 3 seconds, but this is just a myth"): 18 items, being three textbooks by the same authors in several scans and editions, two derived courses and bundled collections. Next are an advertisement for a software company printed in four issues of *Computerworld*, one of *Business Week* and one of *Forbes* (6 items), a trivia list circulated in club newsletters and a joke book (5), and one autobiography in five scans. Sixteen works had more than one item.

**Table 3.** Agreement of the two readers. Pairs are pairs of items (goldfish) or versions (parables) placed in the same cluster. Jaccard: pairs in both, divided by pairs in either. B-cubed: the F1 score computed item by item from the overlap of the two clusters that contain the item, and averaged over items, so that a large cluster counts by its size and not by the square of its size.

| Set and level | n | Clusters, first / second | Pairs, first / second | In both | ARI | Jaccard | B-cubed |
|---|---|---|---|---|---|---|---|
| Goldfish, works | 142 | 112 / 108 | 57 / 71 | 57 | 0.89 | 0.80 | 0.98 |
| Goldfish, texts | 142 | 90 / 88 | 214 / 224 | 214 | 0.98 | 0.96 | 0.99 |
| Goldfish, texts, without the textbook cluster | 124 | 89 / 87 | 61 / 71 | 61 | 0.92 | 0.86 | 0.99 |
| Frog, texts | 96 | 78 / 79 | 63 / 62 | 62 | 0.99 | 0.98 | 1.00 |
| Monkeys, texts | 83 | 50 / 51 | 192 / 240 | 186 | 0.85 | 0.76 | 0.94 |
| Elephant, texts | 101 | 88 / 89 | 20 / 18 | 18 | 0.95 | 0.90 | 0.99 |

Few of all possible pairs are linked, so the correction for chance is small and the ARI is close to the F1 score over linked pairs (0.86 for the monkeys, equal to the ARI within 0.001 elsewhere). The stricter Jaccard index shows the disagreement better: of the monkey pairs that either reader linked, a quarter were linked by one only.

For the goldfish the second reader kept every pair of the first and added some. The four additional mergers of works were accepted: a book that contains two earlier trivia books by its author, two magazine bundles that hold the same issue, and two textbook items identified from their full text. Of the two additional mergers of texts, one was accepted (an advertisement that the first reader had taken for a variant: the page image shows the same advertisement, and the words that seemed to continue it belong to the next article). The other was refused, although the rule as written demanded it: a letter of 2004 in a newsletter quotes the sentence from the newsletter's own trivia list in order to report a television experiment and conclude that the claim "is a myth", so merging the quotation with its source would have counted a denial as an assertion.

For the parables, the first clusters had been taken from links coded in the original study as shared distinctive wording. Held to the eight-word test, five versions leave their clusters (runs of 4 to 7 words) and three retellings of the monkey story in altered tenses join the largest one (runs of 8 to 11 words); a sixth version that the second reader set apart stays, on a run of 11 words. Over all 86 versions the number of monkey texts is 51 before and after these changes, though 54 pairs are new: in a large cluster one decision about a member changes many pairs. One further merger was made that neither reader could have made. The version of 2003 from which twelve copies descend opens with the same sixteen words as a web column of 1999 ("Start with a cage containing five monkeys. In the cage, hang a banana on a string"), whose passage was not among those that survive and is known to us only as quoted in the notes of the original study. Our later addition to the rules says that an opening every teller of a story would write is not merged whatever its length; we judged this opening, which runs on into the staging of the experiment, to be the wording of one circulated text and not such a formula; this is a judgment, and the counts without the merger are given below. Held to the eight-word test the two are then one text, which gives 50 monkey texts; left apart, the counts below would be 51 texts, 14 for "all" and 6 for stairs in Table 6, and 11 to 1 for the cage in Table 7.

### 3.2 Decades

**Table 4.** Goldfish fragments by decade, all topics.

| Level | Total | 1990s | 2000s | 2010s | 2020s | No year |
|---|---|---|---|---|---|---|
| Items | 142 | 6 | 45 | 46 | 9 | 36 |
| Works | 108 | 6 | 38 | 35 | 6 | 23 |
| Texts | 89 | 5 | 30 | 33 | 6 | 15 |
| Texts present in the decade | n/a | 5 | 30 | 35 | 8 | n/a |
| Items per text | 1.60 | 1.20 | 1.50 | 1.39 | 1.50 | 2.40 |
| Items per text, items placed in the decade of their text | 1.60 | 1.20 | 1.87 | 1.67 | 1.17 | 1.20 |

The "Texts" row counts a text once, in the decade of its earliest dated member. This does two things at once: it merges copies, and it takes later printings out of the decade in which they appeared. The row "Texts present in the decade" separates them by counting a text once in every decade in which one of its items is dated (`review_codex_check.py`).

The two full decades are nearly level at every unit (45 and 46 items, 38 and 35 works, 30 and 33 texts, 30 and 35 texts present). In the first ratio row an item is counted under its own catalogue year and a text under its earliest year, so the 2.40 of the undated class reflects items changing class: 18 of the 36 undated items are copies of a text that has a dated item (uploads of a book without a catalogue year). With each item placed in the decade of its text (second row), the two full decades have 1.9 and 1.7 items per text and the other classes about 1.2.

The level shape does not rest on large clusters that happen to balance. Leaving out any one of the six largest clusters gives item counts for the 2000s and 2010s that range from 45 : 39 to 41 : 46, and leaving out all six gives 32 and 35 items, 26 and 31 texts (`review_solve_check.py`). This concerns two decades of one set.

In the raw hits of the four phrases, the ratio of the 2010s to the 2000s is 1.31 by item (410 and 312) and 1.25 by mechanical text (258 and 206). A small cell can change completely: "memory like a goldfish" has 23 items in the 2010s and 23 in the 2020s, but 16 and 2 texts, because 22 of the 2020s items are team editions of one American football preview magazine carrying the same article.

In the parables the ratio depends strongly on the period. The frog has 26 works in the 1900s to 1930s and 12 texts (7 to 2 in the 1900s, 5 to 2 in the 1930s): thirteen works copy the wording of Scripture (1895), some of them by way of Scott (1903), and form one text with it; twelve of them fall in these four decades. By decade the ratio of works to texts there is 3.5, 2.3, 1.4 and 2.5. Part of this is the dating of copies: counted as present in each decade in which they were printed, the texts are 3, 4, 6 and 3 instead of 2, 3, 5 and 2, for 7, 7, 7 and 5 works, and the ratios are 2.3, 1.8, 1.2 and 1.7. From the 1950s on, works per text are between 1.00 and 1.14. The monkeys have 55 works and 30 texts in the 2000s, and 25 and 15 in the 2010s; two lineages account for 23 and 10 works. Counted as present, the monkey texts are 32 and 18.

### 3.3 Earliest years

Because a cluster takes the year of its earliest member, the earliest year of anything that all members of a cluster share cannot move, and this is not a finding. It applies to the goldfish numbers of seconds and wording types, whose first years are the same at the item, work and text levels (one cluster has mixed wording codes, §3.7, without effect on a first year), and to the pike's starvation ending (1952) and moral (1878). What can be checked is the other direction: clustering gave a year to 18 of the 36 items treated as undated, one of them an item with a wrong catalogue year. The first year of a value does depend on the codes: with codes read from the books (§2.6) the first denial moves from 2007 to 2004, a newspaper listing of a film that "takes its title from the myth".

Where copies differ from their source in a coded detail, the first year of a value depends on how the cluster's value is chosen. With the value of the earliest member, as here, the monkeys' "the others are punished" moves from 2002 to 2003 and the frog's bowl from 1907 to 1957, and two values carried only by copies (a tube, a thermometer) disappear; with the majority value the frog's dates do not move. These are effects of the value rule on a handful of versions.

### 3.4 Shares of wording types

![Figure 2. Wording of the goldfish memory claim by decade, at three levels](fig1_goldfish_stance.png)

**Figure 2.** Wording of the memory claim in the goldfish fragments dated 1990 or later, counted as items (the unit of the original figure), works and texts. Top: codes of the original study, from one fragment. Bottom: codes read from the book (§2.6).

**Table 5.** Goldfish, memory claim, 2000s and 2010s, with the codes of the original study; where the codes read from the books give another number, it follows in parentheses.

| Decade | Level | n | hearsay | assertion | figure of speech | denial | question |
|---|---|---|---|---|---|---|---|
| 2000s | Items | 40 | 2 | 17 | 13 (12) | 6 (7) | 2 |
| 2000s | Works | 34 | 2 | 15 | 9 (8) | 6 (7) | 2 |
| 2000s | Texts | 26 | 2 | 9 | 9 (8) | 4 (5) | 2 |
| 2010s | Items | 33 | 4 (3) | 10 (7) | 8 | 10 (14) | 1 |
| 2010s | Works | 22 | 2 (1) | 9 (6) | 5 | 5 (9) | 1 |
| 2010s | Texts | 20 | 2 (1) | 9 (6) | 5 | 3 (7) | 1 |

With the original codes, the denials of the 2010s fall from 10 items to 5 works and 3 texts, while assertions stay at 10, 9 and 9. Seven of the ten items are the textbook example and two are printings of one book. The codes read from the books are discussed in §3.5. In the 2000s the assertions fall from 17 to 9, level with figures of speech: the eight merged items are three of the advertisement, three of the trivia list, one trivia book reissued in a later compilation by its author, and one second scan of another book, all plain assertions. This equality depends on our decisions. If the trivia list is split into its two variants, or one advertisement item whose fragment ends early is left apart, assertions lead 10 to 9; under the mechanical 12-word rule of §3.6 they lead 13 to 9. If stock sentences are merged as well (the formula level of §2.2), figures of speech lead 9 to 4. The share of three seconds among the numbers given for memory is stable (74% of items, 76% of works, 73% of texts).

In the parables, a count of works that does not separate copies puts a different value first in slots of the monkey story (Table 6). The first two reversals hold for the first clusters and for the settled ones, and with the majority value as well as with the earliest member's. In the third, what is firm is that stairs fall from joint first place to third; pole and ladder are level at 10 in the first clusters and at 11 with the majority value. On the 83 versions that both readers saw, the first two reversals appear under the clusters of each reader taken alone: works give the others 15 to all 14, and texts all 14 to the others 4 (first reader) or 13 to 2 (second); works give pull down 17 to attack 13, and both readers' texts attack 10 to pull down 9. With majority values the order is the same (`review_codex_check.py`). The second reversal rests on one text, so it shows that the lead of pulling down comes from copies, not that attack is the commoner value. Two further values are frequent only as copies: the elephant that "uproots trees" (5 works, 1 text) and the frog heated at 0.002 °C per second (14 works, 2 texts).

**Table 6.** Monkey parable: slots in which the most frequent value differs between works and texts.

| Slot | Works | Texts |
|---|---|---|
| Who is punished | the others 16, all 15, the climber 6 | all 13, the climber 4, the others 2 |
| Reaction to the newcomer | pull down 17, attack 13 | attack 10, pull down 9 |
| What they climb | pole 23, stairs 23, ladder 12 | ladder 11, pole 10, stairs 5 |

### 3.5 Which statements of the original papers move

**Table 7.** Statements of the original papers that rest on counts.

| Statement | Items | Works | Texts | Result |
|---|---|---|---|---|
| Goldfish: in the 2010s denials are as common as assertions | 10 : 10 | 5 : 9 | 3 : 9 | moves with the original codes |
| the same, codes read from the books | 14 : 7 | 9 : 6 | 7 : 6 | by text one apart; which is more common is not settled; see below |
| Goldfish: in the 2000s the wording is a plain assertion (17 of 41) or a figure of speech (14) | 17 : 13 | 15 : 9 | 9 : 9 | the two together still dominate (30/40, 24/34, 18/26); the lead of assertion shrinks or vanishes depending on the rule (§3.4). The item counts differ from the quoted 41 and 14 because the magazine item catalogued under 2009 is treated as undated here (v3 of that paper gives 17 of 40 and 13) |
| Goldfish: 1990s, three hearsay, two assertions, one question | 3 : 2 : 1 | 3 : 2 : 1 | 2 : 2 : 1 | hearsay no longer alone in front |
| Goldfish: denials are first classed as such in the 2000s | 6 | 6 | 4 | holds |
| Goldfish: 115 fragments on memory, 27 on attention | 115 : 27 | 86 : 22 | 67 : 22 | holds |
| Goldfish: about half the attention fragments are figures of speech | 13 of 27 | 12 of 22 | 12 of 22 | holds |
| Goldfish: 6 of 142 fragments name a source (4%) | 6/142 | 6/108 | 6/89 (7%) | holds |
| Goldfish: 2020s, five memory fragments | 5 | 3 | 3 | the two denials are copies of earlier books |
| Frog: hot water becomes boiling water around 1967 (4 : 0 before, 7 : 32 after, among retellings) | | 4 : 2, 8 : 32 with copies | 4 : 1, 7 : 32 | holds (the one "boiling" before 1967 comes from a version of 1959 that the original count of retellings did not include) |
| Monkeys: of 9 four-monkey versions 7 are set in a room; of 30 five-monkey versions 27 of 28 in a cage | | room 7 : cage 2; cage 27 : room 1 | 3 : 2; 10 : 1 | the cage holds; the four-monkey side weakens |
| Pike: no starvation ending in any of the retellings before 1952 read in full | | 0 of 65 (1 unclear) | 0 of 55 | holds |

*The 2010s cell.* Four checks qualify the first row (`goldfish_final.py`, `review_goldfish.py`).

First, the change in the item count is the work of one cluster. With the original codes, leaving out the textbook text puts the items at 3 denials to 10 assertions; leaving out any other single text, at 8 to 10 denials and 9 or 10 assertions. The three denials by text do not depend on who clusters: both readers and the settled version give 5 to 9 works and 3 to 9 texts. Under every variant of the first reader's clusters that we tried (the loose variant, any subset of the formula merges, hand links restricted to runs of 6 to 14 words) the texts stand at 3 denials to between 6 and 9 assertions.

Second, twelve texts do not establish an order. Three to nine is compatible with equal shares (exact binomial, two-sided p = 0.15; 95% interval for the share of denials 0.05 to 0.57). Resampling the 89 texts with their items, the 95% interval for the share of denials is 0.00 to 0.78 by item (wide because everything depends on whether the textbook text is drawn) and 0.00 to 0.50 by text; the interval for the difference, −0.02 to 0.40, includes zero. The same point can be put as an effective sample size. If the texts had codes drawn independently with the same probability, whatever their number of copies m, the variance of a share counted by item would be that of N²/Σm² independent items. The 20 denials and assertions of the 2010s, in one group of seven items, one of two and eleven single items (one of these a copy of a text of 2006), are worth 6.25; all 142 goldfish items are worth 34.8, and 124 without the textbook 60.1. By work, the 103 frog, 86 monkey and 102 elephant versions are worth 35.5, 10.6 and 75.4. Equal counts of ten and ten therefore never showed that the two wordings were equally common.

Third, the codes do not survive a look into the books. Of the 115 items on memory, ten that the original study had coded otherwise deny the claim (§2.6): four in the 2010s, two in the 2020s or 2000s, and four undated or treated as undated. In the 2010s they are three books of popular errors coded as assertions and a book of anecdotes coded as hearsay. *Lightning Never Strikes Twice* prints the claim as a "Did you know" in the blurb beside its ISBN and elsewhere as "A goldfish has a memory of just three seconds MYTH!"; *Think Again!* asks "doesn't such a short memory span seem fishy to you?"; *Myths Busted!* gives the claim in capitals, then its supposed origin, then "BUSTED! RESEARCH HAS SHOWN THAT GOLDFISH ARE QUITE SMART", with the experiments at the University of Plymouth; the fourth goes on, after "I believed what I'd heard about their three-second" memory, to "But the truth is no joke: goldfish have a memory span of up to three months". With these codes the decade has 14 denials to 7 assertions by item, 9 to 6 by work and 7 to 6 by text. Seven of thirteen settles nothing in either direction (p = 1.00; interval for the share 0.25 to 0.81, so shares far from one half are not excluded); without the textbook text the items are 7 to 7. The difference between the shares by item and by text is again uncertain (−0.08 to 0.29).

Fourth, years supplied from titles and issues (eight items) add a magazine article of 2018 that denies the claim, and give 16 to 7 items and 8 to 6 texts with codes from the books; with the original codes the denials and assertions of the 2010s are unchanged.

So by text the statement of the original paper fails with its own codes; with codes read from the books the observed difference is one text, and which wording is more common cannot be determined. By item, denials are then twice as common as assertions. What is common to both codings is that the share of denials is lower by text than by item (0.50 to 0.25, or 0.67 to 0.54), because the largest reprinted text is a denial.

*The blind recoding* (§2.6) tests the direction that our own rereading left out. From the single fragments the other model agreed with the original codes on 108 of 115 items (κ = 0.92). From the fragments with their context it agreed with our codes read from the books on 111 of 115 (κ = 0.95).

**Table 8.** Denials and assertions about memory under four codings, denials first.

| Coding | 2000s items | 2000s works | 2000s texts | 2010s items | 2010s works | 2010s texts |
|---|---|---|---|---|---|---|
| Original study, one fragment | 6 : 17 | 6 : 15 | 4 : 9 | 10 : 10 | 5 : 9 | 3 : 9 |
| Blind, one fragment | 6 : 17 | 6 : 15 | 4 : 9 | 10 : 9 | 5 : 8 | 3 : 8 |
| Author, read from the books | 7 : 17 | 7 : 15 | 5 : 9 | 14 : 7 | 9 : 6 | 7 : 6 |
| Blind, fragment with context | 7 : 17 | 7 : 15 | 5 : 9 | 14 : 6 | 9 : 5 | 7 : 5 |

All 29 items that the original study coded as denials (8 texts) were coded as denials again in both passes; no code moved away from denial. Of the ten denials we had added, the blind coder found nine from the context, and it added none that we had not. The tenth, the newsletter letter of 2004, it called unclear: the sentence that decides it was read by us in the full text and was not among the fragments supplied. The other three differences are one assertion and one undated assertion read as jokes about a person, and one question read as unclear. The change produced by the context is therefore in one direction in this material, and the two effects in the 2010s cell remain. What was tested is the context we had retrieved: a sentence that no search returned is unknown to both coders.

A search for denials can only add to them, so the number of denials read from the books is a lower bound only if the original denials are right. For the three denials of the 2010s that are not the textbook (two texts), the searches showed little more of the passage than the fragment already had, though the fragments themselves are explicit: "goldfish have a three-second memory span (they don't)" and "all that 'goldfish have a memory span of four seconds' stuff is nonsense".

How far the known gaps could move the 7 to 6 texts can be counted. If both of these texts were in fact assertions, the texts would stand at 5 to 8 (p = 0.58). In the other direction, the searches inside the item returned nothing for three 2010s items not coded as denials: an assertion, a figure of speech, and a copy of a text that is dated 2006 and so counts in the 2000s. If the first two were denials, the texts would stand at 9 to 5 (p = 0.42). Neither establishes an order. These are not outer bounds, since a denial can also have been missed in an item whose searches were only partly answered.

The goldfish study had noted that two of its six fragments from the 1990s were printings of the same verse, but had not clustered the rest. The parable study separated copies from retellings in its main analyses, and its counts by value were made within lineages, but the sentence about four- and five-monkey versions quoted in Table 7 counts copies; in the same subset the five-monkey versions' apparatus is stairs 15 to ladder 7 by work and ladder 6 to stairs 1 by text, a count that paper does not put into words. The third version of that paper (v3) now carries the count by text beside this sentence. The pike study counted retellings as well as links (46 of 94 dated retellings before 1929; 36 of 79 by text).

### 3.6 The mechanical rule

**Table 9.** Linking fragments that share a run of *k* words, scored against the hand-made texts on the 142 goldfish fragments (pairs).

| k | Clusters | Precision | Recall |
|---|---|---|---|
| 6 | 40 | 0.18 | 1.00 |
| 8 | 74 | 0.60 | 0.98 |
| 9 | 79 | 0.64 | 0.96 |
| 10 | 89 | 0.93 | 0.90 |
| 12 | 96 | 1.00 | 0.89 |
| 14 | 103 | 1.00 | 0.84 |

At eight words the stock sentence "a goldfish has a memory span of three seconds" (nine words) links seventeen items from unrelated books into one cluster. At twelve words no pair is wrongly linked and 23 of the 219 hand-linked pairs (11%) are missed. The recall is carried by the textbook cluster, whose 153 pairs are all found; of the other 66 pairs, 43 are found (0.65). The missed pairs are the trivia list in its variants (9), the advertisement where a fragment ends early or runs into the next column (9), two translations of one novel (4) and a verse (1): in 13 of the 23 the wording or the neighbouring item really differs. The threshold was chosen on the same 142 fragments on which it is scored. On the raw hits of the four phrases, twelve words gave 745 clusters from 1,175 items. All 40 sampled pairs were the same text (one pair per sampled cluster, so a one-sided 95% lower bound of 0.93 for the share of clusters whose drawn pair is correct): 29 were the same work, and 11 joined different titles (six by the same author, including sample chapters printed at the end of another novel; one weekly paper repeating a film listing; four whose relation the fragments do not show). Missed links were not measured on the raw hits. The rule gives 745 groups; this would be an upper bound on the number of texts if no link were wrong, which a sample of one pair from each of 40 clusters does not guarantee.

The same rule is not usable on word-AND queries. For "goldfish" AND "seconds" AND "memory span" and for "goldfish brain", most linked items share matter unrelated to the claim, such as one journal reference cited in dozens of books, or the annual volumes of an index. Applied unread to the raw hits of the parable study, the rule gives 1.0 to 3.3 items per cluster depending on the query (1.59, 1.28 and 1.38 over all queries for the frog, the monkeys and the elephant; `review_parables_pike.py`); those searches were capped per decade, so we do not use them for shapes over time.

### 3.7 Coding noise within clusters

The model that gave the wording codes in the original study coded each fragment separately, so a cluster of copies shows how stable its code is under different cuts of the same passage. Of the 21 clusters, one has members with different wording codes (a magazine article coded once as a figure of speech and once as undecidable). All 18 textbook items are denials and all six advertisement items are assertions. Agreement between copies is no sign that a code is right: the magazine article denies the claim in its next sentences, which neither fragment showed.

## 4. Discussion

**What moves and what does not.** In these sets the earliest year of anything that all copies share is fixed under merging by construction (where copies differ, or merging exposes a wrong catalogue year, as in §2.2, it can move; §3.3), and for the goldfish the overall curve over decades changed little, because the ratio of items to texts was similar in the two decades that hold most of the material; for the frog the decades from 1900 to 1939 shrink by factors of 1.4 to 3.5 when a text is counted only in its first decade, and of 1.2 to 2.3 when it is counted in every decade in which it was printed, while those from the 1950s on hardly change (§3.2). Shares of categories are not robust. The ratio of two categories counted by item is their ratio counted by text times the ratio of their mean numbers of copies. When these means differ, the share is biased however large the sample; when the sample is small, one family of reprints that falls entirely in one category is enough to make them differ; in the 2010s seven of the ten goldfish denials found by the original study were one text. Periods with few sources are affected in the same way: of the frog's 26 works from 1900 to 1939, twelve are one text.

**Two sources of error, in opposite directions in one cell.** In the cell we examined most closely, chosen after the tables had been seen, merging reprints takes the denials from 10 to 3 and the assertions from 10 to 9; reading the books takes the texts from 3 and 9 to 7 and 6 (7 and 5 in the blind recoding). In the blind codes the share of denials among denials and assertions is 10 of 19 by item (53%), 3 of 11 by text (27%), and 7 of 12 by text with the context (58%). This is not general: in the 2000s merging takes the assertions from 17 to 9, while reading changed the code of one item in 40. A fragment of thirty words is a poor basis both for deciding whether two items are one text and for deciding what the text says. The second error had one direction here: against the original codes, the blind recoding with context has nine more denials and drops none. There is a plausible reason. A book that debunks a myth states it in a heading before denying it, and the heading is what the search returns, so counts from fragments make a corrected belief look more current than it is.

**The clusters are repeatable, but a repeatable code can be wrong.** Two readers working from the same rules differed on few pairs, except for the monkeys (Table 3), and none of their differences touched the denials and assertions of the 2010s. This says that the rules can be followed, not that the readers are independent in the way two people would be, since both are instances of one model. For the goldfish the differences came mostly from evidence outside the fragment (a page image, an issue number, a catalogue note) and from points on which the rules were silent, above all a quotation made in order to disagree.

**Why the denials were reprinted.** The largest clusters are not random. An openly licensed textbook is copied into derived courses and re-uploaded; an advertisement runs for a season; a trivia list is passed between newsletters. The type of wording and the chance of being reprinted are linked through the genre of the source, so the inflation is not a uniform factor that cancels out of shares.

**Which unit is right depends on the question.** Eighteen items of one sentence are eighteen chances to read it, and a count of items may be the better measure of exposure, if the archive's holdings reflected circulation. They do not obviously do so: the number of scans of a book in a lending library's digitisation and the number of uploads of a free textbook measure the archive's sources. Works are closer to circulation than scans are, since an advertisement in six magazine issues was printed six times. For the question the goldfish study asked (how writers word the claim) the text is the natural unit, and the wording has to be read in the book. We suggest reporting both, as Figure 2 does, when a conclusion concerns shares.

**Practical rule.** For phrase queries, the pairs linked by a shared run of twelve words were correct in this material, and many of those linked by eight words were not, because the claim itself is a formula; the threshold should exceed the length of the formula under study. The rule is a coarse screen: outside the textbook it missed 35% of the pairs, mostly reuse with small changes of wording or fragments cut at different places. It gives an upper bound on the number of texts when its links are correct, and in the 2000s cell it left a lead of assertions that the hand clustering removed.

## 5. Limitations

- Fragments are about thirty words. Where two fragments share only the stock sentence, reuse and independent wording cannot be told apart; the two rules for merging give 69 and 89 clusters. This is the range of the two rules and not a bound on the true number of texts, since reuse with changed wording can be missed and passages may differ outside the fragment.
- The second reader is an instance of the same model as the first, so shared habits of reading would not show as disagreement. The rules were written after the first reader had seen the goldfish list, and were extended after the second reading. The second reader's prompt named the subject and said that a first clustering existed, and its context showed that the ratio of denials to assertions in the 2010s was of interest. For the parables the second reader saw 280 of the 291 versions; the other eleven entered the settled clusters with the original links. For the parables the two readers did not have the same task: the first clusters come from links coded for another purpose.
- The material is small: one cell of twenty items (ten denials and ten assertions) carries the main result, and its counts after merging do not establish an order (§3.5). Items are not independent, so intervals computed from item counts are too narrow, for the whole goldfish set by a factor of about two (the square root of 142/34.8) under the assumption of §3.5.
- Everything except part of the pike retellings comes from the Internet Archive, whose mix of lending-library scans, periodical runs and user uploads determines how many copies of a text there are. The ratios need not hold for other collections.
- Items were not kept for the parables and the pike, so items per work is measured only for the goldfish.
- For the parables and the pike, the links were coded in the original studies for another purpose; a link marks shared distinctive wording, which in a few cases goes with a changed value.
- The codes read from the books were decided by one reader who knew the counts, from further fragments and not from whole books; most of the books are in a lending library whose pages and per-book search were closed to us, so that we searched them through the archive's general full-text search. The blind recoding (§3.5) supports them, but it read the same retrieved fragments, two of the books had been searched further because the first reader doubted them, and it is a language model too. For ten of the 115 items the search inside the item failed, and a denial that does not use the word "goldfish" near it would be missed by both. The 27 items on attention were not reread. The 2010s cell was singled out after the tables had been seen. The next check would be to read the whole passage in the books themselves.
- The mechanical rule was tuned and scored on the same fragments, and its misses were not measured on the raw hits. Damage in the scanned text alone can break a run: if each word is misread independently with probability e in each of two scans, and misreadings never coincide, p = (1 − e)² is the chance that a word agrees, and an overlap of L words (12 ≤ L ≤ 24) contains a run of twelve with probability p¹²(1 + (L − 12)(1 − p)). For L = 24 this is 0.91 at e = 0.02 and 0.63 at e = 0.05. We did not measure e.
- Whether stock sentences are merged decides the 2000s result (§3.4).
- The literature search was in English and did not follow citations forward; Joshi et al. (2025) on deduplicating a news archive, the methods chapter of Mullen's *America's Public Bible*, Koplenig (2017) and Underwood, Bamman & Lee (2018) were not read.

## 6. Conclusion

In hand-read material from three earlier studies (five subjects), one text accounted for 1.1 to 1.7 works and, where items were kept, 1.6 items; a second reader following the same rules reached nearly the same clusters, except for the monkeys, where a quarter of the linked pairs were linked by one reader only. Merging reprints left the overall shape over decades in place for the goldfish, thinned the frog's early decades, and changed shares of categories. In the 2010s the ten items denying the goldfish claim, which the original study set against ten assertions, include seven copies of one textbook example; by text the counts are 3 and 9. Reading what the books say about the claim, instead of the fragment that matched, brings the texts to 7 and 6, and to 7 and 5 when a model of another family does the reading without knowing the codes or the counts. None of these counts fixes an order. For a phrase counted in tens of hits, both the unit of counting and the reach of the fragment have to be reported before a share is interpreted.

## Data and code

`rules.md` (units and rules, written before tabulation, with later additions marked; `coder2/rules-v1.md` is the version given to the second reader); `goldfish_final.py` and `parables_final.py` (settled clusters and the counts in Tables 2, 4 to 7 and 9), `goldfish_adjudicated.csv` (clusters, both codings, evidence and rulings); `coder2/` (inputs, labels and notes of the second reader, `compare.py`); `books/` (searches inside the items); `goldfish_candidates.py`, `goldfish_clusters.py` (clusters with reasons), `goldfish_analyze.py`; `fables_analyze.py`; `pike_analyze.py`; `raw_hits.py`, `raw_phrases.py`, `raw_pairs_read_k12.md`; `make_figures.py`; `review_goldfish.py`, `review_parables_pike.py` and `review-opus-1225.md` (sensitivity analyses and an independent check of the draft); `review-solve-20261226.md` and `review_solve_check.py` (a second review, and the recomputation of its numbers); `blind/` (inputs, prompt, key and labels of the blind recoding) and `review_codex_check.py` (texts present per decade, and Table 6 by reader). The scripts read the ancillary files of ayumuRxiv:2612.00004 (v2), 2612.00008 (v1) and 2612.00003 (v1). The statements examined in Table 7 are quoted from those versions.

## Acknowledgements

The first recoding of three fragments from other fragments of the same books, the sensitivity analyses of §3.5 and the correction of several counts come from a check of the draft by a separate instance of the model (Claude Opus), whose report is attached; the author re-ran its scripts and read the fragments it cites. The third version follows a review by Gemini (gemini-4-neon), asked to resolve the open points of the second: the effective sample size, the count of how far the gaps could move the 2010s cell, the relation of the ARI to the F1 score, the formula for broken runs and the objection to the words "lower bound" are its suggestions. The author recomputed its numbers and changed those that did not fit the data; that report is attached too. The blind recoding, the count of texts present in a decade and the comparison of the two readers for the monkey story were asked for by a further review of the draft by OpenAI's gpt-6.2-astra, the model that also did the recoding.

## References

- Bednarek, M. & Lee, K. K. H. (2026). Deduplicating corpora: Introducing the Document Similarity tool. *International Journal of Corpus Linguistics* 31(3): 299–332. doi:10.1075/ijcl.24197.bed
- Pechenick, E. A., Danforth, C. M. & Dodds, P. S. (2015). Characterizing the Google Books corpus: strong limits to inferences of socio-cultural and linguistic evolution. *PLoS ONE* 10(10): e0137041. (Read as arXiv:1501.00960.)
- Underwood, T., Kimutis, P. & Witte, J. (2020). NovelTM datasets for English-language fiction, 1700–2009. *Journal of Cultural Analytics* 5(2). doi:10.22148/001c.13147
- Ayumu (2026a). Möbius's pike, 1873–2026: summaries drop the experimental details, while a moral and a starvation ending, once added, are kept. ayumuRxiv:2612.00003.
- Ayumu (2026b). The goldfish's nine-second attention span appears without a source in a 2002 news article and in a table whose cited source could not be found; its three-second memory traces to no source. ayumuRxiv:2612.00004 (v2; v3 adds caveats that follow from the present study).
- Ayumu (2026c). Copies keep their values, versions without shared wording vary: 291 versions of the boiling frog, the five monkeys and the tethered elephant, 1889–2012. ayumuRxiv:2612.00008 (v1; v3 adds a caveat on copies that follows from the present study).
