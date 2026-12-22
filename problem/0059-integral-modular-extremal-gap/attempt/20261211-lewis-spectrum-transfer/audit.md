# Lewis 预印本、证书与 Lean 前提的核对

## 判断

[原题](../../problem.md)要找的上界和整数谱族在同一套外部材料中都有对应结果。[证明](proof.md)给出二者如何推出原题及实重数比较。证据分三层。

* **外部数学结果。** Antony Lewis 在 [Hexagon 2612.00849v1](https://hexagonmath.org/2612.00849v1) 及[配套补充材料](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/modular_bootstrap_supplement.pdf)中给出解析热上界与计算机辅助的整数下界。接受该预印本连同所用的计算证明即可得到尖锐值。补充定理 S21.5 自身以区间估计为假设。没有核实到同行评议发表版，Hexagon 页面标明主要由 AI 生成，作者申报的人工理解范围为无。
* **本端复核。** 已对照原文、形式陈述和验证程序，按固定版本重跑[清单](replay.tsv)中的五个程序。全部正常退出，去掉计时及进程数差异后，输出与上游逐字节一致。复跑验证了程序内的断言，仍须信任所引用的解析推导、由连续问题到区间程序的化约、程序和算术实现。本端未独立重证整套论文。
* **形式证明。** 上游的逐谱上界没有额外区间输入。整数见证定理保留两组共十二个字段。公开源码中有标准公理检查指令。本端只读源码，未重编译上游、未构造这两组证明项，也未改动比较仓。由当前 Lean 接口转接时，两类斜率的精确值及相等性都须保留这些输入，见[候选陈述](proof.md#比较仓的候选陈述)。

## 版本与原题

* 2026-12-12 UTC 查得 Hexagon 只有 2026-12-08 的 v1。主文共 114 页，标识符应写作 `hexagon:2612.00849v1`。[配套仓库说明](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/README.md#L17-L35)将 281 页的第二篇补充材料单列。下文的 S 编号均指该补充材料。
* [公开提交](https://github.com/cmbant/airy-edge-companion/commit/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db)为 `1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db`，时间 2026-12-08 21:53:59 UTC。复核时 `main` 与本地 `research-task/task/research-swarm/lean/review/partial-spectral.md` 的 #59 小节所引提交相同。用归档的全部 4222 个文件重算 [Git 树](https://api.github.com/repos/cmbant/airy-edge-companion/git/trees/89bdf230ad4bdc3ed90254fb8f3d19c0b859097c)，结果为 `89bdf230ad4bdc3ed90254fb8f3d19c0b859097c`。
* [主文 PDF](https://hexagonmath.org/pdf/2612.00849v1) 的 SHA-256 为 `c57ac5d68442946ea2513cb521c2f15cd908824915919afaa2d1c4eab29c813d`。配套仓库中 `modular_bootstrap_supplement.pdf` 的 SHA-256 为 `ef048df3b3a791704d6ebdffa3786c0fed606c96758de1f1f70576f73ca6fdf8`。核对过主文第 38、46、98、109 页和补充材料第 199、241–248、270、274、278–280 页的关键陈述。
* 缓存仓初始提交 `b215bc6574f9004d76d94a39349cc1b4e6266ca7` 的题面与[比较仓源文](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0059-integral-modular-extremal-gap/source/entry.md)仅有相对链接和绝对链接差异。比较仓固定为 `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`。[状态](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0059-integral-modular-extremal-gap/status.toml)与[审查记录](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0059-integral-modular-extremal-gap/review.toml)反映 11 月尚无指定候选值时的判断。
* **既有文献与原稿。** 已发表的 Hartman–Mazáč–Rastelli [JHEP 12 (2019) 048](https://doi.org/10.1007/JHEP12%282019%29048) 在 [§7.3](https://arxiv.org/html/1905.01319v2#S7.SS3) 给出较早的 Virasoro 解析上界，题面摘要为约 $1/8.503$。原题采用 [Chang–Liu–Ma v1 定义 2.1](https://arxiv.org/html/2609.39930v1#S2.SS2)。其 [v2](https://arxiv.org/abs/2609.39930v2) 和[本机原稿](https://github.com/TheorySwampland/modular-bootstrap/blob/49a987205c66e8be7c7925f23ed09a1a81d283ca/research/integral-modular-extremal-gap/output/RESULT.md)提供过构造与界。原稿的 $1.142351/12\le\gamma_{\mathbb Z}\le\gamma_{\mathbb R}<0.11631431$ 仅作历史对照。本文不依赖原稿的定量推导或其 HMR 前提。与预印本相比，本端工作是核对谱定义、写出量词及模变换的对应证明、复核数值输入的适用范围。斜率和 Airy 系数归于上游。

## 定理对应

| 所需内容 | 原文 | 公开源码与适用范围 |
| --- | --- | --- |
| 每手征归一化及热变换 | (1.1)、(2.1)–(2.2)、(5.1)–(5.2) | [常数与恒等式](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Constants.lean#L28-L78)，[热谱](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Crossing/Setup.lean#L1452-L1468)。$n=c-1$ 是实数，真空多项式为 $(1-q)^2$。 |
| 对每个谱的上界 | [定理 A.3](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/crossing_sum_rule.tex#L146-L163)、推论 C.2、补充定理 S8.1 和 S9.23 | [`spinless_spectral_gap`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/FiveTerm/UpperFiveTermPaper.lean#L66-L97) 直接量化正实 $d_i$，只用虚轴上的热方程。允许非零自旋，无需左右成对。 |
| 角势与双温交叉 | (K.1)–(K.2)、定理 K.3 证明末段、[补充定理 S13.1(a)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_foundations.tex#L67-L78) | 正实双温见 [`SpinCrossingMeasureOn`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinDDefs.lean#L74-L83)。[一元延拓](proof.md#谱与模不变性的对应)补齐到比较仓的全上半平面断言。 |
| 整数自旋测度的下界 | (5.5)–(5.6)、[定理 L.1](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_overview.tex#L26-L49) | 包括一般正测度。单靠这一步无法保证局部有限个原子，也无法保证整数重数。 |
| 可供整数化的正测度 | [定理 S20.11 的加强部分](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_liouville.tex#L1260-L1275)和[命题 S21.1](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/integrality_lattice.tex#L11-L46) | [`spinZSlackL8_of_enclosures`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZL8Final.lean#L22-L35) 排除在截断锥上非负且真空值 $\ge-a^{-42}$ 的归一化交换对称测试。[`int5_lat_reserve`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Integrality/Lattice/LatReserve.lean#L840-L862) 得到支配 $a^{-42}\mu_+$ 在截断锥上限制的测度。 |
| 整数自旋与整数重数同时成立 | 命题 S12.6、引理 S21.2–S21.4、[定理 S21.5](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/integrality_lattice.tex#L172-L229) | [`int6_conditional_virasoro_muPlus`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Integrality/Lattice/ReserveFloor.lean#L910-L925) 经 [`int6_exists_int_spectrum`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Integrality/Lattice/LatReserve.lean#L866-L893) 到 [`int6_exists_int_spectrum_of_enclosures`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZL8Corollaries.lean#L129-L161)。这一步给出真正的 [`IsIntegerCounting`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Integrality/IntClosed.lean#L42-L48) 见证。 |

上述最后一步内部使用 $T_\delta(c)\ge0.3a$。确有 $T_\delta(c)/a\to4(\operatorname{arsinh}(1)/\pi)^2>0.3$，例如下文辅助证书有 $\operatorname{arsinh}(1)/\pi>0.28$。取充分大实 $c$ 即可。上游荷数门槛没有给出有效数值。

不要把 [`spinDeltaBestReal`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinIntObstruction.lean#L40-L55) 直接代入 Atlas 的 $G_{\mathbb R}$，其定义使用测试函数阈值。即使援引对偶性，所得正测度也没有题面要求的离散性。[`int6_int_spin_tendsto_of_enclosures`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZL8Corollaries.lean#L196-L205) 中的两个极限针对整数谱及其交换对称子类。比较实重数时只用整数见证和普适热上界即可。定理 S12.16(b) 的有限荷取到性没有用于推论。

## 区间输入

下表使用[原文的证书范围表](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L7-L21)、[程序索引](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/MAP.md)、[结构的实际字段](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZEnclosures.lean#L350-L444)和代码断言。以下局部沿用该节符号，唯将该节的参数 $\Delta$ 改记为 $d$。这里 $d$ 表示该节的[自旋参数](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L36-L40) $\lvert j\rvert/(2a)$，区间估计对连续参数成立。记 $\xi_*=\operatorname{arsinh}(1)/\pi$，$\kappa_*=4\xi_*^2$，$b_t=\sqrt{\max(0,\kappa-2d)/4}$，$\delta_\kappa=\kappa_*-\kappa\in[0,10^{-4}]$，$\gamma_K=(\log1728)/8$。表中涉及 $d$ 的带边和切口积分均含 $2/\pi$，切口另有权 $v^{-2}$。$f_\kappa(d)$ 是源码 [`szF12`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZEnclosures.lean#L61-L92)。

| 字段 | 需要的命题 | 证据与核对 |
| --- | --- | --- |
| `aux_d0` | $0\le b\le\xi_*$ 时 $d_0(b)>2\pi\kappa_*+2\gamma_K+1$ | [式 (S19.23)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L187-L214)。[辅助程序](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_aux_analytic.py#L159-L185)在两个端点以有理数给出严格界，中间由 $b+\sqrt{(\kappa_*-10^{-4})/2-b^2}$ 的凹性覆盖。 |
| `aux_plus` | $\mathscr P_b(X_+)>2\pi\kappa_*+2\gamma_K+1/20$ | [八个闭区间](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_aux_analytic.py#L116-L158)上做单调包络，每段验证 $>1/20$ 的余量。$b=0$ 用 $\mathscr P_b(0)=d_0(b)$。 |
| `aux_minus` | $\mathscr P_b(X_-)>2\pi(\kappa_*-4b^2)+2\gamma_K+1/20$ | 同一程序另八段，右侧取 $b$ 的下端，$X_-$ 用 $\pi/\sqrt{60}$ 的正弦、余弦包络。 |
| `k1_pos` | $P_4$ 中 $\operatorname{Re}e_a$ 在两条边上为正，远端有 $c/x_0^2,c'/u_0^2$ 下界 | [有限切口](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_finite_slit.py#L301-L330)含 $v=0$，[远切口](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_slit_tail.py#L69-L121)自 $x_0=6$ 起。带边有限段逐段验正，[$u_0\ge100$ 用 $t=1/\sqrt{u_0}$](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_small_delta.py#L745-L769)，[验证实部除以 $t^4$ 大于 $0.14$](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_small_delta.py#L894-L929)。$10\le u_0\le100$ 的有限覆盖可与尾界取较小正数。 |
| `k1_edge` | $0<d\le5\cdot10^{-5}$，$\delta_\kappa\le d$，带边校正后**正部**积分 $\le3.73d^2$ | [S19.3(1)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L234-L264)，[Arb 六段与尾部组合](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_small_delta.py#L1447-L1528)。五档 $d$ 的界取最大，断言直接检验整个 Arb 区间小于 3.73，复跑显示约 3.72565。 |
| `k1_slit` | 同一参数范围，试探半径切口积分 $\le10.94d^2$ | 上述两个切口程序的 200 个有限段单元和 40 个尾部单元。使用下述分项相加。 |
| `k2_slit` | $\kappa=\kappa_*$，$5\cdot10^{-5}\le d\le0.0038$，切口积分 $<13.2d^2$ | [S19.3(2)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L266-L290) 的 $P_{4,0}$。[有理数程序](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_pf_slit_secants.py#L105-L149)给出 $12.81+0.32<13.2$。 |
| `k2_edge` | 同一范围，带边校正积分 $<8.4d^2+0.00165d$ | [内段](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_pf_core.py#L155-L184)至 $u_0=1.45$，共 303 段。[外段](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_pf_raw_edge.py#L53-L63)至 $2.5$，再加指数尾。 |
| `k2_wiener` | 同一范围，$W\tanh(\pi u_0)$ 的带边积分 $<70$ | [有理数程序](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_pf_weighted.py#L57-L81)。$W$ 是未乘 $d$ 的系数绝对值和，故 Lean 写成 `edgeW / d`。尾部用 $W<70u_0$，没有假设全域 $W<70$。 |
| `k3_cover` | $\kappa=\kappa_*$，$0.0038\le d\le0.072$，有限覆盖，校正后 $f$ 至多 $-8.3\cdot10^{-6}$，同时有两对幅度界 | [S19.3(3)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L291-L327)。[默认 20 段](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_exact_slope.py#L516-L557)全部通过[Arb 余量和幅度断言](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_exact_slope.py#L495-L513)。上界最接近零的一段为 $[0.0125,0.016]$，显示约 $-8.35963\cdot10^{-6}$。 |
| `k4a_quad` | $f_{\kappa_*}''(d)<-117.6$，$0\le d\le0.004$ | [S19.4(1)](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L492-L512)。[精确程序](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_k4_exact_checks.py#L213-L335)给出 $f''(0)<-119.92$ 和 $f'''<562$，故 $f''<-117.672$。导数与积分交换还用原文的解析支配。 |
| `k4a_far` | $0.072\le d<\kappa/2$ 时 $f_\kappa<0$，$b_t\le0.08$ 时 $<-0.30$，$b_t\ge0.08$ 时 $f_\kappa'<-1/2$，且 $f_{\kappa_*}(0.072)<-0.005$ | [S19.4(2) 的精确程序](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_k4_exact_checks.py#L156-L206)分别检验小 $b_t$、24 段导数和 $0.072$ 处全 $\kappa$ 的起点界。因 $b_t$ 随 $d$ 递减，导数控制区从起点连续覆盖到分界。 |

## 从程序到命题的细节

**切口预算。** [汇总程序](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_small_delta.py#L185-L207)把有限部分已向上放宽到 $10.94$ 的返回值再加 $3\cdot10^{-15}$，故打印的 `10.94000` 不能证明总和 $\le10.94$。但[有限段程序第 328 行](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_finite_slit.py#L314-L330)已分别严格检验 $9.658$ 与 $1.276$，[尾段第 120 行](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_slit_tail.py#L117-L121)检验 $3\cdot10^{-15}$。于是
$$
9.658+1.276+3\cdot10^{-15}<10.94,\qquad
58.8-10.94-3.73=44.13>40.
$$
这补齐了从打印值到 `k1_slit` 所需的余量。不可把[可选纯有理数带边程序](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_p4_edge_full.py#L15-L27)的 $4.759$ 直接代入现有 `k1_edge` 字段。该程序可供采用较弱常数的另一个论证使用。

**上包络与可积性。** [结构](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZEnclosures.lean#L252-L315)要求存在逐点上界及相应的 `IntervalIntegrable`。设 $W_{\rm tot}$ 为包括全部缩放因子的 Wiener 上界，$h$ 为对应符号在 $q_*$ 处的值（中段多项式按定义置零）。带边被积函数的核心是 $\max(E_m,W_{\rm tot}-\gamma_K)-\operatorname{Re}h+\mathrm{shift}$，前两类的 $\mathrm{shift}=d\,r_*(u_0)$，第三类为零。在开区间取原始带边表达式对 $r\ge0,\ -\pi/2<\theta<\pi/2$ 的上确界为 $E_m$。固定参数时它是连续函数族的上确界，故可测。惩罚项非正，$\lvert q\rvert\le1$，且 $r=0$ 可选，故 $-W_{\rm tot}\le E_m\le W_{\rm tot}$。$P_4$ 用 [Wiener 上界](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZEnclosures.lean#L114-L117)，$P_{4,0}$ 和盒内多项式用系数绝对值和。$P_4$ 的正部由非负证书控制。其他两类的有符号表达式由 $2W_{\rm tot}+\lvert\text{shift}\rvert$ 控制，尾部最多线性增长，且 $(2/\pi)\,ds/du_0\le16e^{-2\pi u_0}$。两个端点任意赋有限值即可。切口试探半径同样取含零的上确界，用证书的非负权积分界。

**Cauchy 半径。** 在 [`IsSlitMajCauchy`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZEnclosures.lean#L286-L294) 中每个 $u\ge0$ 都要有具体 $\rho>0$，不能假定半径下确界取到。对 $P_{4,0}$ 取 $y=\sqrt{x^2+d}$，$t=\sqrt{y^2+u/2}-y$，$\rho=\exp(-\pi/(y+t))$，则 $-u\log\rho-4\pi t=-2\pi t^2/(y+t)$，正是[切口证明](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_exact_slope.tex#L457-L466)中估计的项。中段盒用[有限个候选半径和凸性](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/spinning_integer_arb_lib.py#L372-L423)。靠近 $v=0$ 的首段对 $u\le0.1$ 用 [`th_tip` 对应半径](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_exact_slope.py#L411-L428)，对更大 $u$ 用半径 1，得到 $O(v^3)$ 的上界。最后一段用半径 1。逐段常数加首段的 $v^3$ 项给出权可积上包络，分界点可取相邻有效上界的较大者。

**盒内缩放。** 对按 $d$ 缩放的多项式，设盒内 $\lambda=d/d_{\rm hi}$，$Y=x^2+d\le Y_{\max}$，$f_Y(u)=4\pi(\sqrt{Y+u/2}-\sqrt Y)$。有
$$
f_Y(u)\ge f_{Y_{\max}}(u)\ge\lambda f_{Y_{\max}}(u/\lambda)
$$
因为 $f$ 随 $Y$ 递减且对 $u$ 凹，$f(0)=0$。因此把上端多项式在 $u/\lambda$ 的半径用于当前 $u$，切口的上界可同乘 $\lambda$。这解释了[程序中除以 `D_hi` 再按 $d$ 缩放](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_exact_slope.py#L445-L492)的步骤。幅度除以 $\sqrt d$ 后，缩放族在上端最大，未缩放族在下端最大。若 $d\le0.0125$，两上界为 $0.925,9.25$，其余为 $0.76,5.8$。从 $0.0125$ 开始的 M2 盒采用更强的一对，覆盖公共端点。

**覆盖数据。** `k3_cover` 的量词只要求存在有限覆盖。取 $n_{\rm box}=20$，依次有 M4b、M3、M2、M1 各 $6,3,2,9$ 段。由 [M4b](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/certify_spinning_integer_exact_slope.py#L46-L56) 和 [M1–M3](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/spinning_integer_arb_lib.py#L13-L39) 的十进制有理系数表，按 $q^r$ 从 $r=1$、按 $\tau^k$ 从 $k=0$ 读入，缺项补零可统一取 $K=2$、最高次数 11。前 11 盒乘 $d$，后 9 盒不乘。程序以有理端点核对连续覆盖，严格比较在转换为打印用浮点数之前完成。上游还提供七盒选项，本次沿用默认二十盒。

**零点处的导数。** `k4a_quad` 在 $d=0$ 要二阶导数，单侧 Taylor 估计本身不够。固定 $\kappa=\kappa_*$，在 $-\kappa/2<d<\kappa/2$ 内有 $b_t^2=(\kappa-2d)/4>0$。在 [`szC1` 的被积函数](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZEnclosures.lean#L84-L92)中令 $x=\pi^{-1}\operatorname{arsinh}(\sinh(\pi b_t)\cosh u)$，则 $x^2+d\ge b_t^2+d=(\kappa+2d)/4>0$。取含 $0$ 的小闭邻域，利用
$$
x=u/\pi+\pi^{-1}\log\left(B+\sqrt{B^2+e^{-2u}}\right),\qquad B=\tfrac12\sinh(\pi b_t)(1+e^{-2u}),
$$
可知 $x=u/\pi+O(1)$，其关于 $d$ 的一至三阶导数一致有界。把 $1-x/\sqrt{x^2+d}$ 写成 $1-(1+d/x^2)^{-1/2}$ 后，函数和这三阶导数均为 $O((1+u)^{-2})$。故可在零点两侧对积分求导，原文零点公式与 Lean 所需的双侧导数相符。原库也已给出[一阶可微性](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZSzF12Diff.lean#L427-L477)。

## 本端复跑

2026-12-12 02:17:40–02:26:30 UTC 在 macOS arm64 以低优先级、单个计算进程顺序执行。CPython 3.13.2 开启断言，使用 [依赖表](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/requirements.txt)中实际导入的 python-flint 0.9.0（FLINT 3.6.0）、SymPy 1.14.0、mpmath 1.3.0。程序名、经过比较的标准输出摘要见 [`replay.tsv`](replay.tsv)。前三个输出与上游原日志完全一致，后两个仅有时间或进程数差异。

另外单独调用 [`check_1_exact_symbolic_and_rational`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_spinning_integer_liouville.py#L51-L369)，126 项通过，对应[引理 S20.13](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/spinning_integer_liouville.tex#L1566-L1584)。未重复运行该文件的第二部分，它会再次执行中段计算并读两个 Arb 日志。这里已直接运行那两个生成日志的程序。[`verify_int6_band_inverse.py`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/verifiers/verify_int6_band_inverse.py#L1-L4)自述为有限回归测试，不作为渐近证明依据。

可在本尝试目录按下述步骤复核原始资料，临时文件集中在新目录中。第一组命令检查 Git 树、分项算术、默认盒表与原日志摘要，不执行上游程序。

```sh
set -eu
pin=1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db
work=$(mktemp -d ./.replay.XXXXXXXX)
mkdir "$work/source" "$work/tmp"
export TMPDIR="$PWD/$work/tmp" UV_CACHE_DIR="$PWD/$work/cache"
curl -fsSL "https://codeload.github.com/cmbant/airy-edge-companion/tar.gz/$pin" -o "$work/source.tar.gz"
tar -xzf "$work/source.tar.gz" --strip-components 1 -C "$work/source"
uv run --no-project --python 3.13 python -B check.py "$work/source" > "$work/upstream.tsv"
cmp replay.tsv "$work/upstream.tsv"
```

若需重跑五个程序，在同一个 shell 接着运行下列命令。`--run` 会新建日志目录，检查退出码，仅对耗时、`CERT_PROCS` 做规范化并与固定版本的日志逐字节比较。已有本次格式的 `.txt` 与 `.rc` 文件时可改用 `--logs`。

```sh
nice -n 18 uv run --no-project --python 3.13 --with python-flint==0.9.0 \
    --with sympy==1.14.0 --with mpmath==1.3.0 \
    python -B check.py "$work/source" --run "$work/log" > "$work/local.tsv"
cmp replay.tsv "$work/local.tsv"
```

[`check.py`](check.py)是本端的版本、输出与算术核对工具。相同摘要只证明复现了输出。要消去 [上游保留的假设](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/README.md#L52-L58)，仍须在核内证明上述连续参数不等式，或在核内检查能推出这些不等式的证书。上游 [上界](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/FiveTerm/UpperFiveTermPaper.lean#L95-L109) 和 [下界](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/FormalResearch/ModularBootstrap/Spin/SpinZL8Corollaries.lean#L229-L247) 都写有 `#guard_msgs` 和 `#print axioms`，预期仅见 `propext`、`Classical.choice`、`Quot.sound`。下界的两个输入是全称参数，故这项检查不会列出它们。上游固定 [Lean 4.36.0](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/lean-toolchain) 及 [Mathlib `fc4f59e`](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/lean/lake-manifest.json#L4-L13)，[比较仓](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/lean/lean-toolchain)固定 Lean 4.37.0-rc1。版本适配、核内前提和 [Atlas 接口转接](proof.md) 是三个独立的形式化事项。
