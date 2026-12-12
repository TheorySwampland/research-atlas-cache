# 三维偏振的两个二次积分恒等式

本端 ising-c4-08。数学输入为[横轴稿](detector.md)的测度假设和交换假设，不声称已从实际切线推出。本文把正半轴交换关系化为单条曲线的约束，保留 $dM$ 的三维端点。尤其没有假定 $\int y F(y)dy$ 在 Hilbert 范数下存在。

## 命题

令
$$
 B_j(w)=\int_w^\infty(t-w)^j F(t)\,dt,\qquad B=B_2,\qquad
                V=\|B(0)\|^2,\quad W=\|B(1)\|^2.
$$
$w>0$ 时取 $j=0,1,2$，$w=0$ 暂只取 $j=2$。由[横轴 (2)](detector.md)得 $B'=-2B_1,\ B''=2B_0$。则
$$
 \boxed{\begin{aligned}
   V&=\int_0^1\big(\|B\|^2+2w(1-w)\|B'\|^2\big)dw,\\
   2V&=2W+\int_0^1(1-w^2)\|B'\|^2dw .
 \end{aligned}}                                                      \tag{1}
$$
还有绝对收敛的标量积分
$$
             U=\int_0^\infty y\langle F_2,F(y)\rangle dy
$$
满足
$$
       \boxed{\quad \tfrac12\|F_2+G_2\|^2=U-V+2W.\quad}             \tag{2}
$$
其中 $F_2=B(0)$，$G_2$ 按横轴稿同式定义。待证 $U\le V-2W$。正性给反向。

## 从混合核回到正核

沿用[横轴 (5)](detector.md)的 $P,C$。用 $D_0=\partial_x+\partial_y+\partial_z$，则
$$
 C_z(y,x)=P_x(y,z)
   +4\int_0^\infty(\partial_y+s\partial_y^2)P_{x+s}(y+s,z+s)\,ds . \tag{3}
$$
确实 $D_0^2 C=(D_0-2\partial_y)^2P$。沿三变量同增方向用 $s\,ds$ 积分，混合项对 $s$ 分部积分一次。无穷处由齐次性和正八分体内的光滑性。

下列积分会用到的端点估计为，对 $j=0,1,2$ 和 $(a,c)=(1,2),(2,1),(2,2)$，
$$
 \int_0^\infty\!\int_0^\infty v^a u^c
       |(v\partial_v)^j P_1(v,u)|\,dv\,du<\infty .                 \tag{4}
$$

**证明。** 在 $(0,1]$ 取
$$
     m(t)=\max_{1/4\le r\le4,\ 0\le j\le 5}
                     t^{5/2}\|(s\partial_s)^j F(s)|_{s=rt}\|.
$$
则 $\int_0^1m(t)^2dt/t<\infty$，由横轴稿 (2) 及对数轴上的局部 Sobolev 估计。相近的两个小变量，设 $v\asymp u=t$，用 $C t^{-5}m(t)^2$，在 $a+c=3$ 恰好可积。两变量均远离零点时用各自的 $t^{-7/2}$。以下设 $0<u\ll\min(v,1)$，允许在两变量上各取总数至多二的对数导数。对称性给反序。

令 $r=\min(1,v)/4$，沿 $(x,y,z)=(1+s,v-s,u+s)$ 从 $s=r$ 向 $s=0$ 解横轴稿 (5) 的第二阶方程。写 $D_y=D_0-2\partial_y$，右边可写 $(D_y+2\partial_y)^2 C_z(y,x)$。于是 $D_y^2(P-C)=4D_y\partial_y C+4\partial_y^2 C$。沿该线段两次积分并对 $D_y\partial_y C$ 分部积分一次，仅有以下项。

* $P,C$ 及其乘 $r$ 的一次导数在 $s=r$ 的端值。
* $C$ 在 $s=0$ 的端值及 $\partial_y C,s\partial_y^2 C$ 在线段的积分。

按 $C_{u+s}(v-s,1+s)$ 的定义，两个曲线自变量在此处有统一正下界。故 $C$ 及它对三坐标的固定阶对数导数都至多
$$
                       C_0(u+s)^{-1}v^{-7/2}.
$$
$\partial_y^j$ 再付 $v^{-j}$，$j=1,2$。积分与 $C$ 端值的总上盖为 $C_1u^{-1}v^{-7/2}$。求对数导数时先在所估的点固定 $r$，把同一条积分式用于附近点，比例 $v/(v-s),u/(u+s)$ 一致有界，故同样上盖。$P$ 在 $s=r$ 的项，当 $v\le1$ 时至多 $C_2v^{-5}m(v)^2$，当 $v\ge1$ 时至多 $C_2v^{-7/2}$。必要时把 $m$ 的常数区间改为 $[1/8,8]$，不变其可积性。将这些量乘 $v^a u^c$，先积 $u$ 后积 $v$，最差项仍为 $\int_0^1 m(v)^2\,dv/v$。这证明 (4)。

## 带权混合矩

取
$$
       M_{ac}=\iint v^a u^c P_1(v,u)\,dvdu,\qquad
       N_{ab}=\iint y^a x^b C_1(y,x)\,dydx .
$$
正变量积分均从零到无穷。以下只用 $(a,b)=(1,2),(2,1),(2,2)$，写 $c=5-a-b$。由 (3) 有
$$
  N_{ab}=M_{ac}
       -4a\int_0^1(1-w)^b
                  \langle (w B_{a-1}(w))',B_c(w)\rangle dw .        \tag{5}
$$
第一项用 $u=1/x,\ v=y/x$。积分项用
$$
    w=s/(x+s),\quad v=(y+s)/(x+s),\quad u=(1+s)/(x+s).
$$
此时 $0<w<1,\ v,u>w$，绝对 Jacobian 为 $(u-w)^{-4}$。除系数 $4$ 外得到
$$
 \int (1-w)^b(v-w)^a (u-w)^c
                         (\partial_v+w\partial_v^2)P_1(v,u)\,dw\,dv\,du .
$$
先积分 $w$，取绝对值后由 (4) 控制，因为 $w\le\min(v,1)$ 且 $w$ 的区间长度不超过 $v$。所以 $N_{ab}$ 绝对收敛。对固定 $w,u$ 在 $v$ 积分，$\int_w^\infty (v-w)^a(\partial_v+w\partial_v^2)F(v)dv=-a(wB_{a-1})'$。特别 $a=1$ 时第二项有 $+w F(w)$，恰为该导数中的边界值。得 (5)。

## 两个线性条件

由横轴稿 (6) 乘 $z\,dz$ 后换元，得
$$
                 U+N_{21}=V+N_{22}.                                \tag{6}
$$
确实 $U=M_{21}=M_{12}$，$V=M_{22}$。另一条是
$$
                              N_{12}=U .                            \tag{7}
$$
它来自非对角标签的正弦支撑。令 $Y_\epsilon$ 为 $\int_\epsilon^\infty y (A_--A_+)\psi_y\,dy$，即
$$
                  2i\, w M(1+\epsilon M)e^{-\epsilon M}
$$
中 $w$ 表非对角标签。对 $h_1=-\partial_M^2$ 的 Dirichlet 实现，这一质量波取两次导数后的范数为 $O(\epsilon^{1/2})$。由[截锥 (7)](parabola.md)，$\|\kappa Y_\epsilon\|=O(\epsilon^{1/2})$，可用谱投影逐层积分平方得到。取 $\mu([1,2])\le\kappa$，由于强对易，$|\langle Y_\epsilon,\mu([1,2])v\rangle|\le C\sqrt\epsilon\|v\|$。以 $v=\int_\delta^D z^2 A_+\psi_z dz$ 测试，先令 $\epsilon\downarrow0$，再令 $\delta\downarrow0,D\uparrow\infty$。由 (4)、(5) 的绝对可积性和横轴稿 (1)，左侧去绝对值后取实部的极限为
$$
        \bigg(\int_1^2 x^{-3}\,dx\bigg)(N_{12}-M_{12}).
$$
故有 (7)。这里不曾将 $Y_\epsilon$ 自身当作收敛的向量。

## 计算

记
$$
 J=\int_0^1\|B\|^2,\qquad K=\int_0^1w(1-w)\|B'\|^2,\qquad
 I=\int_0^1(1-w^2)\|B'\|^2 .
$$
由 (4) 的 $(1,2)$ 和 $(2,1)$ 两项，$\int_0^1\|B_1(w)\|^2 dw<\infty$，只需把两积分中的 $\min(u,v)$ 上盖为 $u$ 或 $v$。又 $B_1(w)=o(w^{-1/2})$，由横轴稿 (2) 在 $[w,\epsilon]$ 用 Cauchy，再让 $\epsilon\downarrow0$。所以下面所有带 $w$ 的下端边界项都消失。

在 (5) 代 $a=2$，按 $B_1=-B'/2$ 分部积分，得
$$
           N_{22}=U-I,\qquad N_{21}=V+2W-2J-4K.
$$
由 (6) 有 $I-4K=2(J-W)$。再代 $a=1,b=2$，按 (7) 有
$$
        0=\int_0^1 w(1-w)\langle B_0,B\rangle
                       +w(1-w)^2\langle B_0,B_1\rangle\,dw .
$$
以 $B_0=B''/2$ 作分部积分并乘八，得
$$
             0=-4K+2V+2W-4J+(I-4K).
$$
两式相消给 $V=J+2K,\ I=2(V-W)$，即 (1)。又 $\|F_2\|=\|G_2\|$，故 $V+N_{22}=\tfrac12\|F_2+G_2\|^2$，即 (2)。

**核验范围。** (3)–(7) 和末两行配平在所列前提下已逐式自查。尚未证明 $U=V-2W$。只用 (1) 和 $B$ 的绝对连续性不能推出目标，(5) 的全核信息和交换假设还应继续使用。
