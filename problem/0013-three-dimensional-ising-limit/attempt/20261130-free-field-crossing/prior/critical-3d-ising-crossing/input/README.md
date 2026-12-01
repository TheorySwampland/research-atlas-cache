# 输入与研究边界

## 研究目标

本单元独立推进 3D Ising CFT 的 conformal crossing。主线是将 2026 年提出的 Hilbert-space Gram-matrix bootstrap 扩展到 mixed sigma/epsilon pair states，并用 conformal-generator spectral filters 解释 spin-2 OPE decoupling。

## 与其它工作的边界

- 另一 session 的随机电流 / 厚窗路线负责格点非高斯性；本单元不复用其概率下界作为假设。
- critical-3d-ising-conformal-limit-phase-2-session-10 研究的是有限尺度格点 bootstrap 与尺度归纳；本单元研究连续 CFT crossing，不修改它。
- 现有 OpenAI Euclidean tensor spectral-price 理论尚无已证明的映射到 conformal crossing。本单元不强行引入该不变量；若后续找到精确桥梁，再单独立项。

## 核心文献

1. **Chiang–Poland, Conformal Bootstrap Unblocked**, [arXiv:2611.07004](https://arxiv.org/abs/2611.07004)。  
   直接从 conformal symmetry、crossing 和 Hilbert-space positivity 构造 Gram-matrix bootstrap；§5 用不同 insertion configurations 的联合正性产生新 cross-ratio；§6 将谱过滤、Gram bootstrap 与 conformal-block bootstrap 的等价性列为开放问题，并指出 extremal Gram matrices 的近零方向可能编码 operator decoupling。该文当前只处理两个相同标量插入；mixed operators 与递归配置层级尚未完成。

2. **Reehorst, Region bounds, error margins and certified positivity in the numerical conformal bootstrap**, [arXiv:2610.20701](https://arxiv.org/abs/2610.20701)。  
   Theorem 2 给出 3D Ising critical-exponent 的 theorem-grade 区域界，但假设 next even-spin-2 primary 满足 \(\Delta_{T'}\ge11/2\)。§10 与 Appendix G 已证明 mixed sigma-epsilon 系统所需的解析输入：一般外部维数差的 radial recurrence、统一 tail majorant、以及 island band 上 224 个 spinning base-window claims 和 56 个 scalar-interval claims 的机器证书均已完成。尚缺 mixed functionals 本身、tile-level Bernstein checks，以及 mixed 版本的低自旋表/level-map/fold finite checks。作者预期完成 mixed system 后可去掉 spin-2 gap 假设。该路线是本单元最直接的 theorem-grade benchmark。

3. **Cappelli–Maffi–Okuda, The Ising model as a CFT in varying dimensions**, [arXiv:1811.07751](https://arxiv.org/abs/1811.07751)。  
   §4 追踪二维 Ising 中由 \(\epsilon=\phi_{1,3}\simeq\phi_{2,1}\) 的 level-2 Virasoro null vector 导致的 \((\Delta,\ell)=(3,2)\) channel decoupling，并用 EFM 数值追踪其在 \(2<d\le3\) 的延续。作者给出的三维 spin-2 structure constant 在 kink 处约为 \(0.003\)，与零相容但仍处于数值误差量级；这不是三维精确 null-state 定理。该文也明确指出，简单推广二维 null-vector 条件到 \(d>2\) 失败，真正的问题是如何定义一致的 state projection。

4. **Kos et al., Bootstrapping the 3D Ising Model**, [arXiv:1406.4858](https://arxiv.org/abs/1406.4858)。  
   Mixed-correlator bootstrap 的经典基线。用于核对外部算符维数、Z2 sector、OPE coefficient vector 和 crossing convention。

## 使用原则

- 先读原文定义与假设，再引用结论；数值 EFM 的近零系数不等于严格为零。
- 明确区分 3D conformal null descendant、某一 OPE channel 的 decoupling，以及 pair-state Gram matrix 的线性相关。
- 不假设 \(\Delta=7/2\) 是 decoupling spin-2 branch 的精确维数；当前可依赖的是文献中的数值分支追踪。
- CFT crossing 结果只约束候选 CFT，不自动证明格点 Ising 的连续极限存在或唯一。
