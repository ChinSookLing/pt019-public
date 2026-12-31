# PT019 M2 細格全掃 R04 · G3 工程・總量（S007–S013）

GPT-C · 2026-12-12 · v2 原清單 SHA256 99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9。

僅建議，不改色、不改台賬，不簽 PROOF。R01–R03 保持原樣。接續包及 4 個內包的 SUMS 全過。從 Library 取回 Q166 原輸入、CP06 終包、Q173 輸入及 T3 終包；本件各包、嵌套原件的 manifest 核驗見 result/manifest_verification.tsv。原 Q090、Q100、Q183 獨立原件／實跑收據本輪未取得，不能冒充原件核驗。Q194-GPT-C.md §1、§3–6 由 Library 文本直接讀取，非原 Q183。其原 ZIP 無授權 raw-byte 路徑，故本件只按該報告所列公式與數字獨立復算，不宣稱與未取到的精確 TSV 逐位元一致。所有新測例和取捨明列，非歷史重放。

## 逐格結論

| 格 | 原色 | 建議 | 核對與剩餘義務 |
|---|---|---|---|
| S007 poly45 遞迴 · Q090 反例 | COUNTEREXAMPLE | X（封存核收待補） | v2 原清單保留 Q090 歷史反例；Q122-A03 §1.4 引 Q090-A00 §1 撤線性位成本說法；Q109 v2 的 egcd L6–9 已改 while，AST 無自遞迴。新建一般遞迴 Euclid（不是舊 poly45 原碼）在 recursionlimit=1000、F1101/F1100 及 F2001/F2000 觸發 RecursionError，凍結 v2 返回 gcd=1。建議保留歷史反例，不重啟已替代的舊實現；但 Q090 原反例源碼、輸入、stderr／SHA 尚缺，不能聲稱封存原件已獨立驗畢，X 待 Hesper 補核。 |
| S008 poly45 v2 壓測 · Q100 TEST | TEST·終點 | T | Q109 包 SHA a67b381d…、五成員與 Q166 原件逐位元相等；poly45.py a9ce1a4c…；Q122-A03 記 56 長 Fibonacci plane-middle、35 短 plane-low，91 次 polygons 觀測及 egcd 最多 9,996 步，閉證書總 1,585/1,585。新 56 個定向局部 rule 測試均過：14 個 Fibonacci 指標 × 4 組符號，固定 p=(1,0,1,1,2), q=(0,1,1,2,1)，輸入係數最大 6,942 bits，精確 Bézout、迭代上界、0<A<D 與每座標閉驗收全部通過。固定 plane basis、直接呼叫 rule（polys 預算一次），非 selector/CL6/CL7 完整鏈，亦非 Q100 原測例。Q100 原包待補，維持局部工程 TEST，不升位成本或全域 PROOF。 |
| S009 路徑表 v1.3 · 26 行阻塞 | TEST·終點 | T | 原 Q158 path table（ceaa31e2…）§7 逐行解析，不引用合計代替復算。41 唯一行，26 阻塞=21 TEST+2 OPEN+3 GAP；15 非阻塞=9 PROOF+3 TEST+3 OPEN。合計 9/24/5/3。固定於 chain6_v7、cl7chain_v4+dispatch7 的歷史快照，不是現行未閉格數。維持統計 TEST；後續 Q161、Q171 等不能反向修改歷史表。 |
| S010 A49 位成本 · Q171 TEST 基線 | TEST·待升 | T | Q171-A00 §1 直接到件，接受 Q166 CP06 TEST/條件基線；本輪原 CP06 re-run 29/29 根 TSV 字節一致，CP05 13/13 原表一致。1429194 finite mask bits、2077/2077 primitive sums、2289 成本行、35 秩二 W6 綁定、54 新合成；14 W6 定向成功+2 CL6 construct-only。後兩個不是 F5 或全鏈回放。HNF 上游、CL6 F5 前置、混合平面與運行時仍具名，不擴簽全域。 |
| S011 P7 互斥包絡 · Q183 採用 | OPEN·在做 | K | 下游 Q194-GPT-C §1/§5 明載 Q183 §§1/2/5 為 TEST/條件候選，互斥式 coeffmax_d(B_d+coeffmax(L_d,C_R7_full,d))。本輪精確重建 Q173 5 族 Q_d=B_d+L_d，原總表 5/5 與全域 max 精確相等；再按 Q194 §3–4 的冷預處理、讀出、共享閉驗收公式精確復算五族，常數十進位位數及前七位 5/5 吻合，P7 全域 c0 位數/前七位吻合、c1..c4 ceiling 4/4 精確吻合。未獲 Q183-A00 原裁定、原五族完整係數/原始機械回執，不能確認該格原採用義務已完，故 K；補原件可評估條件 TEST（不是等待整條 P7 總簽）。保留 R7 端點共享計價只一次、其餘 G6/runtime/入口等條件與殘差。 |
| S012 long plane-low · 自然覆蓋 GAP | OPEN/GAP | K | Q122-A03 §1：自然 670 去重樣本 plane-low=0、plane-middle=0；35 短定向 plane-low，70 長樣本 n=1100/2000 全轉 rank1。Q161 §4 後來有 L146 真實 CL6 鏈層 6 例，原日誌 6/6 閉證書獨立整數復算 PASS；它們均為 rank1，不是長 plane-low；本輪局部 rule 壓測亦不等於 selector 自然可達。缺合法長輸入自然鏈的 plane-low 見證／不可達證明，或 A00 明確改口徑；保留包絡前提。 |
| S013 全鏈無掃描總簽 | OPEN/GAP | K | Q160 §5.3 未含 BC-A49 非平面、秩二端點、入口盒；Q171 §1 接受條件 A49 但明載 P6/P7 總界 OPEN；Q173 T3 終文仍列 reduced_relations 輪數、R7、G6、入口/全鏈成功域、運行時等；Q194 §6 僅條件互斥 R7 更新，不全閉。須取得現行版本精確入口/完整返回與合法性證明、所有分派的全域次數和寬度、未計項及互斥合成，再由 A00 總簽。舊版缺項已由後續子件處理的部分不宣稱仍一律缺，亦不從這些子件推斷已全閉。 |

