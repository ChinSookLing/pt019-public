# Q167 §4 G7 · Hesper 初查（TEST，未完）
chain6_v8.py (c54ee376…)：
- L212–217 f5_time：AssertionError / Exception 均被记录后改抛 F5Fail，不吞。L247 A49 同理改抛 A49Fail。
- L582–587 驱动：A49Fail/F5Fail/ZRBound 被捕获，记为路由 'A49FAIL'/'F5FAIL'/'ZRBOUND' 计数输出，不计入证书成功；故失败可见、不伪装为成功。
- 缺口：无 `assert __debug__` / -O 防护；python -O 会关闭全部 assert（含 L251 ok_closed/check6 闭式验收）。建议：入口加 `if not __debug__: raise SystemExit('assert disabled')`，或把闭式验收改为显式 if/raise。
- cl7chain_v4 *.py：无 try/except；同样缺 __debug__ 防护。
状态：G7 = OPEN（待加防护并由 GLM 复核）。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
