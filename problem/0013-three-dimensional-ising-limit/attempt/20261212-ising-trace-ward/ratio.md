# 只用最近邻键的原格判据

Lacia，`ising-trace`。最近邻三维 Ising，单位耦合、零场、$\beta_c$、无限体积自由态。保留[固定键差 (1)–(10)](fixed.md)的全部候选假设，以及 [横面守恒 (2)][flux]、[零动量剪切 (1)][shear]、[紧性 (1)][compact]。后果用 [迹判据][trace] 和 [07 的固定点选择][selection]。不预设存在共形切线。

## 固定的原格比值

以[固定稿 (1)](fixed.md)的 $J=J_*$、$D=D_*$，即
$$
 P_i(x)=\tfrac12\sigma_x(\sigma_{x-e_i}+\sigma_{x+e_i}),\qquad
 J=P_1-P_2,\qquad D=P_3-\tfrac12(P_1+P_2)
$$
定义
$$
       S_A(n)=\sum_{z\in\mathbb Z^2}E[A(0)A((z,n))],\qquad
       U(n)=\frac{S_D(n)}{S_J(n)} .                                \tag{1}
$$
$n$ 取充分大整数。没有投影、变长磁对、远端外场或场单位出现在定义中。由于立方对称，两个局部读数均已中心化。两和都非负，分母严格为正。以下 $k_{2,X}$ 对应单位水平剪切 $(T_{11}-T_{22})/\sqrt2$，$k_X$ 对应全迹，二者皆为横面二点积分。对任一实际磁切线列 $X_n\Rightarrow X$，
$$
    \boxed{\qquad
      U(n)\longrightarrow u(X)=\frac{k_X(1)}{8 k_{2,X}(1)},\qquad
      k_X(t)=2\pi\int_t^\infty r b_X(r)\,dr,\qquad
      c t^{-4}\le k_{2,X}(t)\le C t^{-4}.
    \qquad}                                                         \tag{2}
$$
同式逐个适用于任意固定正整数 $f$ 的 $J_f,D_f$ 对。

证明。令 $a(n)=a_*(n)$。在 $(z,n)/n\to(y,1)$ 时，两端用互离的半径 $n/8$ 立方预测。由[固定稿 (4)](fixed.md)，逐点配对除以 $a(n)^2$ 后趋于相应场的配对除以 $\|w_1\|_2^2$。横向远尾 $|z|\ge 16 n$ 时可以各用半径 $|z|/8$ 的立方，按[固定稿 (10)](fixed.md) 除后有 $C_\eta(|z|/n)^{-6+2\eta}$ 盖，取 $\eta<1$ 即绝对可积。对原格自配对取有限横向方片、用两片间站镜或键镜的反射正性、除以片面积并送片宽到无穷，得非负。Riemann 求和给
$$
  \boxed{\quad
       \frac{S_J(n)}{n^2 a(n)^2}\longrightarrow
                   \frac{2 k_{2,X}(1)}{\|w_1\|_2^2},
       \qquad
       \frac{S_D(n)}{n^2 a(n)^2}\longrightarrow
                   \frac{k_X(1)}{4\|w_1\|_2^2}.
   \quad}                                                           \tag{3}
$$
第二式的常数来自 $\tfrac32 T^0_{33}=\tfrac32 T_{33}-\tfrac12\Theta$，任一端含 $T_{33}$ 的横面二点积分由[横面守恒][flux]消失。第一式由[剪切下盖][shear]和[固定稿 (2)](fixed.md)有共同正下界。于是 $S_J(n)=n^{-4+o(1)}$ 且 $0\le S_D(n)\le C S_J(n)$。后一式没有给出小量。

## 量词

令 $\mathcal K$ 为 $K_X(1)=1$ 的实际磁切线族。则 $u$ 在 $\mathcal K$ 上连续。由[迹判据][trace]，$u(X)=0$ 当且仅当该条切线的分离应力无迹，等价于在该条上所有磁矩为共形协变。因整数半径和正实半径给出相同的实际切线，
$$
 \begin{aligned}
   \liminf_n U(n)&=\min_{X\in\mathcal K}u(X),\\
   \limsup_n U(n)&=\max_{X\in\mathcal K}u(X).
 \end{aligned}                                                       \tag{4}
$$
特别地，$S_D(n)=o(S_J(n))$ 等价于全部实际磁切线无迹。**加上** [07 的选择等候选][selection]，这等价于完整 Comparator C。逆向由 C 给归一切线唯一，伸缩保持，继而[迹判据][trace]给无迹。下极限为零只够取得一条共形切线。本端尚未证明下极限为零。

同样的比值还能分辨一段尺度中多少档留有法向响应。对任何 $X$，写 $X_{[s]}=X(s\,\cdot)/\sqrt{K_X(s)}$。由 (2)，
$$
   u(X_{[s]})\asymp s^4\int_s^\infty t b_X(t)\,dt,\qquad
   \sum_{j\in\mathbb Z} u(X_{[2^j]})
                      \asymp \int_0^\infty t^5 b_X(t)\,dt .          \tag{5}
$$
第二式用正项交换求和，允许无穷。固定任意有限组 $j$，左侧各项都是同一条原格列上 $U(\lfloor 2^j n\rfloor)$ 的极限。未证明无穷段求和与原格取极限可以对换。

## 确实测到的量

$D$ 本身是立方对称下的对角无迹键差，不具有标量迹的变换律。零横动量把法向平移荷消掉，两端分别留下 $-\Theta/2$ 的系数，因而横面积分检测到分离迹。单个位置的 $E[D(0)D(ne_3)]$ 没有这个性质。把最近邻键的总和当作迹又有[裸热反测](bond.md)。即使 (4) 的上极限将来为零，仍须区分未知的原格剪切单位与纯三次幂。[定标稿](calibrate.md) 给一种可在原格独立读出的单位。

[flux]: ../20261211-conformal-locality/trace/plane.md
[shear]: ../20261211-conformal-locality/choice/comparison/shear.md
[compact]: ../20261211-conformal-locality/trace/compact.md
[trace]: ../20261211-conformal-locality/stress/trace.md
[selection]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
