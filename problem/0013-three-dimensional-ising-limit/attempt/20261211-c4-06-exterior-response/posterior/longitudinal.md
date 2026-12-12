# 纵向二次权的余项与三点核的五阶符号

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 固定一条实际切线。用 05 端[单点能量 (1)–(4)][potential]、[小窗响应 (1)–(2)][profile]、[标架 (1)–(4)][frame]、[有限根双侧界 (1)][global]、[三点核及融合][triple]、[一次矩 (1)–(3)][moment]和本端[能量转移 (3)](gradient.md)及其候选输入。只在末节取有限不变平均。$T_{33}$ 为欧氏应力的双法向分量，$\Theta$ 为应力迹。内积对第二槽线性。真面能量向量按位置平移回 $\mathcal H_0$，$v_x(g,t)$ 表在位置 $x$ 读 $T_{33}(g,t)$ 所得的向量。

## 分离核

对实对称矩阵 $E$ 写 $q_E(z)=z^\top E z/2$。设 $f,g$ 为面上支撑分离的光滑紧支实权，$U_{33}(g,t)$ 为 $T_{33}(g,t)$ 的真面预测。定义 $R_E=E:R$，
$$
  \lim_{t\downarrow0}\langle C_{33}(f,g),U_{33}(q_E,t)\rangle
           =\iint f(x)g(y)R_E(y-x)\,d^2x\,d^2y .                    \tag{1}
$$
左边用光滑大截断，先去远端再去高度。$R_I$ 即 05 [一次矩][moment]的 $R_X$。径向与无迹分量可写成
$$
                 R(dn)=\tfrac12 R_I(d)I+
                         R_2(d)(nn^\top-I/2)
           \quad (d>0,\ |n|=1),\qquad |R(dn)|\le C d^{-5}.
$$
本页结论是有实的径向符号 $\mathcal P_X(k)$ 使
$$
 \boxed{\begin{aligned}
    c |k|^5\le{}&\mathcal P_X(k)\le C|k|^5 ,\\
    \int\overline{\widehat f(k)}\widehat g(k)\mathcal P_X(k)
                              \frac{d^2k}{(2\pi)^2}
       ={}&\iint g(y)\,\partial_i\partial_j f(x)\,
                          R_{ij}(y-x)\,d^2x\,d^2y .
 \end{aligned}}                                                     \tag{2}
$$
按重复指标求和。即 $\partial_i\partial_jR_{ij}$ 从原点外延拓后有统一的五阶正符号。这里和下面的双侧界常数均可与切线无关。该延拓的比较对含全部频率的测试也是一致的。由 $O(|k|^5)$ 这一对大、小频率同时成立的上盖和正交不变性，延拓唯一。确实两个这样的延拓相减的 Fourier 变换为多项式，大小两端的上盖只允许五次齐次项，而它不能是偶函数。

另有[能量域稿](domain.md)的原迹读数 $N_X(f)=A B_X(f)$ 与压力的分离配对，
$$
     \boxed{\quad
       \lim_{a\downarrow0}\langle N_X(f),U_{33}(g,a)\rangle
                   =2\iint f(x)g(y)R_I(y-x)\,d^2x\,d^2y .
     \quad}                                                         \tag{3}
$$
(2) 的严格正性本身不能给 (3) 的符号。已有尺度律时 $R_I=0$，而 (2) 的下盖仍然成立。

## 把二次权放在能量位置上

记 $q_{E,x}(z)=q_E(z-x)$，$Q_{E,x}(t)=v_x(q_{E,x},t)$。由[单点能量 (3)–(4)][potential]，二次权可任意换中心，$\|Q_{E,x}(t)\|\le C|E|t^{-1/2}$。写 $P_x(g)=\lim_{a\downarrow0}v_x(g,a)$，先要求 $x$ 离 $g$ 支撑有正距。能量内积的实际识别为
$$
   \int f(x)(Q_{E,x}(t),P_x(g))\,d^2x
                     =-\langle C_{33}(f,g),U_{33}(q_E,t)\rangle .
                                                                    \tag{4}
