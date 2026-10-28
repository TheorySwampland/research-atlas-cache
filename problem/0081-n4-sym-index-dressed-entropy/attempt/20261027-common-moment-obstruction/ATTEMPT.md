# Attempt

- **目标：** 判定原始带符号 SU(N) 超共形指数的全区域 dressed 系数窗口熵命题。
- **路线：** 以完整 signed 数组、宏观 Newton 秩与源插入阶为对象，解析控制真实可忽略贡献及剩余非抵消；保留原四电荷、全部源和实际 Gaussian 范数，不以规范总变差替代下界。
- **状态：** 第十五批检测量结果与独立的源插入阶解析接续均已记录；原始熵等式仍未解决。
- **当前结论：** 精确消除全部剩余标量极点的有限 Laurent 乘子有宏观位移障碍；另一方面，任意 o(N²) 次正则源插入的完整贡献可整体删除，不改变上下窗口熵与实际局域化范数的正压力，且与宏观秩选择及整个 x=1 主部扣除兼容。

## Entry

开始日期：2026-10-27；更新日期：2026-10-28。只写当前 attempt；[problem.md](../../problem.md) 只读。源仓库只读，内部代数输入固定于 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。

源插入路线从 `57ace64969e6f33862352ec3d7a16ea15819d31a` 开始，发布前已读取并保留 `4168aa9ad2f1f32536120a44357c63ca070012b4` 中的并行第十五批。为避免覆盖并行编号报告，新增报告采用 [source-insertion-continuation.md](output/source-insertion-continuation.md)；其中证明保留独立起草时的 Fifteenth 标记，详见 [来源记录](work/source-insertion-source.md)。

当前两条接续入口为 [源插入阶报告](output/source-insertion-continuation.md) 与 [第十五批检测量报告](output/fifteenth-continuation.md)。此前 [第十四批](output/fourteenth-continuation.md) 的无极点检测量及 [第十三批](output/thirteenth-continuation.md) 的 Newton 分解、单位极点消除均保留。

## Source-insertion result

写 f_m=x^m+g_m、g_m=(1-x^m)h_m，并始终取 q=xuv/p。在正则源指数中每个 g_m 前只加一次辅助标记 w，定义 I_{N,r}=[w^r]I_N(w)。w 不作 Adams 替换；r 是插入次数，不是物理电荷、Adams 总阶或一个新理论的 fugacity。w=1 才给出原始 SU(N) 指数。

精确保留纯标量参考积分及 r! 后，在原始标量和横向电荷 O(N²) 范围内，r=o(N²) 的完整阶数贡献有
\[
 \log\|I_{N,r}\|\le O(N)+O\bigl(r\log(N^2/r)+r\bigr).
\]
因此任意 R_N=o(N²) 的整个 r<R_N 数组都只有 exp[o(N²)] 的系数增长。删除它保持原题 s_-、s_+，包括全部整数秩、窗口加一和先取秩极限再缩窗。固定小比例 epsilon 的归一化误差为 O(epsilon log(e/epsilon))，无需假设 signed 余项随 cutoff 单调。

估计也控制实际标量 Gaussian 系数范数的完整电荷尾部。标量卷积对每个非负位移一致，横向指数权重全部保留。因此其两个正压力包络在紧的正强度、有限中心和严格横向化学势参数集上一致不变；不声称可能为负的 raw Gaussian 压力处处相等。

[完整证明](work/source-insertion-entropy.md) 不作数值优化，不截掉源模式。正性只用于纯标量参考上界，不能产生 signed 下界。

## Joint rank and insertion reduction

Marked Newton 核 B_ell(w)=sum_r B_{ell,r}w^r 在每个原始横向系数上仍为标量多项式。固定 r 不一定具有整数系数；物理 w=1 合并后的核才沿用整数性。

新的阶乘估计在任意 Newton 秩层选择中仍成立，包括宏观 ell。反演及整个 x=1 主部投影各自仅增加 O(N log N) 的二次电荷对数代价，重叠项已明确控制。联合余项为
\[
 \mathcal R_{N,J,R}=(1-\operatorname{PP}_{x=1})(1-x)
 \sum_{\ell=J}^{N}\frac{\sum_{r\ge R}B_{\ell,r}}{(x;x)_{N-\ell}}.
\]
J_N=o(N)、R_N=o(N²) 时它保持原始两个局部窗口率与 Gaussian 正压力包络。也可先保留 ell>=delta N、r>=epsilon N²，在原定秩/窗口极限后令两个比例趋零，任意次序均恢复原率。

