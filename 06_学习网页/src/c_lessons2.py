# -*- coding: utf-8 -*-
# L4 有机氟化学；L5 降解原理节选；LR2 研究方向 2
L4 = {"id": "L4", "title": "有机氟化学：TFA 为什么这么稳定", "module": "M1",
 "points": ["f-cf", "f-ind", "f-tfa-acid", "f-perfluoro", "f-pfas"],
 "steps": [
 {"title": "这节课解决什么问题", "min": 2, "points": [], "en": "", "role": 0, "body": r"""
<p>第 0 课只给了结论："C–F 强、没有 C–H、羧基是软肋"。这节课用第 1 课的工具把它们讲透。主线是一个问题：<b>同样是两个碳的羧酸，为什么乙酸能被微生物和 •OH 轻松分解，TFA 却几乎刀枪不入？</b></p>
<p class="lbl">学完你应该能：</p><ol><li>解释 C–F 键为什么强；</li><li>解释 CF<sub>3</sub> 为什么是强吸电子基；</li><li>比较乙酸和一/二/三氟乙酸的酸性并说出原因；</li><li>说明 •OH 为什么降解不了 TFA；</li><li>说出"TFA 是 PFAS 终产物"的含义。</li></ol>
<p class="small">主读材料：O'Hagan 2008, <i>Chem. Soc. Rev.</i> 37:308（C–F 键入门教学综述）。</p>"""},
 {"title": "C–F 键：极性本身就是一种额外的'胶水'", "min": 10, "points": ["f-cf"], "en": "C–F bond strength, electrostatic attraction", "role": 0, "body": r"""
<p>一般的直觉是"极性大的键容易断"，比如 C–Cl 键在很多反应里容易断开。C–F 恰恰相反：极性极大，却是有机化学中最强的单键。为什么？</p>
<p>O'Hagan 的解释是：C–F 键高度极化，碳端带明显的正电（δ+），氟端带明显的负电（δ−），<b>这一正一负之间的静电吸引，在共价键之外又加了一层结合力</b>。换句话说，C–F 键有相当的"离子键成分"，两种作用叠加，所以特别结实。</p>
<div class="def">C–F 键强 = 共价结合 + 显著的静电（离子性）吸引</div>
<p>还有两个细节让 C–F 更难对付：</p>
<ul><li><b>氟抓电子抓得太紧</b>：氟的孤对电子很难"借出去"，所以 C–F 中的氟既不容易被质子化，也不容易配位到金属上，难以被"活化"。</li>
<li><b>同一个碳上氟越多越牢</b>：CF<sub>3</sub> 中三根 C–F 互相加强，比单个 C–F 还要稳定。</li></ul>
<p class="plain">所以"硬掰" C–F 的路线代价很高：要么用极强的还原剂（如水合电子，电位约 −2.9 V），要么用高温。更聪明的做法是绕开它，先从别处打开分子。</p>"""},
 {"title": "诱导效应：CF₃ 是一台'电子抽水机'", "min": 8, "points": ["f-ind"], "en": "inductive effect, electron-withdrawing group", "role": 0, "body": r"""
<p>电负性大的原子不仅把自己这根键上的电子拉过去，还会通过 σ 键把相邻原子上的电子也"抽"过来一点，这叫<b>诱导效应</b>。距离越近、电负性越大、数量越多，效应越强。</p>
<p>CF<sub>3</sub> 集中了三个氟，是有机化学中最强的吸电子基团之一。在 TFA 里，它紧挨着羧基，会把羧基上的电子大量抽走：</p>
<div class="def">$\mathrm{F_3C}\!\leftarrow\!\mathrm{C(=O)}\!-\!\mathrm{O}\!-\!\mathrm{H}$　（箭头表示电子被拉向 CF<sub>3</sub>）</div>
<p>这一个效应带来了三个后果，后面都会用到：</p>
<ol><li><b>O–H 键上的氢更容易离开</b> → TFA 是强酸（下一步）。</li>
<li><b>羧酸根上的负电荷更"缺"</b> → 它作为配体给金属的电子更少，抓金属抓得更松（方向 2 的难点）。</li>
<li><b>羧酸根更难被氧化</b>：要从 CF<sub>3</sub>COO⁻ 身上夺走一个电子，比从 CH<sub>3</sub>COO⁻ 身上难得多，所以普通的电化学或光化学"脱羧"对 TFA 往往需要更苛刻的条件。</li></ol>"""},
 {"title": "TFA 为什么是强酸：一张表看懂", "min": 10, "points": ["f-tfa-acid"], "en": "pKa trend of fluoroacetic acids", "role": 1, "body": r"""
<p>把乙酸上的氢一个个换成氟，酸性会一步步增强：</p>
<table class="tbl"><tr><th>化合物</th><th>结构</th><th>pKa（约）</th></tr>
<tr><td>乙酸</td><td>CH<sub>3</sub>COOH</td><td>4.76</td></tr>
<tr><td>一氟乙酸</td><td>CH<sub>2</sub>FCOOH</td><td>2.6</td></tr>
<tr><td>二氟乙酸</td><td>CHF<sub>2</sub>COOH</td><td>1.3</td></tr>
<tr><td>三氟乙酸（TFA）</td><td>CF<sub>3</sub>COOH</td><td>0.2–0.5</td></tr></table>
<p>原因就是上一步的诱导效应：酸交出 H⁺ 后留下的羧酸根带一个负电荷。CF<sub>3</sub> 把这个负电荷往自己身上分摊，羧酸根就更稳定；<b>羧酸根越稳定，酸越愿意交出 H⁺，酸性越强</b>。每加一个氟，pKa 大约下降 1–2 个单位。</p>
<div class="ex"><b>回到第 1 课的公式：</b>pH = 7 时 TFA 的离子比例 $\alpha=1/(1+10^{0.5-7})\approx 0.9999997$。即使在 pH = 3 的酸性水里，也有约 99.7% 是 CF<sub>3</sub>COO⁻。</div>
<p><b>环境含义</b>：TFA 在任何自然水体中都以阴离子存在，所以不挥发、极易溶、普通活性炭吸附不住，只能随水流动。<b>研究含义</b>：做 TFA 降解实验时，体系里实际面对的几乎总是 CF<sub>3</sub>COO⁻ 而不是 CF<sub>3</sub>COOH，配位、吸附、氧化都要按阴离子来考虑。</p>"""},
 {"title": "为什么 •OH 能拆乙酸，却拆不了 TFA", "min": 10, "points": ["f-perfluoro"], "en": "hydrogen abstraction, perfluorinated carbon", "role": 1, "body": r"""
<p>•OH 进攻有机物主要靠两招：</p>
<ol><li><b>夺氢</b>：从 C–H 上拿走一个氢原子，生成水和一个碳自由基，碳自由基随后被氧气氧化分解。乙酸的甲基上有 3 个 C–H，•OH 一夺一个准。</li>
<li><b>加成</b>：加到双键或苯环上。乙酸、TFA 都没有。</li></ol>
<p>TFA 的 CF<sub>3</sub> 上没有任何氢，第一招失效；它也没有双键，第二招也失效。剩下的选择是从羧酸根上夺一个电子，可上一步说过，CF<sub>3</sub> 的吸电子效应让 CF<sub>3</sub>COO⁻ 很难被氧化，•OH 在水中做这件事非常慢。</p>
<div class="def">•OH 失效 = 无 C–H 可夺 + 无双键可加 + 羧酸根难以被氧化</div>
<p>再加上 C–F 键本身极强、氟原子把碳严严实实包起来，全氟碳链就成了"化学惰性"的代名词。</p>
<p class="plain">这也解释了为什么成功的方法都另辟蹊径：水合电子用"塞电子"（还原）代替"夺电子"（氧化）；电子束里的 O•⁻ 是亲核的，直接进攻缺电子的羰基碳；Cu–LMCT 先让羧酸根和铜配位，再用光把电子推给铜。三条路都绕开了 •OH 的死胡同。</p>"""},
 {"title": "PFAS 家族与'终产物'", "min": 6, "points": ["f-pfas"], "en": "PFCA chain length, terminal product", "role": 2, "body": r"""
<p>全氟羧酸（PFCA）按碳数排成一个家族：PFOA（C8）、PFHxA（C6）、PFBA（C4）、PFPrA（C3）、TFA（C2）。很多降解方法处理长链 PFAS 时，每一轮只"剪掉"一个 CF<sub>2</sub>，于是 C8 → C7 → … → C3 → <b>C2（TFA）</b>。到了 TFA，许多方法就停住了，所以 TFA 常被称为 PFAS 降解的"终产物"。</p>
<ul><li>DMSO/NaOH 低温矿化能让 PFOA 脱氟 90% 以上，但类似的碱处理会留下三氟乙酸盐。</li>
<li>超强光还原剂 KQGZ 在 40–60 °C 降解 PFOS、PFOA，产物里也有三氟乙酸盐。</li></ul>
<p>反过来，有些方法（如水合电子、Cu–LMCT）恰恰是链越短反应越快。Guo 2025 观察到，在 Cu–LMCT 体系中全氟羧酸的降解速率随链长缩短而增加，TFA 最快。<b>这一反常现象正是方向 2 吸引人的地方</b>：别人止步于 TFA 的地方，它反而最擅长。</p>
<p class="plain">实用结论：评价任何一种 PFAS 销毁技术时，都要追问"它会不会产生 TFA？产生的 TFA 能不能继续降解？"</p>"""},
 ],
 "storyline": [
  {"role": "问题", "text": "同为 C2 羧酸，乙酸易降解而 TFA 刀枪不入，为什么？", "steps": [1]},
  {"role": "做法", "text": "C–F 键 = 共价 + 静电吸引，是最强的单键，硬掰代价高。", "steps": [2]},
  {"role": "做法", "text": "CF₃ 的诱导效应抽走羧基电子：酸性增强、配位变弱、更难被氧化。", "steps": [3, 4]},
  {"role": "结果", "text": "无 C–H、无双键、羧酸根难氧化，使 •OH 失效；TFA 成为 PFAS 降解的终产物。", "steps": [5, 6]},
  {"role": "新问题", "text": "既然常规氧化失效，怎样从羧基打开 TFA？进入 LMCT 与脱羧。", "steps": [6]},
 ]}

