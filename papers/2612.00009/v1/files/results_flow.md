# 収集から集計までの流れ

| set | query design | snippets returned | identifiers with ostrich + head phrase in snippet | of which serial / periodical | book-length, date = year, coded | coded passages |
|---|---|---|---|---|---|---|
| A | 1760–1859, symmetric phrases (sand 6, bush 4) | 760 | 433 | 219 | 101 | 101 |
| B | 1770–1899, description/hearsay phrases (sand-leaning) | 1249 | 335 | 158 | 91 | 91 |
| C | 1860–1899, symmetric phrases | 1244 | 885 | 353 | 225 | 225 |

- coded passages, all sets: 417
- excluded after checking the title-page year (misdated, out of range or serial; date_corrections.json): 18
- removed as the same passage (characters 20–70 of the snippet identical, e.g. several scans of one book, reprints): 42
- after deduplication: 357
- place: sand 289, bush 64, mixed 4
- kind: metaphor 280, description 56, unclear 21
- used for sand share (sand + bush + mixed): 357

Book-length = not a serial (IA sim_ items, items with a volume number, titles with magazine/journal) and IA date equal to the year; the remaining identifiers between the two columns are serials, undatable items, items outside the set's years, and titles already coded in an earlier set.