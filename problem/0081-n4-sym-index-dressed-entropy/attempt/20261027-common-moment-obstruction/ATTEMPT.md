# Attempt

- **目标：** 判定第 81 题精确带符号 SU(N) 超共形指数的局部系数窗口熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 从原始带符号系数出发，只在标量 dressing 方向作有限强度高斯局域化，以实际局域化范数的解析压力和切线控制恢复原定全序列窗口极限。
- **状态：** 第九批解析推导完成；未追求新数值界。充分判据及其几何目标已证明，物理压力的下界与切线条件尚未证明，原题仍未解决。
- **一句话结论：** 一个固定正强度的标量高斯惩罚即可唯一选出整条受支持 dressed 射线上的任一点；对实际 signed 系数，一项范数下界与八个方向的压力切线控制足以推出该点原始窗口熵等式。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。仅写当前尝试目录；[problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，本批核对后仍固定于 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。本批开始读取的目标 main 为 `f802f10e6314b149e809266a699cf88acc63b9a3`；第八批发布提交为 `6404f106d7e2a707c0c87227da5a28abf680b22a`。

优先阅读 [第九批报告](output/ninth-continuation.md)、[系数桥接定理](work/scalar-gaussian-coefficient-bridge.md)、[严格环面上的精确高斯滤波](work/scalar-gaussian-transform.md)、[dressed 射线的解析暴露](work/scalar-gaussian-dressed-ray.md) 和 [来源及边界](work/scalar-gaussian-source.md)。

## Current result

令 n=N²，只在 a₁ 方向局域化，保留另外三个原始电荷的独立参数：
\[
 G_{N,\tau}(u,\lambda)=\frac1{2n}\log\sum_a|c_N(a)|^2
 e^{-2\lambda\cdot a_\perp-2\tau(a_1-nu)^2/n},\qquad\tau>0.
\]
该量是原始 already-signed 系数的平方范数，不是 unsigned 态计数或规范被积函数的总变差。解析证明给出精确倾斜恒等式、凸性、尾控制，以及“一项全序列下界加八个方向的上切线条件”到原始窗口熵的充分定理。证明固定窗口后取所有整数秩极限，再缩小窗口，没有剔除零系数子序列。

在受支持射线 α_A=(A,3,3,0)，A≥4 上，固定比较几何的混合压力对任意固定 τ>0 都有唯一最大点 α_A，且
\[
 (u,\lambda)=(A,g,g,g),\quad g=\pi/\sqrt{15},\qquad
 \mathcal P_\tau=\pi\sqrt{15}/10,\quad
 \nabla\mathcal P_\tau=(0,-3,-3,0).
\]
若实际指数的局域化压力满足这些值和切线数据，则原始窗口熵等于 π√15/2。**这些物理压力假设本批尚未证明。** 几何上的唯一极值与系数桥接定理不依赖旧的小相位盒，但不能据此声称已完成全相位物理比较。

## Integral connection

局域化范数被精确表示成原始 SU(N) 指数在任意严格内域环面上的标量高斯 Fourier 滤波的 L² 范数，完整保留 q=x₁x₂x₃/p 与全部源项。另有精确的自相关表示和一维热方程恒等式。先对新增 Fourier 积分取模只会回到原 canonical 上界及一个显式代价，不会产生所缺的下界。

因此第八批的轮廓总变差压力极限仍只能作为相应上界输入，不能替代本批判据中的原始带符号范数下界。

## Verification

本批给出解析证明，未新增数值优化、采样算例、相位网格或小数上界。五项 Gaussian 指数、倾斜和热方程归一化恒等式另经精确符号代数核对；这不等同于形式化证明验证。未声称外部独立复核。旧数值证书保持原样且未重跑。

一般 Gaussian ensemble 与 supporting-parabola 原理是既有理论；本批不据为新发明。原仓库已有四电荷高斯强度趋于无穷的局域化公式；本批区别在于仅惩罚标量方向、强度固定、完整严格环面表示、全序列切线判据及其在受支持射线上的精确数据。

## History

[第八批](output/eighth-continuation.md) 保留精确轮廓总变差压力、有限维非凸外层与唯一凸纤维的解析结果。它们没有被改称为 signed 指数下界。

[累计报告](output/report.md)、[第三批](output/signed-continuation.md)、[第四批](output/fourth-continuation.md)、[第五批](output/fifth-continuation.md)、[第六批](output/sixth-continuation.md) 与 [第七批](output/seventh-continuation.md) 保留此前结果及各自适用域，既有证明与程序未删除。

## Continuation

下一项实质任务是对精确 filtered 指数证明局域化范数的下压力和方向切线控制，或找到能排除这些必要匹配数据的解析机制。不能用几何压力代替实际压力，不能用单个 scalar 方向的质量下界冒充另外三个电荷的定位，也不能把热方程恒等式及其未知初始数据当成已求解的渐近。原始全区域熵等式仍未证明或反驳。
