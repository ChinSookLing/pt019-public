# PT019 Q009 λ≤2 全量復跑 — K11 結果包 (TEST)

Job k11-pt019-q009-l2full · k11-gate main ed81729 · PIN 4c39ef69… · 狀態 TEST（Hesper 計算；非 PROOF，PROOF 只由 A00 宣告）

## 時間／範圍
- 起跑 2026-12-07 23:21:28 +08；完成 2026-12-08 12:09:52 +08（約 12 h 48 m；預算截止 12-09 11:21，未超時）
- 分片 492/492，rc=0 全部 492；單片耗時 646–1851 s，平均 1393 s（times.tsv）；鍵 983235/983235
- 取回 checkpoint run 47990957454（2026-12-08 13:01 +08）；INCIDENT=false，STOPPED=false，重啟／恢復記錄：無（K11 uptime 連續自 11-09；磁碟 152G/914G 用 18%）

## 計數 (summary.txt)
L2FULL keys=983235 complete=True kinds={'LR2-SQ': 983235} zero_margin=0 reachable_TEST=71377 members_tried_hist={'6': 983235} T(min/median/max)=5/32/158
- 唯一鍵：預期 983235 / 實收 983235；缺失、重複、失敗：0（l2full.tsv 983236 行含表頭）
- 分流：LR2-SQ 983235；邊界／EMPTY／未分類：0
- 零余量：0
- reachable_TEST=71377（按 TEST 範圍標注）

## Hash
- l2full.tsv sha256 605a97746974b98fc5d1f11e4bad4e4c99539734d77e5b109ade3a20bbe8a20a
- l2full.tsv.gz sha256 d1e5766c25f9824cb1f4bbf1ad103f1e3320c91b48b94c8a6a1d765206a68718
- summary.txt sha256 2c4d5410883f1877985a2955a5dcc5ecf33e7e487e216f30d5a90aa0f90c2d54
- Opus SHA256SUMS c5e4eb8b…; c2.out.gz 16681b1a…; c2.out d82261e7…; l2full.py 2e8f1b22ad659d1e3ff9db01f879d56d58c66c03058411c5c983e50e4ef7db61; KIT.SHA256SUMS OK c223384a…
- 重放 (replay.txt)：REPLAY rows=100 diff=0 MATCH（Python 3.14.4）

## 覆蓋界線
本結果只報 λ≤2 全量域（983235 鍵）在 l2full.py 規則下全部由 LR2-SQ 分流、零余量；不含 λ≥3；機械複核（非作者）未做。

終端公式（TF）OPEN · 關網（WEB OFF）· 不上墻、不改台賬
