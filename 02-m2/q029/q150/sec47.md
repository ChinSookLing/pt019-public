### 4.7 · 中心分母绑定与 C45 `pairs.int_kernel` 可达性（Q150，TEST）

全部为 Hesper 自测 TEST，不记 PROOF。运行：Q137 七条 CL6 命令（chain6_v7）＋ CL7 cl7chain_v4 chain 45×8、46×8、edge 3/20；受测链 stdout 与 Q137／Q126／Q132 基线 **10/10 逐字节同**（`q150/logs/rc.txt`）。插桩只在 `cl7load.CL7` 类方法外包一层并读调用帧局部量，返回原对象；冻结件只读。

**中心分母（Q149-A00 §2 指定核查）**

| 链 | 现行中心构造 | 中心调用 | D₀ 对 Q138 界 | D₀｜lrc_time D（CL7：D·g） | 首中相同 | 观测最大 D₀/V |
|---|---|---|---|---|---|---|
| CL6 | `umn_r`／`certify2`／`zr_stress` → `f5_time` → `CL.f5_centre` → F5-INT `F5int`（不是 lrc_time） | 14,228（自然 chain6／6b／6s 218） | **≤2V 违例 3,315**（其中 chain6／6b／6s 33） | 4,006 | 3,968 | **5**（如 v=(1,2,5)→D₀=25） |
| CL7 | `umn_r7` → `w6`、`threefcl7.certify` → `cl7bind.w6_time` → A49-T01 `selector.select`（不是 lrc_time） | 3,312（chain 45／46 共 139） | **≤10V 违例 38**（全在几何支 41 次中；finite 3,271 次全 ≤10V，最大 6V） | 340 | 337 | **40,940**（rank2；D₀=66,855,536，V=1,633） |

- **结论：Q149 的 lrc_time 首中前提不适用于现行 F5-INT／A49-T01 中心路径**（两者都不按 (D, c) 升序取首个闭时刻；首中相同仅 CL6 28％、CL7 10％，且只出现在 CL6 的 F3／m0／m2 支与 CL7 的 finite 支）。**Q138 的 D₀≤2V／≤10V 不转移**；6.5–6.7、7.7–7.10 的中心 D₀ 记「待替代分母界」。
- **CL6 替代界候选（TEST，读 `f5int.py` 推出，待审）：D₀ ≤ 5V。** 依据：F3 单值 1/(2a)；S3 分母整除 u₁+u₂；无 5 的倍数 1/5→5g；一个 5 的倍数 θ=1/n 或 κ/n，n=5^(1+v₅(u))≤5u，t=(θ+α)/5 → 5n·g≤5V；两个 → 整除 u₁+u₂；三个（m3）→ F3 递归 ≤ 5·(V′/5)，再 ×5·g ≤ 5V。实测 14,228 次全 ≤5V、等号可达；定向（1..36 内全部 1–4 元集 66,711 个＋随机 20,000 个至 2⁴⁰）0 违例。
- **CL7 替代界须为二次型（TEST）：** A49-T01 几何支返回 `time_at` = F(⟨residual,U⟩, ‖U‖²) mod 1（selector L63–68），分母整除 den(residual)·‖S2‖²；实测几何支 D ≤ 8·‖S2‖²（m=D/gcd(D,‖S2‖²) ≤ 8），finite 支由冻结表给出（实测 ≤654）。替代界需要：(i) residual 分母的显式上界（centre_grid 分母 ≤24、HALF、2/5、babai γ），(ii) 由此 D₀ ≤ g·m_c·‖S2‖² ≤ 5·m_c·g·max(V/g,5)²，(iii) finite 表的最大分母（冻结常数）。
- W：两链返回 t∈(0,1)（CL6 14,228/14,228、CL7 3,312/3,312），Q144 §4 的 \|t\|≤1 条件在观测中成立（TEST）。

**C45 `pairs.int_kernel`（Q148-A00 §(b)）**：静态（`q150/static150.py`，钉住 SHA）——唯一直接调用者 `sub.sub_lattice` L82，其唯一调用者 `sub.check`，再无调用者；`t7.read` 闭包 39 个 C45 定义不含它；CL6／CL7 运行期可达的加载器方法只有 `a49_select`（＋CL6 `f5_centre`），`CL7.c45_read`／`cl7bind.c45_fallback` 无调用者，运行期可达 C45 定义 0。动态（sys.monitoring PY_START）——10 条运行中 C45 代码对象只在加载期启动（每次 54 次、18 个代码对象，含 `pairs.<module>` 1 次），运行期 0；`pairs.int_kernel` 加载期 0、运行期 0。**pairs 模块被加载（模块体执行、定义 int_kernel），int_kernel 从未执行。**
