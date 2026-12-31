# Run from the extracted directory with sh all.sh
set -eu
out=$(mktemp -d ./full.XXXXXXXX)
printf "%s\n" "$out"
for p in 421 443 449 457 491 499 503 509 523 547 557 563 571 577 587 593 599 601 607 613 619 631 661 677 683 691 701 709 727 739 743 751 757 769 773 787 797
do
  node audit.js full "$p" > "$out/$p.json.tmp"
  mv "$out/$p.json.tmp" "$out/$p.json"
done
