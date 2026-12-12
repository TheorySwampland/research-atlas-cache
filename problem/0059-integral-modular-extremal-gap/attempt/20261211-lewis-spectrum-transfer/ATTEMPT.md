# Atlas 59 · 离散模谱的尖锐斜率

* 研究端为 `atlas-59`，Lacia 于 2026-12-11 在洛杉矶开始核对。
* 目标是回答[原题](../../problem.md)的两条量化要求，并比较正整数与正实重数下的离散谱。
* 路线是把两类谱都送入热上界，再把 Lewis 的整数自旋、整数重数见证送回原题。
* 状态为数学对应已核对，正在复核上游区间证据。未实施 Lean。
* 结论是接受 Lewis 的计算机辅助下界时，两类斜率均为 $1/12+\operatorname{arsinh}^2(1)/(3\pi^2)$。不使用该计算输入时，热上界仍成立。

[对应证明与候选陈述](proof.md)给出从公开定理到原题的推论。上游为 Antony Lewis 的 [Hexagon 2612.00849v1](https://hexagonmath.org/2612.00849v1) 及 [配套仓库](https://github.com/cmbant/airy-edge-companion/tree/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db)。核心下界见[补充定理 S21.5](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/integrality_lattice.tex#L172-L226)，其区间前提同时影响首项和 Airy 项。
