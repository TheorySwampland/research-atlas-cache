# 正磁窗的单根投影

用于替换[四端稀有分母](../../20261211-tangent-uniqueness/fk/fusion.md)的推导。这里只证明固定个数的正磁窗在奇通道上的定性秩一。升到任意图样用两层固定比率的近远投影和有界核逼近，定性收缩升到幂用两行列式的中壁次乘。后两步是单独输入。

## 设置

固定临界自由态，以 $q_r$ 记磁化密度，$\alpha=\sqrt{q_n}$、$\beta=\sqrt{q_m}$，$m/n\to\infty$ 且 $n\to\infty$。内场 $h$ 支于 $2n<|i|<3n$，外场 $k$ 支于 $m/2<|j|<m$，二者非负，$\alpha\sum h,\beta\sum k$ 一致有界。记 $H=\sum h_i\sigma_i$、$K=\sum k_i\sigma_i$，所用有限个磁窗均有 $E\cosh H,E\cosh K=O(1)$。加两个自由端 $a,b$ 分别接上 $h,k$，二点记 $Q$，原图二点记 $G$。每次在有限盒先算，所有电流不等式只关涉有限图。给定 $n,m$ 和有限个壳后取盒穷尽，底下的估计在盒极限上说明，也可按严格误差余量回传给所有充分大的盒。

欲证 $Q(a,b)/(\beta/\alpha)$ 在任意有限内外磁窗列表上可由有界外积一致逼近。因
$$
 Q(a,b)=\frac{E[\sinh H\sinh K]}{E[\cosh H\cosh K]},
$$
而正距相对混合使分母与 $(E\cosh H)(E\cosh K)$ 相差 $o(1)$，即得所需奇读数行列式估计。

## 真空删标

记 $L_{uv}$ 为 $uv,0$ 两电流完整源分量的积分，按双真空配分归一，总质量为对应二点。上标 $+$ 表示带端图，$0$ 表示只留普通顶点。对任意非负站权 $w_z$，$X(C)=\sum_{z\in C}w_z$，有
$$
 L^+_{ab}e^{-X}\le\sum_{i,j} h_i k_j L^0_{ij}e^{-X}.                     \tag{1}
$$
先取确定标点集 $W$，把指数换为 $1_{C\cap W=\varnothing}$。在双真空中揭出碰到 $W$ 的全部分量 $U$，余图二点即对应的被积量。若 $U$ 吞掉任一端，左侧该项为零。其余 $U$ 均只含普通点，在带端图中这份揭示的质量
$$
 Z_{\rm hit}(U,W)[Z(D\setminus U)/Z(D)]^2
$$
至多等于只留普通点时的同项。确实 $Z_{\rm hit}$ 不变，配分比对加点递减。带端余图上再用 $Q_{-U}(a,b)\le\sum h_i k_j G_{-U}(i,j)$。逐项相加证明所求指示式。对每个点以 $1-e^{-w_z}$ 概率独立标记即得 (1)。这是为了避免在复杂边界上另证下尾。

## 访问和

给定 $N$ 和大整数 $D$，取 $N$ 个全偶子格壳 $S_i$，半径 $s_i=n(2D)^{i+1}$，$s_i\le |z|\le2s_i$。先令 $N$ 大，再令 $D$ 大，最后取 $m/n$ 足够大。用 $g_z=G(0,z)$，定义
$$
 X_i(C)=|S_i|^{-1}\sum_{z\in S_i}1_{z\in C}/g_z,\qquad
 A=N^{-2}\sum_{i,j}X_{\max(i,j)} .
$$
设 $L=(\alpha/\beta)L^+_{ab}$，$L_0=(\alpha/\beta)\sum h_u k_v L^0_{uv}$。两者质量有共用上界 $C$。对任给 $\eta>0$ 有
$$
 L X_i^2,\ L_0 X_i^2\le C,\quad
 L(X_iX_j)\le LX_i+\eta,\quad L_0(X_iX_j)\le L_0 X_i+\eta\quad(i<j),
 \qquad L_0 X_i\ge L_0 1-\eta .                                      \tag{2}
$$

