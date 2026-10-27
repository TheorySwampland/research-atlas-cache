# Primitive detection

- **目标：** 判定 [Physics Atlas #39 的完整 RC 命题](../../problem.md)，保留所有奇数 $q\ge3$、所有 $N\ge q$ 和完整复系数空间的量词。
- **路线：** 接续只读源单元的四系数 primitive 检测与投影幂行列式；优先一般性证明。
- **状态：** 研究进行中；完整 RC 尚未证明或反驳。
- **一句话结论：** 已将四系数商的全部 universal-vector 缺陷压缩到末两层，且 common annihilator 的分解只有两条可能的对角线；剩余 levelness 是一个明确的一次 Cartan 映射的单射性。

## Provenance

源单元固定于 [`6a5d7c246b392972ddbc4c51fea1fe70cc464d35`](https://github.com/ACACIA0047/syk-r-concentration/tree/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2)。当前尝试只写本目录。题面及源仓库均按只读处理。

本轮遵守源入口的一般论证要求，没有开展有限 $(q,N)$ 枚举或数值秩证书。来源、依赖和尚未重新核验的旧结论见 [source.md](source.md)。

## Result

[成果入口](output/RESULT.md) 汇总本批结果与剩余缺口。

- [Cartan 两层归约](work/two-layer-reduction.md)：全部 polynomial degree 的同调支撑、两条 exterior Betti 对角线及一次映射判据。
- [Symplectic 核丛](work/symplectic-kernel-bundle.md)：精确 socle–section 同构、rank、第一 Chern 类和严格负斜率公式；实际满秩和半稳定性尚待证明。
- [符号恒等式检查](check/identity.py) 及 [结果](check/identity.json)：Euler 和斜率公式的全参数代数核验。

