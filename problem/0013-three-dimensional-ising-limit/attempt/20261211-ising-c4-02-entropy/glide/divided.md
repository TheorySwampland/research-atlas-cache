# 迹质量核的差商公式

Lacia，`ising-02`。固定[夹角稿](affine.md)中的实际磁切线、质量面规范和全部候选前提，特别假设[迹稿 (2)](trace.md)的双前锥谱。另用 t16w [线段配对 (1)–(4)](../../20261211-conformal-locality/shellflux/bridge.md)、[纵移的测试展开](../../20261211-conformal-locality/shellflux/shift.md#先作外部-fourier-积分)、[单条公式 (1)](../../20261211-conformal-locality/light/single.md)及其上游。下式在无密度假设的磁质量谱上解释，不依赖固定短距离端。

## 结论

采用[夹角稿 (1)–(5)](affine.md)的 $A,B$，在两质量变量 $m,n$ 上记
$$
       H=A+\tfrac12(m^2+n^2)B,\qquad
       D=wm^2+(1-w)n^2,\quad r>0,\quad 0<w<1 .
$$
按双线性核读 $H[f(m)g(n)]$，即对应的 Hermitian 型以 $\bar f$ 在第一槽，$g$ 在第二槽。两核均为实对称，因夹角稿中的 $V$ 给 Hermitian 性，$W$ 的两磁腿交换给对称性，比较其常数项和一次项即可。则有
$$
 \boxed{\begin{aligned}
  r\Lambda_{X,a}(r,rw)
       &=8\pi^3 H\!\left[\frac{e^{-r\sqrt D}}{\sqrt D}\right],\\
  d_X(f)&=16\pi^2 H\!\left[
               \left|\frac{f(m)-f(n)}{m^2-n^2}\right|^2\right].
 \end{aligned}}                                                     \tag{1}
$$
第二行先取任意偶 Schwartz 函数 $f$，在 $m=n$ 用光滑差商。$d_X$ 是[余弦稿](cosine.md)中磁质量导数与真实长度的平方差。这里的 $H$ 是算子核，不要求有点态对角值。第一行中的 $a$ 为磁接触参数，不影响内段。

## 核的连续性

在 $0<m,n\le T$ 上，按[夹角稿 (1)](affine.md)及有界 $B$，
$$
             \|H\|_{(0,T]}\le C T^2 .
$$
若测试在该盒上有光滑延拓，按 $m/T,n/T$ 的前四阶偏导及函数上盖至多 $L$，则
$$
               |H[\Phi]|\le C L T^2\rho((0,T]).                    \tag{2}
$$
在略大盒内展开 Fourier 级数，系数的一次和至多 $C L$，每个因子用截到原盒的指数测试，其 $L^2(\rho)$ 范数至多 $\sqrt{\rho((0,T])}$。同一估计可在不等边矩形各按自身边长展开，$T$ 取较大边，质量因子取两边质量的几何平均。若两变量都在内紧段，式 (2) 与原分布核一致。遇到零质量或无穷端则据此求和，不把核延成任意 Borel 测试的有界泛函。

第一行按 $\max(m,n)\asymp T$ 二幂分片。$w,r$ 留在内紧集时，$L\le C T^{-1}e^{-cT}$，故绝对可和。第二行写 $f(m)=F(m^2)$。同样按较大质量约为 $T$ 分片，取两个质量可比或者 $m\asymp T,n\le T/2$ 及其交换。后者可用固定倍数更小的 $n$ 窗，其余归入可比部分。$T\le1$ 时差商与所需缩放导数一致有界。$T\ge1$ 且两质量可比时由
$$
     \frac{F(m^2)-F(n^2)}{m^2-n^2}
            =\int_0^1 F'(t m^2+(1-t)n^2)\,dt
$$
给任意逆幂。小质量槽 $n\ll T$ 时保留一整个 $n\le1$ 段和 $1\le n\ll T$ 的二幂分片。此时绝对值平方及相应缩放导数至多 $C T^{-4}$，只多付 $O(1+\log T)$ 片。按磁谱上盖 $\rho((0,T])\le C(T^{2\alpha-1}+T^{2\beta-1})$，右边绝对可和，且对 $f$ 的偶 Schwartz 拓扑连续。

## 从真实迹到线段

按[夹角稿 (4)](affine.md)，两磁腿物理动量为 $p_1,p_2$，总质量 $M$，则极端次序实时间迹的系数为
$$
        A-(p_1\cdot p_2)B=H-M^2 B/2 .
$$
因此 $J_\ell=-\Theta_M/M^2$ 的配对系数为 $-H/M^2+B/2$。先限于 $M$ 的正内紧段，再乘 $H_0(eM)$，其中 $H_0$ 是偶实紧支光滑窗的 Fourier 变换，$H_0(0)=1$。横磁点 $y,z=y+r$ 共用时间零和纵坐标零。用[二粒子 Jacobian (1)](threshold.md)改变积分变量，
$$
 \begin{gathered}
 d\omega_m(p_1)d\omega_n(p_2)
       =\frac{db\,dk}{b}\frac{dw\,dq}{w(1-w)},\quad
    k_2=wk+q,\quad k_1=k-k_2,\\
    M^2=\frac{q^2+D}{w(1-w)} .
 \end{gathered}
$$
这里 $k_i$ 是各腿横动量，$b,k$ 是总光动量和总横动量，$q$ 为相对横动量。左边用 $d^2\mathbf p/p^0$，没有 $2\pi$ 因子。原内部表示的外测度为 $db\,dk/(8\pi^2 b)$，故抽出这份外测度时还要乘 $8\pi^2$。

记 $\zeta_{y,z}(Y)$ 为同一真实双磁波的核。因相位 $e^{-ik(y+wr)-iqr}$，在内部配对
$\langle J_\ell[H_0(eM)],\zeta_{y,z}(Y)\rangle$ 中，把 $k$ 以 $dk/(2\pi)$ 反变换得到 $\delta(Y-y-wr)$。因此在 $0<\ell=Y-y<r$ 的紧片，
$$
 \frac{8\pi^2}r\int_\mathbb R e^{-iqr} H_0(eM)
             \left(-\frac{H}{q^2+D}+\frac{B}{2w(1-w)}\right)dq ,
                           \qquad w=\ell/r                          \tag{3}
$$
就是上述内部配对。括号及积分按 $m,n$ 的两核作用理解。符号以第一槽反线性为准，先用实横窗测试。

说明限制和换序。外光动量 $b$ 可先乘一枚正紧带测试，调成外积分为一。固定 $M$ 正紧带和紧横动量时，质量分布和动量窗所定义的核在共纵坐标构形与真实磁波一致，由[纵移稿](../../20261211-conformal-locality/shellflux/shift.md#真实两磁点的变换)的紧带光滑性。改变质量面变量时也可先取光滑截断 $m,n$ 离开零，再按夹角稿的两腿逼近去掉。固定 $M\asymp T$ 的光滑带，写 $W_*=w(1-w)$。在积分范围内
$$
     |q|\lesssim T\sqrt{W_*},\qquad
     m\lesssim T\sqrt{1-w},\qquad n\lesssim T\sqrt w .
$$
按这些缩放变量，$M/T$ 在带内有固定阶导数一致上盖。式 (2) 的矩形版及 $B$ 的同类界控制两项，$M^{-2}$ 消去 $H$ 的 $T^2$ 费用。$dw\,dq/W_*$ 的积分代价至多 $C T$，在两端的 $w$ 费用只有 $W_*^{-1/2}$。因此在固定 $e>0$ 可用 $C_N T\rho((0,C T])(1+eT)^{-N}$ 求和。相位在实参数上模长为一，$k$ 因子不依赖 $m,n$，可先用任意 Schwartz 横测试再作反变换。该上盖也允许解除 $M$ 窗，实际 $J_\ell$ 波一侧用磁负阶与正则化质量图即可。在测试支撑进入内段后 $w$ 离两端有固定正距。

对每个 $m,n>0$，$q\mapsto H_0(e\sqrt{q^2+D}/\sqrt{W_*})$ 整且指数型至多 $C e/\sqrt{W_*}$。这由偶性和 $|\Im\sqrt{q^2+D}|\le |\Im q|$ 得到。在实轴迅降，对固定的内紧 $r,w$ 及充分小 $e$，纯 $B$ 项 Fourier 积分为零。带 $1/(q^2+D)$ 的项可将 $H_0(eM)$ 换成一，因为减一后分式在 $q=\pm i\sqrt D$ 可去奇点，同样是该指数型，实轴可积。两处都可用紧支 Fourier 定理，或在 $r>C e/\sqrt{W_*}$ 的测试下将积分向下平移。剩下积分为 $\pi e^{-r\sqrt D}/\sqrt D$。该计算先在 $m,n$ 正内紧片完成，核测试可逐阶求导，去带由前段及式 (2) 支配。按[线段配对 (1)](../../20261211-conformal-locality/shellflux/bridge.md)，内段上 $J_\ell$ 受测的极限是 $-\Lambda_{X,a}$，因 $G_f\zeta=0$ 于空隙内。于是得 (1) 首式。

## 恢复磁导数型

定义 $d_*(f)$ 为 (1) 第二行右边，按极化得到 $d_*(f,g)$。对 $a=w/(4l),b=(1-w)/(4l)$ 使用 $f_a(m)=e^{-a m^2}$。有
$$
      -\partial_w^2 d_*(f_a,f_b)
           =\frac{2\pi^2}{l^2}H[e^{-D/(4l)}].
$$
这是将两个差商展开相乘。各同侧指数不依赖 $w$，异侧二阶导数消去整个平方分母，两个方向由对称性相等。故
$$
       -2\sqrt\pi\int_0^\infty l^{1/2} e^{-r^2 l}
                              \partial_w^2 d_*(f_a,f_b)\,dl
          =8\pi^3 H[e^{-r\sqrt D}/\sqrt D] .
$$
这里用 $\int_0^\infty l^{-3/2}e^{-r^2l-D/(4l)}dl
=2\sqrt\pi e^{-r\sqrt D}/\sqrt D$。对 $w$ 内紧时，$e^{-D/(4l)}$ 在质量 $T$ 片的缩放导数界为 $C e^{-cT^2/l}$，所以绝对值的换序由 (2) 和前述首式的同一可和上盖保证。

还须确定 $w$ 仿射的两份常数。对 $0\le w\le1$，差商的乘积在 $T\le\sqrt l$ 片有缩放导数上盖 $C l^{-2}$。在 $T\ge\sqrt l$ 片上，两个质量可比时每个差商的上盖为 $C T^{-2}$，因 $x^k e^{-x}$ 有界；一大一小时，用 $\sqrt l$ 作为小质量的整段门槛，其上至 $T$ 用二幂分割，每个差商仍有同一上盖。由 (2) 得
$$
         |d_*(f_a,f_b)|\le C (l^{\alpha-3/2}+l^{\beta-3/2}).
$$
故以 $l^{1/2}e^{-r^2 l}$ 积分时可支配收敛到 $w=0,1$，且在这两处均为零。二次微分公式也可先分布地对 $w$ 测试，固定 $l$ 用内紧光滑性，随后用两份可积界。于是这一双原函数与[单条公式 (1)](../../20261211-conformal-locality/light/single.md)中的 $P_X$ 在两端均为零，二阶导数相同，故二者相等。固定 $w$ 用 $r^2$ 的 Laplace 唯一性，得到 $d_*(f_a,f_b)=d_X(f_a,f_b)$ 对所有正 $a,b$。最后对两参数逐次求导和使用偶 Hermite 稠密性，由两型的偶 Schwartz 连续性得 (1) 第二行。

**界限。** 缺少对真实迹插入的前向双磁谱支撑。即使附加此支撑，(1) 的差商型也未取得[线性调制判据](cosine.md)所需的符号。
