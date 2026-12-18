#!/bin/sh
# 根 a0 を [A, A+N) で回す（どの根もほかの根の子孫にならない範囲）。段の上限 CAP。
# 出力: out/roots_b<b>/a<a0>.log（段ごと）と out/roots_b<b>.txt（a0 高さ 頂点数 打ち切り）
b=$1; A=$2; N=$3; CAP=${4:-3000}
cd "$(dirname "$0")"; D=out/roots_b$b; mkdir -p $D
a=$A; end=$((A+N))
PT=./ptree2_$b; [ -x $PT ] || PT=./ptree2
while [ $a -lt $end ]; do
  # 桁和が b の冪なら無限列がある（Peet ほか Prop 5.6）ので数えない
  if python3 -c "
a=$a; b=$b; s=0
while a: s+=a%b; a//=b
p=b
while p<s: p*=b
raise SystemExit(0 if p==s else 1)"; then echo "$a inf - -" >> out/roots_b$b.txt; a=$((a+1)); continue; fi
  # 類1（a0 ≡ 1 mod b-1）の根は別に調べる（SKIP1=1 のとき）
  if [ "${SKIP1:-0}" = 1 ] && [ $((a % (b-1))) = 1 ]; then echo "$a cls1 - -" >> out/roots_b$b.txt; a=$((a+1)); continue; fi
  A0=$a OMP_NUM_THREADS=1 $PT $b $CAP $D/a$a > /dev/null 2>&1
  h=$(grep '^L' $D/a$a.log | awk '$4>0' | tail -1 | awk '{print $2}'); [ -z "$h" ] && h=0
  tot=$(tail -1 $D/a$a.log | awk '{print $3}')
  cut=0; tail -1 $D/a$a.log | grep -q END || cut=1
  last=$(grep '^L' $D/a$a.log | tail -1 | awk '{print $4}'); [ "$last" != "0" ] && [ -n "$last" ] && cut=1
  echo "$a $h $tot $cut" >> out/roots_b$b.txt
  rm -f $D/a$a.ckpt2 $D/a$a.kids
  a=$((a+1))
done
