# PT-019 編號序列稽核經驗（給 PT-005／PT-006／PT-008 照做）
Hesper · 2026-12-09（+08）· pt019-archive commit 592ebfe → 32da92f

## 發現了什麼
掃 Q001–Q109，問題四類：
1. 題卡只在本機沒入庫：Q023、Q024、Q098（以為發了就算存了）。
2. 回答只在對方聊天室沒入庫：Q024 小吉首輪（ZIP＋回覆），要回到原對話下載。
3. 編號失誤：計劃發 Q072，實際當 Q071 追問發出，Opus 回成 Q071-A02-v2。違反「新問題＝新號」。
4. 預留未發：Q086 寫進卡裡但從沒發出，表上看像漏號。
另有 Q005／Q016／Q022／Q098 沒有同號回答，但實際已由別的檔承載（RUL-001、Q037-A02、Q017-A01-v2、SRC 檔），沒寫明就像缺件。

## 怎麼做（四步，約 15 分鐘）
1. 從頭到尾列出每一個號（不是只列有檔的），問題與回答兩欄都要。
2. 每個號只能是三種之一：有題卡＋有回答（檔名寫明 A##）；有題卡、回答由別號承載（寫明是哪個檔）；沒有檔但有原因（預留未發、編號失誤、併入 RUL）。
3. 缺件先查本機工作區，再查該席自己的聊天室／文件庫（第 12 條教訓），下載原件入庫並記 sha256；取不到就標 GAP，不補寫、不代寫。
4. 不改舊檔名；錯號只在登記表寫對應關係。表放 00-setup/<項目>-Q-REGISTER.md，之後每發一個新號就加一行。

## 規則（往後照做）
- 編號只增不複用；追問也開新號；-v2 只用於同席重交同一題。
- 「發出」不等於「入庫」：題卡發出當下就入庫；回答到件當下就入庫，附 sha。
- 卡內提到的未來編號（「再按原編號立卡」）要嘛發出，要嘛在登記表寫「預留未發」。
- 一個號沒有同號回答時，登記表必須寫明它的去向。

## 掃描腳本（改 PREFIX、RANGE 即可）
```
import os,re,glob,collections
root='.'; PREFIX='PT019'; RANGE=range(1,110)
q=collections.defaultdict(set); a=collections.defaultdict(set)
for p in glob.glob(root+'/**/*',recursive=True):
    for m in re.finditer(PREFIX+r'-Q(\d{3})(?:-(A\d\d)(-v\d+)?)?',os.path.basename(p)):
        n=int(m.group(1)); q[n].add(os.path.relpath(p,root))
        if m.group(2): a[n].add(m.group(2)+(m.group(3) or ''))
for n in RANGE:
    print(f"Q{n:03d}", 'Q' if q[n] else '-', ' '.join(sorted(a[n])) or '無回答')
```
沒有題卡或沒有回答的號，逐一按第 2 步歸類。

終端公式（TF）OPEN · 關網（WEB OFF）· 不上牆、不改台賬
