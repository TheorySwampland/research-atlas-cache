# 片外一枚磁点与递增面记录的三份位置矩

固定一枚实际磁切线 $X$，$z=0$ 记作真面，$\xi$ 为其磁迹。采用本端[分离通量 (1)](../traceprobe/aperture.md)、[单腿 (1)、(5)–(6)](../traceprobe/velocity.md)、[递增闭锥 (1)](../traceprobe/cone.md)、t16w [镜奇半差 (3)–(5)][edge]和[点插入末式][point]及各自候选输入。不要求 $X$ 有尺度律。与 10 端[正高度的双层法向流 (2)][height]对读，本页只用一份场，末端为一般二次可积的递增记录。

## 正测度

$D$ 为有界开面片，以下取有限方片并即可。令 $F\in L^2(\xi_D)$ 属于[递增闭锥](../traceprobe/cone.md)，即非负面窗的递增光滑有界柱函数的二次极限。记
$$
     q_F(x,z)=E[X(x,z)F]\qquad ((x,z)\notin\overline D\times\{0\}).
$$
离开支撑时以清洁壳定义点。面内位置写 $x,y\in\mathbb R^2$。在 $x\ne y$ 上存在唯一非负局部有限测度 $\nu_F(dx\,dy)$，第二位置支在 $\overline D$，第一位置对面积绝对连续，满足
$$
       \int f(x)w(y)\,\nu_F(dx\,dy)=E[J(f,w)F]
                   \qquad(\operatorname{dist}(\operatorname{supp}f,
                                     \operatorname{supp}w)>0).     \tag{1}
$$
$J$ 为[分离通量](../traceprobe/aperture.md)。记 $\nu_F=dx\,\nu_{F,x}(dy)$。对任意非负光滑紧支面窗 $f$，**允许与 $D$ 相交**，有
$$
 \boxed{\quad
       E[V(f) F]=\int f(x) l_F(x)\,dx,\qquad
          l_F(x)=\tfrac12\int |x-y|^2\,\nu_{F,x}(dy)\ge0 .
        \quad}                                                      \tag{2}
$$
等式按局部积分，$l_F$ 局部平方可积。没有在第二位置加对角原子。对 $x\notin\overline D$ 几乎处处还有
$$
 \boxed{\qquad
        -\partial_z^2 q_F(x,0)=\int\nu_{F,x}(dy),\qquad
       -\nabla_x q_F(x,0)=\int(x-y)\,\nu_{F,x}(dy) .
         \qquad}                                                    \tag{3}
$$
(3) 的零阶和一阶矩未在片内使用。对 $F=a_D$，即[追加方片稿](../traceprobe/addition.md)的远端磁荷密度，$q_F$ 与 $l_F$ 均不依赖磁单位。$a_D$ 属于上述闭锥，因为是远处非负体窗在该片的条件预测除以二点的二次极限。固定距离的预测用[片迹投影][piece]和 FKG，远端极限用[有号首项][rank]的一致误差。有限个分离方片可依次给定，或将[递增闭锥](../traceprobe/cone.md)的证明用在整份并集。

## 证明

先取 $F=\Psi(\xi(\phi_1),\ldots,\xi(\phi_n))$，$\phi_j\ge0$ 光滑紧支于 $D$，$\Psi$ 有界光滑且各偏导非负，所用各阶导数有界。对 $x,y$ 相异，用两枚镜奇半差除以各自的高度作配对，剩余权为
$$
                     \sum_j\phi_j(y)\,\partial_j\Psi(\xi)\ge0,
