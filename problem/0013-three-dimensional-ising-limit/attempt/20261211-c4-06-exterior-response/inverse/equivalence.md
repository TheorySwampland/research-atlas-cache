# 有限图上逆协方差、四点源荷和三次余项的等价性

本页是有限图归约，**没有假定下列任一符号已经成立**。用途是厘清 t13s [一腿源荷](../../20261211-tangent-uniqueness/rigidity/continuum.md) 中未定的符号可以从什么有限图估计得到。即使这些符号全成立，向 Comparator C 仍须进一步论证。

## 记号与陈述

图上所有键 $J_{ij}\ge0$ 有限，Gibbs 权为 $\exp(\sum_{i<j}J_{ij}\sigma_i\sigma_j+\sum h_i\sigma_i)$。$m_h=E_h\sigma$，$C_h$ 是截断二点矩阵，$D_h=C_h^{-1}$，有限全支撑保证严格正定。零场写 $G=C_0$、$D=D_0$。令 $U_{iabc}=-\kappa_4(\sigma_i,\sigma_a,\sigma_b,\sigma_c)$ 在零场取值，位置可重复。$P$ 是零场向全部一次自旋张成空间的正交投影。以下五条均为对**任意有限铁磁图**的全称命题。它们互相等价。

1. 零场下 $D_{ij}\le0$，$i\ne j$。
2. 零场下甚至 $-D_{ij}\ge J_{ij}$，$i\ne j$。
3. 零场下任意四标有
$$
                 \rho_i(a,b,c)=\sum_j D_{ij} U_{jabc}\ge0.         \tag{1}
$$
4. $h\ge0$ 时，$C_h$ 每个矩阵元对每个指定的单点磁化坐标的偏导都非正。磁化坐标是用 $h\mapsto m_h$ 的局部逆，不固定其余外场而是固定其余磁化。等价地
$$
                       -D_h\partial_{h_k} C_h\ge0                 \tag{2}
$$
    按矩阵元成立，对每个 $k$ 如此。
5. 零场下任意两个三元站集 $A,B$（可有交）有
$$
        E[(I-P)\sigma_A\cdot (I-P)\sigma_B]\ge0,\qquad
                       \sigma_A=\prod_{a\in A}\sigma_a .          \tag{3}
$$

证明需要增删顶点或改变键强，未声称在同一张图上五条等价。

## 由逆矩阵符号到一腿源荷

写 $b(A)=D E[\sigma\sigma_A]$，即 $P\sigma_A=b(A)^{\mathsf T}\sigma$。对 $A=\{a,b,c\}$ 三标互异，

$$
  \rho_i(a,b,c)=\mathbf1_{i=a}G_{bc}+\mathbf1_{i=b}G_{ac}
                           +\mathbf1_{i=c}G_{ab}-b_i(A).           \tag{4}
$$

先取 $i\notin A$，新增一个自旋 $w$，用三条同强度 $s>0$ 的键连向 $A$。给定所有原自旋，

$$
 E[\sigma_w\mid\sigma]
          =u_s(\sigma_a+\sigma_b+\sigma_c)-v_s\sigma_A,\qquad
 v_s=(3\tanh s-\tanh(3s))/4>0 .
$$

由 1，$\sigma_w$ 对其余全部自旋的线性回归系数非负，因为等于新图 $-D_{wi}/D_{ww}$。其中第 $i$ 项是 $-v_s b_i^{(s)}(A)$，上标指新图在原顶点上的边际。故 $b_i^{(s)}(A)\le0$，送 $s\downarrow0$ 即可。

再取 $i=a$。记 $\sigma_a$ 对其余自旋的线性回归为 $\sum_{j\ne a}p_j\sigma_j$，$p_j\ge0$，回归余项 $r$ 满足 $E[r\sigma_a]=E r^2>0$。于是

$$
 G_{bc}-b_a(A)=
    \frac{\sum_{j\ne a}p_j\operatorname{Cov}
                         (\sigma_a\sigma_j,\sigma_b\sigma_c)}{E r^2}
           \ge0
$$

由 GKS。若近三标中有重复，例如 $a=b$，则 $U_{jaac}=2G_{ja}G_{ac}$，式 (1) 显然成立。故 $1\Rightarrow3$。

## 由磁化坐标的偏导恢复逆矩阵符号

把 $h\ge0$ 实现为额外自旋 $o$ 的连边，$h_i=J_{oi}$，加星号指所得零场图。矩阵分块给出

$$
     G^*=\begin{pmatrix}1&m_h^{\mathsf T}\\m_h&C_h+m_hm_h^{\mathsf T}\end{pmatrix},
     \quad D^*_{VV}=D_h,\qquad D^*_{Vo}=-D_h m_h .
$$

逐项展开 $U^*$，

