# 有界 CAR 模型的熵耗散与可见信息

沿用[有界模型](equation.md)。本节给出任意固定温度的必要方程和一个熵上界，刻画用有限阶矩计算熵时的精确余项。目标是比较不同秩上的热态。这里不假设余项消失。

## 独立 Majorana 反射

取 Hermitian 色基 $\operatorname{Tr}t_j t_k=\delta_{jk}$，写
$$
 x_a=(2n)^{-1/2}\sum_{j=1}^{n^2} t_j\gamma_{aj},
 \quad\gamma_{aj}=\gamma_{aj}^*,\qquad
 \{\gamma_{aj},\gamma_{bk}\}=2\delta_{ab}\delta_{jk}.
$$
以 $\ell$ 合并 $a,j$。对任一偶密度 $\rho$，置
$$
 \rho_t=\mathcal E_t\rho,\qquad
 \mathcal E_t=\exp(t\mathcal L),\quad
 \mathcal L A=\tfrac12\sum_\ell(\gamma_\ell A\gamma_\ell-A).
$$
每个反射的共轭作用两两对易，故 $\mathcal E_t$ 是独立地用概率 $(1-e^{-t})/2$ 作每个反射。偶的 Clifford 齐次 $k$ 次项乘 $e^{-kt}$，是因为一个不同指标的偶长度乘积恰在其自身指标的反射下变号。$t\to\infty$ 时 $\rho_t$ 趋于全最大混态。对 $t>0$ 有
$$
 a_t^{-1}\rho_t\le \gamma_\ell \rho_t\gamma_\ell\le a_t\rho_t,
 \qquad a_t=\coth(t/2).
\tag{1}
$$
把其余反射先作完即可。所有反射组合均有正权，均匀组合为完全去极化，故 $\rho_t$ 严格正。对数算符单调性给 $\|[\log\rho_t,\gamma_\ell]\|\le\log a_t$，与秩无关。

用 $S$ 表示 von Neumann 熵，定义
$$
 J_n(t)=n^{-2} S'(\rho_t)
    =\frac1{2n^2}\sum_\ell D(\rho_t\Vert\gamma_\ell\rho_t\gamma_\ell),
$$
左端的撇号指沿 $t$ 求导。由 (1) 有
$$
 0\le J_n(t)\le d\log\coth(t/2),\qquad
 n^{-2} S(\rho)=d\log2-\int_0^\infty J_n(t)dt.
\tag{2}
$$
支配函数靠近零为对数级，在无穷远指数衰减。每个 $D$ 项也由数据处理关于 $t$ 非增。

## 热矩的确定演化