L5 = {"id": "L5", "title": "降解原理节选：LMCT、脱羧与脱氟指标", "module": "M3",
 "points": ["d-lmct", "d-decarb", "d-dheh", "d-hf", "d-metric"],
 "steps": [
 {"title": "这节课解决什么问题", "min": 2, "points": [], "en": "", "role": 0, "body": r"""
<p>上一课的结论是：•OH 打不开 TFA，必须另找进攻点。这节课讲方向 2 用到的那条路：<b>用光让铜从 TFA 的羧酸根上"借走"一个电子 → 羧基以 CO<sub>2</sub> 形式脱掉 → CF<sub>3</sub>• 一步步吐出三个氟</b>。最后讲怎样用数据证明氟真的被"吐"出来了。</p>
<p class="lbl">学完你应该能：</p><ol><li>画出 LMCT 的电子去向；</li><li>写出脱羧反应；</li><li>按步骤写出 CF<sub>3</sub>• 怎样释放三个 F⁻；</li><li>说明 CHF<sub>3</sub> 为什么是要专门检测的副产物；</li><li>根据数据算脱氟率和氟质量平衡。</li></ol>
<p class="small">本课是"降解化学原理"模块中与方向 2 直接相关的部分；活性物种家族、动力学进阶、能效指标和电化学在<a href="#lesson-L7-0">第 7 课</a>。</p>"""},
 {"title": "LMCT：光把电子从配体推给金属", "min": 12, "points": ["d-lmct"], "en": "ligand-to-metal charge transfer (LMCT)", "role": 1, "body": r"""
<p>回忆第 3 课：配合物里电子可以从配体的轨道跳到金属的空轨道。如果这种跳跃由光驱动，就叫<b>配体到金属的电荷转移</b>（LMCT）。效果是：</p>
<div class="def">$$[\mathrm{Cu^{II}}\!-\!\mathrm{O_2CCF_3}]^{+}\ \xrightarrow{\ h\nu\ }\ \mathrm{Cu^{I}}\ +\ \mathrm{CF_3COO^{\bullet}}$$
金属被还原（Cu²⁺ → Cu⁺），配体被氧化成自由基（CF<sub>3</sub>COO⁻ → CF<sub>3</sub>COO•）。</div>
<p class="plain">左边是"铜抓着一个三氟乙酸根"的配合物；hν 表示吸收一个光子；右边铜得到一个电子变成 +1 价，三氟乙酸根失去一个电子变成自由基。</p>
<p><b>为什么这一招能绕开难点</b>：上一课说过，直接氧化 CF<sub>3</sub>COO⁻ 很难。LMCT 的妙处在于，电子转移发生在<b>已经配位在一起</b>的两个部件之间，距离极近，而且由光子提供能量，不需要一个"超级氧化剂"在溶液里碰运气。</p>
<p>LMCT 不是铜独有的。Fe(III)、Ce(IV)、Co(III) 等很多高价金属都能通过 LMCT 让配体变成自由基，其中金属–羧酸根键的光解会引发脱羧。2026 年的一篇观点文章专门讨论了用 LMCT 降解全氟羧酸的思路。</p>
<p><b>必要条件</b>：①羧酸根必须真的配位到金属上（配位不上，什么都不会发生）；②配合物要能吸收所用波长的光；③被还原的金属要能重新被氧化回去，否则金属只用一次就"报废"了（方向 2 专题会讲氧气的作用）。</p>"""},
 {"title": "脱羧：CF₃COO• 一放手就是 CO₂", "min": 8, "points": ["d-decarb"], "en": "decarboxylation, Kolbe-type", "role": 2, "body": r"""
<p>CF<sub>3</sub>COO• 是一个极不稳定的自由基，几乎在生成的瞬间就断开 CF<sub>3</sub> 与羧基之间的 C–C 键，放出一分子 CO<sub>2</sub>：</p>
<div class="def">$$\mathrm{CF_3COO^{\bullet}}\ \longrightarrow\ \mathrm{CF_3^{\bullet}}\ +\ \mathrm{CO_2}$$</div>
<p class="plain">这类"羧基自由基失去 CO₂"的反应叫 Kolbe 型脱羧。驱动力很大：CO₂ 是极稳定的分子，而且是气体，一旦生成就离开。</p>
<p>回顾第 1 课的键能表：C–C 键（约 347 kJ/mol）远弱于 C–F（约 485–536 kJ/mol）。<b>脱羧断的是最弱的那根键</b>，这就是"羧基是软肋"的完整含义。</p>
<p>脱羧之后，问题变成了如何处理 CF<sub>3</sub>•。它仍然有三个 C–F 键，但已经是一个活泼的自由基，接下来的命运有好有坏，下面两步分开讲。</p>"""},
 {"title": "好的命运：DHEH 循环吐出三个氟", "min": 12, "points": ["d-dheh"], "en": "decarboxylation–hydroxylation–elimination–hydrolysis", "role": 2, "body": r"""
<p>在有水、有氧的体系里，CF<sub>3</sub>• 会走一条"一步步卸下氟"的路。文献中称之为 <b>DHEH 循环</b>（脱羧–羟基化–消除–水解），Bentel 2019 用它解释了水合电子体系中 TFA 能 100% 脱氟的现象。</p>
<div class="def">$$\begin{aligned}
&\mathrm{CF_3^{\bullet}} \xrightarrow{\ \text{羟基化（如结合 •OH 或经 O}_2\text{ 转化）}\ } \mathrm{CF_3OH} &&\quad\text{①}\\
&\mathrm{CF_3OH} \longrightarrow \mathrm{COF_2} + \mathrm{HF} &&\quad\text{② 消除，放出第 1 个 F}\\
&\mathrm{COF_2} + \mathrm{H_2O} \longrightarrow \mathrm{CO_2} + 2\,\mathrm{HF} &&\quad\text{③ 水解，放出第 2、3 个 F}
\end{aligned}$$</div>
<p class="plain">① CF₃• 接上一个羟基，变成三氟甲醇 CF₃OH；② 三氟甲醇极不稳定，自发甩掉一个 HF，变成碳酰氟 COF₂；③ COF₂ 遇水迅速水解，变成 CO₂ 和两个 HF。HF 在水中以 F⁻ 存在。</p>
<p>三步走完，一个 TFA 分子的三个氟全部变成 F⁻，碳变成 CO<sub>2</sub>，这就是<b>完全矿化</b>。对长链 PFCA，同样的循环每转一圈剪掉一个 CF<sub>2</sub>，链越剪越短，直到 TFA，再按上面的方式收尾。</p>
<p>Guo 2025 的 DFT 计算还发现，链缩短中的一步消除反应在标准条件下能垒高达 42.12 kcal/mol，但有两个水分子参与时降到 7.85 kcal/mol。<b>也就是说，水在关键步骤里是"帮手"。</b>这一点对方向 2 很重要：问题不在于"水会阻止脱氟"，而在于"水会阻止前面的配位"。</p>"""},
 {"title": "坏的命运：H/F 交换与含氟气体", "min": 8, "points": ["d-hf"], "en": "H/F exchange, fluoroform CHF₃, CF₄", "role": 3, "body": r"""
<p>CF<sub>3</sub>• 如果没有及时走上 DHEH 的路，而是从周围分子身上夺到一个氢原子，就会变成<b>氟仿 CHF<sub>3</sub></b>：</p>
<div class="def">$$\mathrm{CF_3^{\bullet}} + \mathrm{R{-}H} \longrightarrow \mathrm{CHF_3} + \mathrm{R^{\bullet}}$$</div>
<p class="plain">R–H 可以是有机溶剂（比如乙腈 CH₃CN 上的氢）、添加剂或其他有机物。</p>
<p>CHF<sub>3</sub> 是气体，会从溶液里跑掉。这带来两个问题：</p>
<ul><li><b>环境问题</b>：CHF<sub>3</sub> 的 100 年全球变暖潜势约为 CO<sub>2</sub> 的 14800 倍。把水里的 TFA 变成大气里的 CHF<sub>3</sub>，等于把问题从水转移到空气。</li>
<li><b>数据假象</b>：TFA 从溶液里"消失"了，去除率看起来很高，但氟并没有变成 F⁻。如果只测母体浓度，会误以为降解很成功。</li></ul>
<p>实际例子：UV/KI 降解 TFA 时检测到少量气相 CHF<sub>3</sub> 和 CF<sub>4</sub>；水热法不加碱时，TFA 主要变成 CHF<sub>3</sub> 和 CO<sub>2</sub> 逸出。</p>
<p>对方向 2 的提醒：Guo 2025 的反应在乙腈里进行，乙腈本身有 C–H，理论上是潜在的"氢供体"。把体系搬进水里时，是否产生 CHF<sub>3</sub> 必须用顶空 GC-MS 专门检测。</p>"""},
 {"title": "用数据说话：去除率、脱氟率与氟平衡", "min": 12, "points": ["d-metric"], "en": "removal, defluorination ratio, fluorine mass balance", "role": 3, "body": r"""
<p>三个指标，可信度从低到高：</p>
<div class="def">$$\begin{aligned}
\text{去除率} &= \frac{[\mathrm{TFA}]_0-[\mathrm{TFA}]_t}{[\mathrm{TFA}]_0}\\[4pt]
\text{脱氟率} &= \frac{[\mathrm{F^-}]_t}{3\,[\mathrm{TFA}]_0}\\[4pt]
\text{氟平衡} &= \frac{[\mathrm{F^-}]_t+3[\mathrm{TFA}]_t+\textstyle\sum(\text{中间体中的 F})+(\text{气相 F})}{3\,[\mathrm{TFA}]_0}
\end{aligned}$$</div>
<p class="plain">浓度都用 mol/L（或 mmol/L）；分母里的 3 是因为每个 TFA 分子含 3 个氟。脱氟率回答"氟有多少真正变成了无机 F⁻"；氟平衡回答"所有的氟都找到了吗"，接近 100% 才说明没有遗漏。</p>
<div class="ex"><b>例：</b>初始 TFA 0.050 mmol/L，理论最多释放 F⁻ 0.150 mmol/L，即 $0.150\times19.0=2.85$ mg/L。<br>反应后测得：TFA 剩 0.005 mmol/L，F⁻ 2.40 mg/L（= 0.126 mmol/L）。<br>去除率 $=(0.050-0.005)/0.050=90\%$<br>脱氟率 $=0.126/0.150=84\%$<br>只算 F⁻ 和残余 TFA 的氟平衡 $=(0.126+3\times0.005)/0.150=94\%$<br>缺口约 6%：可能是中间体（DFA、MFA）或气相 CHF<sub>3</sub>，需要 ¹⁹F NMR 和顶空 GC-MS 去找。</div>
<p><b>判断一篇论文是否可信</b>，就看它报了哪个指标：只报去除率的要警惕；报了脱氟率的较可信；报了氟平衡并测了气相产物的最可信。Guo 2025 做了氟质量平衡，显示 PFOA 降解的主要产物是 HF，短链 PFCA 中间体在 60 min 达到峰值（51%）后下降。</p>"""},
 ],
 "storyline": [
  {"role": "问题", "text": "•OH 打不开 TFA，需要一个绕开 C–F 和'无 C–H'的进攻方式。", "steps": [1]},
  {"role": "思路", "text": "LMCT：让羧酸根配位到金属上，用光把一个电子推给金属，羧酸根变成自由基。", "steps": [2]},
  {"role": "做法", "text": "CF₃COO• 脱羧放出 CO₂，断开最弱的 C–C，生成 CF₃•。", "steps": [3]},
  {"role": "结果", "text": "CF₃• 经 DHEH 循环（羟基化→消除→水解）释放三个 F⁻，完全矿化；水在消除步骤中是帮手。", "steps": [4]},
  {"role": "新问题", "text": "CF₃• 若夺氢则生成 CHF₃ 气体，造成'去除率高但没脱氟'的假象 → 必须用脱氟率和氟平衡说话。", "steps": [5, 6]},
 ]}

