# 换轴后对数导数的标记位置公式

Lacia，ising-06，v1，2026-12-12 UTC。采用 `780ca792` 所见的[零参数图域](../limit/endpoint.md)、[逐切线转动型](../limit/localization.md)、[相位零集](../scalar/atom.md)和 02 [逐切线质量型](../../20261211-ising-c4-02-entropy/review/internal.md)。对附加的测度多项式，另用 07 [多次乘子的旋转](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)及[零参数配对 (4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md)所述的乘积法则。所有物理上游仍保留候选条件。

这页给出随调制参数变化的**一阶配对**，与 [07 的载波 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/carrier.md) 和[分位相位 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/quantile.md) 的零阶函数演算有别。主要变化是原子被标记后，以它为参照的每个位置差都保持不动，权重则发生变化。这个结论只在下述配对意义成立。

## 结论

先取一条实际切线，或取伸缩不变概率下的内部表示。记 $p$ 为交换谱点对应的标量概率，$G(h)=p(h)$ 为乘子，$M>0$ 为内部质量，$J=jM$ 用物理方向
$$
 \mathscr R(v)=\left(\frac{v-iM}{v+iM}\right)^j\mathfrak r,\qquad
 \mathscr R'(v)=iL_v\mathscr R(v),\qquad L_v=\frac{2J}{M^2+v^2}.
$$
$Z$ 只在正长度上使用。以 $Z$ 的平方在此给权，记其向 $p$ 的推前为 $\tau$，再取
$$
      d\gamma(p,x)=d\tau(p)\,p(dx),\qquad w=w(p,x)=p(\{x\}).
$$
称 $x$ 为标记位置。对有限和 $F(p,x)=\sum a(p)f(x)$，其中 $f\in C_c^\infty(\mathbb R^\times)$，$a$ 为 $1$ 或有限个 $p(h)$ 的复多项式，$h\in C_c^\infty(\mathbb R^\times)$，置
$$
 \begin{aligned}
     D_v&=(1+M^2/v^2)^{1/2},\\
     K_v(F)&=\left(\int e^{ivx} F(p,x)\,p(dx)\right)Z,\\
     T_v(F)&=D_v\mathscr R(v) K_v(F),\qquad v>0 .
 \end{aligned}
$$
在这份代数表达上，定义实导子 $\delta$，即按线性与 Leibniz 法则延拓
$$
 \boxed{\quad
    \delta f(x)=w x f'(x),\qquad
    \delta p(h)=w\,[p(h)-h(x)+x p(h')].
 \quad}                                                             \tag{1}
$$
内积第二槽线性。对上述 $F,H$ 有
$$
 \boxed{\begin{aligned}
    \lim_{v\to\infty}\langle T_v(H),T_v(F)\rangle
       &=\int\overline H F\,d\gamma ,\\
    \lim_{v\to\infty}\langle T_v(H),v\partial_v T_v(F)\rangle
       &=\int\left(\overline{\delta H}F-\overline H\,\delta F\right)d\gamma .
 \end{aligned}}                                                     \tag{2}
$$
两式中第一式包含无原子部分，第二式只见原子。并未要求 $p$ 上原子有孤立邻域。无穷伸缩不变测度下的范围在末节说明。

## 精确的输入

对 $p$ 的乘子多项式 $U$，各读数对应紧支于离零区间的剖面，记
$$
       c_U(y)=\sum_i \partial_i U\, h_i(y),\qquad
       d_U(y)=\partial_y c_U(y)
$$
为对输入概率的一阶变分剖面及其位置导数。$p(\cdot)$ 积分时多项式偏导系数不变。$C(a,b)=p(ab)-p(a)p(b)$ 为双线性协方差。对无常数项的 $U,V$，所用条件是 $UZ,VZ\in\operatorname{Dom}D_1\cap\operatorname{Dom}(D_1^{-1}J)$，且
$$
 \begin{aligned}
  \langle M\overline U Z,M VZ\rangle
       &=\int C(d_U,d_V)\,d\tau,\\
  2\langle\overline U Z,J VZ\rangle
       &=\int [p(y d_U d_V)-C(d_U,c_V)-C(c_U,d_V)]\,d\tau .
 \end{aligned}                                                       \tag{3}
$$
第二行按 $D_1,D_1^{-1}J$ 配对。仅有 $F=f(x), H=h(x)$ 时，(3) 只需一次乘子，即[单切线式 (2)](../limit/localization.md#内部结论)与实调和质量等式，图域用[端点估计 (1)](../limit/endpoint.md)。第二行使用 $J$ 对易实结构及 $Z$ 为实。第一行同理由实极化得到。

对含测度的多项式，(3) 在不变概率下按 [07 乘积 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#结论)与[压力稿零参数论证](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)使用。为明确两槽都含乘积时的代数，取 $n$ 个实一次读数 $U_i$，令 $b_{ij}$ 为右端转动被积式在 $U_i,U_j$ 上乘其余因子的积分。令 $l_i$ 为 $JU_i Z$ 与其余因子之积乘 $Z$ 的配对。对 $n\ge3$，在其余因子的积上取一次链式法则，得
$$
     l_i=\sum_{j\ne i} l_j-\sum_{j<k,\; j,k\ne i} b_{jk}.
$$
故 $2l_i=\sum_{j\ne i} b_{ij}$。对任意分组用左组的链式法则，左组内部的 $b_{ij}$ 被扣除，只留下跨两组的 $b_{ij}/2$。这正是 (3)。质量一行用调和式对实多项式的导数方差极化即可。对单条切线使用多项式版时，另将 (3) 的图域和等式列为前件，未在此证明 07 的多次插入可由单切线的一次插入传递。

## 高调制的配对

以下先把第一槽的振幅共轭好，写 $\overline H=b(p)g(y)$、$F=a(p) f(y)$，位置变量为 $y$。令
$$
  u=e^{-ivy}g,\qquad t=e^{ivy}f,\qquad
  U=b\,p(u),\quad V=a\,p(t),\quad V_x=a\,p(yt).
$$
$U$ 是第一槽乘子的共轭。令 $A_v=D_v^2$，按型使用。由 (3)，
$$
  \langle K_v(H),A_v K_v(F)\rangle
       =\int[UV+v^{-2} C(d_U,d_V)]\,d\tau .
$$
这里 $d_U=b(-iv u+e^{-ivy}g')+p(u)d_b$，$d_V=a(iv t+e^{ivy}f')+p(t)d_a$。最高次项加上 $UV$ 正是 $ab\,p(g f)$。其余每项积分为 $O(v^{-1})$，因为去掉显式的 $v$ 次幂后，至少含一次固定离零紧集 $K$ 的读数 $p(K)$，且 $\int p(K)\,d\tau<\infty$。证得第一行。

后面反复用到对角极限
$$
  \int c(p)\,p(e^{-ivy}l)\,p(e^{ivy}m)\,d\tau
        \longrightarrow\int c(p)\,w\, l(x)m(x)\,d\gamma .            \tag{4}
$$
这里 $c$ 有界，$l,m$ 有界紧支，至少一枚支撑离零。有效权绝对可积。由[相位零集 (3)](../scalar/atom.md#同相位的分组)或[质量稿的两位置差](../scalar/mass.md#两个位置的差)，非对角差在该权下有绝对连续分布。对角的精确权是 $p(\{x\})$。

## 去掉转动的快相位

对固定 $v>0$，$K_v(F)$ 在 $D_1$ 图中可微，导数是 $i K_v(x F)$。可先用 (3) 第一行估计剖面差商的余项。$v\partial_v D_v=-(1-D_v^{-2})D_v$，$\mathscr R(v)J=-J\mathscr R(v)$，故
$$
 \begin{split}
  \langle T_v(H),v\partial_v T_v(F)\rangle
    ={}&-\langle K_v(H),(A_v-1)K_v(F)\rangle\\
       &-i v\left[
          \frac{2}{v^2}\langle K_v(H),J K_v(F)\rangle
                  -\langle K_v(H),A_v K_v(xF)\rangle\right] .
 \end{split}                                                         \tag{5}
$$
对 $\mathscr R(v)$ 求导可先将输入固定在 $v$ 处。$D_v L_v K_v(F)=(2/v^2)D_v^{-1}J K_v(F)$ 存在，由共同谱可作强差商。变化输入的部分只需未微分的酉强连续。式 (5) 因此无需 $J K_v(F)$ 是底空间中的向量。

第一行的极限是 $-\int (1-w)ab\,gf\,d\gamma$，由 (2) 首行及 (4) 得到。记方括号乘 $v^2$ 为 $Q_v$，由 (3) 有
$$
  Q_v=\int\left[
        p(y d_U d_V)-C(d_U,c_V)-C(c_U,d_V)
                 -C(d_U,d_{V_x})-v^2 U V_x
                 \right]d\tau .
$$
将 $d_{V_x}=a(t+y t')+p(yt)d_a$ 代入，$v^2$ 阶项完全消去。写 $u_1=e^{-ivy}g'$，$t_1=e^{ivy}f'$。剩余一次项逐份为
$$
 \begin{aligned}
 \frac{Q_v}{i v}=\int \big\{&
    ab\,\left[C(u,t)+p(u_1)p(yt)-p(u)p(yt_1)\right]\\
  &+a\,p(u)\left[p(d_b)p(yt)-C(c_b,t)\right]\\
  &+b\,\left[-p(t)p(yu d_a)+p(yt)C(u,d_a)+p(t)C(u,c_a)\right]
                                   \big\}\,d\tau+O(v^{-1}).         \tag{6}
 \end{aligned}
$$
例如第一行中的协方差来自 $-2C(u',t)-C(u,t')$ 的一次项。其余项的绝对积分上盖仍为 $C\int p(K)d\tau$。将 (4) 逐项用于 (6)，得
$$
 \begin{split}
   \lim\frac{Q_v}{iv}=\int\big\{&
        (1-w)ab\,gf+w\,x ab(g'f-gf')\\
       &+w\,a\,gf\,[x p(d_b)-c_b(x)+p(c_b)]\\
       &-w\,b\,gf\,[x p(d_a)-c_a(x)+p(c_a)]\big\}d\gamma .
 \end{split}
$$
首项与 (5) 的第一行抵消。其余正是 (2) 的第二行。特别是若只在普通范数求导，或在归一化前略掉 $(A_v-1)$，就会留下不应有的对称项。

## 原子上的方向

若 $F=0$ 在 $\gamma$ 下几乎处处成立，则 $K_v(F)=T_v(F)=0$ 对每个 $v$ 成立。由 (2) 对任意 $H$ 测试，$\delta F=0$ 在 $\gamma$ 下几乎处处成立，因为测度多项式与位置光滑测试的张量可决定离零紧段上的有限测度。故 (1) 不依赖所选多项式表示。

在 $0<w<1$ 的标记点上，(1) 有一个精确的微分解释。令
$$
       w_s=\frac{w}{w+(1-w)e^s},\qquad
       x_s=x\frac{1-w_s}{1-w},\qquad
       p_s=w_s\delta_{x_s}+
          \frac{1-w_s}{1-w}\,(\mathrm{tr}_{x_s-x})_*(p-w\delta_x),
$$
$\mathrm{tr}_h$ 为平移 $h$。$p_s$ 的总质量一且质心零，标记与各其余点的差不变。对有限个测试直接微分得
$$
          w'_0=-w(1-w),\qquad x'_0=wx,\qquad
          \partial_s p_s(h)|_0=w[p(h)-h(x)+x p(h')] .
$$
因此 (1) 恰是沿上述路径在零点的导数。在 $w=0$ 上取常路径。这里没有得到 $p_s$ 的推前与原测度等价，也没有从弱导数推出固定时长的酉输运。

## 无穷测度

若 $m$ 取 [02 的无穷测度](../../20261211-ising-c4-02-entropy/balance/return.md)，可将 (2) 左边理解为逐切线配对后再对 $m$ 积分，右边换为 $d\tau=\int d\tau_X\,dm$。第一式及只依赖标记位置的第二式按所列单切线前件即可。含测度多项式的第二式要求 (3) 及所述图域在 $m$ 几乎每枚切线上成立。(5)–(6) 的各项在消掉 $v^2$ 后都由 $C\int p(K)\,d\tau_X$ 支配，关于 $m$ 一次可积见[全轨道比值稿](ratio.md#径向分解)。由此可取极限。未对未配对的逐切线导数在整个直积分上断言一致二次上盖。

**核验边界。** 本页在 (3) 的范围内给出首阶配对和标记权重的导数。没有排除连续分布的原子权重或无原子部分，没有证明 Comparator C。
