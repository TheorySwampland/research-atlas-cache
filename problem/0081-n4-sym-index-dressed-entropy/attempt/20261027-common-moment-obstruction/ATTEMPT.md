# Attempt

- **目标：** 判定第 81 题精确带符号 SU(N) 超共形指数的局部系数熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 在完整取模方法障碍之后，用固定第一 Fourier 矩的凸对偶、全模式矩稳定性和实际复轮廓控制相位抵消。
- **状态：** 第五批已完成。连续相位盒与全第一矩区间的精确证书运行 PASS；原始命题仍未解决。
- **一句话结论：** 同一四维物理相位盒内，实压力被夹在 2.06147 与 2.06176 之间；高能测度的完整虚力平方大于 16，实际带符号积分的认证压力改进提高到 $8\times10^{-5}$。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。只写当前尝试目录；上两级的 [problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，采用固定提交 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。

优先阅读 [第五批报告](output/fifth-continuation.md)、[完整证明](work/fiber-dual-force.md) 和 [来源与限制记录](work/fiber-dual-source.md)。

## Current result

保留 $P=e^{-1/17}$、$Q=e^{-50/17}$、$X=e^{-1}$，四个独立物理相位分别满足
\[
|\alpha-0.3209109977740863|\le10^{-6},\qquad
|\beta_j+1.6732632256093569|\le10^{-6},
\]
并始终取 $q=x_1x_2x_3/p$。完整实能量压力 $V$ 满足
\[
2.06147<V(\omega)<2.06176.
\]
任意实际测度若 $E\ge2.06$，则 $|z_1|\in[0.923,0.938]$ 且完整虚力平方 $L>16$。实际有限秩指数满足
\[
|\mathcal I_N(\omega)|\le
\exp\{N^2[V(\omega)-8\times10^{-5}]+187N+185\},\qquad N\ge2.
\]
相应统一数值上界为 $2.06168$。实压力下界不能转述为带符号指数下界。这些是固定模长的 canonical 界，不是原始系数窗口的新界。

有限凸对偶的精确配方与其向完整固定第一矩问题的收敛已证明。23 个 48 阶有理对偶多项式由连续区间证书验证；1000 个第一矩区间覆盖全部可能值。独立的 254 阶非负 Jackson 核混合给出实压力下界，且高阶矩严格为零。

## Verification

[验证程序](script/fiber_dual_certificate.py)、[整数输入](script/fiber-dual-data.json) 与 [运行输出](output/fiber-dual-certificate.json) 均已保存。程序重新计算完整物理源的有限头部并解析控制无限尾部，检查既有 `interval_source.py` 的 Git blob SHA。执行：

```sh
uv run --no-project python script/fiber_dual_certificate.py
```

全部证明判断使用整数、有理数、整数平方根与向外舍入区间；浮点探索仅用于生成候选。解析轮廓定理仍是明确标识的继承输入。

## History

前三批的取模障碍、任意秩依赖半径控制、显式电荷邻域和初始抵消结果保留于 [累计报告](output/report.md) 与 [第三批报告](output/signed-continuation.md)。第四批的唯一固定第一矩优化、力稳定性及一维归约保留于 [第四批报告](output/fourth-continuation.md) 和 [fiber-pressure-rigidity.md](work/fiber-pressure-rigidity.md)。既有证明与证书未被删除。

第五批使用凸对偶余项直接约束全部高能测度，不把真实实平衡的密度公式强加到近极大测度或带虚力惩罚的优化器上。先前全半径取模障碍及源第 61 批的单全局曲率障碍仍在各自适用范围内成立。

## Continuation

原始全区域系数窗口熵等式尚未证明或反驳；完整系数上界基准 $8.133312$ 未改变。固定模长、局部物理相位盒的结果距离引力 canonical 目标约 $0.306827$ 仍远。下一步应把已认证的高能矩定位用于有限位移的方向性或终端轮廓能量估计，并补齐整个物理相位域，而不是把小步长改进误认为原题已经解决。