$$
确实先用有限大截断，在能量积分定义中令 $a\downarrow0$，即 05 [一次矩稿][moment]首个能量公式。按该稿 (3) 之前的尾估计，二次权远端环 $s$ 在 $t\le s$ 时只付 $C s^{-1/2}$，足以去掉截断。该稿 (2) 用任意紧支权，故也给
$$
 R_E(y-x)=\mathrm{pv}\int
        [q_E(z-x)-\lambda_y q_E(y-x)]\,\mathcal N(x,y,z)\,d^2z,
      \qquad \lambda_y=\frac{(z-x)\cdot(y-x)}{|y-x|^2} .
$$
$\mathcal N$ 为[三点核 (5)][triple]，与真面 $N_X$ 不同。在 $x,y$ 附近常数项为零，一次项对径向融合首项积分为零，其余按[融合 (1)][fusion]有严格正幂，在远端按三次逆距的三因子乘积上盖。由此得到 (1) 存在及上述 $d^{-5}$ 上盖。平移和正交对称性给两分量写法。也可将括号换成 $(z-x)^\top E(z-y)/2$，两者之差对关于 $xy$ 直线的反射为奇。

这里还可在 (4) 的 $P_x(g)$ 处直接用 $v_x(g,t)$，误差为 $O_{f,g,E}(\sqrt t)$。为此在离 $x$ 正距的固定光滑 $g$ 上有
$$
                  \|v_x(g,t)-P_x(g)\|\le C_g t.                    \tag{5}
$$
说明比单用[小窗响应 (2)][profile]多出的一步。若半径 $s$ 的环上
$$
           H_s(g)=\sum_{j=0}^2 s^j\|\nabla^j g\|_\infty,
$$
令 $s$ 为长度单位。在该稿 (2) 中先对 $T_{a3}$ 作一次守恒，所得高度导数由 $T_{ab}$ 配一阶权导数，$a,b$ 为面内指标。该单层二次上盖是 $C t^{\kappa-1}$ 乘小窗因子，故积分后 $T_{a3}$ 的单点能量范数一致有界，只付权的一阶导数。再对 $T_{33}$ 作一次守恒，得到有界的一阶高度导数。这些运算可先在宽 $h$ 的磁窗上作，使用 (2) 的 $h^{3/2}$ 因子，再按平方标定送 $h\downarrow0$。由能量位置的长度次数恢复
$$
 \begin{aligned}
      \|v_x(g,t)\|+\|P_x(g)\|&\le C s^{-5/2}H_s(g),\\
      \|v_x(g,t)-P_x(g)\|&\le C s^{-5/2}H_s(g)\min(t/s,1) .
 \end{aligned}                                                      \tag{6}
$$
$t\ge s$ 用[单点能量 (3)][potential]。取固定分离紧片得 (5)，再与 $Q_{E,x}(t)$ 作 Cauchy 即得所需误差。

## 纵向余项

令 $k\ne0,\ r=|k|,\ n=k/r$，以 $x=0$ 记
$$
  V(k,t)=v_0(e^{-ik\cdot z},t)=J_k\Lambda_k^{1/2} U_{33}(k,t),
  \qquad Q_n(t)=Q_{nn^\top,0}(t),\qquad L(k,t)=r^{-2}V(k,t) .
$$
$U_{33}(k,t)$ 指高度 $t$ 的点压力的动量 $k$ 纤维，$J_k$ 为[能量转移 (3)](gradient.md)的等距映射。写
$$
 \begin{aligned}
     p_k(z)&=e^{-ik\cdot z}-1+i k\cdot z+(k\cdot z)^2/2,\\
     D_n(k,t)&=L(k,t)+Q_n(t)=r^{-2}v_0(p_k,t),\\
     D_n(k)&=r^{-2}P_0(p_k).
 \end{aligned}
$$
中间等式用[单点势 (4)][potential]的仿射消项。最后一行按所有二幂环的范数和定义。这里 $D_n$ 中的 $n$ 总是 $k$ 的方向，不与[逆质量的 $D(k)$](projection.md)混用。记 $D_n^{\rm ev}$ 为 $k$ 与 $-k$ 的均值，必要时下标相应换成 $-n$。当 $ar\le1$ 时，
$$
 \boxed{\begin{aligned}
       c\sqrt r\le{}&\|D_n(k)\|\le C\sqrt r,\\
       &\|D_n(k,a)-D_n(k)\|\le C\sqrt r\,(ar)^{1/2},\\
       &\|D_n^{\rm ev}(k,a)-D_n^{\rm ev}(k)\|
                                              \le C\sqrt r\,ar .
 \end{aligned}}                                                     \tag{7}
