# 一枚真实截锥中心磁点的法向导数

## 1　结论

固定题定临界自由态的任一实际磁切线 $X$，$K_X(1)=1$。采用 [02 偏心点 (1)–(3)][cap]、[t16w 单磁支撑 (1)–(3)][scalar]、[过去尺度上盖 (2)–(5)][upper]、[单档长度尾等号 (2)–(6)][stop]、[02 截锥强预解连续 (1)][strong] 和所引上游的候选条件。使用同一个增广网。回接采用 [02 端点平衡 (6)–(7)][bal]与 [07 原格消漂移][end]。以下均为纸面推导。

取 $u=t-x,\ v=t+x$，横坐标 $y$，真实截锥
$$
 C_c=\{-1/c<u<0,\ v>cy^2/(1+cu)\},\qquad
 p_a=(-a,1/2,0).
$$
用 $\Psi(p)$ 表磁点作用真空。按偏心点稿，先对实内点作局域实小窗，再取四分之一模幂后的普通向量强极限。定义
$$
 \Gamma_X(a,c)=\|\Delta_{C_c}^{1/4}\Psi(p_a)\|^2,\qquad
 B_X(c)=\sqrt{2(1-c)}\,\Gamma_X(1,c),\qquad
 D(X)=-\partial_a\Gamma_X(a,1/2)|_{a=1}.
$$
$D$ 中截锥和 $v$ 固定，只动插入点。$u=-1$ 正在两截面正中。用 $\sigma_t$ 表长度单位改为 $e^t$ 后重定磁单位，$\dot{\ }$ 在本篇指沿 $X_s=\sigma_{-s/2}X$ 求导，向紫外。

**有界连续势和一份精确补偿。** 下文显式构造只用磁二点及 $\Gamma_X(1,1/2)$ 的有界连续实函数 $U$，一份上下有共同严格正界的 Borel 权 $w$ 和一份连续非负量 $J_*$。对每条轨道有
$$
 \boxed{\quad
   U(X_b)-U(X_a)=
       \int_a^b w(X_s)\,[J_*(X_s)-D(X_s)]\,ds .
 \quad}                                                            \tag{1}
$$
$J_*$ 只额外用 $\partial_c B_X(1/2)$。它含一份带严格正权的长度投影差平方。在每个固定点，$J_*=D=0$。在每个非固定点，$J_*>0$，不论该点是否在任何磁加权概率的支撑内。

**因此若 C 失败**，在 02 选出的反例端点平衡测度的正测集上必有
$$
                 D(X)\ \ge\ J_*(X)>0 .                             \tag{2}
$$
亦即在这些场上，沿 $u$ 正向移动一枚局域磁点，其真实模共轭配对在焦点有严格正导数。只证 $D\le0$ 就足以选定全场。允许有正导数，证 $D<J_*$ 在相应测度几乎处处也够。**尚未得到所需方向**。

这把[正质量带检验](focus.md)中可以选择波形的读数换成一枚给定的局域一阶读数。另见[横向平移和局域探针](mirror.md)。该篇解释何以用截锥中的这个位置。

## 2　长度谱尾的一整族指数权

写 $H=M^2$ 为内部质量平方，$Q=\Lambda^2$ 为内部真长度平方，$J$ 为磁嵌入。对 $x>0,\ 0<p<1$ 置
$$
 v_x=J e^{-M^2/(2x)},\qquad Z(x)=\|v_x\|^2,\qquad
 B(p,x)=\|e^{p xQ/2}v_x\|^2 .
$$
暂取任意 $\lambda>0$，令 $d\kappa(y)=dy/[\pi(1+y^2)]$，$y\in\mathbb R$，并记
$$
 h=1-p,\quad R=R(p,y)=h+p^2 y^2/h,\qquad
 T_\lambda(p,x)=\int(h R)^{-\lambda}Z(x R)\,d\kappa(y).
$$
有
$$
 \boxed{\quad
  R_\lambda(p,x):=T_\lambda(p,x)-B(p,x)
       =p x\int_0^\infty e^{px l}
             \|\mathbf1_{\{Q\le l\}}J G_{x,l}\|^2 dl .
 \quad}                                                            \tag{3}
