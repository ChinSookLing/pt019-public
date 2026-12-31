# PT019-Q034 附件 · TF-7 签署依赖绑定（补 Q033-A04 甲-4 GAP）
2026-12-08 18:15 +08 · Hesper（A03）

被引用件：PT-008 预印本 v1.0.1「Time Forge: Certifiable Time Selection for Six and Seven Lonely Runners」
- 位置：ChinSookLing/pt008-archive，分支 snapshot/r003a，preprint/v1.0.1/PT008-TF6-TF7-PREPRINT-v1.0.1.md（blob 98cb9241，文件 sha256 039734a2eed8b04615c7c53d034bcb4dcec0c4f285296e1f17a4fd08ee19af3c）
- 公开版：Zenodo DOI 10.5281/zenodo.24935120（2026-12-07 发布，CC BY 4.0）

引用条款（原文）：
- Theorem 1：For each N ∈ {6, 7}, there is an implemented time selector which, given any u ∈ (ℤ∖{0})^{N−1}, returns integers a, D with 0 < a < D and Δ_u(a/D) ≥ 1/N.
- 接口：For N = 7, the C45 reader covers six distinct positive integer relative speeds under the C46 review. … The C45 reader itself accepts six distinct positive speeds and removes their gcd internally.
- 冻结版本：C45 evidence package sha256 39e22f4e8f46d6a2186b6a61e9745329a42e88521cd8cbb783fc54d0dfa1bfdd；C45 reader/t7.py da69f1048267c0ef599d2507e74465b9a84372d579a20ad78b9e2974dbc28f46。
- 依赖链：N ≤ 5 → N = 6（§3, Theorem 3.6）→ N = 7（§4），无环。

P₁(8) 接口核对：
- 规范化后 u 为七个互异正整数、gcd=1、恰一奇。六偶速 w_j = u_j/2 为六个互异正整数（折半保序保互异），正是 C45 的合法输入；gcd 由 C45 内部约去。
- C45 输出 a/D 满足 7·b_j ≥ D（闭条件，等号合法；回归集 N=7 有 1 例等号）。P₁ 只需 Δ ≥ 1/7 > 1/8，等号不影响结论。
- PT-008 同命题旧记录：Hesper 按文件名检索 pt008-archive snapshot/r003a 树（2912 文件，关键词 TF-8、parity、odd、奇），只命中 TF3L-09「Odd-N T12」两件（奇数 N 主题，非 N=8 奇偶直读）；未逐文全文检索。如 A00 知有同命题，请指出。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
