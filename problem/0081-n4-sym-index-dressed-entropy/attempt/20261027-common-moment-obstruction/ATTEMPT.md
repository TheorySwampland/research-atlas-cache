# Attempt

- **目标：** 判定第 81 题精确带符号 SU(N) 超共形指数的局部系数熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 保留完整源与实际复轮廓，解析研究有限位移的精确能量、有限个低阶矩中的非凸性及原始系数转移。
- **状态：** 第八批解析推导已完成。未追求新的数值界；原始熵命题仍未解决。
- **一句话结论：** 在固定严格内域半径的整个物理相位环面上，得到集体轮廓总变差压力的精确变分表示，并把非凸性归入有限个低阶矩，其余部分严格凸且极值测度唯一。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。只写当前尝试目录；[problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，当前核对后仍采用 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。本批开始读取的目标 main 为 `849c61edd004718203a1bf4169d22a1facb213b1`，发布保留并行提交。

优先阅读 [第八批报告](output/eighth-continuation.md)、[精确轮廓压力证明](work/analytic-collective-contour-pressure.md)、[严格凸纤维与密度证明](work/analytic-fiber-reduction.md) 及 [来源与限制](work/analytic-contour-source.md)。

## Current result

在任意紧的严格收敛半径域，允许全部四个物理相位，并取严格位于对数 Fourier 管域内的闭步长区间。完整第一谐波集体图形轮廓保持行列式与原积分的同伦类。移除 Haar 碰撞对数后，精确配对能量是统一实解析核，不需要源截断或 Taylor 上界。

令 $\mathcal T_N^\xi$ 为该轮廓上的完整总变差，$V_\xi$ 为精确测度能量的上确界，则解析证明给出
\[
 |\mathcal I_N|\le\mathcal T_N^\xi
 \le|\mathcal C|^{-1}e^{N^2V_\xi+KN},\qquad
 N^{-2}\log\mathcal T_N^\xi\longrightarrow V_\xi,
\]
并在上述紧参数集上一致成立。原 SU 标量、配对对角项、Jacobian 与经验第一矩的平滑误差全部保留。

统一 Fourier 衰减允许只增加有限个低阶矩的二次项就使负能量严格凸。每个内部矩向量都有唯一纤维极值测度和定量稳定性；凸对偶取到唯一乘子，剖面为 $C^1$。正确的自洽势给出该极值测度的 Herglotz 二次方程与连续密度。由此得到精确的有限维外层优化，但纤维值仍是尚未求出的无限维凸问题，不能称为原题已经有限计算解决。

## Scope

上述全相位结论是**结构定理**，不是已求值的全相位引力比较。精确压力是该变形轮廓的总变差压力，不能作为带符号指数下界。原始系数窗口仅得到尚未求值的解析上界判据；下界、匹配渐近与原定极限次序的完整控制仍然缺失。

对数 Fourier 管域也不能直接扩大为整个无极点域：额外向量零点的对数奇性需要另证。

## Verification

本批提供完整解析证明，不新增数值优化、相位网格或算例证书。推导内部核对了配对因子、SU 对角抵消、经验参数平滑、凸化符号与 Herglotz 方程的常旋转项；未声称形式化验证或外部独立复核。旧数值证书保持原样，未重跑。

## History

[累计报告](output/report.md)、[第三批](output/signed-continuation.md)、[第四批](output/fourth-continuation.md)、[第五批](output/fifth-continuation.md)、[第六批](output/sixth-continuation.md) 与 [第七批](output/seventh-continuation.md) 保留既有结果及其适用域。尤其第七批的局部数值界没有被宣称推广到整个相位环面，原全半径取模障碍也未被新的结构定理推翻。

## Continuation

原始全区域系数窗口熵等式仍未证明或反驳。下一阶段应解析控制精确凸剖面、原始带符号系数或额外零点的完整乘积分解，而不是继续优化局部数值上界。任何进一步推论均须区分总变差与带符号积分，以及结构性全相位表示与已经完成的熵比较。