## 實際新增復算

1. path_partition.tsv、path_counts.tsv：逐行 41/41 的歷史阻塞分類。
2. q109_member_verification.tsv：5/5 Q109 原成員；poly45_v2_new_stress.tsv、recursive_model.tsv：獨立局部試驗，原 Q090/Q100 未回放；p/q 由 GPT-C 選定，不沿用原作者樣本。
3. cp06_replay.tsv、cp06_replay.stdout：CP06 與其嵌套 CP05 原程序在 scratch 重跑；29+13 表相同。原件不寫入。
4. q161_archived_closed.tsv：Q161 原日誌 6 例逐座標 6*min>=D；僅證書復算而非重跑整鏈。
5. p7_q194_recalc.tsv、p7_q194_global.tsv：精確 Fraction/整數值。Q173 原五族加總與原逐係數 max 精確比較；Q194 報告只公布 c0 及 C_R7_full 的截斷表示，所以比較七個有效數字和十進位長度，沒有假稱原完整係數一致。Q194 §3–5 的 h/k/qgeom/qaccept 與公式以程式列明；nd=5 for dim1–3，nd=4 for dim4/5，該明示解讀與報告全部公布數值一致。不是 Q183 歷史原系數重跑，也不重新證明公式與前提。
6. Q109 歷史 rc 和 Q122/Q161/Q160 path 原文的 SHA、原包位置見 source_pins.tsv。

## S011 數值復算摘要（非全鏈總價）

| dim | C_R7_full 前七位與位數 |
|---|---|
| 1 | 1708607; 827 digits |
| 2 | 3270134; 688 digits |
| 3 | 3483001; 656 digits |
| 4 | 7980306; 25 digits |
| 5 | 7980306; 25 digits |

全域 P7_acc_new 的 c0 為 827 位，前七位 1708607；c1..c4 的 ceiling 分別為 7966733117423468940、71635255342635235、491894525747762、1048281902100。只對照 Q194 公布數值。

## 定向補件（不另開格）

Hesper 如能直接補：① Q090 原反例及 A00 封存裁定，舊 poly45 凍結碼、輸入和失敗日誌；② Q100 原壓測回執、版本 pin、SUMS；③ Q183-A00 原裁定及採用的精確五族互斥係數、回執。以上均非本輪已取得文件。K 格不要求為收藏線重跑主線；若原件補到只核原格，不增格。特別是 S007 的 X 仍為待核建議，並非封存原件核驗完成。

## 交件與重跑

原始外部輸入五 ZIP 的完整 SHA 見 INPUT_SHA256SUMS。將 Q166-GPTC-PACK、Q166-GPT-C-CP06、Q173-PACK、Q173-GPT-C-T3-FINAL 四包放同目錄；原 RESUME 路徑單列。

```
sha256sum -c SHA256SUMS
python3 -I -S -B verify.py --resume /path/PT019-M2-SWEEP-RESUME.zip --sources /path/archives --out /tmp/r04-verify
```

重跑僅生成 result 中機械表和 CP06 stdout/stderr；sweep_decisions.tsv 是人工審查建議，不冒充程序裁定。所需 Python 3.13（本次實跑 3.13.5）；無第三方包，關網。Q194 文本引用的公式已明寫在程式內；其原始 raw-byte ZIP 未取得。

R04 建議 P0 T3 K3 X1(待封存核收) M0。累計審查建議 13/88，P0 T8 K4 X1(待封存核收) M0，剩 75 格待掃。此前 6 格附註由 Hesper 核對，本輪不重算。這是 GPT-C 審查進度，非 A00 裁定完成度。

STOP · 未啟動 R05（S014–S022） · TF OPEN · WEB OFF · 不上牆、不改台賬。
