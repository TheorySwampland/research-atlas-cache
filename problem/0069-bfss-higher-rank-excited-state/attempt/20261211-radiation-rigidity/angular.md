# 大角动量下的算子下界

[入口](ATTEMPT.md) · atlas-69

本节复用旧单元的[经典主序法](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/full-classical-obstruction.md)、[半径余量](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/classical-radius-gap.md)及[根方差](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-root-weighted-core.md)。为把后面的嵌入能窗与旧稿的其它结论分开，给出所用下界的证明。另一个要点是把内部和外部的角动量代价加在一起，而非取两者之一。

## 标度

令 $\lambda=(n,b,m,d)$ 为普通 $\operatorname{Spin}(9)$ 最高权的正交坐标，$n\ge b\ge m\ge d\ge0$，整权或半整权均可。置

$$
F(a,b,c)=\inf_{q_i>0}\left(\sum_{i=1}^3\frac{l_i^2}{2q_i}
    +\sum_{i<j}q_iq_j\right),\qquad l=(a,b,c),
\qquad F_*=F(b,m,d),\quad \Omega=b^{2/3}m^{-1/3}.
$$

以下用到 $\Omega$ 时 $m\ge1$。对 $a\ge b\ge c\ge0,b>0$，写 $W=a^{2/3}b^{-1/3}$。有

$$
F\asymp (ab)^{2/3},\quad
\partial_1 F\asymp a^{-1/3}b^{2/3},\qquad
\partial_2 F,\partial_3 F\asymp W,\quad
\|\nabla^2 F\|\lesssim W/b .
\tag{1}
$$

在 $c=0$ 取有符号正向延拓的一侧导数。确实，先极小化第三半径，令 $q_1=a^{4/3}b^{-2/3}x$，$q_2=b^{4/3}a^{-2/3}y$，则

$$
\frac{F(at,bu,bv)}{(ab)^{2/3}}
=\inf_{x,y>0}\left(\frac{t^2}{2x}+\frac{u^2}{2y}
 +xy+v\sqrt{2(x+(b/a)^2y)}\right).
\tag{2}
$$

$t,u$ 在一附近、$0\le v\le2$ 时，前三项使极小点留在固定正紧集。对数变量下它们给出一致的正 Hessian，最后一项是非负倍的凸函数。隐函数定理及包络求导给出 (1)。有界标签移动至多改变 $C W$ 的能量（$b$ 大时）；降低每个坐标至多 $j\le b/2$ 时，损失 $\lesssim jW$。大于此范围时可用 $F\lesssim bW$。

## 无 Gauss 条件的经典估计

令 $\ell_1\ge\cdots\ge\ell_4\ge0$ 是经典空间角动量矩阵 $L$ 的四个平面奇异值，$R_X=|X|$。纯玻色能量 $H_{\rm B}^{\rm cl}$ 满足

$$
H_{\rm B,2}^{\rm cl}\ge F(\ell_1,\ell_2,\ell_3),\qquad
H_{\rm B,3}^{\rm cl}\ge F(\ell_2,\ell_3,\ell_4)+\ell_1^2/(11R_X^2).
\tag{3}
$$

半径为零的分式按去心界使用。选色正交基使 $X$ 的非零列 $x_i$ 两两垂直，令 $q_i=|x_i|^2$，$z_i=\sqrt{q_i}|p_i|$。动能至少为 $\sum z_i^2/(2q_i)$，且 $L=\sum x_i\wedge p_i$。删除任意 $k$ 列只减去秩至多 $2k$ 的矩阵，故由核范数的最佳低秩逼近
$\sum_{i>k}z_i^\downarrow\ge\sum_{i>k}\ell_i$。据此 $z$ 属于 $(\sum z_i-\sum_{j\ge2}\ell_j,\ell_2,\ell_3,\ell_4,0,\ldots)$ 的置换凸包，必要时去掉强制为零的末项。

二阶势为 $\sum_{i<j}q_iq_j$。三阶势至少为

$$
B(q)=Q^2/4-\tfrac12\sum q_i^2+(2\max q_i-Q)_+^2/4,\qquad Q=\sum q_i.
$$

确实，作空间正交旋转使非零行 $A_i$ 迹正交且 $\operatorname{Tr}A_i^2=q_i$。由无迹三阶矩阵的 $\operatorname{Tr}A^4=(\operatorname{Tr}A^2)^2/2$ 极化，势为前两项加 $\frac32\|\sum_i(A_i^2-q_i I/3)\|^2$。每个括号的长度为 $q_i/\sqrt6$，故反三角不等式给出下界。

