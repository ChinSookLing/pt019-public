Hesper 核对 2026-12-11 23:14 +08
- ZIP SHA-256 2220088a18d2bd1b13195b3699f10db548091197b106fe04f5273bad45d12d67（一致）；SHA256SUMS 27/27 OK。
- 十进制位数限额核对（GPT-C 请 Hesper 查最终 runner）：
  - Q254 最终配置 CPython 3.12.16 -I -B，sys.get_int_max_str_digits()==4300（本机实测）。
  - 3.12.16 下 '%d' % (10**5000) → ValueError（本机实测）。
  - Q254 R2 replay254.py 调用冻结 dispatch7.py（8b43b615…，与 cl7chain_v4 同一文件），runner 未设 set_int_max_str_digits。
  - 结论：Q254 最终配置同样受影响。dim4/dim5 的 log.append(%d) 遇 D 超 4300 位会在证书已得后抛 ValueError。属 MC1-D（合法输入不被异常拒绝）的真实 GAP，运行层，非数学层。
  - 建议修法（不改冻结文件）：最终 runner 入口加 sys.set_int_max_str_digits(0)，并在运行门写明该策略；本地 probe 重跑仍需 Q236-S1 重建树，未做。
- 不转 A00，等 MC3、MC4。