$$
按 $1/r$ 为单位换元只须取 $r=1$。在 $s$ 环乘平滑分割后 $H_s(p_k)\lesssim\min(s^3,s^2)$，取偶部则可换成 $\min(s^4,s^2)$。按 (6) 的首行求和给上盖和存在性，次行求和给两个误差。对下盖，任意有限环的和可用[有限根双侧界 (1)][global]，复数分开取实、虚两份。在固定单位环上 $p_k$ 非零，取足够多环使截断在这一环恒为一。该双侧界右边的局部 $\dot H^{1/2}$ 范数有统一正下盖，或在分割的一片同其支撑外作平方差。送两头截断到极限得证。

按[标架 (1)][frame]，
$$
 \begin{split}
 \|L(k,a)\|^2&=\int e^{-2a\sqrt{r^2+m^2}}\,d\sigma(m),\qquad
     d\sigma=\tfrac12(d\rho_2+d\rho_0/4),\\
 \|Q_n(a)\|^2&=\int e^{-2am}\,d\sigma(m),\qquad
       \sigma([0,M])\le C M .
 \end{split}
$$
次式也由第一式在同一 $n$ 上取 $r\downarrow0$ 得到，因为 $L(k,a)+Q_n(a)$ 的范数至多 $C\sqrt r$。于是
$$
 0\le \|Q_n(a)\|^2-\|L(k,a)\|^2
                   \le C r\,(ar)(1+|\log(ar)|)\quad(ar\le1).
$$
在 $m<r$ 上指数差至多 $2ar$，其余各二幂环用 $Ca r^2 e^{-2am}/m$。利用 $D_n(k,a)=L(k,a)+Q_n(a)$，有
$$
   2(D_n(k,a),L(k,a))
       =\|D_n(k,a)\|^2+\|L(k,a)\|^2-\|Q_n(a)\|^2.
$$
所有这些内积因转半圈和复共轭而为实数。把左边第一向量换成 $D_n(k)$ 时，$L(k,a)$ 中的 $-Q_n(a)$ 仅配残差的偶部。故
$$
    \left|2(D_n(k),L(k,a))-\|D_n(k)\|^2\right|
                            \le C r\sqrt{ar}\quad(ar\le1).           \tag{8}
$$
$ar\ge1$ 时两项的绝对值之和至多 $Cr$。特别地，若 $P_k=J_kJ_k^*$，在 $ar$ 充分小且固定时以 (8) 作 Cauchy，得到
$$
                 c\sqrt r\le \|P_kD_n(k)\|\le C\sqrt r .
$$
这里无需把 $J_k$ 当作满射。

## 识别符号

置
$$
                 \mathcal P_X(k)=\tfrac12 r^4\|D_n(k)\|^2 ,
       \qquad \mathcal P_X(0)=0 .
$$
由 (7) 得 (2) 首行。用 $f_*(k)=\widehat f(-k)$，其中 $\widehat f(k)=\int e^{-ik\cdot x}f(x)d^2x$。由 (8) 及该式之前的同高度公式，(2) 左侧等于
$$
 \lim_{a\downarrow0}\int
          \overline{f_*(k)}g_*(k)\,r^4(D_n(k,a),L(k,a))
                                    \frac{d^2k}{(2\pi)^2}.
                                                                    \tag{9}
$$
当 $ar\ge1$，同高度式右边的三项分别至多 $C/a\le Cr$。故有共同的五次上盖。由 Fourier 反演，(9) 高度固定时为
$$
 \begin{aligned}
      &\int(v_x(f,a),v_x(g,a))\,d^2x\\
      &\qquad-\int (Q_{\nabla^2 f(x),x}(a),v_x(g,a))\,d^2x .
 \end{aligned}                                                      \tag{10}
$$
确实 $v_x(f,a)$ 的标架 Fourier 乘子是 $V(k,a)$，$\nabla^2 f$ 的是 $-r^2 nn^\top f_*(k)$。每个固定高度的两项均绝对可积，由单点能量公式和 $Q$ 的上盖。第一项的乘子是 $r^4\|L(k,a)\|^2$，减 $r^4\|Q_n(a)\|^2$ 不改变积分，因为 $f,g$ 分离且 $\|Q_n(a)\|$ 与 $n$ 无关。相减后极限为零，按 (8) 之前的谱估计可由 $Cr^5$ 支配。第二项按 (4)–(5) 给出 (2) 的分离核，符号为正。

