# 完整物理色表示与实际动力学重数

续于 cache `829bc957465f84c617ead3673ac424e7f6b53183`。本节执行表示论适用性审查，并给出作用于完整 SU(3) 物理空间的精确色支撑与一致 Casimir 界。目标仍是 #69 的无界正点谱；此前的实际匹配候选、激发二聚体、简并和全部相干项保持不变。

**本次结果：** 两种费米宇称的 SU(3) 色支撑都恰为下述有限集合。Gauss 约束据此给出所有物理态一致的总玻色色 Casimir 上界 576，以及高能缩放下的总色动量界 24h。2026 年 Biswal–Jeralds 定理用于支撑的充分性，所需权条件在本节显式验证。

**结论范围：** 这是物理表示结构和方法适用性的结果。没有缩小已正确构造的实际共同核，没有新增本征态、无点谱能窗或高能点谱上界。总色高权趋于无穷不对应本题的高能极限；有限色类型内的无限轨道重数、空间旋转高权和分簇中间表示仍须保留。

## 1. 完整 Clifford 模块的色特征标

题面规定 128 个实费米子和维数为 2^64 的不可约复 Clifford 模块。将十六个实自旋指标两两配对，得到八份复伴随创建算子。这个极化保持色 SU(3) 协变性；这里不把它当作 Spin(9) 协变极化。因此，作为无分级色表示，
\[
\mathscr F_3\simeq
\Lambda^\bullet(\mathbb C^8\otimes\mathfrak{sl}_3)
\simeq(\Lambda^\bullet\mathfrak{sl}_3)^{\otimes8}.
\tag{C.1}
\]
诱导的 Fock 真空色特征平凡：伴随表示的行列式为一，连通 SU(3) 没有非平凡连续一维特征。这与题面给定的 Clifford 色作用相容。

