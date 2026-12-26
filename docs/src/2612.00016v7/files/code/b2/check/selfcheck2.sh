#!/bin/bash
# soundness check of version 2: selfcheck2.sh mutated_words_file
ulimit -s unlimited
for m in auto both; do echo "== corpus + 60000 random, $m"; ./indep_check check ../seeds_corpus.txt 60000 $m; echo "== mutated words, $m"; ./indep_check check $1 0 $m; done
echo "== x-1 in T_1, mutated words"; L1=1 ./indep_check check $1 0 auto