## 与真面法向读数配对

用[投影稿 (1)–(2)、(5)](projection.md)的 $D(k)$、$T(k,a)=J_k\Lambda_k^{1/2}q_a(k)$，$q_a$ 为逆质量迹，$Q_I(a)=Q_{I,0}(a)$。由[能量域稿 (1)–(2)](domain.md)与 $N_X(k)=2\Lambda_k^{1/2}J_k^* D(k)$，
$$
       (N_X(k),U_{33}(k,a))_k=2r^2(D(k),L(k,a)).
$$
将后式的 $D(k)$ 换成 $T(k,a)-Q_I(a)$，所得误差在每个固定 $k\ne0$ 趋零，并由 $C r^3$ 支配。确实 $ar\le1$ 时同 (8)，将 $L$ 拆为 $D_n(k,a)-Q_n(a)$，第二项只与差的偶部配，套用[投影稿 (5)](projection.md)的严格超过半幂的误差。$ar\ge1$ 用各列的一致 $C a^{-1/2}$ 上盖和 $\|D(k)\|\le C\sqrt r$。以下两份被拆开的积分均先保持 $a>0$。

按[标架 (1)][frame]，
$$
        2r^2(T(k,a),L(k,a))=
                  -\tfrac12 r^2\int e^{-2a\sqrt{m^2+r^2}}d\rho_0(m).
$$
对分离的 $f,g$，再减指数中换为 $m$ 的项不改积分。和 (10) 首项同理，所得极限为零。余下 $-2r^2(Q_I(a),L(k,a))$ 对应
$$
                  -2\int f(x)(Q_{I,x}(a),v_x(g,a))\,d^2x ,
$$
按 (4)–(5) 即为 (3)。

## 有限不变平均下的一个严格负值

令 $\nu$ 是任意伸缩不变概率，允许支在固定点上。写 $a_0=\int R_I(1)d\nu$、$a_2=\int R_2(1)d\nu$，准确地说取两份平均核的齐次版本在单位距的系数。则
$$
             \boxed{\qquad
                  5a_0+3a_2=-\frac{45}{\pi}c_\nu<0,\qquad
                  c_\nu=\int\mathcal P_X(e_1)d\nu(X).
             \qquad}                                               \tag{11}
$$
确实 $X_s$ 表以 $s$ 作长度单位的切线，则 $R_{X_s}(x)=s^5 R_X(sx)$，$\mathcal P_{X_s}(k)=s^5\mathcal P_X(k/s)$。可测性由 (4)、(6) 的正高度标定和截断取限得到，$\mathcal P$ 还可先取固定动量环的连续测试再用 (6) 的局部一致收敛。故两份平均分别给 $d^{-5}$ 乘上述两系数及 $c_\nu |k|^5$。在 $d>0$，
$$
     \partial_i\partial_j[d^{-5} n_i n_j]=20d^{-7},
                     \qquad \Delta d^{-5}=25d^{-7}.
$$
而 $|k|$ 的逆 Fourier 核在原点外是 $-1/(2\pi d^3)$，见[仿射转动稿 (8)](rotation.md)。再作用两次 $-\Delta$ 得 $-225/(2\pi d^7)$。代入 (2) 即得 (11)。

**范围与版本**　这里 $\nu$ 有限才能直接积分纵向量。若采用总质量可能无穷的非定常平均，(2) 下盖反而使纵向符号的积分发散。不得把 (11) 施于这样的测度。单条切线上 (3) 允许压力端用真空边界分布，没有断言该端本身为真面二次向量。纵向余项的真面二次代表见[梯形公式稿](trapezoid.md)。上游读取 05 单点势 7b461bd8b6f6、小窗响应 ccd786d4ecd1、标架 6751e1b2a50f、有限根双侧界 de57a655db85、三点 0d8590b28b15、一次矩 a942af02f943、本端投影 3890173803ff、能量域 f35ff6e4ed39。

[potential]: ../../20261211-ising-c4-05/energy/potential.md
[profile]: ../../20261211-ising-c4-05/energy/profile.md
[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[triple]: ../../20261211-ising-c4-05/energy/triple.md
[global]: ../../20261211-ising-c4-05/energy/global.md
[moment]: ../../20261211-ising-c4-05/energy/moment.md
[fusion]: ../../20261211-ising-c4-05/energy/fusion.md
