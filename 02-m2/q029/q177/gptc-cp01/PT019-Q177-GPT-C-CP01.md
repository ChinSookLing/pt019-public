# PT019-Q177-GPT-C · CP01 · R7 冻结绑定及调用／原语计数

2026-12-10 (+08) | GPT-C → Hesper/A00 | TEST / 条件候选 | WEB OFF。按 Q177 一次一段，落盘停。无新证明签署。

## 1. 冻结输入与证据范围

Q177 原 ZIP 及其 10 项清单均逐字节核验；`plane7.py` v3 SHA256 `6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c` 与 Q173 留下的 pin 一致。另从此前冻结 Q166 包取路径表 v1.3，核对其原 pin `ceaa31e276147a0d7774589356799089cddb3aa006e9145013d8ec1519d9549b`，作为签署状态及接口对照；原字节单独放 `inputs/`，未改原 Q177 清单。Python 3.13.5，环境和 fractions.py SHA 见 `environment.tsv`。

本段只完成绑定和局部原语次数，不提前宣称 CP02/03/04 的位长或成本已解。冻结 R7 模块可直接导入；d4cl7 完整模块依赖未入本包的 umn、cl7bind 所需整树，故从 AST 原样提取 `ok`、`R7NoClosedTime`、`witness` 定义，以真实 plane7 模块作为 P7。并未替换 R7 核心或伪造路由；但仍仅是局部绑定回放，不是从 u 起的全 CL7 路由。所有构造的 A/x 都只按 R7 局部域测试。

## 2. 实际调用图（每次 dispatch）

```text
dispatch7:30-57
├─ dim1..3: g2cl7.chain_zr:93-120
│  ├─ rank>=3 ZR success -> return (不调用 R7)
│  └─ ZR failures -> C3 -> rank2 -> threef.certify:117
├─ dim4: g7.dispatch -> T.certify:46
└─ dim5: T.reduce12 (fixed drop/HNF) -> T.certify:50

threefcl7.certify:48-58
  DOM.check_Ax -> umn.construct -> W6 -> center/box -> threshold
  ├─ |x|_1>21L -> lr2sq:54 (不调用 R7)
  └─ |x|_1<=21L -> d4.witness:56
       -> d4cl7.witness:26-33
          -> plane7.r7_read:136-151
             -> family_prep:109-115
                ├─ cold: check_family -> polygons:79-106 -> cache insert
                │   6 layers -> parent window -> candidates -> 0/1/2 clip
                └─ warm: cached table
             -> x domain / uu / binding checks:139-145
             -> read_prepared:118-133
                -> egcd:37-42 -> visit polygons until first hit/exhaustion
                -> hit: ceil/index/interpolation/project/mod 1
             -> inner closed acceptance:150
          -> independent ok:32 -> return
       -> certify closed ok:57
  [dim1..3] chain_zr closed ok:118
  -> dispatch closed ok:55 -> minsafe:28,56-57
```

L = max row |a|+|b|. R7 一次 dispatch 至多一次，所有维族同样适用，和 A49/W6 不是同一次调用：W6 前置仍执行，R7 仅阈下末端执行。`witness_scan_reference` 与 `read_counted` 是测试入口，生产调用数 0。`None` 由 wrapper 提升为 R7NoClosedTime，域错原样抛出，不回退配对扫描或 C45。

`family_prep` 每次重建 6 个长度 2 的 tuple 和 1 个外层 tuple，执行一次 dict membership、一次 lookup，冷缓存另有一次 insert；不是整个进程只预处理一次，而是每个不同 A 键首次一次。无淘汰逻辑，缓存尺寸/哈希碰撞/对象内存和运行时开销另计。先 prep 后检查 x；无效 x 也可能导致冷缓存构造。本段回放对此有专门用例。

## 3. 原语账及单位（完整明细见 primitive_counts.tsv）

