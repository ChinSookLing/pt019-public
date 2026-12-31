python3 -B verify.py >"$tmp/finite.log"
cmp finite.log "$tmp/finite.log"
python3 -B prime.py >"$tmp/prime.log"
cmp prime.log "$tmp/prime.log"
