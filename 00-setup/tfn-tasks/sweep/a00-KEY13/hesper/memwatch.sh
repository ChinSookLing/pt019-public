#!/bin/sh
# sample peak RSS (kB) of lean processes every 2s into $1
peak=0
while true; do
  r=$(ps -C lean -o rss=,args= 2>/dev/null | awk '{print $1, $NF}' | sort -n | tail -1)
  v=$(echo "$r" | awk '{print $1+0}')
  if [ "$v" -gt "$peak" ]; then peak=$v; echo "$(date +%s) $r" >> $1; fi
  sleep 2
done
