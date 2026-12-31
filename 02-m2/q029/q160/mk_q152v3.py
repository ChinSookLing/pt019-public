"""PT019-Q160-A02 (Opus): generator of PT019-Q152-v3.md from PT019-Q152-A02-v2.md (8577e54e...233e).
Every edit is a literal substring replacement asserted to occur exactly once; nothing else changes.
usage: python3 -I mk_q152v3.py PT019-Q152-A02-v2.md PT019-Q152-v3.md"""
import sys, hashlib

V2_SHA = '8577e54e65bffe21bbbb62868ba9578538189393b3c197afa262b17ae388233e'

EDITS = [
    # E1 title
    ("# PT019-Q152-A02-v2 · 现行链中心分母",
     "# PT019-Q152-v3 · 现行链中心分母"),
    # E2 version note (after the -v2 note)
    ("其余各节与 v1（cded16ab…4915）相同，只改了对 §2 的引用与文件表。\n",
     "其余各节与 v1（cded16ab…4915）相同，只改了对 §2 的引用与文件表。\n"
     "**-v3（PT019-Q160 §4，生成器式修订；v2 = 8577e54e…233e）：** 只做三处修订，数学结论与所签界不变。\n"
     "1. **C3 勘误（Q157-A00 §2）：** §3.3 中 plane-middle 的 Λ 改为整数论证：Λ² ≤ 216·4630 = 1,000,080 < 1001² = 1,002,001，且 Λ 为整数，所以 Λ ≤ 1000。v2 写的「Λ ≤ √(216·4630) < 1000」不成立，因为 √1,000,080 ≈ 1000.04。\n"
     "2. **（D2）逐支显式（按 Q155）：** §2.2 的（D2）补上证明，并逐支列出两处除以 g 的位置（F3 L45 的 g₃、F5int L94 的 g）以及代入前后的分母。\n"
     "3. **lift_projection 整性（按 Q155）：** §3.1 引理 T 的证明第 1 步补一句，说明整性由代码断言保证，断言失败时不返回（失败关闭）。\n"
     "其余各行与 v2 逐字相同。\n"),
    # E3 Lambda erratum
    ("- plane-middle：D ≤ MIDDLE_BOUNDS 的最大值 4,630（L178 断言），所以 Λ ≤ √(216·4630) < 1000。",
     "- plane-middle：D ≤ MIDDLE_BOUNDS 的最大值 4,630（L178 断言），所以 Λ² ≤ 216·4630 = 1,000,080 < 1001² = 1,002,001。"
     "Λ = 12‖p‖∞‖q‖∞ 是整数，所以 **Λ ≤ 1000**。（-v3 勘误：v2 写作「Λ ≤ √(216·4630) < 1000」，但 √1,000,080 ≈ 1000.04，"
     "这一句不成立；结论 Λ ≤ 1000 依靠的是整数性。）"),
    # E4 (D2) explicit
    ("- **(D2)** den(t/g) 整除 g·den(t)。见 F3 L45、F5int L94。",
     "- **(D2)** 设 g ≥ 1 为整数。则 den(t/g) 整除 g·den(t)。\n"
     "  - 证：记 t = a/d（既约），则 t/g = a/(d·g)；约分只会去掉公因子，所以既约分母整除 d·g。\n"
     "  - 代码中恰有两处除以 g，逐支如下（-v3 按 Q155 列出）：\n\n"
     "  | 位置 | 除数 | 支 | 除前分母 | 除后分母（整除） |\n"
     "  |---|---|---|---|---|\n"
     "  | F3 L45 `t = t / g` | g₃ = gcd(A)（L31–32） | k = 1（L34） | 2W₀ | 2W₀·g₃ = 2A₀ |\n"
     "  | 同上 | 同上 | k = 2（L35） | 整除 W₀ + W₁（D3） | g₃(W₀ + W₁) = A₀ + A₁ |\n"
     "  | 同上 | 同上 | k = 3，无 5 的倍数（L38） | 5 | 5g₃ |\n"
     "  | 同上 | 同上 | k = 3，一个 5 的倍数（L39–41） | 5n | 5n·g₃ |\n"
     "  | 同上 | 同上 | k = 3，两个 5 的倍数（L42–43） | D5ₐ + D5_b（D1、D3） | g₃(D5ₐ + D5_b) |\n"
     "  | F5int L94 `t = t / g` | g = gcd(A)（L86–87） | m0（L89） | 5 | 5g |\n"
     "  | 同上 | 同上 | U3（L90） | 5n（D1） | 5n·g |\n"
     "  | 同上 | 同上 | m2（L91） | 5(u₁ + u₂) = D5₀ + D5₁ | g(D5₀ + D5₁) |\n"
     "  | 同上 | 同上 | m3（L92） | 5·den(F3(B))；F3 内部已在其 L45 用 B 的 g₃ 做过一次（D2） | 5g·den(F3(B)) |\n\n"
     "  - F5int 的 k ≤ 3 支（L84）直接返回 F3(A)，只经过 F3 L45 一次，没有 L94。"),
    # E5 lift_projection integrality
    ("1. residual = c − lift，其中 lift = lift_projection(y, U, bez)。lattice.py L216–220 断言它是整数向量，并转成 int。",
     "1. residual = c − lift，其中 lift = lift_projection(y, U, bez)。lattice.py L216–220 断言它是整数向量，并转成 int。\n"
     "   - **整性（-v3 按 Q155 补）：** lift = point − (bez·point)·U（L218）。L219 `assert all(F(x).denominator == 1 for x in lift)` 逐坐标核对分母为 1，L220 返回 int 向量。\n"
     "   - 断言不成立时抛 AssertionError，time_at 与 select 都不返回时刻（失败关闭）。所以对每一个实际返回的 t_U，lift ∈ Z⁵ 都成立。\n"
     "   - 本引理只用到这一条：它由代码断言保证，不另依赖 y、gamma 的数论性质。"),
    # E6 file table
    ("| f5int.py（自 Q153-SRC 提取，重算相符） | `8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186` |\n",
     "| f5int.py（自 Q153-SRC 提取，重算相符） | `8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186` |\n"
     "| PT019-Q152-A02-v2.md（v3 的底稿） | `8577e54e65bffe21bbbb62868ba9578538189393b3c197afa262b17ae388233e` |\n"
     "| mk_q152v3.py（v3 生成器，随 PT019-Q160-A02 交付） | 见 PT019-Q160-A02 §8 |\n"),
]


def main(src, dst):
    raw = open(src, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == V2_SHA, 'base is not v2'
    s = raw.decode('utf-8')
    for i, (a, b) in enumerate(EDITS, 1):
        assert s.count(a) == 1, ('E%d occurs %d times' % (i, s.count(a)))
        s = s.replace(a, b)
    open(dst, 'w', encoding='utf-8').write(s)
    print('wrote %s: %d edits, sha256 %s' % (dst, len(EDITS), hashlib.sha256(s.encode('utf-8')).hexdigest()))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