设 \(\rho=\omega_1+\omega_2\)，\(V_\rho=V_{(1,1)}=\mathbf8\)。Weyl 特征标公式直接给出
\[
\chi_\rho=e^\rho\prod_{\alpha>0}(1+e^{-\alpha}),\qquad
\operatorname{ch}\Lambda^\bullet\mathfrak{sl}_3
=4\prod_{\alpha>0}(1+e^\alpha)(1+e^{-\alpha})
=4\chi_\rho^2.
\tag{C.2}
\]
这是 Kostant 外代数恒等式在 A2 的特例；亦见 [Kumar, arXiv:1508.03071, 第一页](https://arxiv.org/pdf/1508.03071)。于是
\[
\boxed{\mathscr F_3\simeq2^{16}V_\rho^{\otimes16}.}
\tag{C.3}
\]
维数为 \(2^{16}8^{16}=2^{64}\)，符合题面。

伴随表示的零权重数是二，所以其外代数的超特征标在极大环面上恒为零。由 (C.1)，总偶、奇子空间的色特征标相同；紧群特征标的唯一性给出
\[
\boxed{
\mathscr F_3^{\rm even}\simeq
\mathscr F_3^{\rm odd}\simeq
2^{15}V_\rho^{\otimes16}
}\quad\text{作为 SU(3) 色表示。}
\tag{C.4}
\]
这里没有断言该同构同时保持 Spin(9)、颜色共轭、超荷或 Hamiltonian。尤其不能由它删除某个费米宇称的动力学。

## 2. 色支撑的精确范围

记色最高权为 \(\tau=(p,q)\)，以区别于普通 Spin(9) 标签 \(\lambda\)。定义
\[
\mathcal S=\left\{(p,q)\in\mathbb Z_{\ge0}^2:
p\equiv q\pmod3,\quad
2p+q\le48,\quad p+2q\le48\right\}.
\tag{C.5}
\]
则 (C.3) 和 (C.4) 的不可约色支撑均恰为 \(\mathcal S\)。

必要性来自两个条件。所有因子均中心平凡，故 \(p\equiv q\pmod3\)。张量积最高权的支配序给出 \(\tau\le16\rho\)。利用
\[
p\omega_1+q\omega_2
=\frac{2p+q}{3}\alpha_1+\frac{p+2q}{3}\alpha_2,
\qquad \rho=\alpha_1+\alpha_2,
\tag{C.6}
\]
这正是 (C.5) 中的两个界。

充分性使用 [Biswal–Jeralds, arXiv:2605.29802v1, 定理 1(1)](https://arxiv.org/html/2605.29802v1)：在 type A，若主整权 \(\nu=m\rho+\beta\)，其中 \(\beta\) 是 \(V(n\rho)\) 的权，\(m\ge n\ge0\)，则
\[
V_\nu\subset V(m\rho)\otimes V(n\rho).
\tag{C.7}
\]
这是明确采用的外部表示论输入。其等参数特例已有更早来源；本节不把它归为新的 BFSS 定理，也不使用未证明的一般类型猜想或额外 saturation 因子。

取 \(m=n=8\)。在和为零的三坐标中，
\[
\beta=\tau-8\rho
=\left(\frac{2p+q}{3}-8,
\frac{q-p}{3},
8-\frac{p+2q}{3}\right).
\tag{C.8}
\]
(C.5) 保证三个坐标均为整数、和为零且均在 \([-8,8]\) 内。这里中间坐标的界使用 \(0\le p,q\le24\)。

为直接验证 (C.7) 的权假设，置 \(w=\beta+(8,8,8)\)。则 \(0\le w_i\le16\)，\(\sum w_i=24\)。令
\[
s=w_1+w_2=24-w_3,\qquad
v=\max(0,s-16),\qquad u=s-v.
\tag{C.9}
\]
有 \(16\ge u\ge8\ge v\ge0\) 且 \(u\ge w_1\ge v\)：最后两个不等式由 \(0\le w_1,w_2\le16\) 分别在 \(s\le16\) 与 \(s\ge16\) 两种情形验证。因此顶行 \((16,8,0)\)、第二行 \((u,v)\)、底行 \(w_1\) 构成合法的 Gelfand–Tsetlin 图。其权为
\[
(w_1,u+v-w_1,24-u-v)=(w_1,w_2,w_3).
\]
移去标量坐标后，\(\beta\) 确为 \(V_{8\rho}\) 的权。

由 (C.7) 及 Cartan product，
\[
V_\tau\subset V_{8\rho}\otimes V_{8\rho}
\subset V_\rho^{\otimes8}\otimes V_\rho^{\otimes8}.
\tag{C.10}
\]
这证明所有 (C.5) 标签都出现，包括最高端点 \((16,16)\)，并由 (C.4) 同时出现在两个费米宇称中。这里判定的是支撑，没有声称各标签的完整重数都已求值。

## 3. Gauss 约束后的空间和 sharp Casimir 界

把纯玻色 Hilbert 空间及费米空间分别分解为色 isotype：
\[
L^2(\mathbb R^{72})
=\widehat{\bigoplus}_{\tau}V_\tau\otimes\mathscr B_\tau,
\qquad
\mathscr F_3=\bigoplus_{\tau\in\mathcal S}
V_\tau\otimes\mathscr F_{3,\tau}.
\tag{C.11}
\]
最终 singlet 耦合满足
\[
\operatorname{Hom}_{SU(3)}(\mathbf1,V_\tau\otimes V_\sigma)
=\begin{cases}\mathbb C,&\sigma=\tau^*,\\0,&\text{其余。}\end{cases}
\]
所以完整物理空间精确为
\[
\boxed{
\mathcal H_{3,\rm phys}\simeq
\bigoplus_{\tau\in\mathcal S}
\mathscr B_\tau\otimes\mathscr F_{3,\tau^*}.
}
\tag{C.12}
\]
集合 \(\mathcal S\) 对对偶 \((p,q)\leftrightarrow(q,p)\) 封闭。\(\mathscr B_\tau\) 仍是无限维轨道重数空间；(C.12) 不是有限维 Hamiltonian 化，也不把色 \(\tau\) 宣称为完整 Hamiltonian 的超选择标签。

题面的 \(\operatorname{Tr}(t_at_b)=\delta_{ab}\) 归一化给出
\[
C_2(p,q)=\frac23(p^2+pq+q^2+3p+3q).
\tag{C.13}
\]
其基本表示值为 \(8/3\)，伴随表示值为 \(6\)。在 (C.5) 的主权多边形上，凸函数 (C.13) 的最大值出现在顶点之一。顶点为
\((0,0),(24,0),(16,16),(0,24)\)，对应最大值
\[
\boxed{\|C_F\|=C_2(16,16)=576.}
\tag{C.14}
\]

令 \(G_B^a,G_F^a\) 为两个因子的 Hermitian 色生成元。完整 Gauss 约束是
\((G_B^a+G_F^a)\Psi=0\)。因费米生成元有界，联合规范不变向量自动在各 \(G_B^a\) 的定义域中，并满足
\[
\boxed{
\sum_{a=1}^8\|G_B^a\Psi\|^2
=\langle\Psi,C_F\Psi\rangle
\le576\|\Psi\|^2.
}
\tag{C.15}
\]
这对任意物理向量成立，不仅对一个准备态或本征态。对广义外部场，可先乘规范不变的紧 cutoff 后使用；对实际共同核中的 L2 场，可直接全局使用。

常数 sharp：\(\operatorname{Sym}^{16}(\mathbf8)\) 含 Cartan product \(V_{16\rho}\)。取一份空间坐标中的对应齐次多项式，乘非零径向紧支撑函数，再与 (C.4) 中的 \(V_{16\rho}\) 配成 singlet，即得到达到 (C.15) 等号的物理光滑向量。两个宇称均可实现。这里没有说预先指定的 \(\lambda=(9,9,9,0)\) 扇区也达到等号。

## 4. 高能极限的颜色参数

沿已有物理缩放，
\[
X=E^{1/4}x,\qquad h=E^{-3/4},\qquad
P_h=E^{-1}H_3=-\frac{h^2}{2}\Delta_x+U(x)+hV_F(x).
\tag{C.16}
\]
全空间 dilation 与色作用对易。半经典玻色色动量是 \(J_{B,h}^a=hG_B^a\)，故 (C.15) 给出
\[
\boxed{
\left(\sum_a\|J_{B,h}^a\Psi\|^2\right)^{1/2}
\le24h\|\Psi\|.
}
\tag{C.17}
\]
因此任何存在的局部半经典测度都支撑于零色 moment-map 层 \(J_B(x,\xi)=0\)。这是所有物理空间旋转标签一致的必要条件；没有假定质量在缩放紧集内紧致，也没有排除质量逃向增长核心。

在 regular 规范轨道区域，定义机械惯量矩阵
\[
\mathbb I_{ab}(x)=\sum_I
\langle i[t_a,x_I],i[t_b,x_I]\rangle_{\rm HS}.
\tag{C.18}
\]
若一个规范不变局部化区域满足 \(\mathbb I(x)\ge cI\)，且 \(\Psi\) 支撑于该区域，原 Cartesian 动能按轨道垂直与水平切向正交分解，其垂直形式为
\[
K_{\rm vert,h}[\Psi]
=\frac{h^2}{2}\int
\sum_{a,b}(\mathbb I^{-1})_{ab}
\langle G_B^a\Psi,G_B^b\Psi\rangle\,dx
\le\frac{288h^2}{c}\|\Psi\|^2.
\tag{C.19}
\]
这个形式恒等式保留原测度，尚未作可能产生连接项的局部平凡化。实际局部化可将 \(\Psi\) 换成规范不变 cutoff 后的 \(\theta\Psi\)，不产生额外垂直导数项。称其为一致 \(O(h^2)\) 时，要求 \(c>0\) 独立于 \(h\)。

界 (C.19) 不能穿过连续稳定子层而保持同一个 \(c\)。交换层及精确 binary 分块层均有退化方向，正是散射分析必须处理的区域。因此本节没有把规范轨道动能删出全部核心／端部问题，也没有推出约化经典动力学非陷获。

## 5. 实际 Hamiltonian 留下的多重数算子

写 \(H_3=H_B+V_F\)，其中 \(H_B=-\Delta/2+U\)。纯玻色部分分别对色作用不变，故保持 (C.11) 中的 \(\tau\)。Yukawa 项具有
\[
V_F=\sum_{I,a}X_I^a\otimes B_I^a,
\tag{C.20}
\]
其中 \(B_I^a\) 是实际费米二次算子，按色伴随表示变换；总体符号和归一化吸收到该定义中。

因此 \(\tau\to\sigma\) 的非零色块必须满足
\[
V_\sigma\subset V_\tau\otimes\mathbf8.
\tag{C.21}
\]
这是对实际算子的有限色块约束，但 \(\mathscr B_\tau\) 上的系数仍是无限维乘法／微分算子。不得因此把完整 Hamiltonian 对角化为相互独立的色块。

还要保留 (C.21) 自身的外重数。例如 \(p,q>0\) 时，\(V_{(p,q)}\) 在 \(V_{(p,q)}\otimes\mathbf8\) 中出现两次。最终 singlet 耦合的一维性不会删除这两个伴随 tensor-operator 方向及其相干项。

[Crampé–Poulain d'Andecy–Vinet, arXiv:2110.03521 / CMP 400 (2023)](https://arxiv.org/pdf/2110.03521) 的 missing-label 代数处理两不可约因子的外重数。把它直接作用在 (C.12) 最后一次 \(V_\tau\otimes V_{\tau^*}\to\mathbf1\) 上，只得到该一维耦合的标量作用，不能据此推断 \(\mathscr B_\tau\) 上的不可约性或实际辐射单射。若用于 (C.21) 等非平凡中间耦合，仍需计算实际约化矩阵元。

## 6. 与真实开放渠道的接合检查

本节没有改变 [原实际匹配](embedded-channel.md) 的 \(A_E,T_E\)。所有物理候选原本已经满足 Gauss 约束；(C.12)–(C.21) 给出其可用的表示组织和一致界，尚未提供 \(\ker A_E\cap\ker T_E\) 的新排除。

两个已核查的结构事实决定了下一步的对象。

第一，原三个 binary pair 图是同一个物理渠道的 Weyl 相关嵌入。完整协变 Poisson 重建下的幅只相差对应的酉识别；堆叠这些幅不会获得新的独立约束。这一点已在原匹配文件说明，不计作本次新结论。

第二，实际开放投影是子 Hamiltonian 的能量投影。取已有 compact-resolvent 高行 SU(2) 普通类型，例如原构造使用的 \(\mu=(9,9,9,0)\)，则
\[
\mathcal H_{2,\mu}=V_\mu\otimes\mathcal M_\mu,
\quad H_2=I\otimes h_\mu,
\quad P_{\rm o}(E)=I\otimes\mathbf1_{(-\infty,E)}(h_\mu).
\tag{C.22}
\]
同一个 \(\mu\) 下有无限内部点能级。父能量超过该类型的最低能级时，开放和闭合方向可以同时位于同一个表示标签之内。纯角向 CG 完备和重耦合恒等式不会计算 (C.22) 的径向谱切断。对含连续子谱的一般类型，原子二聚体开放投影须另外乘 \(P_{\rm p}(h_\mu)\)；不能把连续子空间误列为独立的原子 \(2+1\) 渠道。

这并不否定渐近表示论的作用，而是给出必须支付的具体桥梁：若某个非等价重耦合 \(R\) 真正混合 child 与外部自由度，需控制其与实际 \(\mathbf1_{(-\infty,E)}(H_2)\) 的关系，或直接取得真实子本征函数的约化矩阵元约束。只作用于固定角向耦合空间的酉换基不改变原辐射核。

总色界也不能变成分簇中间色荷的统一界。大的中间表示可以相互配对为有限总表示。主仓 [occupied fast fiber](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/occupied-fast-fiber.md) 已给出的 \(j_{\rm child}\le n/2\) 保留完整 neutral Bose/Fermi occupation；本节不删去这部分带色回返。

## 7. 框架取舍

本次停止把全局总色最高权增长、最终两因子 missing-label 不可约性或 Weyl 图冗余当作可能直接闭合原核的机制。高权特征标／重耦合理论若继续使用，必须作用于实际无界的变量和非平凡多重数空间。

空间 Spin(9) 高权是另一种变量：由旋转 Casimir 测得的半经典角动量尺度为 \(h\sqrt{C_2^{\mathrm{Spin}(9)}(\lambda)}\sim h|\lambda|\)，有限费米自旋只引入 \(O(h)\) 修正。因此非零固定经典角动量对应 \(|\lambda|\asymp E^{3/4}\) 的高权量级。固定 \(\lambda\) 的高径向激发、趋近 Weyl 壁以及增长核心的其他标度都没有因此消失。

也检查了 [Gaikwad–Kibe–van Leuven–Mathieson, arXiv:2512.02103v2, §3 与附录 A.2](https://arxiv.org/html/2512.02103v2) 的 double-gauging／不变量组织。其具体简化涉及玻色模型及空间 singlet，不能直接覆盖本题完整费米和全部 Spin(9) 类型。目前没有理由仅为换变量而重写整个 Gram 约化算子。

沿实际系数 (C.20) 继续计算，得到 [完整 Yukawa 代数与局部约化](yukawa-reduction.md)：它排除宇称以外所有光滑纤维乘法投影对完整物理 Hamiltonian 的约化。这比标签计数更进一步，但仍没有计算 (C.22) 的径向谱切断或实际共同核。既有核心—外部匹配工具继续保留，CAP/current 也不被提升为必选方法。

**结算：** 新增的是 (C.3)–(C.5)、其支撑充分性证明以及 (C.15)–(C.19) 的物理推论；它们用于校正渐近变量和证明需求。没有新谱排除。全程为解析推导，主仓和旧尝试只读。
