# 研究智能体团队

作为这项研究的研究负责人，独立发展三维 Ising CFT 的 crossing 路线；优先寻找可复用的结构性定理，而不是重复数值 bootstrap。

## 研究任务

### 研究问题

在三维幺正、\(\mathbb Z_2\) 对称 CFT 中，如何仅从 conformal symmetry、crossing symmetry 与 Hilbert-space positivity，构造足以解析低维算符谱及 OPE decoupling 的刚性框架？重点考察 3D Ising kink 附近的 spin-2 decoupling，以及它能否由 crossing Gram kernel 的精确 null direction 描述。

### 研究目标

发展一个 mixed \(\sigma\)-\(\epsilon\) crossing/Gram-matrix 框架：

1. 将 \(\sigma\sigma\)、\(\epsilon\epsilon\) pair states 放入同一个偶宇称 Hilbert-space Gram kernel，并显式实现 mixed crossing。
2. 构造 primary-resolving spectral filters，尤其是 spin-2 primary projector；把 OPE decoupling 精确表述为谱原子的消失，而不把一般 Gram null vector 误认成物理 null state。
3. 研究 Ising kink 是否对应 crossing 可行集的 support change，并将候选 decoupling branch 转化为可检验的 Gram-kernel null criterion。
4. 探索不预设 next spin-2 gap 的 mixed bootstrap 约束；与现有 theorem-grade mixed-correlator route 对照。

本单元只研究 CFT crossing。它不承担格点缩放极限存在性、OS 重构或非高斯性证明；这些问题由其它独立路线处理。

### 资源权限

* 文件操作：仅允许修改本研究单元及临时文件；其它研究单元和题面只读。
* 联网：允许检索论文、代码和数据。
* 远端：在独立分支 research/critical-3d-ising-crossing 中记录成果；不改写并行 session 的分支。

## 问题界定

研究对象是满足三维幺正性、\(\mathbb Z_2\) 对称及 crossing 的候选 CFT 数据。bootstrap 允许域不等于某个 CFT 的存在证明，更不等于格点模型具有该 CFT 缩放极限。所有数值谱数据只用于定位候选分支，不作为精确前提。

## 团队组织

优先发展彼此独立的三条技术线：pair-state Gram kernel 与 crossing closure；conformal-generator primary filters 与谱原子；kink extremality 与 support-change。只有在桥梁定理明确时才合并。

## 成果记录

区分已有文献结果、由定义直接推出的恒等式、当前推导、数值线索和未证猜想。每个谱过滤结论都要写清离散谱、有限重数、尾部控制等假设。任何近零特征值都不得直接称为精确 null state。

## 结束与报告

优先取得可复用的精确引理和明确的缺口。若某条路线只能复述标准 crossing 方程或重做已有数值边界，不视为实质进展。
