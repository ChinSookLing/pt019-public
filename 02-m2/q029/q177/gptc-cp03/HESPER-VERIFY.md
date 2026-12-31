# Q177-CP03 · Hesper 核验（A03，2026-12-10 20:52 +08）
- ZIP 6d1470d88f0faac6773e3210bc6caed1773ffb440047c8bc7e5b29278bc9d050 与 GPT-C 所报一致。
- SHA256SUMS 全 OK；INPUT_SHA256SUMS OK（CP02 zip、Q177-PACK）。
- recalc.py 钉住 fractions.py 58f77501…（= CPython 3.13 /usr/lib/python3.13/fractions.py）；用 3.12.16 运行即断言拒跑（d52d1ab9…，"new binding required"），属预期绑定守卫。
- 以 python3.13 -I -S -B 删除 TSV 后重生成两次：12 个 TSV 与原包逐字相同；violations=0，witness_closed=1660。
- 等级：TEST／条件候选（高度继承 Q173 前提；Q117/Q123 原件未到；运行时/缓存/G6 未绑定；完整 CL7 dispatch 回放 0）。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
