# 四枚镜偶磁窗足以分离三次外响应

ising-c4-03，Lacia。版本 2，2026-12-11。研究对象是三维最近邻临界零场自由态的实际磁切线 $X$。本页给出一条条件分离定理。用 t13w [三次外响应](../../20261211-scale-rigidity/mirror/cycle.md) 的定义及 t13s 的全尺度磁混合，不用尺度律、纯幂或共形。所需的格上消去仍待证。

## 陈述

设 $H$ 是一个中心化、翻号偶、平移及正交变换不变的实线性泛函，定义在每个有界区域的二次可积读数上。要求

$$
 H(F)=H(E[F\mid\mathcal E_D]),\qquad
 |H(F)|\le C_H R^3 E|F| \quad (F\text{ 读半径 }R\text{ 的球 }D).
 \tag{1}
$$

$\mathcal E_D$ 是开球外资料，条件均值可在任一外侧薄壳读取。只要求 $R\ge1$ 的增长界。假设一份中心化读数 $F$ 在半径 $u\ge1$ 的球内，$R/u$ 充分大，则有

$$
 \|E[F\mid\mathcal E_{B_R}]\|_\infty
           \le C (u/R)^\alpha E|F|,\qquad \alpha>1/2 ,
 \tag{2}
$$

两球同心。用 t13s [自旋图样混合](../../20261211-tangent-uniqueness/fk/mixing.md) 与[严格滑动磁幂](../../20261211-tangent-uniqueness/rigidity/upper.md)，先传有界柱事件再逼近可得。另用磁窗的 Wick 矩上盖、平稳性及局部二点可积。

任取一张过原点的镜 $\theta$，记 $T=(X-\theta X)/2$，$S=(X+\theta X)/2$。若对任何 $m\ge0$ 与 $0\le d\le 2$ 和相应非负光滑紧支窗均有

$$
    H\left(\prod_{i=1}^{2m} T(f_i)
              \prod_{j=1}^{2d} S(g_j)\right)=0 ,
 \tag{3}
$$

则 $H=0$。只需要镜一侧的窗，因为另一侧按镜像换元，镜面薄带由二点可积和 Wick 矩界舍去。允许 $H$ 为两份满足 (1) 的泛函之差。若采用 t13w [无穷远解析性](../../20261211-scale-rigidity/mirror/infinity.md)，则所有窗还可先限在正侧任一指定开球。对各磁点互异且轨道分离的核作解析延拓，再去碰撞带即可。

## 最小非零阶与大距离的多团估计

反设 $H\ne0$。取最小非零磁阶 $N$，它为正偶数。存在性来自磁窗的指数矩及多项式在局部二次空间稠密。写

$$
  M(f_1,\ldots,f_N)=H\left(\prod_{i=1}^N X(f_i)\right).
$$

它给 $(\mathbb R^3)^N$ 上的缓增分布。具体地，将每枚测试按单位立方的光滑分割拆开，中心 $x_i$ 处的每项由 (1) 和 Wick 上盖控制为

$$
  C_N (1+\max_i|x_i|)^3\prod_i\|f_i\|_{\infty,Q(x_i)},
$$

其中 $Q(x_i)$ 是固定倍单位立方。求和给 Schwartz 连续多重线性型，取其分布核。以下用复线性延拓。

把指标分成 $k\ge6$ 个非空团 $C_j$。给每一团固定不同的速度 $v_j\in\mathbb R^3$。对固定 Schwartz 窗，记 $\tau_x f(y)=f(y-x)$。有

$$
 \lim_{R\to\infty}
 M\big((\tau_{Rv_j} f_i)_{i\in C_j,\ 1\le j\le k}\big)=0 .
 \tag{4}
$$

确实，按上面的单位立方估计，把每窗先切到距自己的中心 $R^\delta$ 以内，尾误差小于任意负幂。这里 $\delta>0$ 取到满足 $6(1-\delta)\alpha>3$。记每团局部磁窗积为 $F_j$，其各固定矩有统一界。最小性说明每一团可先换成 $F_j-EF_j$，因为展开中任何删去一整团的项都为低阶。选 $c>0$ 使各中心的半径 $2cR$ 球两两不交。

先选一枚半径 $O(R)$ 的共同大球 $D$，包含上述全部小球。按 (1) 及开壳分隔，对 $D$ 内任意读数 $Y$ 有 $H(Y)=E[h_D Y]$，其中 $h_D$ 只读 $D$ 外的固定薄壳，且 $\|h_D\|_\infty\le C R^3$。具体取 $H$ 在该薄壳上的有界密度，作用在 $E[Y\mid\mathcal E_D]$ 上即得。现在在普通期望 $E[h_D\prod_j(F_j-EF_j)]$ 中，逐团改成给定本团半径 $cR$ 球外的条件均值。$h_D$ 和其余团都在本球外，替换后的读数可只读本球外侧薄壳，故依次合法。按 (2)，每个条件均值的上确界范数为 $O(R^{-(1-\delta)\alpha})$。得总上盖 $O(R^{3-k(1-\delta)\alpha})=o(1)$，证明 (4)。