LR2 = {"id": "LR2", "title": "研究方向 2：把 Cu–LMCT 光脱氟搬进水里", "module": "R2",
 "points": ["m-culmct", "r-guo", "r-cycle", "r-whymecn", "r-prec", "r-strat", "r-eval", "r-exp1", "r-risk"],
 "steps": [
 {"title": "这个方向要回答什么问题", "min": 4, "points": [], "en": "", "role": 0, "body": r"""
<p>Guo 2025（<i>Nature Communications</i>）报道了一个惊人的结果：铜盐 + 碱 + 365 nm LED，<b>TFA 在 60 min 内降解和脱氟都超过 99%</b>，120 min 完全去除。这在 TFA 降解领域几乎是最快、最彻底的结果之一。但它有一个致命限制：<b>几乎只在乙腈中有效</b>。原文的溶剂对照显示，把乙腈换成水，PFOA 的脱氟率从 100% 跌到 5%（300 min）。</p>
<p>研究方向 2 要回答的核心问题是：</p>
<div class="def">能否让 Cu–LMCT 在水中（或以水为主的体系中）同样高效地矿化 TFA？如果不能直接做到，最接近的可行路线是什么？</div>
<p class="lbl">学完这个专题你应该能：</p><ol><li>复述 Guo 2025 的体系、结果和局限；</li><li>画出铜的光催化循环；</li><li>列出水相失活的原因并对应到可验证的实验；</li><li>说出水相 LMCT 的已有先例；</li><li>为四条"搬进水里"的路线写出假设和风险；</li><li>设计前四组实验和评价表。</li></ol>
<p class="small">先确认会这些（来自其他课）：配位与配体交换（第 3 课）、光子能量（第 3 课）、TFA 的酸性（第 4 课）、LMCT 与脱羧（第 5 课）、脱氟率与氟平衡（第 5 课）。</p>"""},
 {"title": "Guo 2025 到底做了什么", "min": 12, "points": ["m-culmct", "r-guo"], "en": "Cu(OTf)₂, NaOH, MeCN, 365 nm LED", "role": 0, "body": r"""
<p>先把这篇论文的"配方"逐项拆开，每一项都问一句：<b>去掉它会怎样？</b></p>
<table class="tbl"><tr><th>组分 / 条件</th><th>用量 / 设置</th><th>作用</th><th>去掉或替换的结果</th></tr>
<tr><td>全氟羧酸（以 PFOA 为模型）</td><td>0.1 mmol（1 当量），溶于 10 mL 乙腈即约 10 mmol/L</td><td>底物</td><td>降到 0.001、0.0001 mmol（约 0.1、0.01 mmol/L）仍 100% 降解和脱氟</td></tr>
<tr><td>Cu(OTf)<sub>2</sub>（三氟甲磺酸铜）</td><td>0.2 mmol（2 当量）</td><td>LMCT 的金属中心</td><td>Cu 不足 1 当量时反应迟缓；超过 1:1 后再加（如 4 当量）提升不明显</td></tr>
<tr><td>NaOH</td><td>1 当量</td><td>把羧酸变成羧酸根，才能配位到铜上</td><td>不加碱：降解 64%、脱氟 19%；可用 KOH 或氨水代替</td></tr>
<tr><td>溶剂乙腈（MeCN）</td><td>—</td><td>稳定铜配合物、减缓无效的配体交换</td><td><b>换成水：降解 36%、脱氟仅 5%</b>；二氯甲烷 7%/1%；甲醇 18%/3%</td></tr>
<tr><td>365 nm LED</td><td>距离 5 cm，约 21 °C</td><td>激发铜–羧酸根配合物</td><td>500 nm 光几乎不反应</td></tr>
<tr><td>空气（O<sub>2</sub>）</td><td>敞口带透气孔</td><td>把 Cu⁺ 氧化回 Cu²⁺</td><td>N<sub>2</sub> 气氛下降解 5%、脱氟 1%</td></tr>
<tr><td>放大</td><td>1、2、5 mmol PFOA</td><td>—</td><td>降解 76%、96%、89%，脱氟 39%、63%、52%：放大后效率下降</td></tr></table>
<p class="small">表中数值均来自原文图 2a（下方"证据与文献"中可看原图），反应时间均为 300 min。</p>
<p><b>关键结果</b>：</p>
<ul><li>PFOA 在 300 min 内降解和脱氟均为 100%，¹⁹F NMR 和 HPLC-MS/MS 都看不到残留含氟物。</li>
<li>C2–C9 全氟羧酸中，<b>链越短越快</b>：TFA 60 min 降解和脱氟都 >99%，PFNA（C9）最慢。</li>
<li>溶解度低的铜源（CuSO<sub>4</sub>、CuO、Cu(OH)<sub>2</sub>、CuF<sub>2</sub>）和阴离子不易解离的 CuCl<sub>2</sub> 效果差，因为它们形不成能感光的铜–全氟羧酸根配合物。</li>
<li>他们还做了"<b>吸附–洗脱–降解</b>"演示：50 L 模拟污染水先通过碳质吸附柱，再用含氨水的乙腈把 PFCA 洗脱下来（回收率 >98%），洗脱液加铜盐光照 540 min，降解和脱氟都 >99%。</li></ul>
<p><b>作者自己承认的局限</b>：使用含氟的铜盐（Cu(OTf)<sub>2</sub>、Cu(BF<sub>4</sub>)<sub>2</sub>）且是均相体系。他们提出的未来方向正是"<b>开发非均相铜体系，保留高活性，同时去掉含氟组分</b>"。这与方向 2 完全吻合。</p>"""},
 {"title": "铜循环：为什么离不开氧气", "min": 10, "points": ["r-cycle"], "en": "Cu(II)/Cu(I) photoredox cycle, O₂ reoxidation", "role": 0, "body": r"""
<p>把第 2 课的氧化还原和第 5 课的 LMCT 合起来，就得到完整的循环：</p>
<div class="def">$$\begin{aligned}
&\text{① 配位：}\ \mathrm{Cu^{2+}} + \mathrm{CF_3COO^-} \rightleftharpoons [\mathrm{Cu^{II}(O_2CCF_3)}]^{+}\\
&\text{② 光激发 LMCT：}\ [\mathrm{Cu^{II}(O_2CCF_3)}]^{+} \xrightarrow{h\nu} \mathrm{Cu^{+}} + \mathrm{CF_3COO^{\bullet}}\\
&\text{③ 脱羧：}\ \mathrm{CF_3COO^{\bullet}} \rightarrow \mathrm{CF_3^{\bullet}} + \mathrm{CO_2}\ \ \rightarrow\ \text{DHEH，释放 3 F}^-\\
&\text{④ 再氧化：}\ \mathrm{Cu^{+}} + \mathrm{O_2} \rightarrow \mathrm{Cu^{2+}} + \mathrm{O_2^{\bullet-}}
\end{aligned}$$</div>
<p class="plain">第④步让铜回到 +2 价，可以去抓下一个 TFA。没有氧气，铜停在 +1 价，循环就断了。这解释了 N₂ 气氛下几乎不反应的结果。</p>
<p>论文用电子自旋共振（ESR）检测到了超氧自由基 O<sub>2</sub>•⁻ 的信号，直接证明了氧气参与。他们还检测到 •OH，但淬灭实验表明 •OH 只起次要的辅助作用，不是脱氟的主力，这与第 4 课"•OH 对 TFA 无效"一致。</p>
<p>论文还做了一个漂亮的验证：N<sub>2</sub> 下先加 1 当量 Cu²⁺，脱氟不到 1%；再加 1 当量也没用。加入 2,2′-联喹啉后出现紫色的 [Cu(biq)<sub>2</sub>]⁺（546 nm），证明 Cu⁺ 在体系里堆积、回不去了；加过氧化物只有中等改善，转入有氧条件后效率才大幅提升。</p>
<p><b>一个值得注意的数字</b>：按论文提出的机理，1 当量 PFOA 完全脱氟需要 7–14 当量的 Cu²⁺ 参与电子转移（每剪掉一个 CF<sub>2</sub> 至少需要一次 LMCT）。体系里只放了 2 当量铜，所以每个铜至少要循环 3–7 次，这就是氧气不可少的定量原因。对 TFA 来说，一次脱羧之后就进入 DHEH，所需的电子转移次数少得多，这可能是 TFA 反应最快的原因之一（推测，有待验证）。在水相或固载体系中，<b>铜的周转效率</b>会是一个核心指标。</p>
<div class="trap"><b>常见误解</b>：以为"光把 C–F 键打断了"。不对。365 nm 光子约 328 kJ/mol，远低于 C–F 键能。光只负责第②步的电子转移，C–F 的断裂发生在第③步之后的自由基化学中。</div>"""},
 {"title": "为什么只在乙腈中有效：拆成可检验的假设", "min": 15, "points": ["r-whymecn"], "en": "solvent effect, ligand exchange, Cu(OH)₂ precipitation", "role": 1, "body": r"""
<p>这是整个方向的核心难题。不要满足于"溶剂不对"这种笼统说法，要拆成一个个<b>能用实验检验的假设</b>。下面前两条有论文直接支持，后三条是根据配位化学和水化学推出的合理假设，需要你的实验来证实或否定。</p>
<p>先看一个容易被忽略的事实：原文图 2a 第 6 行显示，<b>用纯水作溶剂时 PFOA 并非完全不反应，而是降解了 36%、脱氟只有 5%</b>。也就是说，水里大概只发生了少量的初始脱羧和链缩短，没能完成后面的脱氟。所以问题要问得更精确："水为什么让反应只走了一小段？"</p>
<p><b>假设 H1：水抢走了铜的配位位置</b>（论文支持）。论文指出，乙腈与铜的配位能较低，能减缓"无效的配体交换"；腈类配位可能还起到稳定铜配合物的作用。回想第 3 课：水是 55 mol/L 的强配体，TFA 羧酸根是弱配体，在水里铜–TFA 配合物的比例会非常低。<br><span class="small">检验：在乙腈中逐步加水，用紫外–可见光谱跟踪约 265 nm 的铜–羧酸根吸收带，看它是否随含水量增加而消失，并与降解速率对比。</span></p>
<p><b>假设 H2：碱性条件下铜沉淀成 Cu(OH)<sub>2</sub></b>（论文部分支持）。论文发现 Cu(OH)<sub>2</sub>、CuO 作为铜源基本无效。在水中，Cu²⁺ 遇碱会生成 Cu(OH)<sub>2</sub> 沉淀。按溶度积估算（$K_{sp}\approx2.2\times10^{-20}$），1 mmol/L 的 Cu²⁺ 在 pH 约 5.7 以上就开始沉淀。而体系又需要碱把 TFA 变成羧酸根。不过 TFA 的 pKa 只有约 0.5，在 pH 3–5 时就已基本是阴离子，<b>水相体系也许根本不需要加碱</b>，这是一个可以利用的差异。<br><span class="small">检验：在不加碱、pH 3–5 的水中测试，并记录溶液是否浑浊。</span></p>
<p><b>假设 H3：水中的铜–水配合物 LMCT 产生的是 •OH，而 •OH 对 TFA 无效</b>（推测）。水分子本身也可以作为配体发生 LMCT，产生 •OH（论文也提到了这一来源）。在水里，"光子被铜–水配合物吸收、产生无用的 •OH"可能成为主要的能量浪费途径。<br><span class="small">检验：加入 •OH 淬灭剂（如叔丁醇），看 TFA 降解是否不受影响而 •OH 信号被抑制。</span></p>
<p><b>假设 H4：Cu⁺ 在水中歧化或被稳定性差</b>（推测）。水溶液中 Cu⁺ 不稳定，容易歧化为 Cu 和 Cu²⁺，可能导致铜以单质形式流失、破坏循环。<br><span class="small">检验：反应后观察是否有铜单质沉积，测溶液中铜的价态分布。</span></p>
<p><b>假设 H5：环境浓度下根本配位不上</b>（推测）。实际水中 TFA 只有 µg/L 级（1 µg/L 约 $8.8\times10^{-9}$ mol/L），即使配位平衡有利，配合物的绝对浓度也极低，光子大多被浪费。<br><span class="small">检验：做 TFA 浓度梯度实验（mmol/L → µmol/L），观察速率和表观量子产率如何变化。</span></p>
<p class="plain">把 H1–H5 逐一验证清楚，本身就是一篇有价值的机理论文的骨架；每否定或证实一条，"怎么搬进水里"的答案就清晰一分。</p>"""},
 {"title": "水相 LMCT 并非没有先例", "min": 10, "points": ["r-prec"], "en": "Fe(III) photochemistry, metal-exchanged zeolites", "role": 1, "body": r"""
<p>在决定"能不能做"之前，先看看别人在水里做到了什么。</p>
<p><b>先例 1：铁(III) 的水相光化学</b>。Hori 等 2007 年报道，在水中利用 Fe(II)/(III) 氧化还原反应，可以光化学分解短链全氟羧酸。Fe³⁺ 同样能与全氟羧酸根配位并发生 LMCT 脱羧，O<sub>2</sub> 帮助 Fe²⁺ 回到 Fe³⁺。另有研究发现，Fe³⁺ 体系在 pH 2 时效果最好，研究者将其归因于该 pH 下紫外吸收强以及羟基自由基的参与。<br><span class="small">启发：①选一个在酸性水中能稳定溶解、且与羧酸根结合较强的金属，LMCT 在水里是可以发生的；②pH 是关键变量。缺点：Fe³⁺ 体系通常需要 UV-C 或 pH 很低，而且对 TFA 的效率远不如 Guo 2025 在乙腈中的结果。</span></p>
<p><b>先例 2：金属离子交换沸石（非均相）</b>。有研究把不同过渡金属离子交换进 BEA 型沸石，发现 <b>Fe 交换的 BEA 沸石</b>对 PFOA 有显著的光降解活性：在水相 PFOA 浓度仅 0.7 µg/L 时，吸附系数 $K_d$ 高达 $6.0\times10^{5}$ L/kg，UV-A 照射下 PFOA 半衰期约 1.8 h。<br><span class="small">启发：这几乎就是方向 2 的"非均相模板"。沸石孔道把 PFAS 从稀水中富集到金属位点附近，同时局部排开大量水，绕开了 H1 和 H5 两大难题。下一个自然的问题是：<b>换成 Cu 交换沸石，对 TFA 效果如何？</b>（TFA 比 PFOA 更亲水，吸附可能更难，这是需要正视的差异。）</span></p>
<p><b>先例 3：铜在其他 PFAS 体系中的表现</b>。分子铜催化剂可以电催化降解 PFOA（在非水电解液中），2026 年又有分子铜(I) 在非水电解液中电催化活化 TFA 的工作；CuInS<sub>2</sub>/BiOCl 复合光催化剂已能在水中、紫外照射下让一种 PFAS 表面活性剂（OBS）脱氟约 76%。这些说明含铜材料与 PFAS 的组合正在快速发展，但"<b>水相 + TFA + 高效 Cu–LMCT</b>"这个组合仍是空白。</p>
<p class="small">以上先例中只有 Guo 2025 读了全文；Hori 2007 和沸石研究目前只读到摘要，开题前需要精读原文核实条件。</p>"""},
 {"title": "四条把它搬进水里的路线", "min": 15, "points": ["r-strat"], "en": "ligand engineering, immobilization, confinement, tandem process", "role": 2, "body": r"""
<p>针对上一步的假设，可以设计四条路线。每条都写成"<b>假设 → 做法 → 关键实验 → 风险</b>"。</p>
<p><b>路线 A：配体工程（均相，偏化学）</b><br>
假设：给铜配上合适的辅助配体，既能在水中稳住铜（不沉淀、Cu⁺ 不歧化），又留出一个位置给 TFA 羧酸根，就能重现乙腈的效果。<br>
做法：借鉴乙腈中"腈基配位"的思路，筛选含氮配体（腈类、吡啶类、联吡啶/菲咯啉类）；先在乙腈/水混合溶剂中摸清"能容忍多少水"。<br>
风险：配体本身可能被光照或自由基破坏，也可能占满铜的位置；配体是有机物，带 C–H，可能成为生成 CHF<sub>3</sub> 的氢源。</p>
<p><b>路线 B：固载与限域（非均相，最适合材料背景）</b><br>
假设：把铜固定在多孔材料的孔道里（如 Cu 交换沸石、含铜 MOF、碳氮化物上的铜单原子），孔道疏水的局部环境能排开水、富集 TFA，让铜–羧酸根配合物在水中形成。<br>
做法：以 Fe-BEA 先例为模板，制备不同硅铝比（硅铝比越高越疏水）的 Cu 交换沸石，系统比较吸附与光降解。<br>
风险：TFA 亲水性强，在疏水孔道中的吸附可能很弱；铜溶出；固体材料吸光效率低于均相。<b>这条路线最能发挥材料学背景的优势</b>（合成、表征、构效关系）。</p>
<p><b>路线 C：疏水微环境（介于 A、B 之间）</b><br>
假设：用胶束、聚合物或表面活性剂在水中造出"小乙腈区"，让铜和 TFA 在其中相遇。<br>
风险：TFA 不像长链 PFAS 那样喜欢钻进疏水区；体系复杂，难以回收。优先级较低。</p>
<p><b>路线 D：吸附–洗脱–降解串联（工程化，最稳妥）</b><br>
假设：既然水里难做，就不在水里做。用吸附材料把 TFA 从大体积水中富集，洗脱到小体积有机相中，再用 Cu–LMCT 降解。Guo 2025 已经对 PFCA 演示了这条路。<br>
可做的创新：①专门针对 TFA 的高选择性吸附材料（TFA 比 PFOA 难吸附得多）；②换成更绿色、可回收的洗脱溶剂；③去掉含氟铜盐、回收铜；④"吸附剂本身含铜"，吸附与光降解在同一材料上完成，把 D 和 B 合二为一。<br>
风险：多一个分离步骤，整体成本和溶剂消耗需要核算。</p>
<p class="plain">建议的组合：<b>以路线 B 为主线、路线 D 为保底</b>。B 的科学问题更新颖，D 保证即使 B 不成功也有可发表的工程成果。最终方案请与导师结合组里的设备和经费商定。</p>"""},
 {"title": "怎样评价你的体系：一张评价表", "min": 10, "points": ["r-eval"], "en": "evaluation metrics, controls", "role": 2, "body": r"""
<p>方向 2 的每一个结论都要经得起审稿人追问。动手前先定好"考卷"：</p>
<table class="tbl"><tr><th>维度</th><th>指标</th><th>测法</th><th>为什么必须测</th></tr>
<tr><td>是否降解</td><td>TFA 去除率、k、t½</td><td>LC-MS/MS 或 ¹⁹F NMR</td><td>基础数据</td></tr>
<tr><td>是否真的脱氟</td><td>脱氟率</td><td>离子色谱或氟离子选择电极测 F⁻</td><td>排除"只转化、不矿化"</td></tr>
<tr><td>氟去哪了</td><td>氟质量平衡</td><td>F⁻ + 残余 TFA + ¹⁹F NMR 中间体 + 顶空 GC-MS 测 CHF<sub>3</sub>/CF<sub>4</sub></td><td>排除"变成温室气体跑了"</td></tr>
<tr><td>机理</td><td>淬灭实验、ESR、紫外–可见光谱</td><td>叔丁醇（•OH）、N<sub>2</sub>/O<sub>2</sub> 气氛、无光、无铜对照</td><td>证明是 LMCT 而不是别的路径</td></tr>
<tr><td>效率</td><td>表观量子产率、单位能耗</td><td>测光子通量（化学光量计）</td><td>与其他方法公平比较</td></tr>
<tr><td>催化剂</td><td>铜溶出、循环 3–5 次的活性保持</td><td>ICP-MS / ICP-OES 测溶液铜</td><td>非均相材料的生命线；饮用水铜指导值 2 mg/L（WHO）</td></tr>
<tr><td>真实性</td><td>低浓度（µmol/L 级）、实际水体加标、共存阴离子（Cl⁻、SO<sub>4</sub>²⁻、HCO<sub>3</sub>⁻）</td><td>同上</td><td>回答"能否走出实验室"</td></tr></table>
<p><b>必备对照组</b>：无光；无铜；N<sub>2</sub> 气氛；加 •OH 淬灭剂；只有材料载体（不含铜）。没有这些对照，"是 Cu–LMCT 在起作用"这个结论站不住。</p>
<div class="trap"><b>常见坑</b>：①氟离子选择电极在高铜浓度或强碱下读数会偏，必要时用离子色谱复核；②三氟甲磺酸根（OTf⁻）本身含氟，¹⁹F NMR 和氟平衡计算中要扣除它的贡献（Guo 2025 专门测了 OTf⁻ 来确认 F⁻ 全部来自 PFOA）；③玻璃会被 HF 腐蚀并吸附氟离子，测氟样品建议用聚丙烯（PP）容器保存，并做空白校正。</div>"""},
 {"title": "第一组实验怎么设计", "min": 15, "points": ["r-exp1"], "en": "experimental design, positive control, water-tolerance curve", "role": 3, "body": r"""
<p>前四组实验的逻辑是：<b>先证明自己能复现，再定位水在哪一步"卡住"，然后才试新材料</b>。</p>
<p><b>实验 1：复现 Guo 2025（阳性对照）</b><br>
目的：确认你的光源、分析方法和操作能得到文献结果。<br>
条件：TFA 0.5 mmol/L（乙腈中），Cu(OTf)<sub>2</sub> 1–2 当量，NaOH 1 当量，365 nm LED，空气，室温。0、15、30、60、120 min 取样测 F⁻ 和 TFA。<br>
对照：无光、无铜、N<sub>2</sub>。<br>
判据：60 min 脱氟率接近 >99% 的文献值，误差在 10% 以内；N<sub>2</sub> 下几乎不反应。<b>复现不出来，后面的实验都没有意义。</b></p>
<p><b>实验 2：含水量梯度（水容忍曲线）</b><br>
目的：找出水在多少含量时"杀死"反应，并检验假设 H1。<br>
条件：乙腈/水 = 100:0、95:5、90:10、80:20、50:50、0:100，其他同实验 1。每个条件同时测紫外–可见光谱。<br>
判据：画出"脱氟速率常数 k 对含水量"的曲线，与 265 nm 吸收带强度对比。如果两者同步下降，H1 得到支持。</p>
<p><b>实验 3：纯水中的 pH 与碱的作用</b><br>
目的：检验假设 H2，确定水相中是否需要加碱。<br>
条件：纯水，Cu(NO<sub>3</sub>)<sub>2</sub> 或 Cu(OTf)<sub>2</sub>，pH 分别为 3、4、5、6（不加 NaOH 或少量调节），365 nm。<br>
判据：记录是否出现沉淀；哪怕只有很小的脱氟率，也说明水相 LMCT 有一丝可能，值得优化。</p>
<p><b>实验 4：第一个非均相候选（路线 B 的起点）</b><br>
目的：初步检验"固载 + 限域"能否在水中工作。<br>
条件：制备 Cu 交换沸石（如 Cu-BEA，2–3 种硅铝比）。先做吸附实验（TFA 在水中的 $K_d$），再光照，测 F⁻、TFA 和溶液中的铜。<br>
判据：与"同量 Cu²⁺ 盐均相溶液"和"不含铜的沸石"两个对照相比，脱氟率明显更高；铜溶出低。</p>
<div class="ex"><b>记录模板（每次实验都填）：</b>日期 | 体系组成与浓度 | 溶剂与含水量 | pH | 气氛 | 光源、波长、距离、功率 | 温度 | 取样时间点 | TFA 浓度 | F⁻ 浓度 | 脱氟率 | 氟平衡 | 铜溶出 | 现象（颜色、沉淀） | 结论与下一步</div>
<p class="small">安全提醒：反应会产生 HF/F⁻，操作前完成 HF 安全培训，备好葡萄糖酸钙凝胶；365 nm 紫外光需佩戴防护眼镜。</p>"""},
 {"title": "风险、退路与下一步", "min": 8, "points": ["r-risk"], "en": "risk assessment, fallback", "role": 4, "body": r"""
<p>一个好的研究计划要提前想好"如果不成功怎么办"。</p>
<table class="tbl"><tr><th>风险</th><th>可能的表现</th><th>退路</th></tr>
<tr><td>水相完全不反应</td><td>实验 2 中少量水就让 k 降到接近 0</td><td>转向路线 D（吸附–洗脱–降解），把创新放在 TFA 选择性吸附材料和绿色洗脱溶剂上；同时把"水为什么杀死反应"的机理研究写成文章</td></tr>
<tr><td>TFA 吸附不上</td><td>沸石对 TFA 的 $K_d$ 很低</td><td>换成带阴离子交换位点的材料（季铵化载体、层状双氢氧化物等）作为铜的载体</td></tr>
<tr><td>铜溶出</td><td>反应后溶液铜超标、循环活性下降</td><td>提高铜与载体的结合（单原子锚定、包覆）；或把方向定位为处理浓缩液，下游用离子交换回收铜</td></tr>
<tr><td>产生 CHF<sub>3</sub></td><td>顶空检出氟仿，氟平衡缺口大</td><td>减少体系中的氢源（避免含 C–H 的配体或溶剂），增加氧气供应，促进 DHEH 而不是夺氢</td></tr>
<tr><td>光子效率低</td><td>表观量子产率很低，能耗高</td><td>优化光反应器（薄液层、流动反应器）；或研究可见光响应的配合物</td></tr></table>
<p><b>接下来怎么做</b>：</p>
<ol><li>精读 Guo 2025 全文和补充材料（文件夹里已有全文 XML），重点看补充图 7（溶剂筛选）、图 8（DFT 配位能）、图 23（吸附–降解串联）。</li>
<li>精读两篇水相先例：Hori 2007（铁介导的短链 PFCA 光分解）和金属交换沸石光降解 PFOA 的论文。</li>
<li>向组里确认能用的设备：365 nm LED 光反应器、离子色谱或氟离子选择电极、¹⁹F NMR、GC-MS、ICP、紫外–可见分光光度计，以及能否合成或购买 Cu 交换沸石。</li>
<li>把本专题整理成一页纸研究计划（问题、假设 H1–H5、路线 B + D、实验 1–4、评价表、风险），带去和导师讨论。</li></ol>"""},
 ],
 "storyline": [
  {"role": "问题", "text": "Cu–LMCT 在乙腈中 60 min 即可让 TFA 脱氟 >99%，却只在乙腈中有效，无法直接处理水。", "steps": [1, 2]},
  {"role": "做法", "text": "铜循环：配位 → 光激发 LMCT → 脱羧/DHEH → O₂ 再氧化 Cu⁺；氧气不可少，铜周转效率有待提高。", "steps": [3]},
  {"role": "思路", "text": "把'水为什么不行'拆成 H1–H5 五个可检验假设：水抢配位、Cu(OH)₂ 沉淀、•OH 浪费光子、Cu⁺ 不稳、低浓度配位不上。", "steps": [4]},
  {"role": "做法", "text": "借鉴 Fe(III) 水相光化学和 Fe 交换沸石'吸附 + 光降解'先例，提出四条路线，以固载限域（B）为主、吸附–洗脱–降解（D）为保底。", "steps": [5, 6]},
  {"role": "结果", "text": "用脱氟率、氟平衡、CHF₃、铜溶出、量子产率等评价表和四组递进实验来检验路线。", "steps": [7, 8]},
  {"role": "新问题", "text": "各条路线的风险与退路明确后，下一步是精读先例、确认设备、写出一页纸计划与导师讨论。", "steps": [9]},
 ]}
