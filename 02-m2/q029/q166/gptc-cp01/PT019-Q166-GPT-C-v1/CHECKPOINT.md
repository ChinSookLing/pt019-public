# PT019-Q166-GPT-C · CP01

这是中断前已有成果的保全包，不是正式 Q166 完整验收件。状态：TEST / 条件候选；不宣告 PROOF。

## 已落盘
- 97 项冻结清单与补充输入的哈希已重新校验通过。
- `recalc.py`：独立复算程序；`a49_cost.tsv` 有 1715 条数据行，`call_counts.tsv` 有 1004 条数据行；另有 `exit_counts.tsv`、`grid_counts.tsv`、`finite_meta.json`、`fraction_expansion.tsv`、`load_cost.tsv`、`stage_polynomials.tsv`、`p6_candidates.tsv`、`p6_envelope.tsv`、`polynomial_eval.tsv`、`q162_q160_compare.tsv`。
- `replay.log` / `replay.tsv` / `replay_max.tsv`：上一轮程序已记录 338 个去重直接输入，七个非平面出口均覆盖，L146 执行 18 次，闭验收及匹配记录零失败。当前保全步骤没有重新运行全部回放。
- 网格候选数 L135=6083、L144=649、L146=4250；累计 10982。固定有限表 450183 字节、146 个掩码、9789 个候选时间。均为已有表中的复算数值。

## 尚待完成 / 核实
- 正式简体中文报告 `PT019-Q166-GPT-C.md` 尚未写入。推导逐项校核、首处分歧说明及条件状态需补足；目前候选多项式非常保守，不视为已签界。
- 第一阶段 finite 支是否完整覆盖全部原语和外层接口，仍需逐项核查；HKZ/LLL 重路径与 P6 合成也需独立检查。不得把回放成功当作全域证明。
- 包内缺少全链加载依赖，已有回放只运行冻结 selector，非真实全链运行。
- 下一轮只推进第一阶段：核 `recalc.py`、finite 分支及调用计数，形成正式阶段报告并交独立 ZIP；之后再处理重路径和合成。每个阶段收到 Tuzi 的 `next` 才启动。

## 复现
解压后进入本目录：`sha256sum -c SHA256SUMS` 检查保全件；`python3 -I -S -B recalc.py` 是原程序的复算命令。保全包保留了中断前的表和日志，不覆盖冻结输入。重跑结果应另行核对；如有更改，另立版本。WEB OFF。
