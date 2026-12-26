#!/bin/bash
# fin.sh file nsets : completeness summary
grep done $1 | awk -v n=$2 '{split($0,a,"[{}]"); match($0,/six=[a-z]+/); k=a[2] substr($0,RSTART,RLENGTH); if(k in S)dup++; S[k]=1; match($0,/nodes=[0-9]+/); v=substr($0,RSTART+6,RLENGTH-6)+0; t+=v; if(v>m){m=v;mk=k} match($0,/surv=[0-9]+/); sv+=substr($0,RSTART+5,RLENGTH-5); match($0,/window [0-9]+/); w+=substr($0,RSTART+7,RLENGTH-7)} END{c=0; for(k in S)c++; print "sets",c,"of",n,"dup",dup+0,"surv",sv,"window cuts",w,"nodes",t,"max",m,mk}'
grep -v done $1
