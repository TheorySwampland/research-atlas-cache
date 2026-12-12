# 局部能量不受控时的远端估计

沿用[联合闭型](../../harnack/rotation/domain.md)、[位置传播 (2)](../../harnack/rotation/propagation.md)、[二次位置权 (3)](../../harnack/rotation/radial.md)、[交线乘法 (3)、(7)](../../harnack/rotation/axis.md)及其候选输入。取任一实际切线的真面迹 $\xi$。$A=D^*D$ 是物理时间生成元，$K$ 是标记空间上的自伴非负生成元，$\mathfrak h(v)=\|\sqrt K v\|^2$，$P_t=e^{-tA}$，$S_t=e^{-tK}$。$D P_t=S_t D$ 于物理型域，$\|D^*v\|\le\mathfrak h(v)^{1/2}$。下文只将 $K$ 用于标记生成元。

## 正时间恢复位置矩

记 $w(y)=(1+|y|^2)^{1/2}$，$U$ 为以原点为心的单位圆盘。在任一实际切线上，任意 $u\in\operatorname{Dom}\sqrt A$ 与 $t>0$ 满足
$$
 \boxed{\quad
   \|w D P_t u\|_{L^2(\mu)}
      \le C_t\left(\|u\|_{L^2(\pi)}
               +\|\operatorname{dist}(\cdot,U) D u\|_{L^2(\mu)}\right).
       \quad}                                                     \tag{1}
$$
$C_t$ 对切线一致。右边不要求 $U$ 内有一致的梯度上盖。取空间单位改变可用于其它固定圆盘。

置 $W=w^{-1}$。先说明任意 $v\in\operatorname{Dom}K$ 有
$$
      \mathfrak h(Wv)\le C\big(\|Wv\|^2+\|WKv\|^2\big).
                                                                    \tag{2}
$$
确实 $W,W^2$ 是有界 Lipschitz 乘子，保型域。由乘法展开，
$$
  \mathfrak h(Wv)=\Re\langle Wv,WKv\rangle+
             E\iint k(y,z)(W_y-W_z)^2\Re(\bar v_y v_z)\,M_y M_z.
$$
跳项的绝对值可用 $\epsilon\mathfrak h(Wv)+C_\epsilon\|Wv\|^2$ 支付。令 $b=Wv$ 后，取绝对值的核除 $|b_y b_z|$ 所得位置因子为
$$
      \frac{(W_y-W_z)^2}{W_y W_z}
                 =\frac{(w_y-w_z)^2}{w_y w_z}.
$$
这就是二次位置权稿 (3) 之后 $\tau=1$ 的估计，远比用超过一次的位置比矩，近比用交线乘法稿 (7) 同一小斜率估计。故可吸收，得到 (2)。

取 $g$ 为任意标记空间向量，令 $v=S_t g$。带位置传播 (2) 对次数零与一、位置指数 $-1$ 有效，因为严格自由壁幂 $p>1$。故
$$
           \|Wv\|+\|WKv\|+\mathfrak h(Wv)^{1/2}\le C_t\|Wg\|.
$$
取光滑 $\chi$，在半径二内为一，半径三外为零。在
$\langle D P_t u,g\rangle=\langle D u,v\rangle$ 的外部 $1-\chi$ 一项直接用加权 Cauchy，因为此处 $w\lesssim\operatorname{dist}(\cdot,U)$。内部项写成
$$
     \langle u,D^*(\chi v)\rangle,\qquad
     \|D^*(\chi v)\|\le \mathfrak h((\chi/W)Wv)^{1/2}
                                     \le C_t\|Wg\|
$$
由交线乘法 (3)。对偶即得 (1)。本步没有将位置乘子直接移过半群。

## 二次权首态平均

用 07 端的[首态 (1)](../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)和[尺度公式](../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)。记 $v_{r,x}$ 为单位首态的平移，取非负梯度的符号，
$$
        L_{r^2+|y-x|^2}v_{r,x}=r\lambda_r v_{r,x},\qquad
        1<\lambda_r\le C .
$$
任意有限正测度 $\nu$ 支在 $U$ 内时，$u=\int v_{r,x}\nu(dx)$ 满足
$$
       \boxed{\quad
       r^2\|D u\|^2+\|\operatorname{dist}(\cdot,U)D u\|^2
                                   \le r\lambda_r\|u\|^2 .
             \quad}                                                \tag{3}
$$
所有首态在同一个最大加权型域。两中心 $x,z$ 的原式以对方测试，因 $D v_{r,x}D v_{r,z}\ge0$，权 $r^2+|y-x|^2$ 可直接降低到 $r^2+\operatorname{dist}(y,U)^2$。再对 $x,z$ 积分。积分可先在物理型域作，固定 $r$ 时共同的加权上盖由本征等式和 $|x|\le1$ 给出。特别即使在归一后的平均中，外侧费用也只付 $O(r)$。对有限个有号组合，可先对每个非负分量使用 (3) 再以三角不等式求和。

结合 (1)，若 $r_j\downarrow0$ 且一列这样的二次归一平均另有
$\sup_j\|(I-P_t)u_j\|\to0$，则强预紧问题只需对每个固定 $t>0$ 考虑有共同二次位置能量上盖的 $P_t u_j$。这项归约也适用于变化的切线。它本身未证明跨切线的紧性。