$$
$l$ 表长度平方。这里
$$
 G_{x,l}(m)=
   \int_l^\infty \frac{(x/2)^\lambda z^{\lambda-1}e^{-xz/2}}
                        {\Gamma(\lambda)}
                     {}_0F_1(\lambda;-m^2z/4)\,dz .
$$
由[过去尺度上盖 (3)–(5)][upper]，几乎处处 $l>0$，$\mathbf1_{Q>l}J G_{x,l}=\mathbf1_{Q>l} v_x$。谱尾积分给出 $B-Z$。只需把尾未压缩时的积分认成 $T_\lambda-Z$。

记 $f(m)=e^{-m^2/(2x)}$，
$A(z,m)=z^{-\lambda}\exp[-m^2/(2xz)]$。按该稿 (3)，取实频率 $\xi$，对 $l$ 做正号 Fourier 变换，得
$$
     \int_0^\infty e^{(px/2+i\xi)l}G_{x,l}(m)dl
           =\frac{A(h-2i\xi/x,m)-f(m)}{p x/2+i\xi}.
$$
固定 $m$ 时用 Bessel 函数的多项式界绝对积分，故 Plancherel 后按 $d\rho_X(m)$ 积分，再令 $2\xi/x=py$，得到
$$
    p x\int_0^\infty e^{pxl}\|J G_{x,l}\|^2dl
      =\int\|A(h-ipy,\cdot)-f\|^2_{L^2(\rho_X)}\,d\kappa(y).
$$
$A$ 的范数平方积分恰为 $T_\lambda$，由磁滑动上幂 $\delta_+<1/4$ 在无穷处可积。对每个 $m$，$A$ 在 $\Re z\ge h$ 有界，调和平均恰为 $A(1,m)=f(m)$，故右侧等于 $T_\lambda-Z$，证 (3)。这个标量计算保留真实质量测度，无须密度。因 $p$ 可在 $(0,1)$ 内略增，有
$$
 (p\partial_p-\lambda)R_\lambda
     =p x\int_0^\infty (1-\lambda+pxl)e^{pxl}
                     \|\mathbf1_{\{Q\le l\}}J G_{x,l}\|^2dl
     \ \ge (1-\lambda) R_\lambda .                                  \tag{4}
$$
$\lambda<1$ 时右端严格为正，除非 $X$ 为维数 $1/2+\lambda$ 的固定点。确实零值使[单档等号 (2)–(6)][stop]中的无权积分也为零。反向由同一等号或径向 Hankel 表示。

## 3　选择焦点后留下二阶尺度差

用 $d\omega(b)=2\sqrt\pi\,b^{-1/2}e^{-b}db$ 对 $b>0$ 积分。以花体 $\mathcal B(s,p),\mathcal T_\lambda(s,p),\mathcal R_\lambda(s,p)$ 表将相应量的 $x$ 换成 $2be^s$ 后按这份测度积分，底场为 $X$。同样定义
$$
 Z_0(s)=\int Z(2be^s)d\omega(b)
       =\sqrt2\,e^{-s/2}K_X(\sqrt2 e^{-s/2}),\qquad
 N(s)=e^{-s/2}K_X(e^{-s/2}) .
$$
第一式用 $K_X(r)=(2\pi/r)\int e^{-rm}d\rho_X(m)$ 作高斯积分。任一花体量在 $s$ 处等于 $N(s)$ 乘 $X_s$ 中 $s=0$ 处的同一量。这由[热波换元 (3) 前后][slope]或质量谱和长度单位换元直接得到。

[偏心点稿 (1)、(3)][cap]给出
$$
 \begin{aligned}
    \Gamma_X(a,c)
       &=[2a(1-ca)]^{-1/2}\mathcal B(-\log a,ca),\\
    B_X(p)&=\mathcal B(0,p),\qquad
    N(s)D(X_s)=(\partial_s-p\partial_p)\mathcal B(s,p)|_{p=1/2}.
 \end{aligned}                                                      \tag{5}
$$
确实楔中线点波为 $e^{-b/2}e^{-ak^2/(4b)}v_{2b/a}$，完整抛物线荷 $\mathcal Q=b(Y^2+Q)$，$Y=i\partial_k$。乘 $e^{c\mathcal Q}$ 后外横向的平方积分从 $\sqrt{2\pi b/a}$ 再乘 $(1-ca)^{-1/2}$，外测度 $db/b$ 给出首行。第二行的关键是 $a(1-a/2)$ 在 $a=1$ 的导数恰为零。

