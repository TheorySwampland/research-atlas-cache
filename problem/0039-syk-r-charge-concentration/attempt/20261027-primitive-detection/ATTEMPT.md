# Primitive detection

- **目标：** 判定 [Physics Atlas #39 的完整 RC 命题](../../problem.md)，保留所有奇数 $q\ge3$、所有 $N\ge q$ 和完整复系数空间的量词。
- **路线：** 接续只读源单元的四系数 primitive 检测与投影幂行列式；优先一般性证明。
- **状态：** 本轮两批一般性研究已完成；完整 RC 尚未证明或反驳，未新增完整 RC 参数范围。
- **一句话结论：** 已证明 Cartan 缺陷只在末两层、辛线常数块在实际系数空间泛型单射，以及投影幂的精确两簇核和统一正比例秩下界；剩余实际 pencil 的一次核与行列式常数非零性仍未解决。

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
- [符号恒等式检查](check/identity.py) 及 [结果](check/identity.json)：Euler、斜率、维数余量和法向消失阶公式的全参数代数核验。

下一步的精确目标、依赖关系及已排除的方法见 [continuation.md](work/continuation.md)。

