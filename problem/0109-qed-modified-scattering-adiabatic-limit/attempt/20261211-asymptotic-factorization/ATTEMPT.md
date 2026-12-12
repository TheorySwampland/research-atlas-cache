# QED Adiabatic Limit #109

* **目标**为判定 [Atlas 现行统一域命题](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/109-qed-modified-scattering-adiabatic-limit.md#conjecture) 的 (0)–(3) 全阶合取。
* **路线**为统一域显式核、因果归纳、固定总四动量的光子估计、远区按位置分群、共同伸缩与类时高斯比较。
* **状态**为全题肯定性候选证明已成稿，含本端分项和全链审读。端名 `atlas-109`，Lacia 于 2026-12-11 晚（洛杉矶）启动。
* **一句话结论**为在通常分次 Wick 约定下，本文给出一个先于全部外部数据选定的方案及覆盖四项的证明，内部复核没有定位到尚未证明的主链环节，仍待外部独立核验。

[阅读稿 PDF](output/pdf/proof.pdf) · [主定理](proof.md#main-assertion) · [极限论证](limit.md) · [复核记录](review.md) · [版本与查重](source.md)

## 原题与约定

以官方主分支合并提交 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` 为准。两级目录上方的 cache 题面是十月旧版。comparator 的 `source/entry.md` 与官方版只差链接。11 月 15 日的中间稿修正了两处相位，16 日的合并稿还要求全体光子和鬼场变量共享一个只依赖质量动量的重合零邻域，补全角向半范数，把实现性列入结论。旧符号反例和旧域反例均不适用于现题。

A.5 使用题面所引普通自由场 Wick 展开固定的 Koszul 符号。[方案构造](scheme.md#convention-and-source) 给出独立逐槽左导数的抽取指数和分离点校验。如果把所引文献的偶参数简写读成可丢掉所有抽取符号，会与自由场乘积冲突。正文没有利用这一误读否证题目。

## 证明主线

固定质量 \(m>0\)。[统一域估计](domain.md) 以动量及逆间距的有限次多项式控制 Coulomb 相位的全部质量导数，用 (D3) 的 Taylor 消失吸收。这给出 (0)、Krein 伴随和 BCH 合成律，以及任意固定截断下 (1) 所需的绝对积分。

* [中性缩放](neutral.md)、[带电单线](line.md) 和[共同方案](scheme.md) 按顶点数联合归纳。只要较低阶的估计就能做本阶延拓。先固定中性低次项，再施加 Ward、幺正性与反射，最后以一个实质量常数满足 (L7)。在两端完整壳上核中，Ward 消去局部流项，置换和宇称消去一次项。得到 (L3) 的同一固定阶指数 \(\alpha_n=2^{-n}\)，可带任意预先指定的有限阶参数导数。
* [固定总量光子切割](photon-norm.md) 与[中性块分解](photon.md) 处理多层窄窗。度规与 Ward 消去之后才形成非负包络。它适用于联合测试和旁观者复合，外加指定一条软腿的正幂增益。含长程有质量线的分支保留原切割、位置测试和相位。
* [位置估计](position.md) 从外向内消去带电轨道。在其余实际长程切割中，固定组内坐标、伸缩各组中心并反向伸缩光子动量。所有长质量相位同号，数值分布所需测试阶数不随分部次数增加。由此得到未修饰系数在 (P1) 波包上任意小幂损失的 (P7)。远外区的两端口消去还需要先对开关变分槽的所有位置求和。
* [类时比较](timelike.md) 在一侧波包上把远区作用化为直线高斯。逐端点时间的联合 Fourier 衰减允许去掉转移窗，截距反演在原点取值。接收侧先定有限半范数，生成侧再取小损失并保留严格的支撑余量。相对乘积 (T4)–(T6) 消去两个物理修饰子的开关变分。
* [最终论证](limit.md) 还处理扇区共轭的变分。(V4)–(V6) 把它化为软电流插入并与两端抵消。对 \(h(0)=0\)、\(g_R(x)=g(x/R)\)、\(h_R(x)=h(x/R)\)，全式满足

    \[
    |(\Psi\mid[e^n]\delta_{h_R}M_\eta(g_R)\Psi')|
          \le C R^{-\gamma},\qquad \gamma>0 .
    \]

取对数半径导数、在开关间作线性插值，分别得到 (1) 的存在与独立性。相对 profile 括号误差在 (P1) 权重下有 \(R^{-1}\) 乘对数幂的增益。BRST 端点先相消，导数开关也给 \(R^{-1}\)。两者均能吸收 (P7) 的任意小幂损失，分别给出 (2) 与 (3)。

## 范围与复核

[审读台账](review.md) 列出初稿 `2e21a08`、补强稿 `80413b9`、本端全链检查和协调端交叉审读的范围，另保留单电荷二阶相位检验。工作区参考条目分为 `qed-input.md`、`qed-estimate.md` 和 `qed-limit.md`，各有前提。这里没有声称获得正式发表、独立专家确认或 Lean 核验。结论限于修订后的逐阶散射形式，不涉及原文相互作用场部分、级数可和性、强算子极限或渐近完备性。

需要继续施压时，优先按以下三处核对实际积分，而非只看形式幂计数。

1. [光子联合测试](photon.md#joint-tests-and-positivity-of-the-envelope) 的 (N3) 到 (N1)，尤其单粒子端点、旁观者和指定软腿共存时的估计。
2. [固定组内坐标的伸缩](position.md#a-version-of-p5-with-fixed-internal-coordinates) 的 (P6)，核查每次新增微分的损失和真实质量相位方向。
3. [类时比较](timelike.md#one-sided-comparison) 的 (T2) 与[有限半范数传递](timelike.md#quantitative-passage-through-products)，再接[两层开关半径](limit.md#order-of-the-estimates)。

[路线笔记](route.md) 是早期探索记录，其待办由正文和复核记录更新。`domain.md` 的有限矩推论、`neutral.md` 的 (4) 以及 (13) 之后的加强估计均不参与主证明。阅读稿只收录主链和[文献说明](reference.md)，在本目录用 `uv run render.py` 从各节 Markdown 和 `article.tex` 重建。

## 版本与重建

数学正文快照为 `eb0b23c2d347fc30f3fe00a6657e44ee85980795`。阅读稿版本 `15d0bddeb2`，共 75 页。重建使用本机 TeX Live、`latexmk`、`yurie-thm`，由 `uv` 读取脚本内的 Python 依赖。`tmp/pdfs/` 为本目录内的临时构建区，正式输出为 `output/pdf/proof.pdf`。校验和见[阅读稿检查](review.md#reading-edition-check)。