这里各函数对内参数实解析，所用一阶导连续于切线。具体地，对 $\mathcal B$ 可在 $a,c$ 固定正内紧段、$ca<1$ 处用点波的余弦分片或 [复热延拓 (3)][gauss]。单纤维允许取 $z=1/(2x)$ 的小复邻域，真长度平方尾的普通范数有任意小损失的 $\exp[-l\Re(1/(4z))]$ 上盖。也可用 [实热流第 1 节][real]在改单位至 $|x|=1$ 后的截尾证明，所有常数在固定内紧集一致。按 $b$ 积分时普通平方范数的额外因子至多 $C(b^{\delta_-}+b^{\delta_+})$，可积。因此可先截断 $b,Q$ 和外横坐标，再一致去尾。连续性可在完整点波上直接用 [02 强预解 (1)][strong]及略大的正指数矩，磁管点波的强连续来自共同测试与真实二点。局部一致解析界再给导数连续。$\mathcal T_\lambda$ 用标量式，局部一致性在 $\lambda$ 的任意正紧段成立。

写 $\mathscr D=\partial_s-p\partial_p$。置 $F(s)=e^{-\lambda s} Z_0(s)$，用 $\theta\in(-\pi/2,\pi/2)$ 上的均匀平均 $\mathbb E$，$y=\tan\theta$。有
$$
 e^{-\lambda s}\mathcal T_\lambda(s,p)
       =(1-p)^{-\lambda}\mathbb E F(s+\log R).
$$
在 $p=1/2$ 处，$R=\sec^2\theta/2$，$1-p\partial_p\log R=2\cos(2\theta)$，且 $\mathscr D+\lambda$ 中的常数与前因子的导数抵消。因此
$$
 \begin{aligned}
 e^{-\lambda s}\mathscr D\mathcal T_\lambda|_{p=1/2}
   &= 2^{1+\lambda}\mathbb E\cos(2\theta)F'(s+\log R)
    =-G_\lambda''(s),\\
 G_\lambda(s)&=4\cdot 2^\lambda
                      \mathbb E\sin^2\theta\,F(s+\log R),\\
 G_\lambda'(s)&=-2\cdot2^\lambda
                      \mathbb E\cos(2\theta)F(s+\log R).
 \end{aligned}                                                      \tag{6}
$$
后两式用 $(\log R)'_\theta=2\tan\theta$ 分部。端点乘子 $\sin(2\theta)$ 消去，因 $2(\delta_+-\lambda)<1$。焦点使一阶差的核积分为零，这是下一步摆脱固定幂权的原因。

## 4　有号读数和正项

令 $r=2\cos\theta$，仍取上述均匀角平均。定义
$$
 \begin{aligned}
 P_\lambda(X)&=\mathbb E (3-r^2) r^{1+2\lambda} K_X(r)-B_X(1/2),\\
 J_\lambda(X)&=(p\partial_p-\lambda)
                      \mathcal R_\lambda(0,p)|_{p=1/2}.
 \end{aligned}
$$
$P_\lambda$ 只有一个截锥值，$J_\lambda$ 只另用一次形状导数和磁二点的积分。令 $P$ 的第二项和 $\mathcal R$ 中的 $\mathcal B$ 均取同一个实际网。由 (6)，
$$
 \begin{aligned}
 e^{-\lambda s}N(s)P_\lambda(X_s)
    &=G_\lambda'(s)+e^{-\lambda s}\mathcal R_\lambda(s,1/2),\\
 \boxed{\quad
    \frac{d}{ds}\left[e^{-\lambda s}N(s)P_\lambda(X_s)\right]
         =e^{-\lambda s}N(s)[J_\lambda(X_s)-D(X_s)] .
       \quad}                                                       \tag{7}
 \end{aligned}
$$
首行用 $1-2\cos(2\theta)=3-r^2$，次行将 $\mathcal B=\mathcal T-\mathcal R$ 代回 (5)。特别 $J_\lambda$ 的正号由 (4) 逐份得到。