$$
   U^*_{i o j k}=-\kappa_{3,h}(\sigma_i,\sigma_j,\sigma_k)
                             +2 m_i m_j m_k,\qquad
   U^*_{o o j k}=2m_jm_k .
$$

所以 $i\ne o$ 时，$\rho_i^*(o,j,k)=-(D_h\partial_{h_k} C_h)_{ij}$。三阶导数对称，链式法则也给这是 $-\partial_{m_i} C_{jk}$。得到 $3\Rightarrow4$。

沿 $rh$，置 $A(r)=-D_{rh}\,dC_{rh}/dr$。由 4，矩阵 $A(r)$ 逐项非负，$dD_{rh}/dr=A(r)D_{rh}$。对 $0\le s\le r$，$D_{rh}C_{sh}$ 从 $r=s$ 的单位阵按该线性方程演化，迭代积分给逐项下界 $I$。故

$$
             D_h m_h=\int_0^1 D_h C_{sh} h\,ds\ge h .              \tag{5}
$$

将任一零场图的任一站视为 $o$ 即得 2。显然 $2\Rightarrow1$。上述推导也给 $0\le h'\le h$ 时 $D_h C_{h'}\ge I$，只需改成从 $h'$ 至 $h$ 的线段。进一步，若这些全称命题成立，则对所有非负场和 $i\ne j$ 有 $-(D_h)_{ij}\ge J_{ij}$，由 $D_{VV}^*=D_h$ 即得。

## 三次余项

假定 1。对 $A,B$ 同时各新增一个三脚星 $w,z$，强度相同 $s$，不互连。先剔除全部原站一次回归。由 Schur 补，新星的两个回归余项的二阶矩阵正是新图逆协方差在 $w,z$ 上的主块再求逆。其非对角元非负。给定原站后两星独立，故余项的交叉配对为原站新边际下 (3) 的左侧乘 $v_s^2$。除去此因子，令 $s\downarrow0$，得 $1\Rightarrow5$。

反过来假定 5。先看最大度数三、且每条边至少一端度数至多二的零场图。度数至多二的站，其条件磁化是邻站的非负线性组合。对两邻站的强度 $p,q$，第一项系数为 $(\tanh(p+q)+\tanh(p-q))/2\ge0$，另一系数交换 $p,q$。因此所有含这种站的逆矩阵非对角元都非正。

剩下两个三度站 $w,z$ 不相邻。把其余站集记为 $S$。给定 $S$ 后它们独立。三脚星的条件均值含三个一次项和一项 $-v\sigma_A$，其中 $v\ge0$。确实若三条键为 $p,q,r$，先按第三腿取符号差得到函数
$$
           g_r(u)=\frac{\tanh(u+r)-\tanh(u-r)}2
                 =\frac{\sinh(2r)}{\cosh(2u)+\cosh(2r)} .
$$
三次系数正是 $(g_r(p+q)-g_r(p-q))/2\le0$。

消去两个星后 $S$ 边际仍为零场铁磁两体模型。每颗星给 $S$ 的边际对数权加 $\log\cosh(p\sigma_a+q\sigma_b+r\sigma_c)$ 及常数。这是三变量偶函数，只有常数和二体项。任一二体项非负，因为固定第三站后的混合符号差是凸函数 $\log\cosh$ 的两次正步长差分。即使两颗星共用邻点，也只需把两份贡献相加。

因此 $w,z$ 的一次回归余项交叉配对是两颗星的 $v$ 的乘积乘 $S$ 图上的 (3)，从而非负。再用上面的二乘二 Schur 补，得 $D_{wz}\le0$。至此已证明特殊图类上的 1。

对一般图，把高次站拆成若干个副本，以有限强度 $L$ 的键连成路径，将原站的每条入边分配给不同副本，使所有度数至多三。再给每条边插入一个二度站，原键 $p$ 替换为两条强度 $b$ 的键，满足 $\tanh^2 b=\tanh p$。逐个消去二度站会精确恢复原键。所得图属于上述特殊图类。在任意零场图，若逆二点矩阵非对角非正，保留任意站集后对其二点矩阵求逆仍有同一性质，逐个消元时从非对角元减去非负数即可。因此每个原站仅保留一枚代表，仍有 1。最后 $L\to\infty$，每条副本路径上的自旋趋于全相同，代表站律趋于原图。原图二点正定，逆矩阵连续。证得 $5\Rightarrow1$。

## 尚缺处

这里没有证明任意图上的 (3)。若得到它，由 (1) 和 t13s [连续源荷稿](../../20261211-tangent-uniqueness/rigidity/continuum.md) 的总变差与弱收敛，三标的连续负连通四点的一腿逆核将是非负可积密度。只能使用有限自由宿主先取耗尽且保持相应逆核的极限，这一步另需核验，见 [连续传递](transmit.md)。