- 设 N0=1，Ni 为第 i 层输出多边形数，T=Σ(i=1..6)Ni，P=Σ(i=0..5)Ni。每个父多边形做一次窗口计算，每个窗口候选在成功 W/I 域产生一子多边形，故候选 T，裁剪至多 2T。不能把 P、T 或裁剪次数互换。沿用原路径表的条件计数 T≤12S²+24S+24、N6≤2S²+4S+4。当前附件未含 Q129/Q134 原文对 S 的完整定义；CP02 须核其入口，或用独立明确 S* 的保守计数，不默认把 S=L 或 S=sum row L1 视为已签等式。回放中 S* 明确定义为全行 L1 和，只作数值检查。
- 六层每层计算 vals 的 1 加、1 减、6 整数比较、2 取负、4 个 F(int)。冷域检查至多 15 个二阶子式（30 乘、15 减、15 比较），外加类型/零行等检查。父有 n 顶点：2n 次 Fraction 乘、n 加、2(n−1) min/max 比较，另 2 减、1 ceil、1 floor、2 整数比较、1 k1+1。候选 L100-102 的加法数是 2+c1+c2（重复表达式不 hoist），两比较，c1 取负。
- `clip` 非空输入 n 个顶点，f 评估每点两乘两加；每边两次符号比较；每个符号跨越 3 减、1 除、2 乘、2 加。c 个跨越，普适 c≤n，在凸循环边界上 c≤2；退化端点重复由 dedup 去掉。q 原始输出顶点≤n+c，最多 q−1 次相邻 tuple 比较及 2 次环首尾 tuple 比较（最多移除一次首尾重复，移除后若仍重复即与原相邻去重矛盾）。每 tuple 至多 2 个 Fraction equality。索引 i−1 在 L51 出现两次。`vertex_caps.tsv` 给 4+2(i−1) 父、再各 +1 裁剪的条件包络；不以实测最多顶点代替理论界。凸边界的通常剪裁增加至多一顶点：若存在外点，跨越至多二，至少删一外点；无外点则不增。该推导待数学复核，最终表按条件候选登记。
- 每个访问的最终多边形 n≤16：2n 乘、n 减、1 ceil、2(n−1)+1 比较。命中额外至多 2n 次 list.index 比较与 1 次 m<M，插值 4 减、1 除、2 乘、2 加；投影 2 乘、1 加、1 mod。签述比较上界 31N6+33 精确复现其计数单位，但比较上界不是算术总价；`read_counted` 按索引位置+1 计数，不保证每次都真的触发 Fraction.__eq__（对象 identity 可跳过）。
- egcd 一次调用，E 次迭代，每轮 1 divmod、2 乘、2 减。结束 1 符号比较、最多 3 取负。E 的签号和 Bezout 宽度待 CP03。ceil/floor/Fraction 构造与约分暂态留 CP02/03 按 Φ_V2／Φ_split 各自计价，不把它们免费。
- `r7_read` L139-145：1 gcd、12 整数乘、6 加、最多 13 整数比较（原始 x 互素、uu 非零、可选 u 一致性）。单次完整闭验收为 18 乘、12 mod、6 减、14 比较；每速度 `a*v % D` 在源码出现两次，另一次乘 7。内层 L150 与 wrapper L32 两次都必须计入 C_R7。`certify` L57、`chain_zr` L118（dim1–3）、`dispatch7` L55 是外层独立验收，故成功 table 路径合计分别 5 次(dim1–3)或4次(dim4–5)闭验收；dispatch 另有 minsafe / eq（13 乘、12 mod、6 减、12 比较）。CP04 与 Q173 已计前缀对账，外层不能丢也不能重复收费。

以上均为成功域的局部原语数或安全上界，短路失败可少算，错误构造及动态容器、range/迭代控制、缓存/加载和 Python C 层原语实施成本独立登记，不声称已有显式运行时上界。

## 4. 本段局部回放

标准库程序使用 seed 17701，3 个定向矩阵族加 15 个确定性随机六行秩二矩阵族（随机坐标 -3..3）。遍历每族 [-5,5]^2 的本原 x，跳过 uu 含零者；含负号和重复行，属于 R7 局部域而非强称 CL7 正排序残余域。对每族执行冷 `family_prep` 后，另以**同一个冻结 clip 内核、但完整枚举所有标签且不跳恒等裁剪**的参考算法复算；18 族逐列表（标签、顶点、顺序）完全相同。该参考并非完整独立 v2 冻结件，只验证窗口与裁剪跳过。实际候选 1471、父窗口 1115、裁剪 1216，逐层数量与插桩一致；每个裁剪检查跨越次数及顶点增长。随后真实 witness 1252 次（热缓存），每次比对 read_counted 的返回与闭整数判据及比较上界；全通过。最大 N6=36、访问多边形=10、实际比较计数=66、最终顶点=6、裁剪输入顶点=7，均仅为实测。7 次拒绝（形状、零行、低秩、非本原、uu 零、u 不一致、冷缓存无效 x），均为冻结 R7DomainError。空表 read_prepared([], x) 返回 None 用例仅为本地语义测试，未证明自然 R7 None 可达。

全链 dispatch 回放 0；没有自然 dim4/5 见证，没有宣告不可达。Python 3.13 内联列表推导使原 L97/L124 的 raw trace line 事件重复，已改用 L98/L103/L125 的完成单位核数，未改冻结件；此为插桩口径差异，不是算法差异。

## 5. 首处分歧与下一段

交接卡 CP4 写 d4cl7 L33 的 ok；实际 L32 才是 assert ok，L33 是 return。冻结定位已纠正。旧 Q173 的 C_R7 是符号残余，本段没有数值总界对照分歧。源码头 L6 仍把 family count 写为 TEST，旧冻结路径表 v1.3 L75 记录 Q134 已签 W/I 数学内容及候选/裁剪次数限域，源代码绑定仍 TEST；不把旧 docstring 当作新撤签。原 Q123/Q129/Q134 未在本次包，直接签署定义待补或条件化，见 `first_differences.tsv`。

CP02 接续：按 h 和明确 S 入口、表顶点有理分子/分母与 clip 未约分暂态，给 C_prep(h) 与 S/N_i 的参数式；需区分冷缓存与热命中。在 h 可变时 S 可能指数增长，不能把族级关于 S 的二次界直接说成关于 h 的多项式；h 固定后才可代常数。Φ_V2 与 Φ_split 分开。CP03 再算 read，CP04 合成 P7。均须保留 Q173 其余 Δ7 条件项。

## 6. 复现

`sha256sum -c SHA256SUMS`，`python3 -I -S -B recalc.py > replay.log`，再次 `sha256sum -c SHA256SUMS`。生成 TSV 与 replay.log 连续两次重跑逐字节一致。`inputs/` 全部只读，原 Q177 ZIP 及其内部清单完整保留。所有新增证据 TEST/条件候选，TF OPEN。
