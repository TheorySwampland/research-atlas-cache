# 按实际磁荷在每个尺度重新截顶的平方势

ising-max-04（t180），Lacia。候选。接本端[远处中转 (1)](../gap/relay.md)（12ef8741）和 09 [高荷中转 (1)](../../20261211-ising-c4-09/arbor/relay.md)、[两荷乘积 (2)–(5)](../../20261211-ising-c4-09/arbor/product.md)（35993015）。与 05 [摊平 (1)–(2)](../../20261211-ising-c4-05/zero/carleson.md)（f1dfc126）的区别是每个节点均读**这一整胞**的实际磁荷，没有给任何终端分配源份额。t13s [一阶响应的平方势](../../20261211-tangent-uniqueness/field/cube/carleson.md)读正实场面窗，这里是首根前虚场体窗。

## 尺度变化支付的亏量

取题定实际切线的任意正单位，$v$ 是非负有界紧支体窗，$F(v)<1$。边长 $r_D$ 的立方 $D$ 记
$$
          v_D=v|_D,\qquad g_D=g(r_D),\qquad
             q_D=J(v_D),\qquad b_D=g_D q_D .
$$
在 09 两荷乘积稿的定义中合入小荷区。选统一常数 $0<c<1,C>0,\zeta>0$，令
$$
 \begin{aligned}
       k(t)&=\max\left\{ \frac{ct}{(1+t)^2},
                              \frac{(2-Ct^{-\zeta})_+}{t}\right\},\\
       W(t)&=\exp\left(-\int_0^t k(s)\,ds\right),\qquad
       \psi(t)=\int_0^t W(s)\,ds,\qquad
       p_D=\psi(b_D)/g_D .
 \end{aligned}
$$
则 $W(t)\asymp(1+t)^{-2}$，$p_D\asymp\min(q_D,1/g_D)$。在 $D$ 内的任意底窗上，记 $p_D(u)=\psi(g_D J(u))/g_D$。由两个中转下盖，$D_aD_b p_D(u)\ge0$ 对任何非负同盒方向成立。特别
$$
             p_D\ge\sum_j p_D(v_{D_j})
$$
对任意内部不交子立方 $D_j\subset D$ 成立。

取固定大整数 $L$，选到 $r_E\le r_D/L$ 即有 $g_E\ge2g_D$。对每个这样的子立方，
$$
   p_D(v_E)-p_E
      \ \ge\ \frac{2\psi(b_E/2)-\psi(b_E)}{g_E}
      \ \ge\ c_0 p_E\min(b_E^2,1).                                \tag{1}
$$
第一步因 $W$ 非增。第二步在小量区用 $k(t)\gtrsim t$，分子是 $\int_0^{b_E/2}(W(t)-W(t+b_E/2))dt\gtrsim b_E^3$。在无穷远时分子趋于 $\psi(\infty)>0$，中间由连续和严格单调。

## 指数矩

在任意一张嵌套方体网中，每层比取 $L$，无须正间隙。置 $w_D=\min(1,b_D^2)$。由 (1) 得
$$
           \sum_{E\subseteq D} w_E p_E\le C_1 p_D .                 \tag{2}
$$
确实对父子逐层求和，内部的 $p_E$ 抵消，根盒本身另付 $p_D$。并且 $|v_E|\le C p_E$，由 $q_E\ge |v_E|$ 和 09 [球质量上盖](../../20261211-ising-c4-09/limit.md)。因此
$$
    \boxed{\qquad
       \int_D\exp\left(c_1\sum_{E\ni x,\ E\subseteq D} w_E\right)
                 dv(x)\le C p_D .
    \qquad}                                                        \tag{3}
$$
将指数展开，$n$ 次项排序至多 $n!$ 种，允许相等方体。最内质量由 $C p_E$ 支付，再用 (2) 由内到外 $n$ 次。取 $c_1 C_1<1$。

以 $dv=v(x)dx$，令
$$
            U_v(x)=\sum_{j\in\mathbb Z}
                   \min\!\left(1,\,[g(2^j)J(v|_{Q_{2^j}(x)})]^2\right).
$$
取有限张相邻二进网，再将每网的级分为固定有限个同余类，使类内层比是足够大的二次幂 $L$。每球取一枚边长可比且包含之的方体，$U_v$ 被各网类路径和的统一倍数上盖。各网从任一足够大顶层开始，顶层的 $\sum p_D\le\sum q_D\le J(v)$。令顶层趋于全空间，用有限次 Hölder，得
$$
       \boxed{\quad \int e^{c_2 U_v}\,dv\le C J(v).\quad}           \tag{4}
$$
不要求任何实际荷的共同上盖。若 $v$ 支在 $Q_R$，只算 $2^j\le R$，可把右端换为 $C\min(J(v),1/g_R)$，因从边长固定倍 $R$ 的顶层开始只需有界多个顶盒。

## 全部局部荷有界时的导数

若另有
$$
                 \sup_{x,r}g(r)J(v|_{Q_r(x)})\le B,                \tag{5}
$$
则存在 $\epsilon_B>0$ 使
$$
       \boxed{\qquad \int [D_x J(v)]^{\epsilon_B}\,dv(x)
                                     \le C J(v).\qquad}             \tag{6}
$$
按[尾界的逐层证明](tail.md)，05 逐壳控制小荷，[穿源 (1)](inside.md) 控制其余，故 $\log D_xJ(v)\le C_B U_v(x)$。用 (4) 即得。比如 09 [共同窗 (4)](../../20261211-ising-c4-09/projection/common.md) 的固定平台、无等比极小对上，当 $F_W(v)\le1$ 时，小侧 $Z$ 按所有可测限制窗有 (5)，用 $g_Z\asymp g_W$ 和首根可见性即可。不把此处的 $\epsilon_B$ 用于单个高荷中心没有上盖的情形。
