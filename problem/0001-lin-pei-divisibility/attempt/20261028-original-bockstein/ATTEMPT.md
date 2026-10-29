# Lin–Pei：原始 Bockstein、skew cap 与四阶 exchange 迹

**目标。** 对中心荷 \(c=24n\) 的每个 strongly rational holomorphic complex VOA，证明 \(12\mid nD\)，其中 \(D=\dim V_n\)。本尝试先集中于 \(n\) 奇、\(D\equiv2\pmod4\) 的二进分支。

**路线。** 检验完整原始 sphere 复形上的 \(c_{\mathrm{phys}}:C_2\to R\)、\(f:C_1\to K\)、\(fd_2=c_{\mathrm{phys}}\)，以及由物理求值产生的 selected character；保留 unit、两端 creator、全部 incoming、wedge/exchange、原 dual/Gram、物理分次与固定 \(\alpha\)。已知原始 scalar 周期的源障碍后，继续计算实际 skew creator-kernel、完整 exchange 和原始零模装饰的 transport/current contact。

**状态。** 第三自然批次完成，2026-10-29 UTC。证明任意原始非完美 Gram 上整 skew 算子的两两 trace 为偶数，使实际 skew creator-kernel 的二次模四条件由线性模二条件推出；给出其准确 conductor 与 current-moment 核。完整 selected exchange 归约为一个指定的 quasiprimary 权四 Casimir 迹与 character 数据，显式一半保持不变。一个实际权二零模装饰约化到 stress，两个零模的乘积约化到 stress 加可计算的 translation 泛函。未证明剩余线性／四阶同余或构造所求物理 character；二进支线、普适 \(\mathcal T_2\) 与完整 Lin–Pei 均未解决。

**一句话结论。** 原 \(W_n\) 的 scalar character 障碍仍成立；矩阵路线现在留下一个准确的 skew 线性 conductor 障碍、一个保留原分母的权四 physical trace，以及双零模装饰的实际 translation 泛函，而不是两个独立的 skew 模二／模四检验。

## 当前阅读入口

- [结果](output/result.md)：第三批结果、准确适用域、剩余同余与第二批源障碍。
- [skew cap 与 conductor](work/skew-conductor.md)：非完美原 Gram 上的 trace-even 引理、二次检验冗余和原始 skew／wedge／dual 商。
- [实际 current-moment 核](work/current-kernel.md)：\(\Phi Y=T\beta_1^{-1}\mathfrak m(Y)\)、合法 current 修正的像条件、保留的 exchange mixing 和非 conformal 分母。
- [完整 exchange 的四阶迹](work/exchange-trace.md)：指定 \(\Xi_4\)、完整 Ward 计算及 selected cap 的未缩放精确式；仅需原 weight-two coevaluation 的既有分母。
- [原始零模 transport](work/zero-mode-transport.md)：单零模的实际 stress primitive，以及双零模保留的 translation 泛函和有限递推。
- [完整原始源关系](work/source-relation.md)：任意 \(a\in S_2\) 的实际 collision 二链、两端 residue、整数递推及 selected primitive；主证明不依赖 integral extension comparison。
- [周期的精确系数](work/vacuum-defect.md)：形式级数闭式、约数和公式及 dyadic parity；适用于 ramified DVR。
- [矩阵装饰与原始 contact](work/decorated-period.md)：完整 decorated collision、\(T\) 与 \(L_{-r}\) 的 transport 周期、实际 current primitive 和原 Gram conductor 的限制。
- [构造交接](work/construction-handoff.md)：最新结论的使用边界、未取消的 \(\alpha\) 行、完整 incoming cap 条件与下一实际计算。
- [来源清单](source.json)：固定来源提交、关键文件 Git blob、批次状态与核查范围。

## 第一批结果的当前地位

[二阶 endpoint 状态构造](work/endpoint-state.md) 与 [有限 endpoint 窗口](work/endpoint-window.md) 仍是对固定真实 extension 的条件性结果；它们不再是证明当前 \(\chi(W_n)=0\) 所需的前提。[原始周期 packet](work/source-defect.md) 中的 conformal trace 周期也被第二批实际碰撞关系约化到 \(Rq_\omega\)，不能再作为物理 selected half-value 的潜在探测通道。

[原始 Bockstein 障碍](work/source-bockstein.md) 的 raw-half、unit、stress、零生成元缺陷与 conductor 判据保留为历史结果。第二批结论更强：即使另有非零、高 conductor、非 inner 的 character，只要它尊重完整原始关系并满足 \(\chi(q_\omega)=0\)，仍不能在这个固定 \(W_n\) 上产生非零值。这里没有断言所有 character 或整个 \(H_1\) 为零。

## 证据与范围

第三批直接证明原始 DVR 块分解、skew trace-even 与各 conductor 商；逐项展开完整 normal product、两族 positive-mode return、Virasoro Ward 与 polynomial-kernel 二链，检查对角项、contact 和 transport 符号。没有用例族或有限数值试验替代一般证明。第二批既有 \(n\le32\) 形式 rank 检查仅验证其整数递推与闭式指标，本批没有重复该检查。

所有本地与远程改动仅限本尝试目录；题面、既有尝试及参考仓库不改动。真实 secondary half-cap、原始物理 Gram、固定清分母与完整 incoming 源均保留。
