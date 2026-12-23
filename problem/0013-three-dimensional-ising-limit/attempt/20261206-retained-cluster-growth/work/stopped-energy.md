# 自适应三步报告下的原格能量预算

在原自由宿主 \(D=D_{4s}\) 按三步规则查询 FK 边，不揭自旋符号。给定报告 \(\mathcal A\)，收缩已知开边所得 \(H\) 是普通零场铁磁图，仍按原温工作。对物理边 \(e=uz\) 写 \(\tau_e=\sigma_u\sigma_z\)。下述上盖用原格的能量相关控制真实出口，常数不依出口臂数。

## 报告预测的协方差逐项非负

对任意确定的偶数站集 \(U,V\)，有
\[
 0\le E\operatorname{Cov}_H(\sigma_U,\sigma_V\mid\mathcal A)
 \le\operatorname{Cov}_D(\sigma_U,\sigma_V).                           \tag{1}
\]
在完整 FK 图上，\(\sigma_U\) 的条件均值是“每枚簇中 \(U\) 的站数均为偶数”的指示。它随开边递增。沿查询过程 \(M_i^U=E[\sigma_U\mid\mathcal A_i]\) 为有界鞅。在每一步给定过去，下一条待查边已确定。其开、闭两种条件下，\(M_i^U\) 的差 \(\Delta_i^U\) 非负，来自条件 FK 的正关联。\(V\) 同理。若条件开率为 \(p_i\)，终止后补零增量，则
\[
 \operatorname{Cov}(M_{\rm end}^U,M_{\rm end}^V)
      =E\sum_i p_i(1-p_i)\Delta_i^U\Delta_i^V\ge0 .
\]
独立的破平局随机数可在起始时一同给定。用全协方差公式及每份报告上的 GKS 即得 (1)。因此即使停时本身依赖已见的最大簇，(1) 仍可使用。对物理键对 \(e=uz,\ f=vw\)，Lebowitz 不等式进一步将 (1) 右侧上盖于 \(G_D(u,v)G_D(z,w)+G_D(u,w)G_D(z,v)\)。[Ising 图表示与相关不等式](https://arxiv.org/abs/1707.00520)

记 \(I_{ef}\) 表示两枚物理键都是从已知根 \(a\) 指向外侧 \(z,w\) 的未查键。在这一报告上，给根定正号，原余图 \(P\) 带所有非负根场 \(j\)，能量对的条件协方差恰变成 \(\operatorname{Cov}_{P,j}(\sigma_z,\sigma_w)\)。因此
\[
 E[I_{ef}\operatorname{Cov}_{P,j}(\sigma_z,\sigma_w)]
   \le G_D(u,v)G_D(z,w)+G_D(u,w)G_D(z,v).                             \tag{2}
\]
若 \(r_z=\langle\sigma_z\rangle_{P,j}\)，零场被动二点又满足 \(G_P(z,w)\le r_zr_w+\operatorname{Cov}_{P,j}(\sigma_z,\sigma_w)\)，由增添非负场的 GKS 得出。所以 (2) 同时上盖 \(E[I_{ef}(G_P(z,w)-r_zr_w)_+]\)，允许出现任意多条根臂。此前的弱臂上盖直接约束有臂数限制的同簇事件，两式所读对象各有用途。[按被动簇臂数的原格估计](tree-outlet-capacity.md#对真实出口间的远距离重合给一个原格上盖)

## 原温下密集出口给出一个共同的线性读数

设 \(T\) 为实际未查根键的有向集合，平行物理键逐条计。\(K=|T|\)，\(\Xi=\sum_{e\in T}\sigma_{z_e}\)，\(S=\sum_y n_y\sigma_y\) 计尚在 \(m_0\) 外的近叶站。把根置正后记 \(A=\langle\Xi\rangle_{P,j}\)，\(V=\operatorname{Var}_{P,j}\Xi\)，\(R=\langle S\rangle_{P,j}\)。只留一条实际根臂给外端定价就有 \(A\ge (\tanh\beta_c)K\)。

在全高斯反设下有
\[
                         E V\le C s^2.                                \tag{3}
\]
事实上可对九张确定缝面的一切物理键对求和。条件能量协方差非负，所以只留 \(T\) 不会增加这个上盖。由 (2)，每条键所见的二点乘积的和一致有界。原格二点上盖为 \(G_\infty(x)\le C_\eta(1+|x|)^{-3/2+\eta}\)，取 \(\eta<1/2\)。半径 \(r\) 的球在固定张数的面上只见 \(O(r^2)\) 个站，平方二点的二幂壳和收敛。这给 (3)。若只问相隔至少 \(d\) 的键对，总上盖为 \(C_\eta s^2d^{-1+2\eta}\)。[全高斯反设下的原格二点上盖](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

固定 \(\delta>0\)，称 \(K\ge s^{1+\delta}\) 的报告为 \(D_s^*\)。令 \(H\) 的两点均值仍在当前报告上取。对 \(D_s^*\)，有
\[
 E\mathbf1_{D_s^*}
 \left|R-\frac{\langle S\Xi\rangle_H}{\sqrt{\langle\Xi^2\rangle_H}}\right|
          \le m_s s^{-\delta+o(1)}.                                   \tag{4}
\]
在根符号未固定的零场全图，\(R=\langle S\sigma_a\rangle_H\)，\(\langle\sigma_a\Xi\rangle_H=A\)，\(\langle\Xi^2\rangle_H=A^2+V\)。因此单位化的 \(\Xi\) 与 \(\sigma_a\) 在此报告上的 \(L^2\) 距离平方为 \(2(1-A/\sqrt{A^2+V})\le V/A^2\)。对两者与 \(S\) 的内积差应用 Cauchy–Schwarz，再对报告作一次同样的比较。由逐报告二点非负可用整盒自旋和上盖 \(E\langle S^2\rangle_H\le s^{9/2+o(1)}\)。结合 (3) 和 \(m_s\ge s^{9/4-o(1)}\) 即得 (4)。这里 \(\Xi\) 的两点采用完整原边际，相应的根反馈仍在。

密集分支还有一份真正使用自由 \(P\) 的下界。给定报告，在 \(T\) 中均匀抽一条物理根键，**全体近站共用这一个外端**。将该端硬连到根，用自由 \(P\) 计分。其附着均值在该报告上是
\[
        Y_{\rm one}=\frac1K\sum_{e\in T}\sum_y n_y G_P(y,z_e).
\]
则
\[
 E[\mathbf1_{D_s^*}(Y_{\rm one}-R)_+]\le m_s s^{-\delta+o(1)} .        \tag{5}
\]
因为 \(Y_{\rm one}\le\langle S\Xi\rangle_H/K\)，而
\(\langle S\Xi\rangle_H=R A+\operatorname{Cov}_{P,j}(S,\Xi)\)，且 \(A\le K\)。用 (3)、Cauchy–Schwarz 和整盒二矩即可。式 (5) 给共用硬臂与原温多臂之间的单向比较，四倍尺上的误差可和。可在报告上把它与其它逐报告合法下界取大，稀疏报告沿用原下界。这个均匀外端与各站依磁距离分别挑最佳外端是两种取法，其均值大小仍由原报告分布决定。

原 384 帧在三个宿主宽 64、128、256 上平均分别有 \(124.39,474.30,1558.88\) 条未查物理根键。取例 \(\delta=1/8\)，各档满足 \(D_s^*\) 的帧数为 \(125,126,128\)，每档共 128 帧。这是三个有限宽度上的密度检查，未证明无界宽上 \(D_s^*\) 的概率。[原三步逐帧根键数](../probe/frontier-stopped-rows.csv.gz)

## 保留热反馈时共同读取多少个端点符号

还可使用有界的非线性函数读取根符号。在给定报告的**原**被动自旋边际上工作，根求和所生的 \(\cosh(\sum j_z\sigma_z)\) 作用保留。若 \(K\le k\)，读全部 \(K\) 个外端，输出 \(\Psi=\tanh(\sum_{e\in T}\beta_c\sigma_{z_e})\)。这是给定被动自旋时根符号的条件期望，所以与 \(S\) 的内积准确等于 \(R\)。若 \(K>k\)，依报告任选 \(k\) 条不同物理根键，读外端多数符号，平局取零，同一输出 \(\Psi\) 供全体近站使用。

给根定正号，只保留所选 \(k\) 个场时，将被动零场律乘 \(e^{\beta_c\sum_{e\ {\rm 选中}}\sigma_{z_e}}\)。归一化至少为 \((\cosh\beta_c)^k\)，来自展开时偶项非负，重复端点可先合并耦合。所选符号和非正时分子权至多为一。恢复其它非负场只会降低这个递减事件的概率。故在 \(K>k\) 的每一份报告上，多数读出与真根异号或平局的概率至多为 \((\cosh\beta_c)^{-k}\)。用整盒二矩和 Cauchy–Schwarz 得
\[
 \big|E R-E[S\Psi]\big|\le
       2(\cosh\beta_c)^{-k/2}\sqrt{E\langle S^2\rangle_H}.
\]
全高斯时右侧的平方根相对 \(m_s\) 至多为 \(C B^{7/2}\)，其中 \(B=B_{\lceil C s^3\rceil}\)。因此取 \(k\) 为足够大常数倍的 \(\log(2B)+\log(j+2)\)，读出误差相对 \(m_s\) 沿四倍尺可和，稀疏报告亦已包括。这个结论简化的是保留热反馈后的观测。真正只在少数出口施场的下方模型另由[四出口比较](few-outlet.md)定价。
