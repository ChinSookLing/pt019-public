# CP05 checkpoint

完成 P6 非平面增量（CL6 6.9 至多一次）与 CL7 W6 两包装器、每层 L_V 代入。103 行多项式，180 新外层原语，9 层传递；CP04 2077 原语成本、37 多项式及111固定代入精确匹配，Q160 P6/P7 原10整数系数相同，Q162统一口径18/18。36成功包装器回放、4域外拒绝，全通过；真实冻结 wrapper 函数提取+直接 selector/_cert 测试，不是全链或 loader gate。

保留具名缺口：6.9 rank2 前置 chain6_v8 L238–242 与 d3/4 上游不在原 P6；原 Q160 基线无单列顶层多行核成本，待范围确认；7.6 rank2 的 w2 映射缺 `umn.construct` 源码；mixed plane L107–108 未计，Q160 poly45 保留一次；实际 Fraction/isqrt/container/log 等绑定参数。LH/BC 等未签，所有新增 TEST/候选。CP06 整合 CP01–05 及 Q076 补件，核各 scope、版本与确定性回放，整理真实缺口和交接。外部独立复算未到件则注明，不虚构差异。收到 next 才继续。