$$
其中最后一项省略柱坐标。给定真面以前，原格上关于站镜反射的两侧条件独立，两个半差相乘的条件均值为同侧条件协方差的一半，非负。对任一固定多项式权，传递到分离点的两个零高度极限由[镜奇半差][edge]，在 (1) 右边恰是[单腿稿 (5)](../traceprobe/velocity.md)。相对于无权半差二点归一后，各固定面窗有零场 Wick 上盖，由[反号单流][del]在无场下先条件删图。故对任意固定频率的指数柱函数可逐项求和。以光滑截断和 Fourier 反演处理一般柱函数，收回截断时右边用二次连续，左边用上述二点归一律下一致的矩上盖及一阶导数截断误差。这样保留了非负性，且第二位置只在面窗支撑内。也可用同一论证对任意实光滑柱函数读有号配对。

同一柱函数上，令 $x$ 在 $\overline D$ 外。把 $q_F$ 的外点沿法向微分，再将一次共同法向平移移到全部面窗坐标，就得 (3) 第一式。面内微分则用旋转向量场 $(z e_i,-(y_i-x_i))$，以 $x$ 为中心。外点 $(x,z)$ 的速度是 $(z e_i,0)$，其余点只有法向速度。对总旋转导数恒为零的式子在 $z=0$ 微分即得第二式。两项操作先用多项式，在互异点上作，面窗标之间的近对按[镜奇上盖][edge]处理。法向平移一项也可直接对共同平移恒等式在外点再作一次法向微分。交换面窗积分时，混合导数由 $K_0(|x-y|)$ 乘余下 Wick 配对上盖，外点单独的导数可用[点插入][point]作用在面标乘积的磨光上，再用其在壳外条件下的偶矩上盖。更直接的处理是先在固定总阶对面窗取不交小片，删去不同标签彼此靠近的部分。被删面窗积在二次范数趋零，因其平方的每一 Wick 配对都可积且各标签在一配对中只出现一次。故外点导数与上述混合项均可传极限。再按同样的指数、截断论证到光滑柱函数。

对二次极限 $F$，在互离紧片上 (1) 右边连续，左边的总质量由固定非负光滑包络的配对控制。因此按紧片穷竭取弱极限，张量积给唯一性。固定 $w$，由[分离通量 (1)](../traceprobe/aperture.md)右端绝对值至多 $C_w\|f\|_2\|F\|_2$，因为局部核 $|x-x'|^{-\rho}$ 可积。对穷竭上每一块用这样的正包络，得到第一位置的绝对连续性。离片外点的 $q_F$ 连同各阶导数在紧集一致收敛，由[点插入][point]的外端一次范数估计。故 (3) 仍成立。

按[单腿 (6)](../traceprobe/velocity.md)的二幂分拆，权为 $|x-y|^2/2$ 的 (1) 可由离对角光滑截断递增恢复，分拆的算子和强收敛即给 (2)。局部二次性可用 t16x [单环 (2)][ring]的第一项，支撑均在固定大盒，故只需加到有限的大距离档，其余为零；小档按 $r g(r)$ 求和。这里 $F$ 固定，交错的逼近顺序不依赖未知的点态版本。

## 只用普通预测曲率的两侧界

写 $Q=q_F(x,0)$，$N=-\partial_z^2 q_F(x,0)$。由 (3) 和平方非负，
$$
       |\nabla Q|^2\le 2N l_F,\qquad
       l_F=-(x-c)\cdot\nabla Q-\tfrac12|x-c|^2 N
                         +\tfrac12\int |y-c|^2\,\nu_{F,x}(dy) .    \tag{4}
$$
所以 $\overline D$ 落在以 $c$ 为心、半径在 $[r_-,r_+]$ 的圆环内时，最后一项被 $r_\pm^2 N/2$ 从两侧夹住。以 $c=x$ 看，任何 $\overline D$ 都给出其到 $x$ 最小、最大距离平方乘 $N/2$ 的两侧界。对于 $D\subset E$，$a_E$ 和 $a_D$ 各自给非负测度。两测度的差在 $y\notin\overline D$ 必非负，在 $\overline D$ 内尚未取到符号。

[edge]: ../../20261211-conformal-locality/choice/magnetic/planar.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[point]: ../../20261211-conformal-locality/local/point.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[ring]: ../../20261211-ising-kac-fold/generator/annulus.md