核验 (2)。对普通源 $u,v$，把每个源量除以 $\beta^2$，写 $A_z=G(u,z)/g_z$、$B_z=G(z,v)/\beta^2$、$C_{zw}=G(z,w)/g_w$。由分离的相对二点正则性和轴向滑动比较，$A_z=1+o(1)$，$B_z=G(u,v)/\beta^2+o(1)=O(1)$，$C_{zw}\le1+o(1), C_{wz}\le o(1)$ 对 $i<j,z\in S_i,w\in S_j$。同壳 $C_{zw}$ 双平均为 $O(1)$，直接用 $4s_i$ 上磁化率及壳基数下界。单访精确给 $A_z B_z$，两访至多 $A_z C_{zw} B_w+A_w C_{wz} B_z$。以 $\alpha h_u\beta k_v$ 加权即得普通源的三式。

带端源取 $A_z=\alpha Q(a,z)/g_z$，$B_z=Q(z,b)/\beta$、$C_{zw}=Q(z,w)/g_w$。记 $P_z=\sum_u(h_u+k_u)G(u,z)$；$P_z=O(g_z/\alpha)$，因为所有壳半径均为 $n$ 的固定倍数，$\beta$ 对这些倍数已充分小。令 $Q_h,Q_k$ 分别仅留内端、外端。鬼点比较给
$$
 Q(a,z),Q(z,b)\le P_z,\quad
 Q(z,w)\le G(z,w)+P_zP_w,\quad
 0\le Q(z,b)-Q_k(z,b)\le P_z Q(a,b),
$$
内外交换亦然。故 $A_z=O(1)$，与 $\alpha Q_h(a,z)/g_z$ 相差 $o(1)$；$B_z=Q_k(z,b)/\beta+O(g_z/q_n)$。全偶点到原点可沿坐标作步长二的路径，用外端磁化对单步镜像的估计给 $B_z=Q_k(0,b)/\beta+o(1)=O(1)$。$C_{zw}$ 的新增项至多 $O(g_z/q_n)$。由此得到与普通源相同的对角上界及两访估计。用单访再得
$$
 LA=\left[N^{-2}\sum_{i,j}|S_{\max(i,j)}|^{-1}
   \sum_{z\in S_{\max(i,j)}} \alpha Q_h(a,z)/g_z\right] Q_k(0,b)/\beta +o(1).
$$
两因子各只依赖一端。

## 较外壳平均的理由

由 $L(\sum_i(X_i-1))^2\ge0$ 和 $X_i+X_j=X_{\min(i,j)}+X_{\max(i,j)}$，(2) 给 $LA\le L1+\eta+C/N$。另一方面 $L_0[(X_i-1)(X_j-1)]\le2\eta$ 对 $i\ne j$，同下标的费用至多 $2C$。取两份独立的较外壳下标，其重合概率至多 $2/N$，故 $L_0(A-1)^2\le2\eta+4C/N$。对 $t>0$ 用 (1)，
$$
 t(L1-LA)\le Le^{t(1-A)}\le L_0e^{t(1-A)}
 \le e L_01+e^t t^2 L_0(A-1)^2 .
$$
末步按 $t(1-A)$ 是否超过一分开即可。先选 $t$ 大，再选 $N$ 大，最后选 $\eta$ 小，得到 $L1=LA+o(1)$。因此两点归一化后满足所需定性秩一。

## Lean 接口

[单根估计](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Lattice/Fusion/Proof.lean)中的 $\mathrm{Fusion.pairApproximation}$ 已从有限图经普通自由盒耗尽得到。有限图核心为 [Survival](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Lattice/Fusion/Survival.lean)、[Laplace](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Lattice/Fusion/Laplace.lean)、[Sector](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Lattice/Fusion/Sector.lean)，壳平均见 [Average](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Analysis/Fusion/Average.lean)。

[任意有号读数](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Lattice/Signed/Proof.lean)中的 $\mathrm{Mixing.signedDeterminant}$ 仅以格上临界自由态为输入。这两项均已通过单文件严格增量编译。它们控制的是两乘两行列式；四点偶通道带稀有度的额外正幂增益未由此证明。