固定点维数 $1/2+\nu$ 时，$B(p,x)=(1-p)^{-\nu} Z(x),\ Z(x)\propto x^\nu$，所以 $D=0,\ B_X(1/2)=1$。在 $\lambda=\nu$ 有 $P_\nu=J_\nu=0$。以下只取 $\lambda$ 在 $[l,h]\Subset(0,1/4)$，使 $l<\delta_-\le\delta_+<h$。

**严格的参数顺序。** $-\partial_\lambda P_\lambda(X)$ 上下有共同严格正界。上界来自滑动幂。对下界，微分后符号由
$$
  \int_0^2(3-r^2)\log r\, r^{2\lambda}
                    (r K_X(r))\frac{dr}{\sqrt{4-r^2}}
$$
决定。$r K_X(r)$ 递减且在一处为一，故在 $(0,1)$ 上负贡献的绝对值至少
$\int_0^1 r^{1/2}(-\log r)dr=4/9$。在 $(1,\sqrt3)$ 上正贡献至多
$3^{1/4}\int_1^{\sqrt3}(3-r^2)(r-1)dr<4/9$，其余非正。故有结论。比较指数因而至多有一个零点。

## 5　去掉工程倍率

若 $P_l<0$，置 $\lambda(X)=l$，若 $P_h>0$ 则置 $\lambda(X)=h$。其它情形取 $P_\lambda=0$ 的唯一解。$\lambda(X)$ 连续，沿尺度局部 Lipschitz。再置
$$
 \begin{aligned}
    L_l(X)&=\int_{-\infty}^0 e^{-l s} N(s)\,ds ,
      &L_h(X)&=\int_0^\infty e^{-h s} N(s)\,ds ,\\
 U(X)&=\lambda(X)+\frac{\min(P_l(X),0)}{L_l(X)}
                         +\frac{\max(P_h(X),0)}{L_h(X)},\\
 J_*(X)&=J_{\lambda(X)}(X)+
              \frac{|\min(P_l(X),0)|}{L_l(X)}
                    +\frac{\max(P_h(X),0)}{L_h(X)} .
 \end{aligned}                                                      \tag{8}
$$
滑动幂给两积分一致收敛和共同正上下界。以上函数连续有界。置
$$
 w(X)=
 \begin{cases}
    1/L_l(X), &P_l<0,\\
    1/L_h(X), &P_h>0,\\
    (-\partial_\lambda P_\lambda(X))^{-1}|_{\lambda=\lambda(X)},
                                   &P_l\ge0\ge P_h .
 \end{cases}
$$
在根严格内含时，由 (7) 隐式微分得 (1)。在两外段上，$e^{-l s}N(s)L_l(X_s)$ 是第一积分上端移至 $s$，$e^{-h s}N(s)L_h(X_s)$ 是第二积分下端移至 $s$。分别对 $P_l/L_l$、$P_h/L_h$ 用商法则，因另一端固定，新增的两项恰为 (8) 中的正号。根在端点的时间集上，几乎处处相应 $P_l$ 或 $P_h$ 的轨道导数为零，(7) 给 $J_*=D$，且 $U$ 的导数也为零。沿每条轨道作绝对连续积分，得 (1)。这一步不依赖选取某个磁余循环指数后有全支撑的正权概率。

若 C 失败，取 [02 平衡测度][bal]。假如该测度几乎处处 $D<J_*$，则由伸缩不变性及 Fubini，对几乎每个起点，(1) 在任意固定正长度段有严格正差。特别是有界连续势 $U$ 沿红外步一严格下降。由该稿 (6)–(7) 的单侧版本，这不可能。可对单位差先沿红外平均一次以直接用离散诱导测度，或以 $-2w(J_*-D)$ 为红外有界轨道导数按 (1) 代入该稿的 $\mathcal B_F$。故有 (2)。固定点上两端截取均不发生，$U=\nu$ 是实际磁维数减半，$J_*=0$。没有从这一点推出非固定处的导数上盖。

[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[upper]: ../../20261211-conformal-locality/escape/length/upper.md
[stop]: ../../20261213-bridge-entropy/work/anglestop.md
[strong]: ../../20261211-ising-c4-02-entropy/infinite/cone.md
[bal]: ../../20261211-ising-c4-02-entropy/balance/return.md
[end]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[slope]: ../../20261211-conformal-locality/light/slope.md
[gauss]: ../../20261213-bridge-entropy/work/anglegap.md
[real]: ../../20261213-bridge-entropy/work/coneflow.md
