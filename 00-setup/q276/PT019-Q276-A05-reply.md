# PT-019 Q276 · Seat A05 — DeepSeek reply (verbatim)

- Site: chat.deepseek.com (signed in as [redacted], account shown as "Chin Sook Ling")
- Chat title (auto-generated): 复核PT019卡
- Chat URL: https://chat.deepseek.com/a/chat/s/aca967fb-b859-4e18-bb75-0854df5735ce
- New chat: yes. Message sent once; Regenerate never clicked.
- Settings: DeepThink ON, Search OFF (confirmed on the new-chat composer before sending)
- Attachment: /workspace/work/q276/PT019-Q276-A05-card.txt — uploaded, shows "PT019-Q276-A05-card.txt  TXT 2.75KB"
- Message sent (exact): 请按附件 PT019-Q276 复核卡作答（完整读完附件），用你自己的推理，不联网。
- Reply: complete. Reasoning collapsed to "Thought for 132 seconds"; answer body read verbatim from the rendered page (accessibility-tree read, not clipboard).

## Full reply (verbatim, as rendered)

1 OK（闭式）——令𝑋=𝑒(𝑦)、𝜔=−𝑖𝐵𝑒𝑖𝜋𝑦、𝜉=𝐿sin⁡(𝜋𝑦)/𝐵，有𝐿(1−𝑋)=2𝜔𝜉,𝐵𝑋=−𝜔2。设𝐷𝑗=𝜔𝑗𝐸𝑗，则𝐸0=2,𝐸1=2𝜉，递推𝐸𝑗=2𝜉𝐸𝑗−1−𝐸𝑗−2，故𝐸𝑗=2𝑇𝑗(𝜉)，从而∣𝐷𝑝∣2=4𝐵𝑝𝑇𝑝(𝜉)2=𝑐𝑇𝑝(𝜉)2（需𝑝∈𝑍≥0，卡中应默认）。

2 OK（符号）——全𝐷𝑖≠0时，因∣𝐷𝑖∣2=𝑐𝑇𝑝(𝜉𝑖)2，有𝐻=Π𝑖∣𝐷𝑖∣2(1−∑𝑖𝑇𝑝(𝜉𝑖)−2)。若有零因子，取一个零指标𝑖，则𝐻=−𝑐Πℓ≠𝑖∣𝐷ℓ∣2≤0；多零时两边同为0，故也成立。

3 OK（必要条件）——若某∣𝜉𝑖∣≤1，则∣𝑇𝑝(𝜉𝑖)∣≤1，该项倒数≥1，故𝐻≤0；有𝐷𝑖=0时也𝐻≤0。因此𝐻>0推出所有∣𝜉𝑖∣>1，即所有∥𝑢𝑖𝑥∥>𝜃。推论𝛿≤𝜃⇒𝐻≤0处处成立。小限定：𝜃需𝐵≤𝐿；若𝐵>𝐿，则𝐻>0根本不可能，结论更强。

4 OK（可见方向）——取到点𝑥∗使所有∥𝑢𝑖𝑥∗∥≥𝛿，令𝜉∗=𝐿sin⁡(𝜋𝛿)/𝐵>1。则∣𝑇𝑝(𝜉𝑖)∣≥𝑇𝑝(𝜉∗)，当𝑇𝑝(𝜉∗)2>𝑛时𝐻(𝑥∗)>0；题给𝑝>ln⁡(2𝑛)/ln⁡(𝜉∗+𝜉∗2−1)正是充分条件。随后用𝑇=∑𝑗<𝑚𝑒(𝑗(𝑥−𝑥∗))，取𝑚大于𝐻的度数即可使∫∣𝑇∣2𝐻=𝑚𝐻(𝑥∗)−∑∣𝑘∣<𝑚∣𝑘∣𝐻𝑘𝑒(𝑘𝑥∗)>0。

5 OK（等号障碍）——由sin⁡(𝜋/𝑁)≤𝐵/𝐿（或𝐵/𝐿≥1）得𝜃≥1/𝑁或直接𝐻≤0。若紧输入𝛿=1/𝑁，则𝛿≤𝜃，由第3项对任意𝑇有∫∣𝑇∣2𝐻≤0。所举三例的“紧”在小问题(a)中核对为真。

6 OK（盲带）——𝐿=𝑁,𝐵=10时𝜃𝑁=(1/𝜋)arcsin⁡(10/𝑁)。𝑁=4时𝜃4≈0.2902，例𝑉=(2,3,5)在𝑥=6/7得(2/7,3/7,2/7)，且分段检查可知最大值正是2/7（不是仅下界），故1/4<2/7<𝜃4：严格有解但不可见。

7 OK（结论）——“𝐻某处正”与“存在三角多项式𝑇使∫∣𝑇∣2𝐻>0”等价：反向显然，正向用集中在正点的 Fejér/Dirichlet 型正核；与𝛿>𝜃的等价需𝑝充分大（第4项）。构造𝑇确实要先定位𝑥∗，故它是验证证书而非找时间算法。表述上应把“（𝑝充分大）”绑定在第二个等价号上。小问题 Q(a) PROOF草稿 / TEST：两例均紧。𝑁=5,𝑉=(1,3,4,7)：取𝑥=1/5，距离为(1/5,2/5,1/5,2/5)，故𝛿≥1/5。在[0,1/2]上若min⁡>1/5，速度1迫使𝑥>1/5；𝑑3>1/5与𝑑4>1/5的交集只剩约(0.4,0.45)，而在该段𝑑7=∥7𝑥∥≤1/5，矛盾。故𝛿=1/5。𝑁=6,𝑉=(1,3,4,5,9)：取𝑥=1/6，距离为(1/6,1/2,1/3,1/6,1/2)，故𝛿≥1/6。在[0,1/2]上若min⁡>1/6，𝑑1>1/6迫使𝑥>1/6；𝑑3,𝑑4,𝑑5>1/6的交集只剩约(13/30,11/24)，而在该段𝑑9=∥9𝑥∥≤1/6，矛盾。故𝛿=1/6。

(b) IDEA（非证明）：紧输入未必都与(1,…,𝑁−1)仅靠“整体乘非零整数＋置换”相关；两例更像“提升替换”：(1,2,3,4)→(1,3,4,7)是把同余类2提升为2+5，而𝑁=6例是把模6类3提升为3+6=9并删去2。猜测核心内紧输入由某个模𝑁多重集的有序差覆盖加整数提升生成；单纯“差覆盖所有非零模𝑁”不够——反例𝑁=5,𝑉=(1,1,2,3)的模5差覆盖所有非零，但𝑥≈0.23给出min⁡>1/5，并不紧。建议标 TEST，用𝑁=7,8枚举“提升替换”树检验。

给 Opus 的小问题：第5项放宽条件中若𝐵/𝐿>1，𝜃=(1/𝜋)arcsin⁡(𝐵/𝐿)无定义；是否统一改写为“此时𝐻≤0恒成立”，以免把“𝜃≥1/𝑁”写成唯一表述？终端公式：TF OPEN · WEB OFF · 不上墙、不改台账。

Transcription notes: the answer body above is character-for-character as rendered on the page. Math is rendered by the site as MathML, so in this plain-text copy superscripts appear inline (∣𝐷𝑝∣2 = |D_p|², 𝜔2 = ω², 𝑥∗ = x*, 𝜉∗2−1 = ξ*²−1). "小问题 Q(a)" continues the rendered block that begins "7 OK（结论）", and "终端公式：…" continues the final rendered block. The DeepThink reasoning trace ("Thought for 132 seconds") is collapsed on the page and is not part of the answer body.
