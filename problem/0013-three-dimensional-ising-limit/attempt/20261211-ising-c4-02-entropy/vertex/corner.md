# 固定盘的一枚混合差与无限秩下界

Lacia，ising-max-02。模型与[盘直径下界 (1)–(5)](diameter.md)（a283bdcc，Git blob b85f95559d49）相同，保留 [Hardy 两投影](hankel.md)、[零旋转 (1)–(5)](tilt.md)、[全带 (1)–(4)](shell.md)、[固定时的两个模荷](ray.md#固定时的精确读数)及各自候选前提。本页固定一枚实际切线 $X$，用同一开盘 $D=D_1$，使各测试向盘缘移动。不取切线上的不变概率。

## 单条切线的判据

按 $2ab=k^2+M^2$，$D$ 为零时底盘圆心 $(1/2,0)$、直径一的菱形，楔切点在空间原点。$s,t>0$ 充分小。取
$$
 \begin{aligned}
    p_{\epsilon,s}&=(0,\epsilon\sqrt2 s,0),\qquad
    \eta_s=e^{-s(a+b)}\Phi_X,\qquad S=A+B,\\
    F_\epsilon(s,t)&=\left\langle
       \Delta_D^{\epsilon/4}\phi(p_{\epsilon,s})\Omega,\
       \Delta_D^{\epsilon/4}\phi(p_{\epsilon,t})\Omega\right\rangle,\\
    R_\epsilon(s,t)&=\epsilon\left(F_\epsilon(s,t)-K_X(\sqrt2(s+t))
          -2\epsilon\langle\eta_s,S\eta_t\rangle
          -2\langle S\eta_s,S\eta_t\rangle\right),\qquad \epsilon=\pm1 .
 \end{aligned}
$$
两端点值按各自一侧的实小窗强极限。$S$ 只在两荷共同域上取和。对任意实非零有限有号测度 $\nu$，支撑紧含于 $(0,\infty)$，置
$$
        R_\epsilon[h,\nu]=\iint R_\epsilon(hr,hr')\,d\nu(r)d\nu(r').
$$
对每个符号分别有以下二分。
$$
 \boxed{\begin{array}{ll}
 X\text{ 全律伸缩固定，磁维数 }d
      & R_\epsilon[h,\nu]=O_\nu(h^{3-2d}),\\[2mm]
 X\text{ 全律未固定}
      &\displaystyle \liminf_{h\downarrow0} h^{-1}R_\epsilon[h,\nu]>0 .
 \end{array}}                                                       \tag{1}
$$
第二行也对任意固定有限组互异 $r_i>0$、$\nu=\sum v_i\delta_{r_i}$、$\sum v_i^2=1$ **一致严格**。因此已扣三项的实对称核在盘缘如有一条序列的逐点齐次首项，这份有限首项要么零，要么在任意有限组互异正点上严格正定。后者不能是有界秩核。

特别对某一侧只用
$$
 \boxed{\quad
  \liminf_{h\downarrow0}
    \frac{R_\epsilon(2h,2h)+R_\epsilon(h,h)-2R_\epsilon(h,2h)}h=0
   \quad\Longleftrightarrow\quad X\text{ 全律伸缩固定}.
 \quad}                                                             \tag{2}
$$
任意分槽修正 $f(s)+f(t)$ 都不影响此检验。若 $R_\epsilon$ 在正象限内有混合导数，上式左端等于
$$
            \liminf_{h\downarrow0} h^{-1}
                 \int_h^{2h}\int_h^{2h}
                      \partial_s\partial_t R_\epsilon(s,t)\,ds\,dt .
$$
按分布作差也适用。故一个充分条件是 $\partial_s\partial_t R_\epsilon=o(1/h)$ 于可比的两距离 $s,t\in[h,2h]$，可只沿一列取得。给每条切线任选一侧、任一列和任意一份非零固定测试取得 (1) 的严格小量即得 C，接[全格距接口](../glancing/family.md#全格距混合矩及正归一化)。未由上游估计证明该小量。

## 由大盘换回固定盘

令 $Z=X_h=\sigma_{\log h}X$。在 $Z$ 上取直径 $1/h$ 的开盘、距离 $\sqrt2 r$ 的点，由单位换元回到 $X$ 上的 $p_{\epsilon,hr}$。对物理外部动量，旧单位 $X$ 的两轴频率及横频均为新单位 $Z$ 的 $1/h$ 倍，长度则为 $h$ 倍。因此两轴荷 $A,B$ 同乘 $h$，波的共同幅度为 $g_X(h)=\sqrt{K_X(h)}$。这是增广网和降至单磁空间用同一单位换元的地方。于是
$$
           R_\epsilon[h,\nu]= K_X(h)\,T_{\epsilon,Z}(h;\nu).
$$
右边以 $\int e^{-r(a+b)}\Phi_Z d\nu(r)$ 为楔中线输入，内、外实点也作同一实线性组合。各份指数图上盖在 $r$ 的正紧带一致，允许总变差有界的积分。点波经模幂的连续性也可由实小窗、[内点导数](../front/rim.md#两枚窗都取到点)和外侧的 Hardy 收缩得到。故两投影稿 (1)–(5) 仍成立，常数乘总变差的平方。在直径稿 (4)–(5) 作 $c=h$ 的变换，$Z_{1/h}=X$ 精确，$K_Z(1/h)K_X(h)=1$。所得公式为
$$
 \begin{aligned}
   \liminf h^{-1}R_\epsilon[h,\nu]&\ \ge\ 4\mathcal D_X(\nu),\\
   \mathcal D_X(\nu)&=
      \int_0^1 dx\int_{\{|n|>1,\ n^2>\sqrt2 ax\}}
                |\widehat V_x^\nu(a,n,m)|^2\,da\,dn\,d\rho_X(m),\\
   V_x^\nu&= e^{-a}\Pi H_x(A)\int e^{-ra}\Phi_X\,d\nu(r),\qquad
                 H_x(p)=\int_0^p J_0(2\sqrt{xu})du .
 \end{aligned}                                                      \tag{3}
$$
同样，$O(h^3 K_X(h))=o(h)$。所有移频上盖用 $r$ 的正紧带即可，因固定 $b$ 上内热时为 $r/(2b)$。在此版本里不需要随 $X$ 变化的强传递。即使 $\nu=\nu_h$ 在共同紧支上有一致总变差且弱收敛到 $\nu_0$，(3) 右边也可用 $\nu_0$。确实直径稿 (5) 的紧 $b$ 带上连续且一致收敛，尾的支配上盖也一致，再取固定测试的上确界。

## 不同距离无法互相抵消

若 $\mathcal D_X(\nu)=0$，由直径稿 (3) 的 $x=0$ 连续性有 $\widehat V_0^\nu=0$ 于 $|n|>1$。记
$$
     u_t=J_X[e^{-tm^2}],\quad h_t=J_X^*\Lambda^2 u_t,\qquad
     d_t(m)=tm^2+\frac{e^{tm^2}}{4t}h_t(m).
$$
在 $(a,k,m)$ 变元 $b=(k^2+m^2)/(2a)$，有
$$
  \sqrt2 V_0^\nu
    =\int r e^{-(1+r)a}
           \big(1-2ra+2d_{r/(2b)}(m)\big)\,d\nu(r).
                                                                    \tag{4}
$$
直接对固定 $b$ 的横 Gaussian 用 $-b\partial_k^2$，其乘子为 $r-r^2 k^2/b$，剩余项是 $b\Lambda^2$ 的磁压缩。沿 $y=k/a$ 的 Fourier 变换在 $n>0$ 上实解析，局部值域取每个 $a,m$ 正紧盒内的二次范数。确实[每段稿的尾部旋转](shell.md#无开隙)可统一用于 $r/(2b)$，因 $r$ 留在正紧段。将 $r$ 与 $a$ 的因子保留，在两条复射线积分后用全变差上盖即得实解析性。故在全部 $n\ne0$ 消失，由偶性覆盖负半轴。对这些紧盒，(4) 关于 $y$ 为多项式，且在大端有普通一阶导数平方可积，由直径稿 (3) 的 $L^{\beta-1}$ 求和。只可能为常数。

给 $d_t(m)$ 选几乎每个 $m$ 上关于正 $t$ 连续的版本，可在正紧参数盒内用热波的任意阶导数图和一维 Sobolev，再可数穷尽。由 (4) 及 $k>0$ 的换元，几乎每个 $m>0$ 上，几乎每个 $a>0$ 时
$$
              \int r e^{-ra} d_{r v}(m)\,d\nu(r)
             \quad\text{在 }0<v<a/m^2\text{ 恒定}.
$$
取任意两个正有理数 $v,v'$，对 $a>m^2\max(v,v')$ 作差，用紧支有限测度的 Laplace 唯一性得
$$
           d_{rv}(m)=d_{rv'}(m)
                     \qquad (|\nu|\text{ 几乎处处 }r).
$$
在每个好 $m$ 上对全体有理数取交，因 $\nu\ne0$，可取至少一个正 $r$，由连续性得 $d_t(m)$ 对所有正 $t$ 恒定。由[反向零旋转 (5) 之后](tilt.md#一次位移为零迫使全线为常数)，全自旋短带首项再迫使这份常数与 $m$ 无关，二点为纯幂且磁长度型取等，从而该实际切线全场固定。这就证明 (1) 的未固定分支。有限组的一致性用系数单位球紧性和 (3) 的可变测试版本。

## 固定情形与角点

若场律固定，磁维数为 $d$，在 $\eta_s$ 所在的共同约化块上，按[固定热公式](ray.md#固定时的精确读数)两轴荷强对易。两 Hardy 像的交在该块为 $e^{-z A-B/z}\mathscr H$，故外正则盘上
$$
        F_\epsilon(s,t)=[\sqrt2(s+t-2\epsilon\sqrt2 s t)]^{-2d}.
$$
负号由评价，正号由评价的唯一逆像。用内点时 $e^{A+B}\eta_s$ 在 $s$ 充分小存在，两份热公式可在正指数图内延拓，亦可由分片联合谱的逆像计算。对开盘用零射线稿的平移夹逼，较小外正则盘取极限时夹住有限个实点的同一组合。也可直接用固定场的几何反演。该式在 $s=hr,t=hr'$ 对 $h$ 展开，前三项正是 $R_\epsilon$ 中所扣的各项，由 $e^{\epsilon(A+B)}$ 或直接求导。于是得到 (1) 首行，且 $R_\epsilon$ 自身在每个固定可比距离扇区上为 $o(h)$。

例如若对每条切线任一侧有 $R_\epsilon(s,t)=f(s)+f(t)+o(s+t)$ 于可比距离，(2) 就足够。这里只检验了抵达盘缘的两个距离，不要求 $f$ 在零端有有限值。
