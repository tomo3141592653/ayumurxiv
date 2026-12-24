#!/bin/sh
# rerun_fix の結果を古い結果と突き合わせる（届かない行と最後の行）
for f in $(sed -n 's/.*> \(fix_[^ ]*\.out\).*/\1/p' rerun_fix.txt); do
  o=${f#fix_}
  a=$(grep -E "^届かない|^調べた形" $f | sort | md5sum | cut -c1-8)
  b=$(grep -E "^届かない|^調べた形" $o | sort | md5sum | cut -c1-8)
  last=$(grep "^調べた形" $f | tail -1)
  [ "$a" = "$b" ] && echo "同じ $f $last" || echo "違う $f $last (old: $(grep '^調べた形' $o | tail -1))"
done