## 镜面的有限个字符方程

写 $\widehat M$ 为 Fourier 变换，动量点记 $p=(p_1,\ldots,p_N)$，每个 $p_i\in\mathbb R^3$。平移不变性给出支集约束 $\sum p_i=0$。对单位法向 $e$，令 $\theta_e$ 是相应镜像。$\theta_{e,A}$ 表对指标集 $A$ 中每个变量作镜像，其余不动。借 (3) 对任意 $e$ 使用，并以翻号及镜对称补上奇数个 $S$ 的自动消去，得到

$$
 \sum_{A\subset[N]}(-1)^{|A|}(-1)^{|A\cap J|}
             (\theta_{e,A})_*\widehat M=0\qquad (|J|\le5).
 \tag{5}
$$

这里 $J$ 标出 $S$ 的插槽。奇数个 $S$ 时 $T$ 的数目也是奇数，故总镜像变号。式 (5) 通过任意窗乘积并用分布连续性得到，包括对角线。

对任意 $p\in\operatorname{supp}\widehat M$，置

$$
 \mathcal A(p)=\{A\subset[N]:\sum_{i\in A}p_i=0\},\qquad
 b(p)=\dim_{\mathbb R}\operatorname{span}\{\mathbf1_A:A\in\mathcal A(p)\}.
$$

断言 $b(p)\ge6$。取一个 $e$ 避开所有非零子集和的垂直方向。在 $p$ 的某个邻域内，(5) 中只有 $A\in\mathcal A(p)$ 的项可能非零。这是因为在 $p$ 处对其余 $A$ 有 $\sum_i(\theta_{e,A}p)_i=-2e(e\cdot\sum_{i\in A}p_i)\ne0$，并且项数有限。若 $b(p)\le5$，在指标列上选出 $b(p)$ 个主元列 $I$，使限制到 $I$ 在上述行张成空间中单射。对 (5) 中 $J\subset I$ 的等式全部相加，系数中出现

$$
        \sum_{J\subset I}(-1)^{|A\cap J|}
                =2^{|I|}\mathbf1_{\{A\cap I=\varnothing\}} .
$$

因限制单射，只有 $A=\varnothing$ 可存活，迫使 $\widehat M$ 在此邻域为零，矛盾。该论证只取线性组合，允许 Fourier 变换含法向分布导数。

## 支集最小秩与独立平移

选 $p$ 在非空支集上使 $b=b(p)$ 最小，记行空间为 $W$。在 $p$ 的某个邻域 $U$ 内，不会出现新的零和子集。因此在 $U$ 内每个支集点的行空间都包含于 $W$，由最小性恰等于 $W$。于是

$$
 U\cap\operatorname{supp}\widehat M
    \subset\{q:\sum_i w_i q_i=0\ \text{对任意 } w\in W\}.
 \tag{6}
$$

取 $W$ 的一组基 $w^1,\ldots,w^b$ 为零一行，按列向量 $(w^1_i,\ldots,w^b_i)$ 相同与否划分指标。非空类数 $k\ge b\ge6$，因为矩阵行列同秩。取 $a_1,\ldots,a_b\in\mathbb R^3$ 使 $v_i=\sum_\nu w^\nu_i a_\nu$ 在不同类上均不同，只需避开有限个真线性子空间。

取乘积型光滑紧支截断 $\chi=\prod_i\chi_i(q_i)$，支在 $U$ 内而 $\chi\widehat M\ne0$。其逆 Fourier 变换 $m(x_1,\ldots,x_N)$ 为光滑函数，等于 $M$ 在一组固定 Schwartz 窗各自平移到 $x_i$ 后的值，允许按 Fourier 约定反射窗口。由 (6)，$\chi\widehat M$ 支在 $\sum v_i\cdot q_i=0$。它为有限阶的紧支分布，故乘上该线性式的充分高次幂后为零。直接验证可用距超平面 $\epsilon$ 的截断，若分布阶为 $l$，乘到 $l+1$ 次后截断积直到 $l$ 阶的上确界均为 $O(\epsilon)$。因此

$$
          R\longmapsto m(x_1+Rv_1,\ldots,x_N+Rv_N)
$$

为多项式。各固定 $x_i$ 并入窗口平移，(4) 又使该多项式在正无穷趋零。故 $m$ 恒零，矛盾，分离得证。

## 对 C 的使用范围

若能对每条实际切线的每个相容三次外响应证明 (3)，则按[周期逼近稿](../../20261211-scale-rigidity/mirror/cycle.md)可得 C。若只能证明这些配对由单一常数决定，则给 $\dim\mathcal N_X\le1$，可排除该稿的全有尺度律而 C 失败分支。其非尺度协变分支仍需排除一份非零响应。

本页使用 t13w `89369ac`、t13s `53550e6` 已列的磁混合、开壳分隔、严格幂等候选输入。Fourier 支集、有限字符和多团推导为本页的条件证明。未独立核验全部上游链。
