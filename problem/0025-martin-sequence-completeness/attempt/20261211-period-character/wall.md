# 小参数的二阶项与实周期的界

本节给出[齐次积分](crossing.md)在零附近的普适二阶项，并由边际分布推导实周期的两侧界。主要用途是[排除添加辅助积分后的规模混淆](stable.md)。热带首项的背景见 [Panzer 的 Hepp 界](https://arxiv.org/abs/1908.09820)和 [Arkani-Hamed、He、Lam 的 stringy canonical forms](https://arxiv.org/abs/1912.08707)。[旧稿](https://github.com/TheorySwampland/phi4-period/blob/2796d0a6b1a2daf54a443d3acbfb8a8ffa1cb220/research/martin-sequence-completeness/work/small-mellin-normalization.md)处理了零阶及一次修正。

设 $m$ 为原题图删点后的边数，$D=m-1$，$\mathcal H=\lim_{t\downarrow0}t^D I_G(t)$。则

$$
 \boxed{\displaystyle
 \frac{t^D I_G(t)}{\mathcal H}
   =1-\frac{m}{2}\zeta(2)t^2+O(t^3).} \tag{1}
$$

令 $b(t)=t\mathrm B(t,t)/2$，$\mathrm B(t,t)=\Gamma(t)^2/\Gamma(2t)$。对全部 $t>0$，有

$$
 b(t)^{m-1}\ \le\ \frac{t^D I_G(t)}{\mathcal H}\ \le\ b(t)^{m/2}.
 \tag{2}
$$

特别在物理点，

$$
 \boxed{\displaystyle
 \frac{\mathcal H}{2^{m-1}}\le P(G)\le \frac{\mathcal H}{2^{m/2}}.} \tag{3}
$$

除三点图外，(2)、(3) 的不等号全部严格。实际上 $I_G(t)/\mathrm B(t,t)^{m-1}$ 随 $t$ 严格递增，$t^D I_G(t)/b(t)^{m/2}$ 严格递减，三点图时两者均为常数。

## 一般权重

先证明一个更一般的 (1)。设 $\Psi=\sum_A x^A$ 为拟阵的基多项式，$A$ 同时表示基及其指示向量。设 $\lambda>0$，$\eta$ 在基多面体的 $\lambda$ 倍内部，要求该多面体在 $\sum x_i=\operatorname{rank}$ 中满维。定义

$$
 I(t)=\int\left(\frac{\Psi(x)^\lambda}{x^\eta}\right)^{-t}d\log x
$$

并固定一个坐标为一。仍用 $D=m-1$ 和相应热带首项 $\mathcal H$。则

$$
 \frac{t^D I(t)}{\mathcal H}
 =1-\frac{\zeta(2)}{2}\sum_e\eta_e(\lambda-\eta_e)t^2+o(t^2).
 \tag{4}
$$

图取互补树拟阵、$\lambda=2,\eta_e=1$ 即可。严格内点性来自原题收敛。在图的情形，[锥积分延拓](reconstruction.md)保证 $t^D I_G$ 在零点解析，故可写 (1) 的三阶余项。

### 相邻基的贡献

在 $E=\mathbf1^\perp\subset\mathbb R^m$ 上用欧氏体积。由齐次性，把原有对数图表沿 $\mathbf1$ 投到此空间只产生一个固定倍数。该倍数在分子分母相消，下文在积分和首项中同时略去。记

$$
 v_A=\lambda A-\eta,\quad
 h(y)=\max_A v_A\cdot y,\quad
 C_A=\{y:h(y)=v_A\cdot y\}.
$$

内点条件给出 $h(y)\ge c|y|$，$c>0$。缩放 $\log x=y/t$ 后，在 $C_A$ 上设

$$
 L_t(y)=\log\left(1+\sum_{B\ne A} e^{-(A-B)\cdot y/t}\right).
$$

则
$t^D I(t)=\int_E e^{-h(y)} e^{-\lambda t L_t(y)}dy$，
$\mathcal H=\int_E e^{-h(y)}dy$。$L_t$ 一致有界且几乎处处趋于零。用二阶余项及支配收敛，得

$$
 t^D I(t)=\mathcal H-\lambda t\int_E e^{-h} L_t\,dy+o(t^2).
$$

对每个 $B\ne A$，先仅保留对数中的一个竞争项。写 $n=(A-B)/|A-B|$，在 $C_A$ 上分解 $y=u+t s n$，$u\perp n,\ s\ge0$。积分除以 $t$ 后的被积函数由
$e^{-c|u|}\log(1+e^{-|A-B|s})$ 控制。极限中 $u$ 必须在 $C_A\cap C_B$。若交集不是余维一，则贡献为零。若是余维一，在该面的相对内部只有两基并列，故对每个 $s>0$，充分小的 $t$ 使 $u+t s n\in C_A$。此时极限贡献为

$$
 \frac{\zeta(2)}{2|A-B|}
 \int_{C_A\cap C_B} e^{-h}\,dS ,
$$

因为 $\int_0^\infty\log(1+e^{-s})ds=\sum_{j\ge1}(-1)^{j-1}/j^2=\zeta(2)/2$。一维中的零维面积按计数测度理解。

把单项对数相加与原 $L_t$ 之差非负且不超过各对单项对数较小者之和。这由总对数至少是单项最大值、至多是单项之和得到。在刚才的坐标中，两个单项同时有贡献要求三个基并列。三个不同的 $0,1$ 向量不共线，故这样的 $u$ 为零测集，按同一控制函数该误差积分为 $o(t)$。

相邻两基只交换一个元素，故 $|A-B|=\sqrt2$。对此也可直接给基赋一般的并列最高权，恰两基最大。如果它们相差多于一次交换，对某个 $e\in A\setminus B$，对称基交换给出可同时双向交换的 $f\in B\setminus A$。二者权重只能相同，否则某一基可增权，遂出现第三个最高基。对称交换可由 $B+e$ 中的圈与 $A-e$ 所张超平面的补得到，圈与余圈不能只交于 $e$。

两侧合计，记 $W_{AB}=\int_{C_A\cap C_B}e^{-h}\,dS$，无序求和得到

$$
 \lim_{t\downarrow0}t^{-1}\int_E e^{-h} L_t\,dy
 =\frac{\zeta(2)}{\sqrt2}\sum_{A\sim B}W_{AB}.
$$

### 消去面的总面积

在各锥体上分别积分 $e^{-h}$ 的梯度，内部面抵消，给出
$\int e^{-h}\nabla h=0$。再积分 $e^{-h}\nabla h$ 的散度，两侧法向梯度的跳跃量为 $|v_A-v_B|=\lambda\sqrt 2$，故

$$
 \lambda\sqrt2\sum_{A\sim B} W_{AB}
 =\int_E e^{-h}|\nabla h|^2\,dy .
$$

二式可先在球内实施，再利用指数衰减去掉外球面。按概率权重 $e^{-h}/\mathcal H$，几乎处处唯一的最高基 $A$ 满足 $\mathbb E v_A=0$，故 $\mathbb E A_e=\eta_e/\lambda$。用 $A_e^2=A_e$，

$$
 \mathbb E|v_A|^2=\sum_e(\lambda\eta_e-\eta_e^2).
$$

代回即证 (4)。

## 用树分布估计有限参数

回到原题，记 $Z(t)=t^D I_G(t)$。在缩放坐标上取归一化积分测度。给定 $y$，令 $p$ 是各互补树 $A$ 的概率分布，$p_A=e^{A\cdot y/t}/\sum_B e^{B\cdot y/t}$，$p_e=\sum_{A\ni e}p_A$ 是单边占用概率。用 $S(p)$ 表示这个有限分布的 Shannon 熵，$h_2$ 表示二元熵，对数取自然底。对 $t$ 求导有

$$
 (\log Z)'(t)=-2\,\mathbb E_t S(p). \tag{5}
$$

确实 $t\log\sum_A e^{A\cdot y/t}$ 对 $t$ 的导数为熵。熵有界，积分由 $e^{-h}$ 控制，允许微分。

### 边际的分布

对每个 $e$，可另选一条边固定为一。由于所有 $p_e$ 不依赖共同伸缩，且不同图表的对数 Jacobian 绝对值一，此举不改分布。将树多项式写为 $a x_e+b$，固定其它变量后

$$
 p_e=\frac{a x_e}{a x_e+b},\qquad
 \frac{x_e^{t-1}dx_e}{(a x_e+b)^{2t}}
 =(ab)^{-t}p_e^{t-1}(1-p_e)^{t-1}\,dp_e .
$$

所以 $p_e$ 服从 $\operatorname{Beta}(t,t)$，甚至独立于这套图表中的其它边参数。由 beta 积分求导，

$$
 \mathbb E_t h_2(p_e)=
 \psi(1+2t)-\psi(1+t)=-\tfrac12(\log b(t))' ,
$$

其中 $\psi$ 为 gamma 函数的对数导数。

### 两个熵不等式

对每组固定边参数，

$$
 \frac12\sum_e h_2(p_e)\ \le\ S(p)\
 \le\ \sum_{e\ne e_0} h_2(p_e)
 \quad\text{对任意一条 }e_0. \tag{6}
$$

右侧因为基大小固定，去掉一项指示数仍决定整个基，再用熵的次可加性。若 $m>2$，各个 $p_e$ 在零和一之间，而剩下 $m-1$ 个指示数不可能全零，故它们并非独立，右侧严格。

为证左侧，将互补树的满秩圈矩阵的第 $e$ 列乘 $\sqrt{x_e}$，得矩阵 $C$。令 $K=C^{\mathsf T}(CC^{\mathsf T})^{-1}C$。按 Cauchy–Binet 和满秩子式为 $0,\pm1$ 的原圈矩阵性质，$p_A=\det K_{A,A}$。取列参数的对数导数也得 $p_e=K_{ee}$。正交投影的互补子式给出 $p_A=\det (I-K)_{A^c,A^c}$，可把 $C$ 的行正交归一后补为正交阵并取互补子式。故 Hadamard 不等式给出

$$
 p_A\le\prod_{e\in A}p_e,\qquad
 p_A\le\prod_{e\notin A}(1-p_e).
$$

分别取负对数，再按 $p_A$ 平均，两个不等式相加除二即得。若 $m>2$，删点图至少三边连通，任两条边能同时处在某个互补树中。第一组 Hadamard 不等式若全部等号，$K$ 就是对角阵，与投影对角元全在零与一之间矛盾。故左侧也严格。

将 (6) 代入 (5)，得到

$$
 (m-1)(\log b)'\le (\log Z)'\le(m/2)(\log b)' .
$$

用 $Z(0)=\mathcal H,b(0)=1,b(1)=1/2$ 积分，即得 (2)、(3) 及单调性。三点图直接有 $I_G=\mathrm B(t,t)$。
