# Lin–Pei：原始 Bockstein 与有限 endpoint 提升

**目标。** 对中心荷 \(c=24n\) 的每个 strongly rational holomorphic complex VOA，证明 \(12\mid nD\)，其中 \(D=\dim V_n\)。本尝试先集中于 \(n\) 奇、\(D\equiv2\pmod4\) 的二进分支。

**路线。** 在完整原始 sphere residue 复形上寻找实际 \(c_{\mathrm{phys}}:C_2\to R\) 与有理 \(f:C_1\to K\)，使 \(fd_2=c_{\mathrm{phys}}\)，并由原物理构造计算 \(\chi(W_n)=n^2D^2/24\bmod R\)、\(\chi(q_\omega)=0\)。先检验原始二阶 Gram，再构造同一 extension 的 Hasse endpoint；所有 unit、两端 creator、incoming correction、wedge/exchange、原 dual/Gram、物理分次与固定 \(\alpha\) 均保留。

**状态。** 第一自然批次完成，2026-10-28。已得到新的原始源障碍、二阶 endpoint 的实际 residual 构造判据、以及不依赖 torsion 指数的有限 endpoint 阶数。尚未构造目标物理 \(c_{\mathrm{phys}}\)、\(f\) 或非零 selected character；未证明完整 Lin–Pei，也未证明普适 \(\mathcal T_2=nD^2/12\) 的积分性。

**一句话结论。** 原始二阶提升化为 \(S_2/2S_2\) 上保留全部 mode 的修正问题，所需 higher endpoint 降至 \(J_*=2^{\lfloor\log_2(n-2)\rfloor}\)；非零物理 character 必须在显式有限原始周期 packet 中显现，而已排除的 scalar、unit-only 修复和 relative 提取均无法提供该值。

## 阅读入口

- [结果](output/result.md)：本批最强结论、证据边界及下一步。
- [原始源与 Bockstein 障碍](work/source-bockstein.md)：新增实际 stress boundary、零生成元缺陷判据、真实 conductor 检验、非闭 secondary 提取的障碍，以及实际正模 vacuum defect 方程。
- [二阶 endpoint 状态构造](work/endpoint-state.md)：参考态 \(t_2^0\)、完整 residual、必要且充分的实际 mode 方程、原始 \(2\)-torsion Gram 周期与剩余 current-action parity。
- [有限 endpoint 窗口](work/endpoint-window.md)：完整 Hasse trace 方程的整参数变换、局部单位消元，以及额外全局 \(2\chi=0\) 情形的加强界。
- [有限原始周期 witness](work/source-defect.md)：保留 \(q_\omega\) 的实际 source 恒等式、至多 \(\lfloor(n-2)^2/4\rfloor\) 个周期的显式递推及其与 endpoint 的关系。
- [构造交接](work/construction-handoff.md)：历史接口、未取消的 \(\alpha\) 行、完整 incoming cap 条件与下一实际构造。
- [来源清单](source.json)：固定来源提交、关键文件 Git blob 与已有尝试边界。

## 证据与范围

本批采用参考仓库指定五稿及必要原始证明中的完整 source、integral extension comparison、Gram 和 full-contact trace identity 作为明确输入；新结论在这些输入的原始假设下给出逐式证明。文献中的 characteristic-zero Ext／chiral homology 比较不被直接提升为积分同调消失。

未进行例族枚举、toy VOA 替代或数值推断。核查针对新增源边界、二阶 residual 和整二项式消元中的具体疑点；没有重跑无变化的历史计算。所有改动仅在本尝试目录内，既有尝试与题面保持原状。
