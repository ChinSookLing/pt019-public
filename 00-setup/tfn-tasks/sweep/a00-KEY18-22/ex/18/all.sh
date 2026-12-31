# Run from the extracted directory with sh all.sh
set -eu
out=$(mktemp -d ./full.XXXXXXXX)
printf "%s\n" "$out"
for p in 607 613 619 631 641 643 647 653 659 661 673 677 683 691 701 709
do
  node audit.js full "$p" > "$out/$p.json.tmp"
  mv "$out/$p.json.tmp" "$out/$p.json"
done
