# Attempt

- **目标：** 接续第 81 题，判定精确带符号超共形指数的局部系数熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 在全半径取模障碍之后，保留完整物理源与原 SU 归一化，利用实平衡残差、虚力及可允许的复轮廓定量控制相位抵消。
- **状态：** 第四批接续完成：实压力界已收紧，定量相位抵消证书提高 33.5 倍；固定第一矩凸性与力稳定性已证明。四维物理相位盒上的实际带符号积分已有有限秩定量改进；整个深异常相位域已有显式正改进常数。三个新增证书及中心特化均报告 PASS。原命题仍未解决。
- **一句话结论：** 在指定四维相位盒内，完整签名积分的压力上界比真实总变差压力统一降低至少 \(6.7\times10^{-8}\)，且全部轮廓余项已计入；另以 Green 容量将源报告全异常域的存在性抵消常数显式化，但这些改进仍不足以达到引力比较值。

## Entry

开始日期：2026-10-27；本批更新：2026-10-28，Asia/Shanghai。

题面为上两级目录中的 [problem.md](../../problem.md)，保持只读。源单元为 [n4-sym-index-dressed-entropy](https://github.com/ACACIA0047/n4-sym-superconformal-index/tree/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy)，冻结在提交 fa83ee2114784bf15feb4deebdc192b9a7d71d37。本尝试只写当前目录。

第一批已提交为 [b4165ca](https://github.com/ACACIA0047/research-cache/commit/b4165cae4231c12ba1b4e31d3fa1784c61e3373f)。当前报告保留第一批证明，并把当时明确留下的任意 rank-dependent 半径问题升级为本批的有限秩统一定理。

优先阅读 [本批带相位报告](output/signed-continuation.md)，历史证明保留在 [累计报告](output/report.md)。第二批已发布为 [ee6ac945](https://github.com/ACACIA0047/research-cache/commit/ee6ac9453ffd90a535ad8aaae3ffdcf22bd2d0f9)。第三批结果入口：

| 内容 | 文件 |
| --- | --- |
| 完整源的相位盒定量抵消与有限秩界 | [phase-box-signed-debit.md](work/phase-box-signed-debit.md) |
| 同盒实压力区间与非空高能带 | [phase-box-real-pressure.md](work/phase-box-real-pressure.md) |
| 全异常相位域的显式签名改进 | [uniform-signed-pressure-gap.md](work/uniform-signed-pressure-gap.md) |
| 不依赖平衡假设的 Green 容量力下界 | [green-capacity-force-bound.md](work/green-capacity-force-bound.md) |
| 真实实平衡测度的精确密度公式 | [equilibrium-density.md](work/equilibrium-density.md) |
| 相位盒抵消证书 | [phase_box_debit_certificate.py](script/phase_box_debit_certificate.py)、[输出](output/phase-box-debit-certificate.json) |
| 相位盒实压力证书 | [phase_box_pressure_certificate.py](script/phase_box_pressure_certificate.py)、[输出](output/phase-box-pressure-certificate.json) |
| 全异常域常数证书 | [uniform_signed_gap_certificate.py](script/uniform_signed_gap_certificate.py)、[输出](output/uniform-signed-gap-certificate.json) |
| 浮点探索与失败记录 | [force-projection/README.md](explore/force-projection/README.md) |

第二批结果继续作为输入：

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

第三批证明在以下四物理相位独立变化的闭盒上成立：
\[
|\alpha-0.3209109977740863|\le10^{-6},\qquad
|\beta_j+1.6732632256093569|\le10^{-6}.
\]
固定原 one-nome 模长并保留 \(q=x_1x_2x_3/p\)，令 \(V(\omega)\) 为完整实规范能量压力，则
\[
2.03<V(\omega)<2.083543,
\]
\[
|\mathcal I_N(\omega)|\le
\exp\{N^2[V(\omega)-2\times10^{-9}]+187N+185\},\qquad N\ge2.
\]
该结论是实际带符号积分的上界改进；实压力的下界不能转述成指标下界。整个 \(\operatorname{Re}f_1\ge11/8\) 相位域还得到显式改进量 \(d_*=\exp[-50000e^{100}]\)，其数值极小，作用是闭合源报告中仅由紧性得到的存在性常数。

新的实平衡密度公式给出真实实压力极大测度的连续性与 Toeplitz 上界，但不得未经证明将它施加到 \(E-\epsilon L\) 的极大测度或任意近极大测度上。下一步应利用多模虚力与实残差约束，结合更强的有向曲率或终端轮廓能量证书，争取在引力比较附近获得有用的全相位上界。仅提高当前小步长常数的精度不足以跨过剩余缺口。

前两批排除的任意秩依赖半径及相位平均取模路线仍然受原障碍约束；源第 61 批对单个全局曲率常数方案的障碍也未被解除。独立边界归一化、精确系数投影、进一步轮廓变形与接触项均须保留各自的证明条件。

原问题的完整窗口命题尚未证明或反驳，原基准已认证系数上界 \(8.133312\) 未改进。本批固定模长的 canonical 签名压力界不等同于该系数基准。


## Fourth continuation (2026-10-28)

- Exact complete-real-pressure cap: $V(\omega)<2.0712$ throughout the unchanged four-angle physical box.
- Improved actual finite-rank signed bound: $|\mathcal I_N(\omega)|\le\exp\{N^2[V(\omega)-6.7\times10^{-8}]+187N+185\}$ for every $N\ge2$.
- Unique real higher-mode optimizer at fixed first Fourier moment; weighted moment rigidity and an $O(\epsilon^2)$ reduction of the full signed variational problem to a scalar first moment.
- New technical files: [fiber-pressure-rigidity.md](work/fiber-pressure-rigidity.md), [sharper-phase-box-pressure.md](work/sharper-phase-box-pressure.md), [fourth-continuation.md](output/fourth-continuation.md), [sharper_signed_certificate.py](script/sharper_signed_certificate.py), [saved certificate](output/sharper-signed-certificate.json).

These are canonical signed pressure results, not a new coefficient-window upper bound. The original problem and previous method obstructions remain open/valid in their stated senses.