这两个势下界均逐坐标非减，可以删除 $z_i=0$ 的列。固定 $a_i=z_i/q_i>0$，在上述凸包上最小化仿射函数 $\sum_i a_i z_i/2+t\sum_i z_i/a_i$ 加以 $q_i=z_i/a_i$ 代入的势下界，$t\ge0$。沿坐标交换线该函数为凹函数。三阶的平衡区二阶导数是 $-(1/a_i+1/a_j)^2/2$，不平衡区势只含非最大项的两两乘积，二阶导数非正，分界上一阶连续。二阶模型同理。置换多面体每条边平行于坐标交换线（由暴露面内只能交换等系数位置即见），故逐面下降可取顶点。重排使大半径配大荷。二阶的结论即得。

三阶剩至多四个半径 $u\ge v\ge w\ge z$，相应荷 $A\ge b'\ge c'\ge d'$，$A\ge\ell_1$，余者为 $\ell_2,\ell_3,\ell_4$。零项按极限，$c'=0$ 时直接用动能 Cauchy 界。设 $Q'=u+v+w+z$。若 $u\ge v+w+z$，去掉首项动能后已至少是 $F(b',c',d')$。否则令 $p=u+v,s=w+z,t'=u-v,h=uv/p$，则

$$
B-hs-wz=\frac{(p-s)(ps-(t')^2)}{4p}\ge0 .
$$

前两荷均按 $b'$ 合并到半径 $h$。若 $h\le9w/16$，用几何均值替换 $h,w$ 会使势不增，动能降低至少 $(c')^2(1-\sqrt{h/w})^2/(2h)\ge(c')^2/(8Q')$。否则 $x=s/p\le 8(1-y^2)/9$，$y=t'/p\le x$，上式与 $hs$ 之比至少 $(1-x)/(1+x)\ge1/17$。可将 $h$ 增至 $18h/17$，动能降低至少 $(b')^2/(36h)\ge (b')^2/(9Q')$。故余量至少 $(c')^2/(9Q')$。改合并 $u,w$，同一非负式因 $u+w\ge v+z,u-w\le v+z$ 仍适用，保留首项荷的余量至少 $(A^2-(c')^2)/(2Q')$。按 $9/11,2/11$ 混合两个下界得 $A^2/(11Q')$。半径在顶点选择时可能改变，因此保留上段的 $tQ'$，先得
$H_{\rm B,3}^{\rm cl}+tR_X^2\ge F+2\ell_1\sqrt{t/11}$，再对 $t$ 优化，得到 (3)。

## 从角动量到量子形式

记 $H_{\rm B}=T+U$。在总普通类型上（含有限个费米旋转因子），有

$$
\begin{aligned}
H_{\rm B,3}|_\lambda
&\ge F_*-C\Omega+(n-C)_+^2/(11R_X^2),\\
H_{\rm B,2}|_\mu
&\ge F(\mu_1,\mu_2,\mu_3)-C\mu_1^{2/3}\mu_2^{-1/3}
\qquad(\mu_2\ge1).
\end{aligned}
\tag{4}
$$

第二式对任意内部色类型成立。为说明对相近角荷的常数，记 $\lambda$ 或 $\mu$ 为 $\Lambda$，取 $h_i=\Lambda_i+5-i$，$M$ 为四个 Cartan 平面荷 $h_i$ 的斜矩阵。对 $iM$ 的有序本征值 $\xi_j$，在相应复正交基中定义

$$
\mathcal R(L-M)=\sum_{j,k}
\frac{|(iL-iM)_{jk}|^2}{1+|\xi_j-\xi_k|}.
$$

令 $G(L)$ 表示 (3) 对应的三荷函数，$W_*$ 表示 (4) 对应的误差标度。存在 Cartan 线性泛函 $l$，系数 $O(W_*)$，使

$$
G(L)\ge G(M)+l(L-M)-C W_*\mathcal R(L-M).
\tag{5}
$$

证明如下。令 $D=iL-iM$，$\sigma=\sqrt{\mathcal R}$。由极小极大原理在 $\xi_j$ 以下谱空间估计扰动，若单位向量离上端的平均差为 $x$，则 $|v^*D v|\le\sigma\sqrt{1+2x}$。故每个本征值移位至多 $\sigma+\sigma^2/2$，下侧同理。当 $\sigma$ 充分小时，移位为 $D_{jj}+O(\sigma^2)$。为见后一式，对补空间按 $|\xi_k-\xi_j|^{-1/2}$ 两侧加权，有界扰动范数至多 $\sqrt3\sigma$，因为对 $k,l\ne j$ 有 $1+|\xi_k-\xi_l|\le3|\xi_k-\xi_j||\xi_l-\xi_j|$。相邻间距至少一，故补空间带权逆一致有界，Schur 补中的二次误差由 $C\sigma^2$ 控制。于是 (1) 的 Taylor 估计给小扰动下的 (5)，其中 $l$ 为相应三个带符号 Cartan 变分乘频率导数。若 $\sigma$ 不小，移位至多 $C\sigma^2$，将三个荷同时下调这么多并用 (1) 后的单调损失界即可，$|l(L-M)|\le C W_*\sigma$ 也能吸收。

在总最高权向量上，$\mathcal R$ 的期望对轨道角动量 $J^{\rm orb}=J-S_{\rm spin}$ 为 $O(1)$。确实 Cartan 偏差是有界矩阵；每一实根对的方差和为 $\langle\Lambda,\alpha\rangle$，这是升算子湮灭与根对交换子的恒等式，按不同正交规范至多改变固定倍数。$iM$ 本征基中相应非零项的本征值差恰为 $h_i-h_j,h_i+h_j$ 或 $h_i$，足以支付该方差。矩阵 $S_{\rm spin}$ 有界，且 $l$ 期望误差至多 $C W_*$。将 (5) 代入 (3)，把首荷平方换为 $L_{12}^2$，每个固定 $X$ 下得到一个对真实动量非负的二次多项式。齐次化后其矩阵半正定，故也可在复向量 $(-i\nabla\Psi(X),\Psi(X))$ 上取值并积分。没有对一般正符号作 Weyl 保正假设。$J^{\rm orb}_{12}$ 在最高权向量上为 $\Lambda_1-S_{{\rm spin},12}$，与半径权对易。旋转不变性将所得界传至整个同型分量。这证明 (4)。

## 外部角荷的代价

以下沿 $m\to\infty$ 的任意标签序列。二分裂中把外方向 $\hat y\in S^8$ 固定时，外快振子的第 $j$ 激发层连同有限费米载体，作为 $\operatorname{Spin}(8)$ 表示，所有权坐标绝对值至多 $j+C$。这是因为每次玻色产生贡献一个矢量，费米因子有限。若子普通类型 $\mu$ 与此层相配能给父 $\lambda$，则

$$
\mu_i\ge(\lambda_{i+1}-j-C)_+,\quad 1\le i\le3,\qquad
\mu_4\le C.
\tag{6}
$$

前一式由 $B_4\downarrow D_4$ 正交交错、张量权移动界和互反性得到。后一式因为子玻色坐标只有三条九维向量，泛稳定群为 $\operatorname{Spin}(6)$，再张量有限子 Clifford 只带来固定移动。这里的 $j$ 为从标量真空起算的总玻色与费米快占据。对完整子量子形式，(4)、(6) 蕴含

$$
H_{\rm B,2}|_\mu\ge F_*-C\Omega(j+1).
\tag{7}
$$

确实 $j\le m/4$ 时 $\mu_2\gtrsim m$，故 (4) 的误差至多是 $F(\mu_1,\mu_2,\mu_3)$ 的 $C/m$ 倍。先乘此相对系数，再按 (6) 下调至目标；大 $j$ 直接用非负性及 $F_*\lesssim m\Omega$ 即可。未对 $\mu_1$ 加上限。

令 $j$ 有一固定上界，外方向连同该快层和中心 Clifford 的旋转类型为 $\nu$，则 $\nu_2,\nu_3,\nu_4$ 只在固定范围内。若 $\nu_1\le(1-\xi)n$，$\xi>0$ 固定，则存在 $c_\xi>0$ 使大 $m$ 时

$$
H_{\rm B,2}|_\mu\ge F_*+c_\xi(nm)^{2/3}.
\tag{8}
$$

因为 $\lambda$ 是 $V_\mu\otimes V_\nu$ 的成分，四个坐标之和不超过两因子相应和。故前三个子坐标之和至少是 $b+m+d+\xi n-O(1)$。结合 (6)，将下界三元组移动有界距离后，至少有一个坐标额外增大 $c\xi n$。沿增加路径，最大坐标可先截到 $O(n)$，第二大坐标 $\gtrsim m$。由 (1) 每一频率至少 $c m^{2/3} n^{-1/3}$，故能量额外增加 $\gtrsim_\xi (nm)^{2/3}$。取 (4) 的相对误差 $O(1/m)$ 仍得 (8)。该论证同样适用于初始真空的自由球谐阶数 $\ell\le (1-\xi)n$，把有限中心旋量一并计入 $\nu$ 即可。
