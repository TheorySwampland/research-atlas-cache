# 带符号二次超荷项的全域界

本节将[旧单元的自旋收缩](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-finite-mass-point-spectrum/work/point-bounded-spin-source.md) 在取同能压缩之前使用。得到直接的秩多项式界，其中没有外区半径阈值和零阶常数。这一步也简化了[普通膨胀](threshold.md) 的形式延拓。对每一秩 $n$，置 $d_n=n^2-1$，$\mathfrak b[u]=\|h_n^{1/2}u\|$。对任一实单位超荷 $Q_\alpha=Q_{\alpha,\mathrm{kin}}+M_\alpha$，有
\[
 \boxed{\quad
 |\mathfrak m_\alpha[u,v]|\le(1+12d_n)
  \left(\mathfrak b[u]\|v\|+\|u\|\mathfrak b[v]\right).\quad} \tag{1}
\]
$\mathfrak m_\alpha$ 是二次乘子 $M_\alpha$ 的带符号形式，定义域为 $D(h_n^{1/2})$。不能从 (1) 推出 $\|M_\alpha u\|$ 或 $|M_\alpha|$ 的同一界。

## 直接恒等式

采用[旋转记号](rotation.md#算符与空间)。对核心向量，
\[
 \boxed{\quad
 i\sum_{i<j}\sum_\beta\gamma^{ij}_{\alpha\beta}[Q_\beta,S_{ij}]
       =10Q_\alpha-6M_\alpha .\quad} \tag{2}
\]
事实上 $[Q_\beta,S_{ij}]=-\tfrac i2\sum_a(\theta^a)^t\gamma^{ij} B_a e_\beta$，其中 $B_a$ 为超荷中的一、二伽马矩阵。由于 $\gamma^{ij}$ 反对称，左边使用 $-\tfrac12\sum_{i<j}\gamma^{ij}B_a\gamma^{ij}$。一、二伽马系数分别为 $10,4$，给出 (2)。每个 $i,j$ 固定时，求和后的 $Q_\beta$ 仍是实单位超荷。每个颜色的 $S_{ij}$ 范数至多 2，故 $\|S_{ij}\|\le2d_n$。将弱交换子的两个超荷分别作用到测试向量，并将 $10 Q_\alpha$ 平分到两侧，得到 (1)。共同核心闭包给出唯一延拓，对任一实单位旋量可先改正交基。

特别地，令 $\Pi_e=\mathbf1_{[0,e]}(h_n)$，则
\[
 \|\Pi_e\mathfrak m_\alpha\Pi_e\|\le 2(1+12d_n)\sqrt e,\qquad
 |\mathfrak m_\alpha[u,u]|\le\eta\mathfrak b[u]^2+
 \eta^{-1}(1+12d_n)^2\|u\|^2 .
\]
这将[旧的无穷小形式界](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-finite-mass-point-spectrum/work/physical-polynomial-curvature-form.md) 中 $O(\eta^{-4}n^{32})$ 的零阶代价换成了 $O(\eta^{-1}n^4)$。在每个固定秩，(1) 甚至不需 $O(\mathfrak b[u]^2)$ 项。这里不能删去增长的系数来宣称低能压缩为 $o(\sqrt e)$。

## 产品上追踪每块的作用

考虑带有任意自由中心和内部块的完整物理产品，写 $Q^s_\alpha$ 为产品超荷，$h_s=(Q^s_\alpha)^2$。使用[输入 Clifford 矩阵和列迹](rotation.md#算符与空间)，设
\[
 \|v\|_\tau\le1,\qquad
 \max_\alpha\|Q^s_\alpha v-qv\Gamma_\alpha\|_\tau\le\delta,\qquad
 0<q\le1.
\]
定义标量
\[
 \mathcal S(v)=\sum_{i<j}\tau(R_{ij}\,v^* S_{ij}^{s}v).
\]
$S^s$ 包含自由中心费米子。记 $d_s$ 为产品颜色方向总数，包含自由方向。将 (2) 与输入右乘 $\Gamma_\alpha$ 配对再对 16 个指标平均，得到
\[
 q\mathcal S(v)=10q\|v\|_\tau^2
       -6\,\operatorname{Re}\frac1{16}\sum_\alpha
             \mathfrak m^s_\alpha[v\Gamma_\alpha,v]
       +O((1+d_s)\delta). \tag{3}
\]
形式在各列上取归一化平均。核对左边的系数时，$\sum\gamma^{ij}_{\alpha\beta}\Gamma_\alpha\Gamma_\beta=-8i R_{ij}$，交换子两项相加给因子二。原始精确点态 $W$ 满足 $\mathcal S(W)=8$，由[直接维里式](shear.md#本征空间上的弱维里式) 得到。

将 $v$ 先投影到 $|h_s-q^2|\le D$，$0<D<q^2/2$，记作 $v_0$。由谱演算及单个超荷的右侧正负号分解，
\[
 \|v-v_0\|_\tau\le3q\delta/D,\qquad
 \mathfrak b_s[v-v_0]\le q\|v-v_0\|_\tau+\delta .
\]
令 $\mathfrak c_b=\operatorname{Re}\mathfrak m_{b,\alpha}[Q_{b,\alpha}\,\cdot\,,\,\cdot\,]$，即 $V_{B,b}+V_{F,b}/2$ 的弱形式，与 $\alpha$ 无关。由 (1)、$v_0$ 的超荷残差仍至多 $\delta$，以及[产品恒等式 (13)](threshold.md#归纳)，
\[
 \mathcal S(v)=10\|v\|_\tau^2-\frac6{q^2}\sum_b\mathfrak c_b[v_0]
      +O\left((1+d_s)\frac{q\delta}D\right). \tag{4}
\]
具体地，将 $qv_0\Gamma_\alpha$ 换成 $Q^s_\alpha v_0$ 时，其差的 $\mathfrak b_s$ 半范数至多为 $2q\delta$，故 $\mathfrak m$ 的替换代价为 $O((1+d_s)q\delta)$。未对 $v$ 本身附加哈密顿算符图域条件。所有式子对不同产品的直和同样适用，此时 $d_s$ 取最大值。

在任一块 $b$ 上，以其余能量纤维化，记该块的谱变量为 $e_b$。由 (1)，在 $[0,x]$ 上 $|\mathfrak c_b|\le2(1+12d_{n_b})x$。每个非空纤维的最高允许能量不超过其中 $e_b+2D$。因而对任意一批块 $\mathcal L$，
\[
 \left|\sum_{b\in\mathcal L}\mathfrak c_b[v_0]\right|
 \le 26\sum_{b\in\mathcal L} n_b^2
       \left(\langle h_b\rangle_{v_0}+2D\|v_0\|_\tau^2\right). \tag{5}
\]
以下各块求和在直和时均为 $\sum_{\text{标号}}\sum_b$，按项分别使用各项的向量，块集合可随项改变。

若总秩 $N\to\infty$，$q\to0$，$D=q^2 N^{-6}$，则对每个固定 $K$，
\[
 \boxed{\qquad
 \sum_{b:n_b\le K}|\mathfrak c_b[v_0]|=o(q^2).\qquad} \tag{6}
\]
这是[相对窄窗估计 (14)](threshold.md#趋零时的相对窄窗) 的推论，继承所列轮廓及切片输入。逐块对非空纤维按其余能量分解。若窗中心 $x_b\le D N^2$，粗界为 $C_K D(N^2+1)$。其余纤维的相对宽度不超过 $N^{-2}$，中心不超过 $q^2$，所以界为 $o_K(1)x_b$。所有正中心之和不超过 $q^2+(N+1)D$。累加两类误差即得 (6)。秩一自由内部块直接为零。
