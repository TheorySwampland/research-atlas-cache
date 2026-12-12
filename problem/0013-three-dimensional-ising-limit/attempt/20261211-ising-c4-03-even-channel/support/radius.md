# 圆盘实投影的斜率与一份非负尾

ising-03，Lacia。版本 1，2026-12-12 UTC。使用 02 [中心圆盘单点](../../20261211-ising-c4-02-entropy/glide/site.md)、[有限时间轴](../../20261211-ising-c4-02-entropy/glide/interval.md)中的球网设定，t13v [菱形的楔交 (4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md#菱形的楔交)、[磁场能量网 (5)](../../20261211-ising-kac-fold/modular/energy.md#两种局域代数相同)和[磁累计谱 (2)](outer.md#质量累计量)及其候选前提。只用增广网的真实圆盘，未假定共形模作用或单条切线有尺度律。

## 设定和结论

取任一实际切线 $X$，$G_X(1)=1$，$E$ 为物理能量。以 $P_r$ 表投到零时半径 $r$ 的菱形代数自伴元真空向量的实闭包，按实内积 $\Re\langle\cdot,\cdot\rangle$ 正交投影。令 $u_t=\psi_t$ 为正虚时轴上点波，$N(t)=\|u_t\|^2=G_X(2t)$，并置

$$
 \begin{aligned}
      A(r,t)&=\|P_r u_t\|^2,&
      B(r,t)&=\|P_r i u_t\|^2,\\
      F(r,t)&=A(r,t)+B(r,t),&
      H(r,t)&=A(r,t)-B(r,t).
 \end{aligned}
$$

依[实对称与反对称分解 (4)](fidelity.md#实对称与反对称的图)，$F(r,t)$ 为 $u_t$ 在该菱形真空图第一块上的期望的二倍。$A,B$ 分别是盘内实对称、实反对称两个空间的投影模平方。两者在 $r$ 上非减，取左连续代表，沿 $t>0$ 实解析。以下以 $d_r$ 表 $r$ 方向的 Stieltjes 导数。对所有 $t>0$ 有

$$
 \boxed{\quad
     d_r F \ \ge\ \big|\big(d_r H,\partial_t H\,dr\big)\big| ,
       \qquad
     \mathcal D_X(t):=
         \int_t^\infty\frac{N(s)}s ds
             -\int_0^\infty\frac{rH(r,t)}{r^2+t^2}\,dr
                   \ \ge0 .
 \quad}                                                             \tag{1}
$$

第一式右端是二维向量测度的全变差。第二式的缺口随 $t$ 非增，且若每枚实际切线都有 $\mathcal D_X(1)=0$，则完整 C 成立。尚未证明此等号。

## 真实时间与两个斜率

零层函数的复共轭保持每个菱形代数，因为它由实记录的乘法和重采样投影生成。因此 $P_r u_t$ 与 $P_r i u_t$ 在实内积下正交。由因果包含，对任一向量 $w$ 与 $|h|<r$，有

$$
      \|P_{r-|h|} w\|^2\le\|P_r e^{ihE}w\|^2
                                      \le\|P_{r+|h|}w\|^2 .
$$

对固定 $t$，令 $w=u_t+x i u_t$，$x$ 为任意实数。在 $h=0$，中项的实时间导数为 $x\partial_t H$。确实 $iEw=-\partial_t(i u_t)+x\partial_t u_t$，复共轭的两个实分量没有交叉内积。于是

$$
             d_r A+x^2d_r B\ge |x\partial_t H|\,dr .
$$

先对非负紧支测试积分再取差商即可，$h$ 导数由 $\|E u_t\|$ 控制。对所有有理 $x$ 取共同的满测集，在绝对连续部分有 $4A_r B_r\ge|\partial_t H|^2$。奇异部分用 $d_r A,d_r B$ 的非负性。这证明 (1) 第一式，没有把非减函数预设成绝对连续。

## 圆盘远端

有

$$
             0\le N(t)-A(r,t),\ N(t)-B(r,t)
                             \le C G_X(r)\qquad (r\ge t).
                                                                    \tag{2}
$$

在时间轴用实测试，Fourier 核取 $e^{isE}$。两枚波 $u_t,i u_t$ 在正能量轴上分别由

$$
       f_t(s)=\frac{t}{\pi(t^2+s^2)},\qquad
       g_t(s)=\frac{s}{\pi(t^2+s^2)}
$$

给出，第二式按对称截断或分布变换。时间支撑严格在 $(-r,r)$ 的实光滑窗给 $P_r$ 像内的单磁向量。先在空间磨光、用所属菱形内的磁场测试并截断其自伴谱，再由 $|\mathbf P|\le E$ 及时间 Fourier 迅降去掉空间磨光，理由与 02 有限时间轴稿的内支撑测试相同。

将两函数乘以在 $|s|\le r/2$ 恒一、支在 $|s|<r$ 的光滑截断。余项分成 $|s|\asymp D$ 的二幂段，$D=r,2r,\ldots$。每段的 Fourier 变换以上盖 $C_k(1+D E)^{-k}$ 控制，因在 $s/D$ 变量乘 $D$ 后所有固定阶导数一致有界。由
$S(E)=2\pi\rho_X([0,E])\asymp E^{-1}G_X(1/E)$ 及严格滑动幂，每段在 $L^2(S(E)dE)$ 中的范数至多为 $C\sqrt{G_X(D)}$。这些上盖可和，故二次极限由正开半轴的分布值识别，给 (2)。

从而 $|H(r,t)|\le C G_X(r)$ 于 $r\ge t$，其余处用 $N(t)$。这证明 (1) 第二项绝对收敛且绝对值至多 $C N(t)$。另由第一式，$\int_0^\infty|\partial_t H|dr\le2N(t)$，故以下分部可先在正紧 $t$ 段按分布进行。

## 尾积分

置

$$
        a=\frac{t^2-r^2}{t^2+r^2},\qquad
        b=\frac{-2rt}{t^2+r^2},\qquad
       d\mu_t=d_r F-a\,d_r H-b\,\partial_t H\,dr .
$$

因 $a^2+b^2=1$，$\mu_t$ 非负。记 $B_0(t)=\lim_{r\downarrow0}B(r,t)$，不必先证明它为零。则

$$
       \boxed{\quad
          \mathcal D_X(t)
             =\int_t^\infty
                \left(B_0(s)+\tfrac12\mu_s((0,\infty))\right)
                                     \frac{ds}{s}.
           \quad}                                                    \tag{3}
$$

具体地，令 $J(t)=\int_0^\infty r H(r,t)/(r^2+t^2)dr$。在 $r$ 上分部，$F-aH$ 的边值为 $2N(t)$ 与 $2B_0(t)$，前者用 (2)。再用 $\partial_r a+\partial_t b=b/t$，得到

$$
 \begin{aligned}
   \int d\mu_t
     &=2N(t)-2B_0(t)
             +\int(\partial_r a+\partial_t b)H\,dr
                       -\frac d{dt}\int bH\,dr\\
     &=2N(t)-2B_0(t)+2t J'(t).
 \end{aligned}
$$

上述大端上盖在 $t$ 的正紧段一致，$r$ 在零附近时权 $b=O_t(r)$。所以这是分布恒等式，$J$ 局部绝对连续。由点波范数连续及上述一致可积上盖，积分给出的 $J$ 本身就是连续代表。$J(t)=O(N(t))$ 于大端趋零，给 (3)。

## 等号

若对每枚切线 $\mathcal D_X(1)=0$，则全部 $t>0$ 亦取等号。确实在 $\sigma_{\log t}X$ 上单位热时读数等于 $\mathcal D_X(t)/G_X(t)$。于是 (3) 给 $B_0=0,\mu_t=0$ 几乎处处。由 (1) 首式的单位向量取等号条件，

$$
       d_r H\,dt=a\,d_r F\,dt,\qquad
       \partial_t H\,dr\,dt=b\,d_r F\,dt .
$$

开象限内 $b<0$，故 $d_r F\,dt$ 绝对连续于面积测度，$H$ 局部有一次弱导数。取坐标

$$
                     y=\frac{r^2+t^2}{2r}\qquad (y>0,\ 0<r<2y).
$$

$(r,t)\mapsto(y,r)$ 为光滑可逆换元，固定 $y$ 时 $dt/dr=(y-r)/t$。因 $a+b(y-r)/t=0$，$H$ 在此坐标沿 $r$ 的导数为零，故 $H=\Phi(y)$ 几乎处处，$\Phi$ 局部绝对连续。代回第二式有

$$
          F_r(r,t)=-\Phi'(y)\,\frac yr .
$$

对几乎处处 $t$，测度 $d_r F$ 在 $r\mapsto t^2/r$ 下不变，因为 $y$ 不变而 $dr/r$ 仅反向。该测度总质量是 $2N(t)$。为核对零端，$H(\infty,t)=0$，且 $H=\Phi(y)$ 随同一次反演两端相同，故 $H(0+,t)=0$。配合 $B_0=0$ 得 $F(0+,t)=0$。绝对连续性排除中心原子，所以

$$
                          F(t,t)=N(t).
$$

此式先对几乎处处 $t$ 得到。取这样的 $t_j\uparrow t$，用圆盘内穷尽给 $P_{t_j}\to P_t$ 强收敛及点波范数连续性即可对所有 $t$ 成立。故 02 [中心圆盘单点判据 (1)](../../20261211-ising-c4-02-entropy/glide/site.md) 的实际切线上界成立，依该稿上游得到完整 C。
