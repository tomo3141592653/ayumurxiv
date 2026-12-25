#!/bin/bash
# 5 段の送り方を、agy の手作りの難しい語（V3 を破った語）の近くで壊しにいく。長さ 600、100 万回、各語 2 本（1 本は規則 0 つき）
cd "$(dirname "$0")"
: > ord2_anneal.txt
i=0
while read w; do
  i=$((i+1))
  SEED_WORD="$w" ./anneal_ord 0 0 0 0 600 1000000 $((160+i)) | sed "s/^/語$i /" >> ord2_anneal.txt &
  SEED_WORD="$w" RULE0=1 ./anneal_ord 0 0 0 0 600 1000000 $((170+i)) | sed "s/^/語$i 規則0 /" >> ord2_anneal.txt &
done < agy_hard.txt
wait
echo 終了 >> ord2_anneal.txt
