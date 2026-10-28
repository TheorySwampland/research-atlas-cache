# Attempt

- **目标：** 判定原始带符号 SU(N) 超共形指数的全区域 dressed 系数窗口熵命题。
- **路线：** 以完整 signed 数组及其宏观 Newton 余项为对象，解析控制非平凡标量根的已合并贡献与原始电荷局域化；不以总变差代替 signed 下界。
- **状态：** 第十五批解析接续完成。精确消极点检测量的局域性问题得到尖锐否定结论；原始熵等式仍未解决。
- **当前结论：** 所有非平凡标量根的每一层主部均非零。删去低 Newton 层、整个 x=1 主部及全部有效秩不超过 r 的主部后，最小分母恰为 E_{N-r-1}。当 r=o(N) 时这些删除不改变原始熵，但任何完整消极点的有限 Laurent 插入仍需 (1/2+o(1))N² 的标量位移宽度。

## Entry

开始日期：2026-10-27；本批日期：2026-10-28。只写当前 attempt；[problem.md](../../problem.md) 保持只读。源仓库只读，原有限头迹等证明输入继续固定于 fa83ee2114784bf15feb4deebdc192b9a7d71d37。

本批实际起点为远端 main 的 520d11a71d31f4ead628c40173cb1fea976e5cc1，其中已包含第十四批。优先阅读 [第十五批报告](output/fifteenth-continuation.md)、[全部极点层的非零性](work/two-scalar-pole-persistence.md)、[尖锐检测量定理](work/optimal-scalar-detector-width.md) 与 [来源及研究决策](work/scalar-detector-source.md)。

## Current result

对 N 的完整 Newton 余项，先删除 ell<J 的项，再删除整个单位标量极点，以及所有有效秩不超过 r 的非平凡根主部，0<=J<=r<=N-2。记剩余数组为 S_{N,J,r}，则其最小标量分母为
\[
 E_{N-r-1}(x)=\prod_{a=2}^{N-r-1}(1+x+\cdots+x^{a-1}).
\]
这是最小分母定理，而不只是一个形式公共分母。证明使用原模型双标量切片的精确公式，逐层给出非零的第二根单位系数；唯一例外情形由全秩符号公式处理。

当 r=o(N) 时，联合删除的原始系数范数在二次电荷范围内为 exp(o(N²))，并且实际标量 Gaussian 范数的误差也有次二次对数。所有重叠投影均已计入，所以两种原始窗口熵率以及正部 Gaussian 压力都保持不变。

但任何非零的有限四变量 Laurent 多项式 W，若要系数逐项地消除这个余项的全部标量极点，必须满足
\[
 E_{N-r-1}\mid W,\qquad
 \operatorname{width}_x W\ge
 \frac{(N-r-1)(N-r-2)}2.
\]
允许 W 混合另外三个原始电荷，也不能绕过此结论。等号由 E_{N-r-1} 达到。于是，现有熵不变删除范围内，不存在标量位移宽度 o(N²) 的通用精确消极点乘子。

最优乘子的系数范数为 (N-r-1)!，对数仍是次二次的，但所有标量位移在 N² 指数尺度上均无正的抑制率。精确 Gaussian 滤波公式显示，乘法会混合一个宏观长度的局域化中心区间；范数代价小并不等于原始电荷局域。

## Scope

本批关闭的是“用有限 Laurent 乘法精确清除完整余项的所有极点，同时保持 o(N²) 位移”这一类路线。没有排除保留极点的局域检测、依赖特殊电荷消失的论证、微分操作或具有另行控制误差的近似滤波。

实际非零层并不等于已经有黑洞尺度的下界。宏观主部与正则多项式部分的 signed 合并、目标 Gaussian 下压力、以及横向电荷的方向切线控制仍然缺失；原题未被证明或反驳。

## Record

双标量 U(N) 公式明确归于 Hatsuda 的既有精确结果；本批新增的是其对完整 Newton 核、逐层主部非零性及最小检测量的应用。未做数值界优化、算例或旧证书复跑，也未安排外部独立复核。解析证明不被称为形式化验证。

[第十四批](output/fourteenth-continuation.md) 中 ||D_m||_1=2^(m-1) 已修正为 <=；其安全转换界不变。[第十三批](output/thirteenth-continuation.md)、[Newton 分解](work/newton-rank-assembly.md)、[熵不变性](work/newton-macroscopic-entropy.md) 与 [第十二批](output/twelfth-continuation.md) 保留此前结果。本批只扩展其适用的联合删项并判定剩余分母的最小性。

[第十一批](output/eleventh-continuation.md) 的局域 Laurent 检测与 [第九批](output/ninth-continuation.md) 的 signed 范数充分判据仍是下界工具；它们并不要求先消除所有标量极点。其物理下界前提仍待完成。

## Next

应直接分析宏观 signed 极点与正则部分的完整合并，或构造保留必要极点的局域功能；不再把寻找短位移的通用精确消极点乘子当作待解的优化问题。任何目标下界仍须来自实际原始系数，而不能由边界切片非零、孤立留数或总变差下率替代。
