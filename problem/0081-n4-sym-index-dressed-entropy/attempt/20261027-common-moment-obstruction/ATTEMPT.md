# Attempt

- **目标：** 接续第 81 题，判定精确带符号超共形指数的局部系数熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 用同一个有限 Fourier 矩见证闭合原 unitary 轮廓取模方法的全半径障碍，再把实平衡残差转化为保留相位的复轮廓估计中的定量亏损。
- **状态：** 第二批接续完成。任意随秩变化的半径、相位平均、显式四维邻域均已有统一有限秩证明；新增一份精确算术证书报告 PASS。带相位残差定理已证明，完整物理源的数值目标尚未认证。原命题仍未解决。
- **一句话结论：** 即使每个秩独立选择任意物理半径、并对相位与规范变量联合积分取模，基准射线上的优化估计仍有渐近下限 \(6.15327079>\pi\sqrt{15}/2\)；\(N\ge20000\) 时，在 \((5,3,3,0)\) 周围半径 \(10^{-3}\) 的四维立方体内，其与引力预测的缺口统一大于 \(0.01778\)，而新的平衡残差不等式为真正的相位抵消提供了可认证的有限矩目标。

## Entry

日期：2026-10-27，Asia/Shanghai。

题面为上两级目录中的 [problem.md](../../problem.md)，保持只读。源单元为 [n4-sym-index-dressed-entropy](https://github.com/ACACIA0047/n4-sym-superconformal-index/tree/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy)，冻结在提交 fa83ee2114784bf15feb4deebdc192b9a7d71d37。本尝试只写当前目录。

第一批已提交为 [b4165ca](https://github.com/ACACIA0047/research-cache/commit/b4165cae4231c12ba1b4e31d3fa1784c61e3373f)。当前报告保留第一批证明，并把当时明确留下的任意 rank-dependent 半径问题升级为本批的有限秩统一定理。

优先阅读 [累计报告](output/report.md)，或按以下顺序阅读第二批结果：

| 内容 | 文件 |
| --- | --- |
| 统一结论、秩阈值、显式邻域与系数窗口解释 | [adaptive-radius-window-obstruction.md](work/adaptive-radius-window-obstruction.md) |
| 完整 SU 一体项的统一吸收与 Jensen 下界 | [uniform-rank-radius-obstruction.md](work/uniform-rank-radius-obstruction.md) |
| 有限秩凸性、相位平均及 annular 比较 | [finite-rank-total-variation.md](work/finite-rank-total-variation.md) |
| 实平衡残差、中心化 Gram 条件及带相位估计 | [transport-residual-signed-bound.md](work/transport-residual-signed-bound.md) |
| 新的精确算术证书及输出 | [uniform_radius_certificate.py](script/uniform_radius_certificate.py)、[uniform-radius-certificate.json](output/uniform-radius-certificate.json) |
| 来源、继承结果及适用范围 | [source.md](source.md) |

第一批证明继续作为已认证输入：

| 内容 | 文件 |
| --- | --- |
| 有限矩见证与唯一全局最小值 | [common-moment-obstruction.md](work/common-moment-obstruction.md) |
| 非对称半径的凸性与对称化 | [radial-symmetry.md](work/radial-symmetry.md) |
| 原规范积分总变差的精确压力 | [total-variation-pressure.md](work/total-variation-pressure.md) |
| 固定内域半径的 Bernstein 排除定理 | [interior-radius-obstruction.md](work/interior-radius-obstruction.md) |
| 两份原始算术证书 | [certificate.py](script/certificate.py)、[interior_certificate.py](script/interior_certificate.py) |
| 原始证书输出 | [certificate.json](output/certificate.json)、[interior-certificate.json](output/interior-certificate.json) |

## Continuation

本批已经闭合任意 \(N\)-依赖内域半径的缺口，包括以任意速度逼近一个或多个收敛边界的序列。相位平均与相位上确界的优化指数也已统一比较。重复细化同一 unitary 轮廓上的总变差层级，不能达到该引力比较值。

新的带相位路线保留完整物理源，证明
\[
V-E(\rho)\ge\frac{|R_1(\rho)|^2}{8(1+\sum_m m|\operatorname{Re}f_m|)}
\]
以及虚力的中心化 Gram 正性。接下来的具体目标是在真实物理相位域上，为结合实残差、虚力及显式源尾项的有限矩优化给出全局下证书，并计入完整的轮廓余项。源第 61 批已排除的单个全局曲率常数方案仍然受其原障碍约束；新的残差条件不自动解除该障碍。

独立的边界归一化与系数转移、精确 Fourier 投影、规范轮廓变形和有向曲率估计，应分别证明其保留相位与接触项的步骤。源仓库其他 Ward、角色与接触路线的未闭合假设仍按原记录保留。

本批没有改善源报告中 \(8.133312\) 的已认证系数上界，也没有建立新的系数下界、相等区域或原命题反例。对取模上界表达式的下界，不能转述成带符号指数或其系数的下界。
