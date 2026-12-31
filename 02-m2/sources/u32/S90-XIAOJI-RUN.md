# S90 小吉 U32 tree — source + Hesper rerun (TEST)
Build (Hesper, aarch64 sandbox; -march=native not available, zig needs explicit target):
python3 -m ziglang c++ -std=c++17 -O3 -target aarch64-linux-musl -mcpu=generic tree_u32.cpp -o tree_u32
seq 3 8 | xargs -P 6 -n 1 ./tree_u32 | sort -n > counts.txt
cat miss_N{3,4,5,6,7,8}.txt > misses.txt
Xiaoji command: g++ -std=c++17 -O3 -march=native -Wall -Wextra tree_u32.cpp -o tree_u32 (same run lines).
SHA256 MATCH: tree_u32.cpp 3264e246…, counts.txt cc14f287…, misses.txt df315e66…. Wall 9.4 s.
Totals 3,978,710 = first 2,579,080 + swap 1,399,556 + miss 74. hits_all.txt.gz = all hit lines (Hesper side).
