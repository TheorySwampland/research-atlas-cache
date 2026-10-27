# Primitive detection

- **目标：** 判定 [Physics Atlas #39 的完整 RC 命题](../../problem.md)，保留所有奇数 $q\ge3$、所有 $N\ge q$ 和完整复系数空间的量词。
- **路线：** 接续只读源单元的四系数 primitive 检测与投影幂行列式；优先一般性证明。
- **状态：** 已推进五批一般性研究，最新一批为 2026-10-28；完整 RC 尚未证明或反驳，未新增完整 RC 参数范围。
- **一句话结论：** 已确定加权降算子各幂的泛型秩并再次严格改善奇数族二阶秩界；实际商的公共核被限制到临界偶分量占优的区域；固定算子新增二次增长的最高权次数族及完整字符串单射。完整 pencil 与行列式仍未解决。

## Provenance

源单元固定于 [`6a5d7c246b392972ddbc4c51fea1fe70cc464d35`](https://github.com/ACACIA0047/syk-r-concentration/tree/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2)。当前尝试只写本目录。题面及源仓库均按只读处理。

本轮遵守源入口的一般论证要求，没有开展有限 $(q,N)$ 枚举或数值秩证书。来源、依赖和尚未重新核验的旧结论见 [source.md](source.md)。

## Result

[成果入口](output/RESULT.md) 汇总本批结果与剩余缺口。

- [Cartan 两层归约](work/two-layer-reduction.md)：全部 polynomial degree 的同调支撑、两条 exterior Betti 对角线及一次映射判据；明确保留源 top injection 假设。
- [Symplectic 核丛](work/symplectic-kernel-bundle.md)：精确 socle–section 同构、rank、第一 Chern 类和严格负斜率公式；实际满秩和半稳定性尚待证明。
- [实际辛线 pencil](work/symplectic-line-pencil.md) 与 [常数块单射定理](work/symplectic-line-base.md)：将 levelness 归约为明确的三行映射，证明所有 $s\ge2$ 的常数块泛型单射，并保留真实系数约束。
- [Gram 方法障碍](work/line-pencil-gram-obstruction.md)：证明同一标量判据不能继续排除残余 pencil 的一次核，也不能排除常数公共核。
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

下一步的精确目标、依赖关系及已排除的方法见 [continuation.md](work/continuation.md)。

