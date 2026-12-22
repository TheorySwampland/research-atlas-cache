# 来源、版本和证据地位

参考版本固定为 `TheorySwampland/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892`。所有下列仓库链接指向该不可变版本。初始工作版本是 `00a653727ca9a942994dd60e4f560813fb56fb67`。完整路径、原始 blob SHA 和大小另见 [provenance.json](output/provenance.json)。

## 第十批次新增来源与证明边界（2026-10-30 UTC）

新增 [半典范 ACM 模](work/half-canonical-first-image-module.md)、[椭圆见证与二次 jet 预算](work/elliptic-witness-jet-budget.md)、[三次正规生成与符号平方缺陷](work/cubic-normality-symbolic-defects.md)。三稿独立交叉审查后由根端完整复核；没有将数值核查称为几何认证。约化光滑椭圆见证是明确附加假设，不由一般度一见证存在定理推出。

**相对消失与模结构。** 直接读取 [Stacks, Section 32.19 / 0EX2](https://stacks.math.columbia.edu/tag/0EX2)，Lemmas 32.19.1–32.19.2，及 [0E7G](https://stacks.math.columbia.edu/tag/0E7G)，Lemma 37.72.2：相对维数至多一时最高次上同调与任意基变换交换，无须添加平坦性。完整 ordinary graph 的闭浸入论证保留全部概形结构；独立 all-order jet 证明还用绝对 KV、Serre 与 Leray 核查相对消失。[Jeffries, Math 615: Local Cohomology](https://jack-jeffries.github.io/UM/LCnotes.pdf)，Theorems 4.58、4.78（printed pp. 73、79），核对全截面模、局部上同调与分次对偶。$N$ 的自对偶来自与乘法相容的 Serre 配对，不由对称 Hilbert 分子猜测；$\Theta$ 的 ACM 性不被转写成 $\mathcal O_Y$ 的 CM 性。

**实际椭圆曲线。** [Ein–Lazarsfeld, Global generation of pluricanonical and adjoint linear series on smooth projective threefolds](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Ein.Laz.PALS.pdf)，Theorem 3.2(I)、printed pp. 888–889，是 pinned 度一见证判据的原始输入。历史参数为 $(\sigma_3,\sigma_2,\sigma_1,\sigma_0)=(9,15,15/8,3/2)$，对应 $V\ge730,r\ge228$；不把其存在结论升级为 smooth elliptic。[Atiyah, Vector bundles over an elliptic curve](https://math.berkeley.edu/~nadler/atiyah.classification.pdf)，Theorem 5、Lemma 15 及 Theorem 9（printed pp. 430–432、438），核查 degree-zero rank-two 分类、$\operatorname{Sym}^j\mathscr F_2=\mathscr F_{j+1}$ 及其一维纯幂截面。新法丛排除使用实际 $I_C^2$ 邻域与实际 normal jets；lc 根重数限制另给直接 divisorial valuation 证明，不把必要条件当充分条件。

**历史归属与依赖。** 下列原文均在同一不可变 reference pin 读取；准确 SHA/大小见 provenance：

| 历史原文 | 本轮用途与边界 |
| --- | --- |
| `minimum-selector-base-line-criterion.md`、`minimum-selector-degree-one-curve-algebra.md` | 复用每基点度一见证与其类型边界；不作为本次新发现。 |
| `section-atomic-serre-cohomology.md` | 任意实际源子概形的 $2\rho<r-1$ 消失；用于完整纤维证明之一及 reduced-point normal-bundle 排除。内部 pending-review 地位不变。 |
| `elliptic-line-ribbon-normal-bundle.md`、`elliptic-base-thickening-vanishing.md` | 核对旧的光滑包含曲面假设及半稳定厚化消失；新 $I_C^2$ 论证不依赖 primitive ribbon 延拓。 |
| `no-francia-cubic-embedding-and-obstruction-window.md`、`birational-finite-base-quadratic-freeness.md` | 历史已有 $3A$ very ample、$6A$ 射影正规；本次新增 $R_3R_n=R_{n+3}$ 和 $3A$ 射影正规。 |
| `euler-contraction-cone-obstruction-duality.md` | 历史已有 $T_R^1,T_R^2$ 对偶及 Euler splitting；上批原稿新增归属澄清，不改变其正确公式。 |
| `conormal-torsion-degree-bound.md`、`primitive-conormal-syzygy-criterion.md` | 复用 conormal kernel 与实际 resolution 思路；新的 $H^1(P/I^{(2)})_5$ 不等同于 $I^{(2)}/I^2$。 |

本轮三项 symbolic-thickening 消失仍未获证明；需另加 full-cone $T_R^1(-2)=0$ 才能由三项消失推出 $\Delta=s$，也不能推出空基底。把线性切片替换成幂会改变实际带过滤代数，旧切片类的延拓本身仍是提升问题；未把这点冒称为实际最小 CY 反例。

[算术脚本](script/check_module_jet_budget.py) 和 [输出](output/module-jet-budget-check.json) 只核查本轮精确多项式及指标。Forum #19 起始读取 86 条评论，没有上一条本尝试报告之后的新讨论；未把论坛报告当成数学输入。所有修改限于本尝试，未读写其他题目目录。

## 第九批次新增来源与证明边界（2026-10-29 America/Los_Angeles；UTC 2026-10-30）

新增 [高阶 jet 的实际源曲线](work/high-jet-source-curves.md)、[小纤维的源曲线识别](work/small-fiber-source-curves.md)、[完整环的微分提升窗口](work/cone-differential-window.md)。三稿经内部交叉核查，根端另行检查关键推导和原始定理，仍未获外部独立认证。有限曲线型、ordinary blowup 正规性与 smallness 继续保留其历史输入范围。

**混合乘子理想、源支撑与次数。** [Lazarsfeld, A short course on multiplier ideals](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf)，Theorems 2.3–2.4，核查乘子理想与 Nadel 消失。新证明用绝对消失、Serre 和 Leray 明确得到相对推前为零；没有省略相对正性的依据。[de Fernex–Ein–Mustaţă, Multiplicities and log canonical threshold](https://arxiv.org/pdf/math/0205171)，Theorems 0.1、1.2，原文直接允许在光滑簇上子概形的不可约分量一般点取局部环，故二维公式 $e(I)\ge4/\operatorname{lct}(I)^2$ 可用于源曲线。它约束横截理想，不断言曲线本身奇异。

**lc 端点。** [Fujino, Fundamental Theorems for the Log Minimal Model Program](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf)，Theorem 8.1，printed p. 751 / PDF p. 25，取空的 lc-center 并集及单位 non-lc ideal，直接给 lc 对的 ample 消失。这里只证明 $K_Y+\Gamma_j$ 为 $\mathbf Q$-Cartier，未误加 $K_Y$ 本身的该性质；没有假定 lc 边界存在。该残余 lct 与历史恢复 MMP 的 $\tau$ 分开。

**真实小纤维与原基底交长。** [Stacks 0806](https://stacks.math.columbia.edu/tag/0806)，Lemma 31.33.5，给 ordinary blowup 的泛性质及唯一性；[0FVA](https://stacks.math.columbia.edu/tag/0FVA)，Lemma 42.59.11 的证明，识别 regular-immersion 的完整 Artin 例外射影平面。源曲线上的原基理想实际可逆，才使 $H[D_y]=\ell(B_0\cap D_y)$ 成立；一般 normalized Rees graph 或另一条仅满足 $q\le e<3q$ 的曲线不能自动套用这个等式。$\Delta$ 只控制正次数分量，不控制原 ample contraction 的 $H$-null 分量数。

**分次对偶与 Gaussian。** [Stacks 08SH](https://stacks.math.columbia.edu/tag/08SH)，Proposition 92.14.4，及 [08PZ](https://stacks.math.columbia.edu/tag/08PZ)，Lemma 92.5.4，核查 lci cotangent complex 和其同调有限生成。[Stacks 0A81](https://stacks.math.columbia.edu/tag/0A81) 的局部对偶及 [0DW6](https://stacks.math.columbia.edu/tag/0DW6)，Lemma 47.21.6，支持维数四有限长度 Ext 的唯一度数；[Jeffries, Math 615: Local Cohomology](https://jack-jeffries.github.io/UM/LCnotes.pdf)，Theorem 4.58，printed p. 73，明确核对分次局部对偶的 $a$-shift。本稿从完整环的顶局部上同调独立算出 $a(R)=0$，不假定 standard grading。

[Greb–Rollenske, Torsion and cotorsion in the sheaf of Kähler differentials on some mild singularities](https://arxiv.org/pdf/1012.5940)，Theorem 2、printed pp. 2–3，核查 normal lci 且 codimension-two smooth 时的微分反身性。只在穿孔锥使用该结论；不把 lci ample 模型等同于 lci 锥顶，也不将该文一般例子冒充实际最小 CY 分支反例。Gaussian 的正权 Euler 分裂是复向量空间分裂，不是线丛的代数联络。层生成与全局截面满射严格分开。

本批重读并核查以下固定版本历史原文；准确 blob 与大小加入 provenance：

| 文件 | 使用范围 |
| --- | --- |
| [semismall-cone-tangent-source-injection.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/semismall-cone-tangent-source-injection.md) | 完整 section cone 的穿孔 torsor 与 Atiyah 构造；新高阶窗口明确增加 normal lci 穿孔范围，不推翻历史一般 non-lci kernel 警告。 |
| [section-atomic-serre-cohomology.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/section-atomic-serre-cohomology.md) | 实际限制秩满足 $2\rho<r-1$ 时，任意曲线概形的 $H^1(H)$ 消失。只用于小纤维源曲线的条件 genus 推论；保留 pending-review 状态。 |
| [atomic-selector-curve-effectivity.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/atomic-selector-curve-effectivity.md) | 历史 intrinsic one-section 条件与新 restriction-rank-one 条件不混用。 |
| [one-section-base-curve-obstruction.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/one-section-base-curve-obstruction.md) | 比较实际 ideal-power 障碍的已有范围，未将 complete-base curve 结论移给所有小纤维。 |

[算术检查](output/source-curve-budget-check.json) 只核查新次数、cutoff 和分次指标，不认证几何。未循环调用 $V^{3/4}$，未将曲线次数、辅助 cube 或层生成冒作完整源端体积下降。Forum #19 在本批开始时已读至上一条自身报告之后，没有新评论作为输入。

## 第八批次新增来源与证明边界（2026-10-30 UTC）

新增 [Rees 支持局部化](work/rees-support-localization.md)、[实际 jet-nef 与有效稳定](work/jet-nef-effective-stabilization.md)、[厚点的实际截面环变形](work/curvilinear-slice-lifting.md)。新推导已交叉核查，尚未外部独立认证。一般图层不增加 Du Val；有限曲线型应用仍保留分类及 smallness 的原输入地位。只有完整环负权消失的条件推论使用额外 orbifold HN／full-cone bridge。

**负性与 Rees 配置。** [Fujino, Fundamental Theorems for the Log Minimal Model Program](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf)，Lemma 4.16(1)，printed p. 740 / PDF p. 14，直接核查正规 proper birational 态射上的负性符号：对本稿的 nef exceptional $D$，代入文献的 $B=-D$。限制和连通分量分解均作用于整个 Cartier $F$，未假定 individual Rees primes 为 $\mathbf Q$-Cartier。[Stacks 0892](https://stacks.math.columbia.edu/tag/0892) 核查有限拉回的 ample；[Stacks 0FVA](https://stacks.math.columbia.edu/tag/0FVA) 的证明明确识别 regular-immersion 吹起的例外除子为射影丛。新的 single-prime 应用只涵盖已核对的实际约化整曲线等情形，不涵盖任意非约化参数理想。混合 Hodge 不等式是本尝试既有输入；新增的是 contracted-prime 的预算和局部化用途。

**有效稳定及 Nadel 障碍。** [Stacks 08A2](https://stacks.math.columbia.edu/tag/08A2) 的 regularity 定义和传播，以及 [08A7](https://stacks.math.columbia.edu/tag/08A7) 的乘法满射，补齐原“仅单调而无稳定次数”缺口；新稿另给三截面 Koszul 证明。[Lazarsfeld, A short course on multiplier ideals](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf)，Theorems 2.3–2.4 及证明，直接核查 local/Nadel vanishing。[Fujino 同文](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf)，Theorems 3.2、3.4(i)，核查 normal Nadel 与 birational torsion-free。相对推前使用 log resolution 上差为 pullback 的精确等式；不将负 pullback 声称为绝对 big。此处的 residual lct 不是旧 MMP $\tau$。

**实际截面环与提升窗口。** Frobenius 归一化、低次乘法闭合、局部非平凡性、全阶单位方向和有限生成均在新稿直接证明。[Stacks 08SM](https://stacks.math.columbia.edu/tag/08SM)，Lemma 92.16.1，给一阶代数变形的余切分类；[08QR](https://stacks.math.columbia.edu/tag/08QR) 给 transitivity；[08SH](https://stacks.math.columbia.edu/tag/08SH)，Lemma 92.14.2 与 Proposition 92.14.4，核查正则商的 shift。三正则线性切片出现 $T_R^2(-3),T_R^3(-4),T_R^4(-5)$，不能误写成三个 $T_R^2$ 项。

新读的固定版本历史原文如下；准确 blob 和大小已入 provenance：

| 文件 | 本次核查及不采用的越界推论 |
| --- | --- |
| [finite-base-cusp-tangent-lifting-barrier.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/finite-base-cusp-tangent-lifting-barrier.md) | 旧 cusp 商及三切片谱序列不是新结果；本批新增的是实际切片的 $\Delta-s$ 维权 $-2$ 类。 |
| [curvilinear-base-parameter-square-zero.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/curvilinear-base-parameter-square-zero.md) | 只用实际光滑曲线型点的一般三生成元恰等于原参数理想；未移用 singular multiplicity-two 情形。 |
| [finite-base-degree-seven-obstruction-vanishing.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/finite-base-degree-seven-obstruction-vanishing.md) | 保留 residual LGP、$a\ge M+3,d\ge2a+1$ 等假设；其权 $\le-7$ 消失不消掉新低权提升窗口。 |
| [finite-base-multiplicity-sextic-vanishing.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/finite-base-multiplicity-sextic-vanishing.md) | 旧 top-weight 消失不是 forcing；未把长度五应用扩成当前任意厚度的存在定理。 |

另重读用户指定三份源端恢复原文，维持“retained 四次分支已闭合、旧 proper fields 未因此全部排除、5740 预算不可移用”的审计。未读写其他 problem 目录。[新算术证书](output/jet-stabilization-check.json) 只核查 11 个恒等式、4 个全范围正系数证明和指标，不替代几何证明。完整源端体积、第一正规像、实际切片及其 Artin/有限代数始终区分。

## 第七批次新增来源与证明边界（2026-10-30 UTC）

新增 [一般第一像与源素因子](work/general-first-image-contraction.md)、[有限曲线型上同调预算](work/curvilinear-cohomology-budget.md)、[固定二次包络排除 RNC](work/atomic-quadric-hull.md) 和 [历史完整锥判据的低 Chern 特化](work/low-chern-cone-cutoff.md)。最后一篇明确是既有内部定理的数值应用，不是新的 orbifold HN 证明。新稿经内部交叉审阅，尚未机器形式化或外部独立认证。

**一般图与次数预算。** [Stacks Project, 37.44.1 / 02LS](https://stacks.math.columbia.edu/tag/02LS) 核对 proper 加 finite fibers 得 finite；[29.38.7 / 0892](https://stacks.math.columbia.edu/tag/0892) 核对有限正规化保持相对 ample 的使用。正规图仅被证明有限映到乘积，不被误作普通 graph 的闭嵌入。[Eisenbud–Green–Hulek–Popescu 原始作者 PDF](https://eisenbud.github.io/papers/pdfs/2006-002.pdf) 第 1 页的 degree–span 不等式直接用于每个实际 Rees 例外分量的限制秩；其 Theorems 0.1–0.2（第 2 页）给四维最小次数分类和有理正规曲线的二次生成。[Conca–Faenzi 原稿](https://dfaenzi.perso.math.cnrs.fr/publis/CF.RNS.pdf) 的 introduction 与 Section 2 核对 scroll 的维数、嵌入和线性 ruling。核心 RNC 证明另外直接写出 Koszul 提升，不假定中间像 CM、项目正规或 $H^1(M)=0$。

**剩余收缩像曲线。** [Stacks Project, Section 54.3 / 0AGP](https://stacks.math.columbia.edu/tag/0AGP)，尤其 Lemmas 54.3.1、54.3.2、54.3.5，核对二维 regular-local 理想的点吹起、例外 $\mathbf P^1$、正则性和残余长度递减；[54.17.1 / 0C5R](https://stacks.math.columbia.edu/tag/0C5R) 另给正则曲面分解。证明保留中心剩余域的有限扩张。得到的是第一像侧曲线的正规化为 $\mathbf P^1$，没有将它混同为收缩纤维的有理性或 $R^1$ 消失。

**厚度与上同调。** [Kollár, Singularities of pairs](https://arxiv.org/pdf/alg-geom/9601026)，Theorem 2.17.1（PDF 第 13 页）及 2.17.3、2.17.6（PDF 第 14 页）直接核对全局 KV 与相对 GR 的准确使用。平面及共同 raw span 的逆像可以有额外曲线；新证明先用实际原子性排除未标记的除子，再选一般曲面不含剩余固定曲线。所得 $k_*\ell-J$ 的有效 Cartier 比较保留非约化厚度。$\lambda\le4k_*^2\Delta$ 的应用仍继承有限曲线型分类和 smallness 的全部输入，其中 all-Chern Du Val／自由双倍是内部待复核结果，不是三份明确采用稿件之一。

**本批新读的固定版本内部资料。** 下表原文均在同一 CY 单元；准确 blob SHA、大小和读取角色写入 provenance。

| 文件 | 本次使用与范围 |
| --- | --- |
| [parameter-base-cubic-kernel-bound.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/parameter-base-cubic-kernel-bound.md) | 核对消失部分只需 $a>\beta$，而三维核上界才需 $a\ge\beta+4$；长度五不是该一般消失定理的假设。新 RNC 几何证明独立于此检测器。 |
| [cubic-weight-quartic-detection.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/cubic-weight-quartic-detection.md) | 保留 full ring、实际 conormal map、$a\ge\max\{3,M+2\}$ 和 $d\ge2a+1$。不从任意 Artin tangent 推回 full-ring tangent。 |
| [cartier-cone-cyclotomic-constant-obstruction.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/cartier-cone-cyclotomic-constant-obstruction.md) | 只对已经实际积分的 graded extension 使用常数值障碍；未移用小基底范围的“primary zero 自动积分”。 |
| [parameter-base-minimum-cubic-kernel-vanishing.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/parameter-base-minimum-cubic-kernel-vanishing.md) | 核对历史高 Chern 的 scroll／pencil 机制；本批不用其高 Chern 或 free-pencil 输入。 |
| [finite-base-degree-seven-syzygy-count.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/finite-base-degree-seven-syzygy-count.md) | 识别既有混合 Artin 配对结构，避免把原 annihilator 等式冒称新结果。 |
| [minimum-selector-positive-prime-degree.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/minimum-selector-positive-prime-degree.md) | 实际 nef minimum 的正素因子次数 floor。floor 本身无附加 Chern 或体积门槛；$V\ge137,c\le2V+24$ 只用于其后续 weight-seven 数值应用。 |
| [cdv-full-cone-negative-tangent-vanishing.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/cdv-full-cone-negative-tangent-vanishing.md) | 额外采用才得到完整负权 cutoff；本批精确验证 $x=136,327$ 的全范围正多项式特化，未独立重证其 orbifold HN 定理。 |
| [semismall-cone-tangent-source-injection.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/semismall-cone-tangent-source-injection.md) | 只使用其完整锥 cotangent-complex 同构；同文另一个 semismall source injection 的 genus 假设不在此应用中。 |

[Stacks Project, Proposition 92.14.4 / 08SH](https://stacks.math.columbia.edu/tag/08SH) 的两项 cotangent complex 与正文的泛点单射证明核对：这里 normal lci 的 ordinary $\Omega$ 与 cotangent complex 给相同 derived Ext；没有误换成仅 locally trivial 的 $H^1(T_Y(-wA))$。原始 Guenancia／GKPT 结果没有被当成直接声称该内部 full-cone 消失定理。

本轮还重读 all-Chern normality、nef-big conductor、degree-one-normalization-base-obstruction，以及与旧字段有关的 nonextracting-field-production 范围。当前一阶像结构定理不自动覆盖旧 proper-field normal closure，也未改变旧 $\tau$ 的含义。

[新算术脚本](script/check_first_image.py) 和 [输出](output/first-image-check.json) 给 15 个精确恒等式、12 个全参数非负系数证书；不把有限数值扫描、局部基点模型或抽象锥当成实际最小 CY 的实现。Forum #19 已只读核查；未读取其他 problem 目录，亦未把其他单元讨论当成数学输入。

## 第六批次新增来源与证明边界（2026-10-29 UTC）

新增 [第一正规像的小收缩](work/curvilinear-small-image.md)、[三次伴随与完整环](work/finite-base-cubic-recovery.md)、[有符号伴随的源端障碍](work/signed-adjoint-source-barrier.md)、[dense 偶数截面与 Hodge 常数](work/dense-even-hodge-control.md)。四稿已经内部交叉审阅；几何尚未被机器形式化或外部独立认证。

**第一正规像。** 原始 [Stacks Project, Lemma 33.17.3 / 0BFP](https://stacks.math.columbia.edu/tag/0BFP) 核查了正规目标上有限纤维附近的同构结论。[Kollár, Singularities of pairs](https://arxiv.org/pdf/alg-geom/9601026) 的 Corollary 11.13（PDF 第 63 页）给 Gorenstein canonical 的有理性；Corollary 11.9（PDF 第 61 页）及其证明给 CM、典范层推前相等与有理奇点的准确等价。普通 curvilinear 吹起的方程、$K=2E$、小收缩和 $g_*\omega_Z=\omega_Y$ 均在新稿中直接证明，没有把目标 Q-Gorenstein 当作隐含前提。

**实际三次商。** 新读取以下固定版本原文，逐项保留其 pending-review 地位：

| 文件 | 新应用及范围核查 |
| --- | --- |
| [birational-finite-base-quadratic-freeness.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/birational-finite-base-quadratic-freeness.md) | 有限基底、CY 消失与双有理首次映射给三次生成；精确三次商另需残余 LGP 与度数条件。本批在实际曲线型支直接证明该度数条件，未移用高 Chern 限制。 |
| [finite-base-multiplication-and-deformation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/finite-base-multiplication-and-deformation.md) | 实际高次 restriction quotient 和四次乘法；不导入变形方向结论。 |
| [thick-base-flat-persistence-classification.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/thick-base-flat-persistence-classification.md) | 参数约化与 Artin 迹配对，保留厚度；不导入长度五的平滑化范围。 |
| [canonical-quartic-fixed-quotient.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/canonical-quartic-fixed-quotient.md) | 完整 quartic 商在整个固定循环上的识别及 $q_4\le h^1(\mathcal O_{Z_0})$。 |
| [canonical-degree-cycle-cohomology.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/canonical-degree-cycle-cohomology.md) | $KZ_0<K^2$ 时的全循环 $h^1\le KZ_0$；不删除非约化或 null 分量。 |
| [low-chern-quartic-ring-interface.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md) | 与旧低 Chern quartic 预算对照，区别 cubic subalgebra 和第一正规化环。 |

[Ballico 的原始论文](https://ajms.ksu.edu.sa/sites/ajms.ksu.edu.sa/files/imce_images/subsets-of-a-projective-variety-x-pn-spanni_2012_arab-journal-of-mathematica.pdf) 的 Lemma 1 证明（PDF 第 5 页）明确给特征零下一般互补线性截面的 LGP。初次 PDF 打开超时，根端随后已成功读取该段。[Lazarsfeld, A short course on multiplier ideals](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf) 的 Theorem 3.13 及 Theorem 3.15 证明（第 21–22 页）核查 Skoda 的准确维数界，供一般有限基底中 $\mathcal J(I^3)=I\mathcal J(I^2)$ 的子空间包含使用。

**有符号源端障碍。** 本批使用实际 section atomicity；其输入来源仍是原审计。重新读取 [minimum-selector-surface-projection-bound.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/minimum-selector-surface-projection-bound.md)，只在指定 $s(X)>42$ 的 image-dimension 推论中使用任意六截面定理。混合交数的旧输入也与 [Boucksom–Favre–Jonsson, Theorem A](https://arxiv.org/pdf/math/0608260) 的体积微分／凹性作核对。新 $\sigma_q$ 始终是指定实际 ideal-power 系统的参数，不改称旧 quartic MMP 的 $\tau$。

**两个 Hodge 常数的不同输入层。** 重新全文阅读第二单元的 [positive-hodge-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/positive-hodge-production.md) 和 [small-model-chern-bound.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/small-model-chern-bound.md)。新的 $2976$ 路线仍使用这些内部输入，但不增加 Du Val／free-double 输入；$1048$ 路线额外使用后者及 [free-double-quartic-generation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/free-double-quartic-generation.md)，并直接证明任意一次基底下的 $6A$ very ample。历史有限基底的更强 $6A$ 正规生成结果没有被冒称为本批新发现。

[de Cataldo–Migliorini 的已发表原刊 PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p14-p.pdf) 的 Section 2（pp. 2091–2092）明确允许任意域系数；Theorem 5.1.1（p. 2099）给需要的紧支撑 Artin 消失。本批逐项核查模二 perverse 支持条件、各向同性和 torsion 抵消，不使用模二分解定理。

[本批算术证书](script/check_dense_recovery.py) 给全范围多项式认证与有限整数样例两个独立层次，详见 [输出](output/dense-recovery-check.json)。未重复扩张旧测试，也未把数值相容数据或局部 curvilinear 模型当作实际最小 CY 的存在证明。Forum #19 在本次提交前只读核查，读取时没有上一条本尝试报告之后的新评论；未把其他单元报告作为新证明前提。

## 第五批次新增来源与证明边界（2026-10-29 UTC）

新增四份证明：[Du Val 输入与一次恢复](work/du-val-source-recovery.md)、[canonical 曲面缺口](work/canonical-surface-defects.md)、[曲线型等号分类](work/curvilinear-adjoint-equality.md)、[正规化缺口上同调](work/graded-normalization-cohomology.md)。本批次先补全此前历史读取的遗漏，再作新推导；不是把历史定理重新宣布为本次结果。

**继承输入的准确地位。** 原 [all-chern-canonical-section-normality.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/all-chern-canonical-section-normality.md) 在实际 nonfibred smooth-flop 最小选择子、$V\ge730$ 下给一般 normal Du Val 截面及自由的 $|2H|$，没有 Chern 额外假设。其依赖的 [nef-big-conductor-normality.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/nef-big-conductor-normality.md) 保留 **pending separate mathematical review** 状态；不属于 `input/README.md` 明确采用的三个稿件。本批次核查了应用所需假设和证明链，未声称独立认证其全部 conductor/cusp 计算。另核对 [near-high-chern-quadratic-freeness.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/near-high-chern-quadratic-freeness.md) 的独立 Reider 引理及其指向 all-Chern 扩展的后续说明。

**直接核查的原始文献。** [Kollár, Singularities of pairs, Theorem 7.5.1 及其证明](https://arxiv.org/pdf/alg-geom/9601026)（PDF 第 43 页）给 plt inversion；Höring–Secci 的 [Theorem 2.7](https://arxiv.org/pdf/2309.17029) 作交叉核对。由此得到 $F_H\le K_Z$、一次典范恢复和残余端点至少一。Reider 的两个基点例外及奇偶性仍按下列已读原始讲义使用；本次明确给出所有 $n\ge2$ 的整除性推广及固定 tuple 的转移证明。

[Howald, Multiplier ideals of monomial ideals, Main Theorem](https://arxiv.org/pdf/math/0003232)（PDF 第 2 页，及后文证明）用于独立核对 $(x,y,z^k)$ 的 Newton 内部公式。主文同时写出 $k$ 次普通点主化：最终严格变换满足 $b_j=j,a_j=2j$，直接计算阈值与所有整数次乘子理想，因此无需把未证的奇异正规吹起性质当作输入。[Stacks Project, Lemma 54.17.1 / 0C5R](https://stacks.math.columbia.edu/tag/0C5R) 的原始证明核对了正则曲面双有理态射分解为点吹起，供 canonical 固定部／点重数公式使用。

**两个不同证据层。** 新的 $H^2(Z,nM_H)=H^3(Z,nM_H)=0$、精确 $\epsilon_n$ 和 $R^2g_*\mathcal O_Z=0$ 只用此前已证的一阶等式及 strict CY 条件，不依赖本批次补回的 Du Val 输入。一次恢复、所有完整倍数从二次起自由，以及在实际 selector 上应用曲线型分类，则明确依赖该输入。局部分类本身只需 $|2H|$ 自由及既有伴随缺口识别，不需要 Chern 的 $V^{3/4}$ 估计。

还完整读取了 [free-double-quartic-generation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/free-double-quartic-generation.md)，确认它控制完整源端环的生成次数，并不消去第一正规化环的二次缺口或 $h^1$ 项。其自身的 pending-review 状态也不改变。

[新算术证书](script/check_canonical_defects.py) 核对多项式及局部幂／乘子理想长度；有限枚举仅补充文中的一般证明，不宣称几何实现。三路交叉审阅均未发现阻断性问题，仍不构成外部独立认证。Forum #19 最新相关讨论已只读查看，未读取其他 problem 目录，也未把其他单元报告当作本次证明输入。

## 第四批次新增来源与证明边界（2026-10-29 UTC）

新增 [marked-tuple-base-preservation.md](work/marked-tuple-base-preservation.md)、[uniform-residual-adjoint-recovery.md](work/uniform-residual-adjoint-recovery.md) 和 [quadratic-normalization-test.md](work/quadratic-normalization-test.md)。它们在既有实际假设下排除新增残余基点，识别原基理想的全部残余赋值，并将恢复端点及逐次正规化缺口归约到原完整 $|H|$。

关联空间的最高 jet 微分、单一标记归属和原基点保留是本批次完整写出的推导。排除相关两点依赖 [Ein–Küchle–Lazarsfeld, Theorem 3.1](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf) 及原最小选择子 covering 输入已给出的单点下界；两点吹起上的凸组合与消失论证也对照其 Lemma 4.1。没有假定相关两点独立，也没有删除 covering 输入的研究证据范围。

直接重读了 [Kawamata, Proposition 4.2](https://arxiv.org/pdf/math/0003169) 及证明、[Subadjunction II, Theorem 1](https://arxiv.org/pdf/alg-geom/9712014)、[Reider 的原论文书目信息](https://annals.math.princeton.edu/1988/127-2/p04)，以及 [Lazarsfeld 对 Reider Theorem 2.1(i) 的完整证明](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.LLS.pdf)。后二者的读取范围明确区分：Reider 原站提供题名、页码与 DOI，具体两个例外及证明直接从 Lazarsfeld 的原始证明讲义核对。

Kawamata 的 CY 命题用于原完整 $|nH|$；点模型的独立 $\operatorname{lct}>2/3$ 推导重新核对其证明中的 ample 余量和 subadjunction，未直接把 $K_T=2E$ 的模型当作 CY。所有次数的实际基点保留进一步将残余阈值提升到至少一，并将 Liu 在原 CY 源端的 $|nH|$（$n\ge4$）自由性正确转移到实际 $|nQ_m|$。

新的二次正规化检验和 RR discrepancy 度数界保留各自定义；伴随一阶缺陷为零不意味着正规化缺口为零。基理想只声称整闭包／所有除子阶数相等。新证明已完成内部多路交叉核查，仍待外部独立数学复核；[算术证书](script/check_residual_geometry.py) 不机器认证几何定理。

## 第三批次新增来源与证明边界（2026-10-29 UTC）

本次新增 [degree-one-field-transition.md](work/degree-one-field-transition.md)、[degree-one-point-unloading.md](work/degree-one-point-unloading.md) 和 [degree-one-section-rings.md](work/degree-one-section-rings.md)。新证明继续使用已审核的实际最小选择子、nonfibred smooth flop 范围及同一个 reserve-21 完整点系统。

重新核查原 adjoint residue、删除二十点的字段链及第一正规像的完整环，确认当前字段变全并不排除此前的 proper 字段；旧四次闭包的 $5740$ 常数也不能转用于后者。点平面清理是实际射影收缩，全部残余基点理想被保留。Liu 原文只用于 CY 源端的 Cartier ample descent 和 $|4H|$ 自由性；Fujino 原文另行提供非-CY 点模型的 $|1536Q_m|$ 自由性，两者没有混用。Beauville 原始论文明确允许 canonical 固定部分，其 image-degree 下界可以用于当前双有理 canonical map。

新来源读取、几何推导和交叉核查均已记录；这些仍是采用输入框架内的研究证明，不构成外部认证。精确算术证书不能代替几何存在证明；数值相容射线未被实现为任何 CY 或曲面族。完整版本、blob SHA、大小及本次记录见 [provenance.json](output/provenance.json)。

## 使用原则

第二批次新增 [完整 jet 的四次分支排除](work/marked-companion-volume-exclusion.md)。其一般命题只使用显式的 section atomicity、完整 leading/next jets、nef 点吹起类和普通光滑中心主化；应用于当前 CY 构造时，原子性及多点正性仍按下列采用输入和历史证明地位使用。新证明经过本轮多路交叉检查，但未被机器形式化或外部独立认证。

本次重新核对了最小选择子的原始 strict-decrement 链、Küchle 的 nef-big 原始定理和 Bierstone–Milman 的光滑中心主化。既未把旧内部输入改称为已发表定理，也未从单一 quartic 分支排除推断全局有界性。

用户要求的三份证明均已全文精读；历史总结果与大型 continuation 只对本路线相关内容定向阅读。第二单元的当前交接、源端恢复相关后续和已清理的 ordinary point planes 已纳入本轮起点。

`input/README.md` 允许采用的三个 openai/math 指定版本稿件是本项目的明确输入。其他内部证明保留各自“待独立数学复核”的研究状态。本轮假设审核并不声称独立认证全部历史研究，也不把这些内部结果改称为已发表定理。新推导在 `work/` 中给出完整论证。

旧交接的配额暂停由本轮明确的新任务恢复；它不限制当前用户要求的新尝试。工作仓库原有 `20261027-mixed-k3-budget/ATTEMPT.md` 已只读查看，用于确认并行目录边界；其中的不同 K3 路线不作为本轮新证明的输入。

## 参考仓库证明链

| 固定版本文件 | 在本轮中的作用 |
| --- | --- |
| [calabi-yau-threefold-hodge-bounds/ENTRY.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/ENTRY.md) | 研究目标与范围 |
| [calabi-yau-threefold-hodge-bounds/input/README.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/input/README.md) | 已采用输入的权威地位 |
| [calabi-yau-threefold-hodge-bounds/work/continuation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/continuation.md) | 历史与交接；只取与本路线有关内容 |
| [calabi-yau-threefold-hodge-bounds/output/result.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/output/result.md) | 历史总结果；定向阅读相关部分 |
| [calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md) | 完整最小体积定义与 smooth flop 实现 |
| [calabi-yau-threefold-hodge-bounds/work/section-preserving-volume-replacement.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/section-preserving-volume-replacement.md) | 最小选择子与完整截面空间 |
| [calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md) | 混合交数与 covering-curve 输入 |
| [calabi-yau-threefold-hodge-bounds/work/negative-chern-prime-short-path.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/negative-chern-prime-short-path.md) | 本次重读 “A strict decrement of movable volume”；对子系统原子性的具体输入 |
| [calabi-yau-threefold-hodge-bounds/work/minimum-selector-surface-projection-bound.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/minimum-selector-surface-projection-bound.md) | 六截面 surface-image 的 Hodge 有界分支 |
| [calabi-yau-threefold-hodge-bounds/work/small-wall-nef-trace-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/small-wall-nef-trace-production.md) | nef 实现与谱的前提 |
| [calabi-yau-threefold-hodge-bounds-2/ENTRY.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/ENTRY.md) | 第二单元目标与资源边界 |
| [calabi-yau-threefold-hodge-bounds-2/input/README.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/input/README.md) | 三个指定稿件作为采用输入 |
| [calabi-yau-threefold-hodge-bounds-2/work/continuation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/continuation.md) | 当前交接 |
| [calabi-yau-threefold-hodge-bounds-2/output/result.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/output/result.md) | 当前结果总览 |
| [calabi-yau-threefold-hodge-bounds-2/work/quota-frontier-route.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/quota-frontier-route.md) | 已完成的相邻 adjoint 前沿 |
| [calabi-yau-threefold-hodge-bounds-2/work/residual-source-route.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/residual-source-route.md) | 此前源端转移批次 |
| [calabi-yau-threefold-hodge-bounds-2/work/iterated-degree-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/iterated-degree-production.md) | 用户指定：小 cube 不能重置的完整证明 |
| [calabi-yau-threefold-hodge-bounds-2/work/crepant-volume-recovery.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/crepant-volume-recovery.md) | 用户指定：精确源端 trace 与临界恢复 |
| [calabi-yau-threefold-hodge-bounds-2/work/normal-closure-source-transfer.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/normal-closure-source-transfer.md) | 用户指定：实际 norm 源端除子与 tau |
| [calabi-yau-threefold-hodge-bounds-2/work/minimum-degree-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/minimum-degree-production.md) | 最小选择子实际低 degree 映射 |
| [calabi-yau-threefold-hodge-bounds-2/work/normal-selector-feedback.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/normal-selector-feedback.md) | Chern 次线性估计 |
| [calabi-yau-threefold-hodge-bounds-2/work/selector-volume-deficit.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/selector-volume-deficit.md) | 实际 jet 点数与局部正性 |
| [calabi-yau-threefold-hodge-bounds-2/work/positive-hodge-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/positive-hodge-production.md) | 完整 Hodge 和的次线性估计 |
| [calabi-yau-threefold-hodge-bounds-2/work/nef-model-hodge-transfer.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/nef-model-hodge-transfer.md) | 小 ample 模型与源端 Picard 转移 |
| [calabi-yau-threefold-hodge-bounds-2/work/small-model-chern-bound.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/small-model-chern-bound.md) | 小 ample 模型上的 Euler–Chern 比较 |
| [calabi-yau-threefold-hodge-bounds-2/work/ruled-height-repair.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/ruled-height-repair.md) | 实际 quartic 全局分歧预算与 5740 常数 |
| [calabi-yau-threefold-hodge-bounds-2/work/orbifold-tensor-descent.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/orbifold-tensor-descent.md) | 实际源端 B 的 bigness 与 lct 体积比较 |
| [calabi-yau-threefold-hodge-bounds-2/work/normal-closure-local-constraint.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/normal-closure-local-constraint.md) | finite-smooth 区域的 lct 下界 |
| [calabi-yau-threefold-hodge-bounds-2/work/normal-closure-branch-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/normal-closure-branch-production.md) | 实际分歧、惯性与坏中心定位 |
| [calabi-yau-threefold-hodge-bounds-2/work/normal-closure-canonical-representation.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/normal-closure-canonical-representation.md) | 四源形式与群表示的实际范围 |
| [calabi-yau-threefold-hodge-bounds-2/work/normal-closure-volume.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/normal-closure-volume.md) | 普通 bounded-degree closure 不足的历史限制 |
| [calabi-yau-threefold-hodge-bounds-2/work/quotient-mmp-volume-transfer.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/quotient-mmp-volume-transfer.md) | 固定源反例及其准确适用边界 |
| [calabi-yau-threefold-hodge-bounds-2/work/transfer-threshold-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/transfer-threshold-production.md) | 已产生的 point-plane cleanup |
| [calabi-yau-threefold-hodge-bounds-2/work/quartic-threshold-ray.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/quartic-threshold-ray.md) | cleanup 几何与剩余曲线阈值 |
| [calabi-yau-threefold-hodge-bounds-2/work/transition-denominator-repair.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/transition-denominator-repair.md) | 先前 integral-Weil 提取，区别新 Corollary 1.4 使用 |
| [calabi-yau-threefold-hodge-bounds-2/work/source-prime-volume-descent.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/source-prime-volume-descent.md) | 实际 source-prime 单独 crepant 操作 |
| [calabi-yau-threefold-hodge-bounds/work/degree-one-normalization-base-obstruction.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/degree-one-normalization-base-obstruction.md) | 第一单元第一正规像与完整环的差；第四次自由性判据 |
| [calabi-yau-threefold-hodge-bounds/work/canonical-image-base-defect-bound.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/canonical-image-base-defect-bound.md) | 第四批次重读原基点体积缺口及 discrepancy 度数；未将该文高 Chern 的 Harris 估计移用于当前低 Chern 分支；新度数界另由 RR 推出 |
| [calabi-yau-threefold-hodge-bounds-2/work/jet-adjoint-section-field.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/jet-adjoint-section-field.md) | 当前完整 adjoint residue 与 canonical 字段等式 |
| [calabi-yau-threefold-hodge-bounds-2/work/elliptic-excess-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/elliptic-excess-production.md) | 旧／新点数、二十点删除与允许字段变全 |
| [calabi-yau-threefold-hodge-bounds-2/work/nonextracting-field-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/nonextracting-field-production.md) | 有限群固定 adjoint ratios 的 packing 及任意中间点数条件 |
| [calabi-yau-threefold-hodge-bounds-2/work/low-degree-canonical-core.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/low-degree-canonical-core.md) | generic canonical map 与 degree-one trace 的历史范围 |
| [calabi-yau-threefold-hodge-bounds-2/work/ruled-target-production.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/ruled-target-production.md) | 新 retained 四次字段是 ruled-target 生产的前提 |
| [calabi-yau-threefold-hodge-bounds-2/work/jet-adjoint-excess-control.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/jet-adjoint-excess-control.md) | 不同 reserve-186／二十一点删除版本的计数区别 |
| [calabi-yau-threefold-hodge-bounds-2/work/elliptic-canonical-cover-constraint.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/elliptic-canonical-cover-constraint.md) | 旧三次字段的 fixed-divisor 约束不排除新 identity 字段 |

## 已发表与原始文献

| 来源 | 精确使用 |
| --- | --- |
| [Caucher Birkar — Geometry of polarised varieties](https://www.numdam.org/item/10.1007/s10240-022-00136-w.pdf) | Corollary 1.4, printed p. 51; proof p. 88 in published version；Uniform birational multiple for every big integral divisor on (X,0); independent of branch lct |
| [Mircea Mustata — IMPANGA lecture notes on log canonical thresholds](https://www.impan.pl/~pragacz/mustata1.pdf) | Property 1.18, p. 11；Local lct at least reciprocal ordinary multiplicity |
| [Janos Kollar — Flops](https://doi.org/10.1017/S0027763000001240) | Theorems 2.4 and 3.5；Smooth Cartier flop and effective directed termination |
| [Ein, Lazarsfeld, Mustata, Nakamaye, Popa — Asymptotic invariants of base loci](https://www.numdam.org/item/10.5802/aif.2225.pdf) | Theorem A/B; nef-big case；Zero asymptotic valuation of nef-big divisors |
| [Ein, Kuchle, Lazarsfeld — Local positivity of ample line bundles](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf) | Theorem 3.1；Inherited local positivity input; original theorem checked |
| [Oliver Kuchle — Multiple point Seshadri constants and the dimension of adjoint linear series](https://www.numdam.org/article/AIF_1996__46_1_63_0.pdf) | Theorem 1.1；Finite-multipoint inherited positivity input |
| [Osamu Fujino — Effective base point free theorem for log canonical pairs—Kollar type theorem](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf) | Theorem 1.1 and Remark 1.2；Inherited uniform 1536 multiple |
| [Edward Bierstone, Pierre D. Milman — Functoriality in resolution of singularities](https://arxiv.org/pdf/math/0702375) | §1.1、Theorem 1.3、admissible blowing-up 的定义；主化由光滑中心吹起组成，并在原理想为单位的开集保持同构 |
| [Jie Liu — Note on quasi-polarized canonical Calabi-Yau threefolds](https://arxiv.org/pdf/1809.00481) | Theorem 1.2; Lemma 2.1(2), arXiv v1 pages 1-3；Original source $\lvert4H\rvert$ freeness and integral Cartier ample descent; does not apply to the non-CY point blowup |
| [Arnaud Beauville — L'application canonique pour les surfaces de type general](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf) | Theorem 5.5 and Remark 5.6(1), Inventiones Math. 55 (1979), printed pp. 137-138；Birational canonical volume and actual image degree at least 3p_g-7; original fixed part is permitted |
| [Yujiro Kawamata — On effective non-vanishing and base-point-freeness](https://arxiv.org/pdf/math/0003169) | Proposition 4.2、证明及 Theorem 3.1；原 CY 完整一般成员 lc，及独立点模型阈值的证明改写 |
| [Yujiro Kawamata — Subadjunction of log canonical divisors II](https://arxiv.org/pdf/alg-geom/9712014) | Theorem 1（PDF p. 1）、证明中的微扰（PDF p. 4）；独立阈值附录的最小 lc 中心 |
| [Igor Reider — Vector bundles of rank 2 and linear systems on algebraic surfaces](https://annals.math.princeton.edu/1988/127-2/p04) | Annals of Mathematics 127 (1988), 309–316，DOI 10.2307/2007055；书目信息核对 |
| [Robert Lazarsfeld — Lectures on linear series](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.LLS.pdf) | Theorem 2.1(i)，PDF p. 7；§4 的完整证明，PDF pp. 22–23；Reider 两个基点例外及 adjunction 奇偶性 |
| [Robert Lazarsfeld — A short course on multiplier ideals](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf) | Definition 1.3、Theorems 2.2–2.3、Remark 3.16；消失、乘子理想与相同整闭包的基理想 |

Birkar 的新使用是 Corollary 1.4 对 **原 CY 上任意整 big 除子** 的结论，不是误将 Theorem 1.1 的 nef 假设删除。令 CY 边界为零、辅助伪有效除子为零，统一整数仅依维数；它不依赖分歧阈值。这一点使新源端构造的指数计算保持显式。

所有对源端体积的比较都涉及实际完整线性系；只在证明里比较其解消上的子系列，未将子系列的小 moving cube 当成新 CY 最小体积。

