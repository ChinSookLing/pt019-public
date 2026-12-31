# PT019-Q194 · GPT-C · S1 复核回执

**2026-12-10 (+08)｜TEST｜TF OPEN｜WEB OFF**

本段仅执行 Q194 S1（冻结输入核验、CP3 重建与逐字节比较）；未启动 S2 分类或 S3 成本合成。未修改原始 ZIP 或冻结源码。运行环境：Python 3.13.5，POSIX sh、sha256sum；复算脚本只用 Python 标准库。所有重建均在独立临时目录中执行。

## 1. 冻结绑定

| 输入 | 字节数 | SHA256 |
|---|---:|---|
| PT019-Q190-A06-CP2.zip | 375540 | `c284c6e8337912f0d3a3b0ca8a84160d36a1d0853364cdf5af5f940527a3818a` |
| PT019-Q190-A06-CP3.zip | 189168 | `0e1391848abe2f9fe6690f6155c44cd8c7d077ed7d1ff65aa694160e63bf825e` |
| PT019-Q194.md | 2268 | `d1145b525696ae8bfa7cd93f8868a566cf5a35f963fc903bf3cac895bb04389b` |

两 ZIP 完整性检查均通过，尺寸及哈希前缀与 Q194 卡一致。每轮核验 CP2 `SHA256SUMS` 45/45、CP3 `SHA256SUMS` 24/24；另核 CP2 `INPUT-SHA256SUMS` 30/30（与主清单重叠，不计作 30 个独立新增件）。每轮执行后重新检查主清单，冻结文件不变。

跨包直接比较 CP2 与 CP3 的 `cases.json`、`g6_counts.tsv`、`g6_expr_chains.tsv`、`g6_sites.tsv`、`chains.py`，5/5 逐字节一致，两轮同样通过。详见 `result/input_pins.tsv`、`manifest_verify.tsv`、`cross_package.tsv` 和核验日志。

## 2. 实际复跑

两次从原 ZIP 全新解压，每次在 CP3 根目录运行：

```sh
sh RUN.sh ../cp2/input/src/cl7chain_v4
```

CP3 原脚本自检全部通过。四张指定结果与 CP3 原 `result/` 逐字节相同；另以 CP2 冻结源重建表达式链，与 CP3 原 `input/` 一致。两轮输出和标准输出日志相同。

| 生成件 | SHA256（原件 = 第一次 = 第二次） |
|---|---|
| g6_vs_beta.tsv | `382a320ea01e5080362d53225176c8a320f1976c67e740acd98703371d075fb4` |
| g6_beta_checks.tsv | `eb64942ef5a05c3130f923a8ecaa908c5f5a8787cedf72ab8df6a997e0e51249` |
| g6_component_bridge.tsv | `1179e981be1d70cd84892ed8d75063d6de780c15fe2f84357795670f009e42b2` |
| summary.out | `96c59d8d5e243a16f667a35672a4438995102e136c2a47175168d48d0015c50c` |
| g6_expr_chains.tsv | `fccd286ed4243663184485c0819a529cdf6e2fd1f24e2a827bfedb91fb767465` |

**首处分歧：NONE。** 逐文件大小及三个完整哈希见 `result/replay_compare.tsv`。链表不算作第五张 CP3 结果表，而是额外的冻结表达式链再生核验。

## 3. 独立重计结果状态

对再生的 `g6_vs_beta.tsv` 用标准库 CSV 逐行读取、检查站号唯一性并按 status 重计；对 `g6_beta_checks.tsv` 核其记录数及状态，不引用 summary 作为统计程序输入。

| 状态 | 站数 |
|---|---:|
| TEST_MATCH | 156 |
| GAP_MISSING_BINDING | 64 |
| GAP_MISSING_BOUND | 116 |
| GAP_MODEL | 97 |
| GAP_SCOPE_OR_MODEL | 148 |
| GAP_TRANSIENT_INVISIBLE | 7 |
| GAP_UNOBSERVED | 43 |
| EXCLUDED_DIAGNOSTIC | 227 |
| 合计 | 858 |

GAP 合计 475；站点×类别/seed 数值比较记录 1302/1302 为 TEST_MATCH。与 Q194 卡完全一致。该数是已冻结实测数据上的比较复现，不是本段新运行的 1302 次 CL7 原语实测，不把重跑等同于证明。

## 4. 适用范围、首个待处理事项

本段没有执行 CP2 的 94 个完整样例，也没有重新采集 CP2 插桩数据或 params.json；CP2 的 94/94 属原冻结结果与 Hesper 回执，不冒称 GPT-C 新跑。S1 只需重建 CP3 四表和表达式链，已完成。CP3 的比较器、bridge 与 chains 为原脚本；GPT-C 独立增加字节核对、跨包对账及状态计数，未独立重证其 β 公式。

后续仍需处理 475 站，首个暂态缺口保持 `plane7.py:41` divmod 商/余数不可见；`g2cl7.py:98 -> chain6.zr_readout` 聚合边界 31 次的成本不据失败语义签署而自动闭合。Q193 参数完整原件未作为单独附件到件；本段不需要它，不预判 S2/S3 的完整性。所有既有 GAP 与 EXCLUDED_DIAGNOSTIC 原标签保留。无新增 PROOF、无台账修改。

## 5. 复跑及交接

从本交付包根目录运行：

```sh
sha256sum -c SHA256SUMS
python3 -I -S -B recalc.py
sha256sum -c SHA256SUMS
```

脚本每次自行建立两套独立临时目录、执行原 CP3 RUN.sh，失败立即报告对应错误或首字节差异。原始三输入同附，`result/` 保存重建原表、日志及独立核验 TSV。下一段 S2 只在 Tuzi 输入 next 后启动。

**S1 完成，TEST；S2/S3 未启动，TF OPEN。**
