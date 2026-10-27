# Primitive detection

- **目标：** 判定 [Physics Atlas #39 的完整 RC 命题](../../problem.md)，保留所有奇数 $q\ge3$、所有 $N\ge q$ 和完整复系数空间的量词。
- **路线：** 接续只读源单元的四系数 primitive 检测与投影幂行列式；优先一般性证明。
- **状态：** 已推进十批一般性研究，最新一批为 2026-10-28；完整 RC 尚未证明或反驳，未新增完整 RC 参数范围。
- **一句话结论：** 已证明超临界范围内全部相邻投影幂像的同权重直和分解，并在实际三簇退化点得到精确的一阶秩增益；固定算子的更高次数潜在核被缩到显式中心化分拆理想。实际 pencil 的一阶被迫核、完整二阶商及固定目标检测的局限也已明确。临界二阶法向、rectangle 允许性与完整 RC 仍待解决。

## Provenance

源单元固定于 [`6a5d7c246b392972ddbc4c51fea1fe70cc464d35`](https://github.com/ACACIA0047/syk-r-concentration/tree/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2)。当前尝试只写本目录。题面及源仓库均按只读处理。

本轮遵守源入口的一般论证要求，没有开展有限 $(q,N)$ 枚举或数值秩证书。来源、依赖和尚未重新核验的旧结论见 [source.md](source.md)。

## Result

[成果入口](output/RESULT.md) 汇总本批结果与剩余缺口。

- [Cartan 两层归约](work/two-layer-reduction.md)：全部 polynomial degree 的同调支撑、两条 exterior Betti 对角线及一次映射判据；明确保留源 top injection 假设。
- [Symplectic 核丛](work/symplectic-kernel-bundle.md)：精确 socle–section 同构、rank、第一 Chern 类和严格负斜率公式；实际满秩和半稳定性尚待证明。
- [实际辛线 pencil](work/symplectic-line-pencil.md) 与 [常数块单射定理](work/symplectic-line-base.md)：将 levelness 归约为明确的三行映射，证明所有 $s\ge2$ 的常数块泛型单射，并保留真实系数约束。
- [Gram 方法障碍](work/line-pencil-gram-obstruction.md)：证明单一标量判据的局限；第六批以保留分组信息的秩纤维论证排除了全部公共常数核，一次核障碍仍在。
- [投影幂插值](work/projected-power-interpolation.md)、[精确两簇核](work/projected-power-two-cluster.md) 与 [一阶法向障碍](work/projected-power-normal-order.md)：给出非零作用公式、全部两簇核、泛型秩下界及该特化处一阶补秩的限制。
- [Weighted lowering](work/weighted-lowering.md)、[完整一阶法向映射](work/projected-power-first-normal.md) 与 [奇偶转移](work/projected-power-parity-transfer.md)：精确法向秩、实际非零扰动子式，以及对每个 $p\ge2$ 严格优于全部未扰动两簇特化的秩界；仍有非零残余核。
- [Rectangle 算子](work/projected-power-rectangle-operator.md)：通过 resultant 精确消去补集权重，在整个 distinct locus 上将实际限制的核识别为 $\ker\Psi_p$；其单射性仍待证明。
- [临界偶通道检测](work/critical-even-detection.md)：取 base-image 商之前的双系数检测与 Catalan 余维界，以及实际商上的满 evaluation 开集；两种结论的作用范围分别保留。
- [固定算子的次数带](work/projected-power-degree-band.md)：对每个 $p\ge2$，证明总次数 $d\le\lceil p/2\rceil$ 上单射；剩余核可限制为更高次数的平移不变输入。
- [Weighted lowering 幂](work/weighted-lowering-power.md) 与 [奇数族二阶法向映射](work/projected-power-second-normal.md)：包含像消去项的完整分块、同一个解析方向上的符号秩，以及明确的剩余类型。
- [实际商的源复杂度界](work/pencil-source-border.md)：共享同一个 base 的联合 incidence 排除了低原子 border-rank 公共核，并对整个实际 pencil 的独立一次核源直线给出限制。
- [普通对称乘法的障碍](work/rectangle-symmetrization-obstruction.md)：证明实际协变族不经该乘法因子化；另给出单射的中心取值比较映射，保留它与实际算子的未闭合区别。
- [符号恒等式检查](check/identity.py) 及 [结果](check/identity.json)：Euler、斜率、维数余量和法向消失阶公式的全参数代数核验。
- [二阶系数检查](check/second_normal.py) 及 [结果](check/second_normal.json)：在两个独立不定元中核验实际二阶代表与旧像的系数和非零行列式，不代入任何有限参数值。
- [加权降算子的泛型秩](work/weighted-lowering-generic.md)：经实际转置和一般配置标准形，应用已发表 Cox–Nagata 定理得到各幂的精确格路公式；满射范围扩至 $N\ge3j-k$，并确定奇数族完整二阶泛型秩。
- [实际 pencil 的秩分层](work/pencil-rank-profile.md)：排除整个非临界公共核，允许非临界分量任意复杂度的柱状排除，以及整个 pencil 在三个大坐标子空间上的单射。
- [中心化与子判别式向量](work/projected-power-centered-witnesses.md) 和 [完整字符串单射](work/projected-power-string-injection.md)：三族精确非核见证、最高权次数达到二次量级、反射的高总次数带，以及不重复计算同次数的显式秩界。

- [有序分组 Gram 与完整非临界消元](work/pencil-ordered-gram.md)：全部实际公共常数核消失、整个 pencil 在完整非临界源上单射，以及剩余临界偶源的精确向量丛判据。
- [同次数最高权重数](work/projected-power-same-degree.md)：子判别式与二次中心量的双指标族形成三角评价，在单个最高权次数中给出线性增长的独立像，并传播到完整字符串。

- [子判别式代数](work/projected-power-subdiscriminant-algebra.md)：全部满足源次数约束的非纯子判别式单项式像独立；同一显式次数中可检测随参数平方根指数增长的重数。
- [全阶簇约化与双碰撞](work/projected-power-all-order-cluster.md)：给出全部实际核方程、明确谱过滤、超临界 projected-power 单射，以及精确二次分裂和剩余商空间判据。

- [最高 primitive 缩减](work/pencil-top-primitive.md)：同一实际 pencil 排除所有较低临界 Lefschetz 层；独立保留的 primitive 二形式系数对在未投影目标中，其最小多项式核次数至少为 $s$，但商目标上的一次核仍待处理。
- [固定乘子空间](work/projected-power-multiplier-sector.md)：补齐纯 $H$ 幂；对每一个固定中心幂和乘积证明整个受限单项式族的实际像独立，并给出奇次数的平方根指数重数族。
- [强 Lefschetz 阈值](work/projected-power-strong-lefschetz.md)：实际 degree-$a$ projected power 在 $N\ge3a-1$ 时全部幂均具有最大秩；$2a\le N\le3a-2$ 时任何 primitive 元都不可能具有此性质。临界 primitive 子空间与乘法核的交仍未确定。
- [Primitive Frobenius 与双碰撞方阵](work/projected-power-primitive-frobenius.md)：证明一般 primitive Frobenius 形式非退化、精确直和分解，以及消去整个 odd source 后的更小方阵与原三项碰撞判据等价。
- [辛二形式幂的精确核](work/symplectic-power-kernel.md)：单个二形式的 $s$ 次幂作为临界系数时，generic 核维数恰为 $\binom{6s+2}{2s-2}$；这是该受限构造族的障碍，不是完整临界系数空间的反例。

- [精确核协变](work/pencil-kernel-covariant.md)：由明确的 singular nonsymmetric Jack polynomial 构造实际 Boolean 核，再以多项式方式延拓到完整辛二形式空间；raw pencil 的唯一 right minimal index 恰为 $2s$。
- [投影幂的被迫核](work/projected-power-forced-kernel.md)：对所有 $N\ge2a$ 精确计算 $L^cg$ 的 generic 核或像；所有二次及更高幂的 $L^cg^k$ 均具有环境最大秩。
- [实际簇系数与同权重平移](work/projected-power-cluster-coefficient.md)：证明实际 $H$ 及 $f_B^2H$ 的全幂最大秩，保留 $H,G,J$ 的同一权重关系；给出临界环境 annihilator 向 $h^\perp$ 的精确正合列及剩余图像斜率。
- [奇次幂和的正定压缩](work/projected-power-odd-compression.md)：通过实际有限变量评价与 Hall 配对，证明受限 duplicated Schur-Q 族的联合单射；给出随参数指数增长的检测空间和合法的次数提升，明确不将这些向量称为最高权向量。

- [实际核核心与 secant 锥](work/pencil-kernel-core.md)：对任意预先给定、维数不超过显式指数规模阈值的最高 primitive 子空间或闭锥，证明同一 base 下整个实际 pencil 的检测；排除 raw 协变的完整 $2s+1$ 维核心，给出进一步商丛和全局协变 border-rank 下界。
- [平衡 primitive 配对](work/projected-power-balanced-frobenius.md)：证明全部允许的 $L^cg^k$ 平衡配对泛型非退化，给出精确两簇 signature 和实际目标直和；第一幂配对对每个非零实 primitive 乘子均不定，不能被当作正定形式。
- [再次缩减双碰撞方阵](work/projected-power-collision-reduction.md)：证明同权重 $L^2J\,P_{q-1}$ 与 $G\,P_q$ 联合独立，严格消去整个最低偶源，保留所有源修正；剩余源为 $P_{q+1}\oplus LP_q$，并给出实际簇系数的精确强制核和辅助逆。
- [完整低次数带的正实性](work/projected-power-stable-accretivity.md)：在全部幂和模式上证明统一 $1/8$ 范数下界，检测整个 $d\le p-1$ 次数带及其完整字符串；下一次数有显式检测超平面，剩余核至多一维。

- [全部相邻投影幂的直和](work/projected-power-consecutive-decomposition.md)：用同一实际权重见证和完整 Vandermonde 行列式证明 $N\ge3q$ 的联合分解；给出整个 primitive 商的坐标，并使碰撞残余目标沿共同平移保持固定。
- [实际三簇点的完整一阶法向](work/projected-power-three-cluster-normal.md)：确定全部特化核、正的一阶秩增益和精确奇偶边界组合；最高 bare 扇区的完整一阶导数为零，下一步是其正确二阶法向。
- [最高权评价缺陷](work/projected-power-highest-evaluation.md)：在较大统一次数范围内，用中心化评价理想精确描述潜在核，给出小分拆数上界、显式 Hall 检测空间和完整字符串；下一次数的单条候选核线仍保留。
- [实际 pencil 的法向与饱和商](work/pencil-normal-saturation.md)：证明固定 base 下的一阶被迫核及完整二阶类，给出一般 base 吸收固定小维目标检测空间的定理；辅助五圈检测不能直接下降到实际商。
- [三簇法向标量检查](check/collision_normal.py)及[结果](check/collision_normal.json)：在 $\mathbb Q(q)$ 中核验十个通参数恒等式，没有有限参数代入或数值秩计算。

下一步的精确目标、依赖关系及已排除的方法见 [continuation.md](work/continuation.md)。