标准 Hall--Littlewood 有限秩公式把 B_ell(w) 识别为完整 singlet 因子乘以长度为 ell 的分拆子空间上物理代入算子的对角迹。二次横向截断只需 exp[O(N)] 维的对称函数空间，但这不保证迹项小或不会抵消。[联合证明](work/joint-rank-source-reduction.md) 明确区分这些结论与未建立的物理下界。

## Concurrent detector result retained

第十五批使用原模型双标量切片证明：完整数组在所有非平凡标量根处的各层主部均实际非零。对删除低 Newton 层、整个 x=1 主部及有效秩不超过 r 的主部后之余项 S_{N,J,r}，0<=J<=r<=N-2，其最小标量分母恰为
\[
 E_{N-r-1}(x)=\prod_{a=2}^{N-r-1}(1+x+\cdots+x^{a-1}).
\]
当 r=o(N) 时该批指定删项保持原始窗口熵及正 Gaussian 压力。但任何完整清除该余项极点的非零有限四变量 Laurent 多项式 W 均须满足
\[
 E_{N-r-1}\mid W,\qquad
 \operatorname{width}_xW\ge (N-r-1)(N-r-2)/2.
\]
等号可达，乘子范数为 (N-r-1)!，但次二次范数代价不等于局域标量位移。该路线的通用短位移优化已被排除。

[逐层非零性](work/two-scalar-pole-persistence.md)、[尖锐检测量定理](work/optimal-scalar-detector-width.md) 和 [该批来源记录](work/scalar-detector-source.md) 均不修改。第十四批的 ||D_m||_1=2^(m-1) 已由该并行批修正为 <=，安全检测下界不变。

本次源插入删项不是有限 Laurent 乘法，故不与上述障碍矛盾；也未将其最小分母结论自动移植给新的 source-truncated 余项。保留必要极点的局域功能、特殊电荷消失、微分操作和误差受控的近似滤波仍非该障碍所排除。

## Scope and record

**原始熵等式仍未证明或反驳。** 尚无联合宏观 signed trace 的匹配渐近、目标 Gaussian 范数下压力或横向独立切线控制。一个宏观秩项、分拆对角项、源阶项或非零极点层都不能替代完整合并后的下界。

正则多项式部分和非平凡标量相位仍保留。广延插入数迫使二次电荷范围内存在广延数量的有界 Adams 指标插入，但这只是支持条件，不能用来删除其他模式。完整单位极点论证没有假定可推广到正的 twisted scalar 测度。

本接续只作解析推导，没有数值界优化、采样算例、旧证书复跑或外部独立复核；不声称形式化验证。先前报告、证明及程序均保持原样。相关标准公式与新推导在各自来源文件中区分。

## History

[第十三批](output/thirteenth-continuation.md)、[Newton 分解](work/newton-rank-assembly.md)、[熵不变性](work/newton-macroscopic-entropy.md) 与 [第十二批](output/twelfth-continuation.md) 保留完整单位极点、低秩层及根单位浅层消除。

[第十一批](output/eleventh-continuation.md) 的局域 Laurent 检测和 [第九批](output/ninth-continuation.md) 的 signed 范数充分判据仍是下界工具，均不要求先消除全部极点。[第十批](output/tenth-continuation.md)、[第八批](output/eighth-continuation.md) 的轮廓总变差结论仍按原适用域保留，未改称 signed 下界。[累计报告](output/report.md) 与更早各批的数值证书不变。

## Next

直接研究同时具有宏观 Newton 秩和 N² 级正则源插入的完整 signed trace，控制其必要极点、正则部分及目标电荷集中。局域功能应保留必要极点或具有另行证明的近似误差，不再寻找短位移的通用精确消极点乘子。实际下界必须来自完整原始系数，而非孤立迹项、边界非零或总变差下率。
