# 穿源切面内的首根法向，无须根隙

Lacia，ising-max-09。候选。用[内外分割 (1)–(4)](bridge.md)（89116029）、[任意缩点 (1)](common.md)（35993015）、[小球 (1)–(3)](jump.md)（81d5246e）、04 [同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）与 01 [任意实角协方差非负](../../20261211-c4-01-dilation-order/rank/tree.md)（e1621bab）。与 04 [外环 (1)](../../20261211-scale-information/contact/annulus.md)（13b670e6）互补。这一页比较同一切面以内不同内点，允许整窗在任意多枚近根上有实质磁权。

## 主张

题定模型的任一实际磁切线。以下先取长度单位 $R=1$，磁单位 $g(1)=1$。非负有界紧支体窗 $v=h+k$，$F(v)=1$。$h$ 是 $Q_r(o)$ 内的限制，$k$ 是余部，$5/4\le r\le7/4$。设
$$
 \begin{aligned}
      &F(h),F(k)<1,\qquad J(h)+q_o(k)\le B,\qquad
               |k|_{Q_L(o)}\ge a_0>0,\\
      &J(h)-J(h|_{Q_{r-d}})+q_o(k)-q_o(k|_{Q_{r+d}^c})
                        \le B d\qquad (0<d\le1/4) .
 \end{aligned}                                                      \tag{1}
$$
$B,L,a_0$ 为常数，深度式的中心都是 $o$。记 $h_x(h)=D_xJ(h)$，$D_x$ 是体窗点导数密度。对每个 $x\in Q_{1/2}(o)$ 都有
$$
       \boxed{\qquad
          c h_x(h)\le A_x:=
              \frac{-D_xM(v)}{M(h)M(k)}\le C h_x(h).
       \qquad}                                                      \tag{2}
$$
常数不读表的密度、外径、首根法向或第二根位置。特别地 $D_x F(v)/h_x(h)$ 在整个 $Q_{1/2}$ 上的上下比有固定上盖，虽然二者各自都可很小或很大。换回原单位时 (1) 用 $g_R J(h),q_o(k)/g_R,g_R |k|_{Q_{LR}}$，深度 $d$ 以 $R$ 为单位。(2) 右侧及左侧各乘 $g_R$。$D_xF(v)$ 为原单位导数。

## 内表增加固定磁荷

记 $a,b$ 为内外分割稿的两枚相反面标，$M_m=-D_m M$，$M_{ab}=D_aD_b M$；再记 $M_\varnothing=M$。对 $m=\varnothing,a,b,ab$ 以及 $0\le t\le1$ 写
$$
       B_m(t)=\frac{M_m(h+t k)}{M(h)M(t k)},\quad
       B_m^\lambda(t)=B_m(t)+\frac{\lambda}{h_x(h)}D_x^h B_m(t) .
                                                                    \tag{3}
$$
右侧 $D_x^h$ 只动内表，包含分母 $M(h)$。记 $S=B_\varnothing$、$S^\lambda=B_\varnothing^\lambda$。给定任意有限 $\Lambda>0$，则对 $0\le\lambda\le\Lambda$ 有
$$
 \boxed{\begin{aligned}
    &|B_m^\lambda(t)|\le C_\Lambda,\qquad
     B_a^\lambda(t)B_b^\lambda(t)-S^\lambda(t)B_{ab}^\lambda(t)
                                                        \ge c_\Lambda,\\
    &B_a^\lambda(t)/S^\lambda(t)
               \quad\text{在 } S^\lambda(t)\ne0
                              \text{ 的每个区间上非减}.
 \end{aligned}}                                                     \tag{4}
$$
关键是第一行对已升角的内表仍有**两面**式。以下用真实体窗传递，避免另要求单站大格角的穿源估计。

先固定一行，删去 $h$ 在 $Q_\epsilon(x)$ 内的一切源，记为 $u$。深度增量只会减小，因删处离壁远且 $J$ 的混合系数非负。在空心的中央用半宽 $\eta\ll\epsilon$ 的光滑非负小球 $b_\eta$，调强度到 $J(u+b_\eta)=J(u)+\lambda$，内表仍严格根前。存在性由首根可见性，或用小球 (1) 的证明。各中间强度下，总荷不超过 $B+\Lambda$。对内表中距壁不超过 $1/4$ 的任意点 $y$，由 04 同盒两点 (1) 在 $y$ 与小球之间积分，
$$
           h_y(w+b_\eta)\le C_\Lambda h_y(w),
                 \qquad w=u|_{Q_{r-d}}+s(u-u|_{Q_{r-d}}),
                 \quad0\le s\le1 .
$$
确实 $\partial_t\log h_y(w+t b_\eta)\le C D_{b_\eta}J(w+t b_\eta)$，右侧积分至多 $C(B+\Lambda)$。故新内表满足 (1) 的内侧深度条件，常数只依赖固定数据和 $\Lambda$。

给新内表与 $k$ 用内外分割 (3)–(4)，在下表 $u+b_\eta+t k$ 上得到此处 (4) 第一行。对这一份实际窗，第二行来自任意实角上 $\Gamma_{ak}\ge0$，由双流未除分母式先在有限图用，再按面标二次均值传递。没有用已经过根的整窗有正 Taylor 系数。

核对 $\eta\downarrow0$。内表填球的配分比记为 $S_0=M(u+b_\eta)/(M(u)M(b_\eta))$。小球 (1) 给
$$
                 \frac{J(b_\eta)}{S_0}\to
                                   \frac{\lambda}{h_x(u)},\qquad
             \frac1{S_0}\to 1+q_x(u)\frac{\lambda}{h_x(u)} .
$$
第二式来自 $S_0=1-q_x(u)J(b_\eta)(1+o(1))$。$\lambda=0$ 时取空窗即可。对任意 $t$，在距 $x$ 为 $\epsilon$ 固定小倍的壁用任意缩点 (1)，在 $M_m(u+b_\eta+t k)/M(b_\eta)$ 中将归一小球换成 $1+\mathrm i J(b_\eta)X(x)$ 的壁预测，误差 $o(1)J(b_\eta)$。此处另一侧只读有界模指数和距小球固定正距的至多两枚面标，故不要求合窗仍在首根前。再除以 $M(u)M(t k)S_0$，极限恰为 (3) 以 $u$ 代 $h$ 的式子。固定行 $M(t k)$ 在全段有正下盖。令 $\epsilon\downarrow0$，得到 (3)。一步步都在 $0\le t\le1$ 一致，最后一步对点标可用 Wick 支配及局部可积性，面标与点标互离；远标项 $h_x(u)$ 用[边层 (1)](rim.md)所用固定行传递。故第二行也传递，取任意无零紧子段即可。

## 在过根后的同一段上比较

(3) 给 $S^\lambda(1)=-\lambda A_x/h_x(h)$，故 (4) 先给 (2) 上盖，非负性来自首根单调。若下盖失效，取 $A_x/h_x(h)\to0$。先在 $t=0$ 附近选一个**固定** $0<t_0<1$，使 $S(t_0)\ge1/2$。这是因为 $S(0)=1$，在 $|t|\le1$ 以 $h$ 固定、只对 $t k$ 变剂量，内外两份条件消息依[内壁 (1)](surface.md)及[外壁 (1)](basin.md)均有固定上盖，Cauchy 可用。

$t<1$ 时 $h+t k$ 在首根前，由 (3) 有
$$
        S^\lambda(t)=S(t)\left[1-\lambda
              \frac{q_x(h+t k)-q_x(h)}{h_x(h)}\right] .             \tag{5}
$$
括号中的商非减，且在 $t=t_0$ 至少为 $c_0>0$。确实虚角正系数给分子至少 $t_0\Gamma_{x k}(h)$，仅计 $k$ 在 $Q_L$ 内的质量。用 04 同盒两点 (1)，$x$ 与这部分相隔固定比例，$J(h)\le B$，故 $\Gamma_{xy}(h)\gtrsim h_x(h)h_y(h)\gtrsim h_x(h)$。取 $\Lambda=2/c_0$，有
$$
               S^\Lambda(t_0)\le-1/2,\qquad
                       S^\Lambda(t)<0\quad(t_0\le t<1).
$$

在 $t=1$，$S^\lambda(1)\to0$ 对整个 $\lambda\in[0,\Lambda]$ 一致。由 (4) 及 $B_a^0(1)>0$（首根处的非负性和 (4)），连续性迫使 $B_a^\lambda(1)\ge c'_\Lambda>0$ 遍及全段。另一方面 (4) 第二行给
$$
             B_a^\Lambda(t)/S^\Lambda(t)
                 \ge B_a^\Lambda(t_0)/S^\Lambda(t_0)
                 \ge-2C_\Lambda\qquad(t_0\le t<1).
$$
乘以负的 $S^\Lambda(t)$，再令 $t\uparrow1$，即有 $B_a^\Lambda(1)\le2 C_\Lambda|S^\Lambda(1)|\to0$，矛盾。证毕。

所用内部绝对剂量 $J(h)$ 和外侧有限点 $q_o(k)$ 不可直接互换。这里的固定正质量只用于 (5) 取得 $c_0$，对所有满足 $\Gamma_{x k}(h)\gtrsim h_x(h)$ 的内点也有相同结论。
