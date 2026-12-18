# 两份自旋、一个球心和一张球面的四个正读数

沿用[球面两源](ball.md)及[圆柱磁谱](cylinder.md)的候选前提。这里只检测能和**一对磁点**耦合的低标量。记 $S,M$ 为中心磁点的面预测与球面磁平均，$A$ 是径向生成元，$t>0$，$r=e^{-t}$。两个测试端按中间球面反射对放，在两张相距 $t$ 的圆柱截面上取共同方向的同一读数。$E_t UV$ 表跨两端配对 $\langle U,e^{-tA}V\rangle$，多副本时取乘积半群。本文 $e$ 是最低非真空翻号偶标量能量，即热维数。

## 一个二阶行列式

对两份独立原场用 $X=(\sigma_1+\sigma_2)/2$、$Y=(\sigma_1-\sigma_2)/2$。下标 $X,Y$ 指对相应磁腿取同样的线性组合，例如 $S_X=(S_1+S_2)/2$。取
$$
        L=S_X M_Y,\qquad \widetilde L=M_X S_Y,\qquad V=M_X M_Y,
        \qquad
   D(r)=64\det
       \begin{pmatrix}
         E_t L\widetilde L&E_t LV\\
         E_t V\widetilde L&E_t VV
       \end{pmatrix}.                                             \tag{1}
$$
四个元素非负。事实上中心点可以用向各自一侧推出的非负小磁窗，给定球面后再换为预测。因与其相乘的另一腿在面上，这一操作保持读数。对 $V$ 两条腿均在面上。用[域标记 (1)–(3)][label]的原格分区，给定两副本同异号图，非零 $X,Y$ 分别是互不相交的两张铁磁图，四项在格上均为非负权，磨光和投影后传至此处。此步不对这些权另用 FKG。它们在 $r$ 充分小时均严格正，见下式。

设 $F_0=SM-E[SM]$，$F_1=M^2-E[M^2]$，记
$$
         P_{ij}(r)=E_t F_i F_j,\quad
         J(r)=(E_t SS)(E_t MM)-(E_t SM)^2 .
$$
则精确有
$$
  \boxed{\begin{aligned}
        \frac{D(r)}{P_{11}(r)}
              &=P_{00}(r)-\frac{P_{01}(r)^2}{P_{11}(r)}-J(r),\\
        J(r)&=r^{2\Delta}\sum_{k\ge1} v_k r^{2k},
        & v_1&=\frac{\Delta(2\Delta-1)}3>0.                         \tag{2}
  \end{aligned}}
$$
因为 $\sqrt2(L+\widetilde L)$、$2\sqrt2 V$ 是两原副本中 $SM,M^2$ 的差除以 $\sqrt2$，而 $\sqrt2(L-\widetilde L)$ 是两枚奇腿交替积除以 $\sqrt2$，最后一枚的自配对为 $J$。换色即对单份原自旋翻号给出混合项为零。因此 $8E_t L\widetilde L=P_{00}-J$，另三项乘八依次为 $P_{01},P_{10},P_{11}$。$J$ 的级数用 $AS=\Delta S$ 和[磁圆柱 (2)](cylinder.md)。

## 低谱给出的两个答案

以 $a_d=\|\Pi_d F_0\|^2$ 记非真空标量谱重。定义
$$
        C_d=\int_{\mathbb S^2}|x-e_1|^{d-2\Delta}\,d\omega(x)
            =\frac{2^{1+d-2\Delta}}{2+d-2\Delta}.
$$
它对 $d\ge2\Delta$ 严格递增。对 $0<d\le3$ 在当前对称扇区，
$$
              \Pi_d F_1=C_d \Pi_d F_0.                              \tag{3}
$$
确实该段非零态均为标量初级态。可用[固定端低谱识别][low]及其所用的后裔论证，标量的二阶后裔起点严格高于 $1+2$，自旋一的一阶标量后裔若恰碰三则为守恒的零向量。与一枚初级态的配对，中心到单位面的距离是一，两枚面腿的距离幂作球平均正是 $C_d$。面腿先磨光时，碰撞上盖可积。$a_e>0$，$2\Delta<e<2$。

令 $d_*$ 为 $(e,3]$ 内第一枚 $a_d>0$ 的能量，若无则置 $\infty$。有
$$
 \boxed{\displaystyle
    \frac{D(r)}{P_{11}(r)}=
     \begin{cases}
     a_{d_*}(1-C_{d_*}/C_e)^2 r^{d_*}+o(r^{d_*}),&d_*<\infty,\\
     O(r^{3+\eta}),&d_*=\infty ,
     \end{cases} }                                                \tag{4}
$$
其中 $\eta>0$ 可依赖固定端。证明时先算 $\det P$。两能量 $e,d$ 的交叉项是 $a_e a_d(C_e-C_d)^2 r^{e+d}$。一个能级内部的行列式在 (3) 的范围内恒零，任一高于三的交叉项都另有严格幂。再用 $P_{11}\sim a_e C_e^2 r^e$，$J=O(r^{2\Delta+2})=o(r^3)$ 得 (4)。由此也得四个正元素的严格性。

特别地
$$
       \lim_{r\downarrow0}\frac{D(r)}{r^3 P_{11}(r)}
        =\begin{cases}
          +\infty & d_*<3,\\
          (1-C_3/C_e)^2\|c\|^2 & d_*=3,\\
          0& d_*=\infty .
        \end{cases}                                                 \tag{5}
$$
这里 $\|c\|^2=a_3$。固定端上任一趋零列有 $D(r)\le0$，或更弱地，(5) 左侧下极限非正，就消去一对磁点能检测的整个 $(e,3]$。若 $c\ne0$，则这四个数归一成概率表后，两端分别选用 $X,Y$ 色中心标记的指示量必有严格正协方差。若 $d_*=\infty$，不能仅由 (4) 声称严格负号。此检验与[旧比较稿][compare]的差异是只用一个固定表、精确给出达到三的常数。它不排除与两磁点正交的其它态，也没有证明实际符号。

[label]: ../../20261211-ising-c4-03-even-channel/orientation.md
[compare]: ../../20261211-ising-c4-03-even-channel/comparison.md
[low]: ../../20261211-ising-c4-07-radial-comparison/spectrum/value.md
