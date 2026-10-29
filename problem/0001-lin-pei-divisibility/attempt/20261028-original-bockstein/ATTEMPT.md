# Lin–Pei：原始 Bockstein 与完整碰撞关系

**目标。** 对中心荷 \(c=24n\) 的每个 strongly rational holomorphic complex VOA，证明 \(12\mid nD\)，其中 \(D=\dim V_n\)。本尝试先集中于 \(n\) 奇、\(D\equiv2\pmod4\) 的二进分支。

**路线。** 检验完整原始 sphere 复形上的 \(c_{\mathrm{phys}}:C_2\to R\)、\(f:C_1\to K\)、\(fd_2=c_{\mathrm{phys}}\)，以及由物理求值产生的 selected character；保留 unit、两端 creator、全部 incoming、wedge/exchange、原 dual/Gram、物理分次与固定 \(\alpha\)。根据新算出的原始源障碍，继续追踪取 scalar trace 之前的实际矩阵装饰与 transport/current contact。

**状态。** 第二自然批次完成，2026-10-29 UTC。已在完整原始复形中给出实际有限二链，使 \(W_n=\beta_nq_\omega+d_2\mathcal B_n^{\mathrm{sel}}\)。因此任意满足物理分次的真实 character 都有 \(\chi(W_n)=0\)，无需任何 higher endpoint 前提。未构造非零物理 selected character，未证明二进分支、普适 \(\mathcal T_2=nD^2/12\) 积分性或完整 Lin–Pei。

**一句话结论。** 完整碰撞关系将所有权二 scalar trace 周期约化为实际 vacuum top 周期；原 \(W_n\) 的 half-value 无法作为物理分次 ordinary-sphere character 的值实现，剩余 mixed incoming 研究必须保留明确的原始 translation 与 Virasoro transport defect。

## 当前阅读入口

- [结果](output/result.md)：第二批主定理、精确系数、路线变化与未解决事项。
- [完整原始源关系](work/source-relation.md)：任意 \(a\in S_2\) 的实际 collision 二链、两端 residue、整数递推及 selected primitive；主证明不依赖 integral extension comparison。
- [周期的精确系数](work/vacuum-defect.md)：形式级数闭式、约数和公式及 dyadic parity；适用于 ramified DVR。
- [矩阵装饰与原始 contact](work/decorated-period.md)：完整 decorated collision、\(T\) 与 \(L_{-r}\) 的 transport 周期、实际 current primitive 和原 Gram conductor 的限制。
- [构造交接](work/construction-handoff.md)：最新结论的使用边界、未取消的 \(\alpha\) 行、完整 incoming cap 条件与下一实际计算。
- [来源清单](source.json)：固定来源提交、关键文件 Git blob、批次状态与核查范围。

## 第一批结果的当前地位

[二阶 endpoint 状态构造](work/endpoint-state.md) 与 [有限 endpoint 窗口](work/endpoint-window.md) 仍是对固定真实 extension 的条件性结果；它们不再是证明当前 \(\chi(W_n)=0\) 所需的前提。[原始周期 packet](work/source-defect.md) 中的 conformal trace 周期也被第二批实际碰撞关系约化到 \(Rq_\omega\)，不能再作为物理 selected half-value 的潜在探测通道。

[原始 Bockstein 障碍](work/source-bockstein.md) 的 raw-half、unit、stress、零生成元缺陷与 conductor 判据保留为历史结果。第二批结论更强：即使另有非零、高 conductor、非 inner 的 character，只要它尊重完整原始关系并满足 \(\chi(q_\omega)=0\)，仍不能在这个固定 \(W_n\) 上产生非零值。这里没有断言所有 character 或整个 \(H_1\) 为零。

## 证据与范围

主定理直接展开原始二阶 residue 与 literal coevaluation，并完整证明 current endpoint 的零迹；只倒置常数项为一的形式幂级数，不取消任何非单位整数。新二链与整数递推、生成函数闭式及矩阵装饰公式已经交叉核查。另对 \(n\le32\) 的独立形式 rank 变量核对了系数递推与约数和、平方奇偶公式，没有代入 VOA 例族，也没有用有限计算替代一般证明。

所有本地与远程改动仅限本尝试目录；题面、既有尝试及参考仓库不改动。真实 secondary half-cap、原始物理 Gram、固定清分母与完整 incoming 源均保留。
