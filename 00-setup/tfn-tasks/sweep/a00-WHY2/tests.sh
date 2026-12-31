python3 -B check.py > "$tmp/test"
cmp trace.txt "$tmp/test"
for x in fable/*.py;do
    python3 -B "$x" > "$tmp/hesper"
    cmp "${x%.py}.out" "$tmp/hesper"
done