考虑开链矩阵字、归一化色迹及其有限个乘积，必要时将标量算符乘色单位。取这些表达式的矩极限，包含任意多迹积。按[固定字重排](equation.md#固定字的重排)，这只需要所有闭环的极限。若 $\rho_n$ 的这些矩沿一列秩收敛至 $\phi$，则 $(\rho_n)_t$ 的矩对每个 $t$ 都收敛到一个由 $\phi$ 决定的 $\phi_t$。

证明时给每种 $\gamma$ 加一套独立的 CAR 生成元 $\gamma'$，第二套处于最大混态。将 $\gamma$ 替为 $e^{-t}\gamma+\sqrt{1-e^{-2t}}\,\gamma'$，再对第二套按分级张量取期望。此作用在各偶齐次单项式上正好是 $\mathcal E_t$，故完全一致。对固定字展开，第二套的偶矩由 CAR 和迹循环作带符号的 Wick 收缩。一条被删的配对自带 $1/(2n)$，色边重接至多产生一个新环，故展开为有限多个归一化多迹及 $1/n$ 的非负幂。跨环重排的修正同理。于是取秩极限合法。这一描述不以原热态是否分解为前提。

## 两个二次型

在矩阵值算符上对密度 $\rho_t$ 取
$$
 q(A,B)=\omega_t(\operatorname{tr}_n A^* B),\qquad
 r(A,B)=\omega_t(\operatorname{tr}_n B A^*),
 \qquad G=(r+q)/2.
$$
$\omega_t$ 是 $\rho_t$ 的期望。$D_t$ 是 $G$ 度量下 $(r-q)/2$ 的代表，即 $G(A,D_t B)=(r-q)(A,B)/2$。它是自伴收缩。在 $\rho_t$ 本征基中，$D_t$ 逐元乘以 $(p_i-p_j)/(p_i+p_j)$，即
$$
 D_t=\tanh\big(\tfrac12\operatorname{ad}_{\log\rho_t}\big).
$$
令 $v_a=\sqrt2 x_a$，$g(y)=y\operatorname{artanh} y$，$|y|<1$，端点取 $+\infty$。逐矩阵元展开，得到
$$
 J_n(t)=\sum_{a=1}^{2d} G(v_a,g(D_t)v_a).
\tag{3}
$$
确实每项对单个 $\gamma_{aj}$ 的归一化色系数为 $1/n^2$，而 $(p_i+p_j)g((p_i-p_j)/(p_i+p_j))/2$ 等于 $(p_i-p_j)\log(p_i/p_j)/4$。各 $G(v_a,v_a)=1$。

在矩极限 $\phi_t$ 上，同样的 $q,r,G$ 在所有奇次开链与迹的乘积的有限线性包上定义，商去 $G$ 零空间再完备得 $\mathcal K_{\phi_t}$。仍有自伴收缩 $D_{\phi_t}$ 代表 $(r-q)/2$。定义
$$
 J(\phi_t)=\sum_a G_{\phi_t}(v_a,g(D_{\phi_t})v_a).
\tag{4}
$$
该量由矩确定，可能的端点奇性按单调极限理解。

## 无须求模算符的有限检验

对 $0<s<1$、$\zeta=\pm1$，置
$$
 \begin{aligned}
  \mathcal V_{s,\zeta}(A;v)
    &=2\operatorname{Re}G(A,Dv)-G(A,(I+\zeta sD)A),\\
  A_{s,\zeta}(v)&=(I+\zeta sD)^{-1}Dv .
 \end{aligned}
$$
对有限或极限 Hilbert 空间，都有
$$
 G(v,g(D)v)=\frac12\sum_{\zeta=\pm1}\int_0^1
       \sup_A\mathcal V_{s,\zeta}(A;v)\,ds .
\tag{5}
$$
最优值减去任意一点的值为
$\|(I+\zeta sD)^{1/2}(A-A_{s,\zeta}(v))\|_G^2$。这是配方以及
$g(y)=\int_0^1 y^2/(1-s^2y^2)\,ds$。固定检验 $A$ 时，右端仅通过 $q,r$ 线性依赖矩。在极限空间，取有理复系数的固定多项式的可数集足够。对每个 $s,\zeta$ 先固定该检验再取极限，得
$$
 J(\phi_t)\le\liminf_n J_n(t),\qquad
 \limsup_n n^{-2}S(\rho_n)\le
 \mathcal S(\phi):=d\log2-\int_0^\infty J(\phi_t)\,dt .
\tag{6}
$$
两次用 Fatou 即可，零检验确保非负。故任何聚点压力还满足该聚点自身的 $\limsup n^{-2}\log Z_n\le\mathcal S(\phi)-\beta\phi(h)$，这里的上极限仅取产生该聚点的秩列。

更精确地，取增加的有限检验集 $\mathcal A_j$ 含零，并穷尽上述可数集。令 $J_{n,j}(t)$ 用 (5) 把最优值换成这套检验中的最大值。则
$$
 \mathcal S(\phi)-\liminf_n n^{-2}S(\rho_n)=
    \lim_{j\to\infty}\limsup_n\int_0^\infty
                   [J_n(t)-J_{n,j}(t)]\,dt .
\tag{7}
$$
因为 $J_{n,j}\le J_n$，对每个固定 $j$ 用 (2) 支配收敛，再用单调收敛。对每个 $n,j,t$，差为最优向量到检验集的加权距离平方的积分。因此这项正缺陷有具体的近似意义。若使用生成 $h$ 的热态而先不施加噪声，则下节可证明在 $t=0$ 的这一点缺陷为零。

## Gibbs 起点的精确性

令 $\rho_n=e^{-\beta n^2 h}/Z_n$，$h$ 为原固定多项式，$\beta>0$ 任意固定。在任一热矩收敛的秩列上有
$$
 J_n(0)\longrightarrow J(\phi)
         =\beta\,\phi(\mathcal L h).
\tag{8}
$$
因为 $S'(\rho_t)|_{0}=-\operatorname{Tr}(\mathcal L\rho_n)\log\rho_n
=\beta n^2\,\omega_n(\mathcal L h)$，只需证明左边与中间相等。

证明中 $D_0=-\tanh(\beta\delta_n/2)$。按[实时间逼近](equation.md#实时间演化)，它作用于任意固定的奇次矩阵多项式，可在联合算符范数中按秩一致地用同类多项式逼近。这个范数控制 $G$ 范数，$D_0$ 在 $G$ 中为收缩，所以逐次迭代可逼近 $D_0^l v_a$ 的每个固定次数。具体地，有限阶逼近的极限向量与 $D_\phi$ 作用的配对由 $G(A,D B)=(r-q)(A,B)/2$ 唯一确定。在 $G$ 中先取固定精度再让精度趋零，归纳即得所有标量谱矩的收敛。函数 $g$ 在端点无界，但
$$
 \sum_a G(v_a,(\operatorname{artanh}D_0)^2 v_a)
   =\frac{\beta^2}{4}\sum_a\|[H,v_a]\|_G^2\le C_{\beta,h}.
$$
由此尾部一致可积，连续截断后得 (8)。$\mathcal L h$ 的极限记号指固定词 OU 展开对 $t=0$ 的导数，有有限个收缩项。

对 $t>0$，(1) 也给出各基本反射的对数二阶谱矩界，但此时没有证明 $\log\rho_t$ 的实时间作用仍保留上述多项式闭包。故 (8) 不能直接积分以消掉 (7)。即使有了该积分的等号，仍须比较不同秩能实现的极限矩集合，或构造匹配的下界。这两点正是这里保留的缺口。

## 平滑后矩阵值的模作用界

还有比 (1) 逐个 Majorana 强的一致估计。对任意 $t>0$，$A=x_a$ 或 $x_a^{\mathsf t}$ 有
$$
 \left\|(I_n\otimes\rho_t^{1/2})A(I_n\otimes\rho_t^{-1/2})\right\|
       \le \frac{2C_*}{\sqrt{1-e^{-2t}}}.
\tag{9}
$$
取伴随可交换正负半次幂。每个固定长度的矩阵字及归一化色迹，按乘积界有同样的按秩一致估计。

证明用两套独立 CAR。记原模式为第一套，热浴为全最大混合的第二套。初始态 $\rho\otimes I/D$ 中 $D=2^{dn^2}$，旋转每一对生成元
$$
 \gamma^{\rm keep}=a\gamma+b\gamma',\qquad
 \gamma^{\rm lost}=-b\gamma+a\gamma',
 \qquad a=e^{-t},\ b=\sqrt{1-a^2}.
$$
每个记录的 Majorana 只涉及一种空间，整个旋转由偶酉实现。以保留与丢失两套为张量次序，在此坐标下记联合密度为 $\sigma$，其保留边缘为 $\rho_t$。因原态为偶态且热浴最大混合，原来的第二套 $\gamma'$ 与联合密度逐个对易。对对应的矩阵同样有 $b A_{\rm keep}=A'-a A_{\rm lost}$。

对任意色列 $v=(v_i)_i$，把保留空间的 $v_i$ 与丢失空间恒等组成列映射 $V:w\mapsto\sum_i e_i\otimes v_i\otimes w$。有
$$
 \|(I\otimes\sigma^{1/2})V\|_{\rm HS}^2
     =\sum_i\langle v_i,\rho_t v_i\rangle .
$$
对 $A'V$，由上述对易性先通过 $\sigma^{1/2}$，代价至多 $C_*$。丢失项的矩阵元为保留宇称算符 $\Pi$ 乘丢失模式。于是
$$
 \left((I\otimes\sigma^{1/2}) A_{\rm lost} V\right)_i
   =\sum_j \big(\sigma^{1/2}(\Pi v_j\otimes I)\big)
                             (A_{\rm lost}^{\,0})_{ij},
$$
$A_{\rm lost}^{\,0}$ 只在丢失空间上。把右边看成 Hilbert–Schmidt 行的右乘，所用矩阵为 $(A_{\rm lost}^{\,0})^{\mathsf t}$，范数仍至多 $C_*$。$\rho_t$ 与 $\Pi$ 对易，故未乘前的平方和与 $V$ 相同。两项用三角不等式得 (9)。这只给出一致有界性，不能单凭 (9) 把模作用的像认定为有限阶多项式的闭包。
