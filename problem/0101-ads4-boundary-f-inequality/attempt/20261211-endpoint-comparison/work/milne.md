# 临界切上的协变功和共同远端

**结论**　可以在[临界比较](critical.md)式 (2) 的两项之间先插入一条光滑的真实墙历史。对固定的开关宽度，用一阶熵定律消去全部中间演化。此后才缩小开关宽度。这样得到分布意义的整份交面接触。实际移位单侧荷仍须有明确的共同远端约定。若末面显式变分是下述有限阶局域泛函，余下的交圈项为 $o(1)$，在有限墙上不一定为零。

下文给出一组充分条件和证明。另给出控制未界应力远端的一种局部标度判据。没有把这些条件当成原题的逐条推论。

## 同一楔上的两种荷

取 $L=1$，沿用[移位视界](horizon.md)的坐标

$$
R=\sqrt{1+|X|^2},\quad P=T+Z,\quad Q=Z-T,\quad
u=\frac{P}{C+R},\quad v=\frac{Q}{C+R}.
$$

这里 $R$ 是横向坐标，远端参数另记为 $b$。墙为 $C=c=\cosh x_c$，记 $S=\sinh x_c$、$d=c/S$、$e=1/S$、$\rho=(c+1)^{-2}$、$M=2\pi^2$。墙上的 $Y=Z/S$、$p=P/S$、$q=Q/S$ 仍按临界文。令

$$
\mathscr C_b=\{v=b,\ u\ge0\},\qquad
\mathscr H_{a,b}=\{u=0,\ a\le v\le b\}.
$$

均只取墙内。原锥为 $\mathscr C_1$，临界切为 $u=0,v=1$。静态 boost 及临界 Killing 场去掉周期因子后为

$$
\xi_0=u\partial_u-v\partial_v,\qquad
\xi=u(1-u)\partial_u+(1-v)\partial_v,\qquad
\zeta=\xi-\xi_0=-u^2\partial_u+\partial_v .
\tag{1}
$$

直接用 $\xi P=P$、$\xi Q=2C-Q$、$\xi C=P$ 即得。两种荷的真正差在无穷远只涉及 $\zeta$。

记 $K_\beta(\Sigma)$ 为计入 $2\pi$ 的未来向荷，含体、墙和共同约定的切面项。对 $J^A=-2\pi T^A{}_B\beta^B$，在 $\mathscr C_b$ 取 $-dv$ 定向通量，在 $\mathscr H$ 取 $du$ 定向通量。于是静态墙的 Ward 等式给

$$
\begin{aligned}
K_b^{\rm ref}
&=K_\xi(\mathscr H_{1,b})+K_{\xi_0}(\mathscr C_b)\\
&=K_{\rm stat}+K_\xi(\mathscr H_{1,b})
                    -K_{\xi_0}(\mathscr H_{0,b}).
\end{aligned}
\tag{2}
$$

第二行须在相同的边缘荷和面连接下相减。写成第一行时，只用移位楔内的两段面。两段在 $u=0,v=b$ 的共同切片基底须衔接。若定义的是应力通量，以下总将内部断点处用到的同一改进项一起计入。

**移位单侧荷输入。** 设临界参考态的单侧模对数在所用切口的一阶矩阵元中由式 (2) 的 $b\to\infty$ 极限给出。允许用 $\log b$ 的紧支光滑单位质量平移窗。只要求对下文每个固定开关宽度的切口态切向量成立。若从全模算符得到该结论，还须识别中心项、单侧缝合及这些未界矩阵元。$K_{\rm stat}$ 包含同一静态热核和迹所定的块常数。式 (2) 没有直接令 $K_{\xi_0}(\mathscr C_b)$ 在无穷远等于零。

这里的物理输入也可直接放在有限迹的一阶定律上。设 $U_\alpha$ 是原锥数据沿任意一条所选中间历史到 $\mathscr H_{1,b}\cup\mathscr C_b$ 的演化，包括末面到参考面基底的酉识别。以 $\widehat\varrho_\alpha=U_\alpha\varrho_\alpha U_\alpha^\dagger$ 表示末面态。固定迹时

$$
\frac{d}{d\alpha}S_{\rm ent}(\varrho_\alpha)\big|_0
=\operatorname{Tr}\dot{\widehat\varrho}_0
            (-\log\widehat\varrho_0).
\tag{3}
$$

点号在本文指 $\alpha$ 导数。来自 $\dot U_0$ 的对易子与 $-\log\widehat\varrho_0$ 的配对为零。这个事实不要求具体求出 $\dot U_0$。式 (2) 在此处所需的含义是，以 $K_b^{\rm ref}$ 替换右边的模对数后，误差在上述远端极限消失。对有中心的加权迹，取相同块权，仍是式 (3)。只要改动的演化和末面识别支撑在有界的 $v$ 带内，按局域演化的缝合把末面拉回原锥后，超出该带的共同演化相消。此时无需对随 $b$ 任意变化的态给出一致模估计。

## 光滑开关

两壁在初始 $\mathscr C_1$ 上精确重合。临界文中的真实壁图为 $\sigma_\alpha(Y)$，满足

$$
\sigma_\alpha(d)=0,\qquad
h(Y)=\dot\sigma_0(Y)=d-Y .
$$

在墙上定义 $\tau=S^2(Y-d)$，方向朝过去。取 $\chi\in C^\infty$，在 $z\le1/3$ 为零，在 $z\ge1$ 为一。固定 $\epsilon>0$，在真实图上改用

$$
\sigma_{\alpha,\epsilon}(Y)=\sigma_\alpha(Y)[1-\chi(\tau/\epsilon)],\quad
\phi_\epsilon=\dot\sigma_{0,\epsilon}
  =h+U_\epsilon,\qquad U_\epsilon=(Y-d)\chi(\tau/\epsilon).
\tag{4}
$$

这是只在过去支上使用的公式。欧氏制备和切口邻域保留真实历史。每个固定 $\epsilon$ 先在 $\alpha=0$ 求一次变分，因而可按 $\epsilon$ 选小 $\alpha$ 保持图为类时墙。沿 $\mathscr H$ 改动的末面只有 $0\le Sc(v-1)\le\epsilon$ 这一带。深处的远端为静态墙。需要向物理楔外延拓时，可在负 $T$ 一侧乘上远过去的光滑截止，文末给出一种取法。

**局域 Ward 输入。** 在相同切片和源约定下，以 $D_\sigma$ 记完整的单位墙坐标体积位移密度。它含在固定参数下真实变动的全部耦合和混合矩。对任意光滑图，以 $\beta$ 为体 Killing 场，在图上使用

$$
a_{\sigma,\beta}=\beta^x-\beta^i\partial_i\sigma .
$$

对紧支的环境变分和图变分，采用[墙文](cap-wall.md)的符号

$$
\delta I=-\frac12\int T^{AB}\delta g_{AB}\,d{\rm vol}_g
          +\int D_\sigma\,\delta\sigma\,d{\rm vol}_{\mathrm{dS}_3}.
$$

取共同微分同胚的拉回，$\delta g=\mathcal L_\eta g$、$\delta\sigma=-a_{\sigma,\eta}$。若无未计入的源或实异常，协变 Ward 等式对任意紧支向量 $\eta$ 给

$$
\left\langle\nabla_A T^A{}_B,\eta^B\right\rangle
=\int \langle D_\sigma\rangle\,a_{\sigma,\eta}\,d{\rm vol}_{\mathrm{dS}_3}.
$$

括号左边指期望分布与测试向量的配对。令 $\eta$ 等于 $\xi$ 乘区域的光滑近似示性函数。因 $\xi$ 是体 Killing 场，只有乘子的导数留在应力一侧。对几何通量于是得到

$$
\begin{aligned}
&\langle K_\xi(\mathscr C_1)\rangle
 -\langle K_\xi(\mathscr H_{1,b})+K_\xi(\mathscr C_b)\rangle\\
&\hspace{22mm}=-2\pi\int_{\partial\cap\{u\ge0,\ 1\le v\le b\}}
             a_{\sigma,\xi}\langle D_\sigma\rangle\,d{\rm vol}_{\mathrm{dS}_3}.
\end{aligned}
\tag{5}
$$

这里 $D_\sigma$ 用参考体积元，含面积比及图位移转到单位法向位移的因子。积分区域对 $v=1$ 有未来面，对 $u=0,v=b$ 有过去面。固定 $\epsilon$ 后，若体内一点密度光滑、墙项是有限法向导数乘光滑密度，则壁面法向与两面法向在交圈处线性无关，法向 delta 的导数可连同跳面一起配对。将这个变分认作真实开放荷还要求端部基底和视界改进相符。

在参考墙 $\xi^x=p$，并且固定墙内 dS 坐标时 $\xi^x=P/\sinh x$ 对 $x$ 的偏导为零。因此图因子的一次变分仅为 $-\xi^Y\phi_\epsilon'(Y)$。$\phi_\epsilon'(Y)$ 在 $Y\ge d$ 一致有界，支集宽度为 $\epsilon/S^2$。参考密度均匀，故对每个固定 $c$，这项为 $O_c(\epsilon)$。下端不动，上端在已归静态处。这个结论使用了完整位移功。若只把墙应力乘诱导度规的迹来积分，移出的法向功一般不能这样估计。

### 为什么出现两个不同的响应

记 $G=\delta^2\log Z$，在单位球体积下取乘子 $g_0=A_0/M$、$g_1=A_1/M$，正质量和局部多项式的延拓按[球谐插值](harmonic.md)。$\delta\langle D\rangle=-G\,\delta\sigma$ 是欧氏约定。真实态的光滑图响应为 $g_1Y-dg_0$。开关图相对真实图只增加过去演化中的 $U_\epsilon$。若固定墙的光滑源一阶响应是同一接触延拓的因果核，则

$$
\dot{\langle D\rangle}_\epsilon
=g_1Y-dg_0-g(\mathcal L)U_\epsilon,\qquad
\mathcal L=(Y^2-1)\partial_Y^2+3Y\partial_Y
\quad(Y\ge d).
\tag{6}
$$

这里 $g(\mathcal L)$ 沿 $Y$ 增大方向取零初值。确实，$Z=\sinh x\,\cosh s$、$(T,X)=\sinh x\,\sinh s\,(-n_0,\mathbf n)$、$n\in\mathbb H^2$ 时，

$$
g_{\rm bulk}=dx^2+\sinh^2 x\,(-ds^2+\sinh^2s\,dH_2^2).
$$

因果曲线投到 dS 仍因果。壁上 $s=\operatorname{arcosh}Y$ 是朝过去的时间，$-\Box_{\rm dS}$ 对 $SO^+(1,2)$ 不变函数即为 $\mathcal L$。初始面和开关在整个壁面 Milne 片上都只依赖 $Y$。锥内观察点向未来的因果域留在 $u\ge0$，直到遇到初始面，所以用同一个齐次初值解没有暗加 $u=0$ 的壁源。对每个球面 Green 质量，赤道上的法向导数跳跃给单位初速，得到此零初值解。对局部多项式直接作用在光滑 $U_\epsilon$ 上。常数核的交换子为零，真实的常数源响应 $-dg_0$ 保留。

对含时间导数的源，有限核中可用[面连接公式](causal.md#含时间导数的有限核)。若真实时间生成元为 $H$，$D_H=\partial_s+i[H,\cdot]$，$H_j=\partial H/\partial\sigma^{(j)}$，有

$$
\delta H=V\,\delta\sigma+D_H\mathcal C[\delta\sigma],\qquad
V=\sum_{j=0}^m(-D_H)^j H_j,\qquad
\mathcal C[h]=\sum_{j=1}^m\sum_{k=0}^{j-1}
 (-D_H)^k H_j\,h^{(j-1-k)} .
$$

因此源变分在开放端带面算符 $\mathcal C$。用相应的酉面识别，线性驱动为 $Vh$，改基底不改式 (3)。对式 (6)，$U_\epsilon$ 在初始面附近所有导数均为零，不需要为开关另指定奇异的初始动量。$V$ 的显式变分和时间排序的接触一起计入 $g$。这个操作不能将一个壁面高阶项只在 Lorentz 响应中舍去。

## 末面交圈

先把式 (5) 末面几何荷的变分分解成态变分与末面算符的显式变分。态变分用式 (2)–(3)。因 $\sigma_{\alpha,\epsilon}=0$ 于足够深的 $\mathscr C_b$，显式变分只涉及 $\mathscr H_{1,b}$ 的壁领和边缘项。共同切口上同一视界算符的态变分若在两种荷中相同，逐项相消。若物理熵或参考模对数还含独立的端部项，应在这一步一同列入。

### 局部判据

假设在固定末面数据下，几何荷的显式变化是有限阶、协变、局域的线性变分。壁的移动可用在固定厚度的壁领中支撑的坐标识别。具体地，在 $u=0$ 上取坐标 $x_h=\operatorname{arsinh}|X|$、$v,\varphi$。墙交点的一阶位移为

$$
\delta x_h=\phi_\epsilon(d\,v),\qquad
\lambda=Sc(v-1),\qquad
f_\epsilon(\lambda)=-\frac{\lambda}{S^2}\big[1-\chi(\lambda/\epsilon)\big].
$$

这里 $\phi_\epsilon(d\,v)$ 中的 $d\,v$ 是数 $d$ 与坐标 $v$ 的乘积。在墙上 $\tau=\lambda$。沿 $x_h$ 用固定光滑截尾延伸这个位移，既保持 $u=0$ 又固定 $v=1$ 的交圈。

交圈上可用三个定义函数

$$
n=x-x_c,\qquad \tau_{\rm amb}=S(Z-C),\qquad p_{\rm amb}=P/S .
$$

在墙上它们后两者就是 $\tau,p$。交圈处两个零法向的内积为 $1$，$dn\cdot d\tau_{\rm amb}=1$、$dn\cdot dp_{\rm amb}=0$。三者的 Gram 行列式为 $-1$。在墙的正交标架里，$d\tau$ 是单位类时余向量，$dp$ 的类时、空间分量绝对值都为一。并且

$$
\nabla^2\tau_{\rm amb}=\tau_{\rm amb}g,\qquad
\nabla^2 p_{\rm amb}=p_{\rm amb}g,\qquad
\xi=p_{\rm amb}\nabla^\sharp\tau_{\rm amb}
                -\tau_{\rm amb}\nabla^\sharp p_{\rm amb}.
$$

因此对任意固定阶数，标架内所需的几何导数在大 $c$ 时一致有界。在视界上 $\xi=-\lambda\partial_\lambda$。交圈处 $\partial_{x_h}|_v=\partial_x|_{\rm dS}-\partial_\lambda$，固定厚度壁领中的相应系数及其固定阶导数仍有界。由此可见，$\partial_v$ 看似带来的 $Sc$ 大因子不是协变局域系数的真实量级。

取方位角平均并将固定壁领的积分放入系数，显式末面余项若为

$$
\mathfrak e_{c,\epsilon}
=2\pi S\left[
\sum_{j=0}^m\int_0^\infty a_{j,c}(\lambda)\,
 f_\epsilon^{(j)}(\lambda)\,d\lambda
+\sum_{j=0}^m b_{j,c} f_\epsilon^{(j)}(0)\right],
\tag{7}
$$

其中 $a_{j,c}$ 在零附近有 $j$ 阶连续导数，则

$$
\lim_{\epsilon\downarrow0}\mathfrak e_{c,\epsilon}
=\frac{2\pi}{S}
\left[\sum_{j\ge2}(-1)^{j-2}a_{j,c}^{(j-2)}(0)-b_{1,c}\right].
\tag{8}
$$

这是反复分部积分，利用 $f_\epsilon'(0)=-S^{-2}$，其余所有零点导数为零，$\|f_\epsilon\|_1=O(\epsilon^2/S^2)$。即使作用含有限阶横向导数，将光滑图延拓到壁领后再限到视界，也只产生这类固定阶导数。若没有 $b_{1,c}$，且积分项至多二阶并带 $\xi$ 的零点，则这个余项在有限墙已经为零。一般只要方括号为 $o(S)$，末项即为 $o(1)$。这一判据不覆盖退化标架中的非局域识别、未消去的独立缝合测度，也不能把裸短距发散当成有界系数。

### 两个纯墙检验

对三维壁上无动力学的实局部项，令 $L_S=\partial_{\log S}$。圆球上只有切向压力时

$$
N(v)=\frac{c^2/v-2c+v}{3S^4}L_S W,\qquad
\left.\partial_\alpha N_{e^\alpha c}(e^\alpha)\right|_0
=-\rho\frac{A_0-A_1}{3}.
$$

这条式子中的 $v$ 是[流原函数](primitive.md)的圆切参数。若熵取平凡态的零，单用该 $N$ 就缺少[临界文](critical.md)的 $\mathcal R$。

* 对 $W=\int\sqrt h\,f(\mathcal R_h)$，圆墙的 $\mathcal R_h=6/S^2$。一次标量曲率变化在球谐 $s_j=j(j+2)$ 上是 $4d(s_j-3)/S^2$ 倍的图形变。二阶核中二次多项式的首项为 $-16M d^2 f''(\mathcal R_h)/S$，因此 $\mathcal R=-48M d^2 f''(\mathcal R_h)/S$。固定交圈长度时，$4MS f'(6/S_\alpha^2)$ 的导数正给出该数，$S_\alpha^2=e^{2\alpha}c^2-1$。取 $f(z)=z^2$，结果是 $-8d^2 W/3$。
* 对 $W=\int\sqrt h\,|\operatorname{Ric}_{\rm tf}|^2$，所有圆墙上的 $W,N$ 和普通 Wald 项都为零。一次图变化给 $-d(\nabla_i\nabla_j\sigma)_{\rm tf}$。由单位三球上 $\int|\nabla^2\sigma|_{\rm tf}^2=\frac23s_j(s_j-3)\int\sigma^2$，得 $A_j=-4M d^2 s_j(s_j-3)/(3S)$，所以 $\mathcal R=-4M d^2/S$。交圈上 $k^2=S^{-2}-S_\alpha^{-2}$ 是该圆在圆墙内的曲率向量平方。$-2\pi\int_{\rm circle} k^2\,dl$ 的导数恰为此数。

两项都显示若要有限墙的精确等号，交圈约定会有影响。这里没有单凭闭球作用指定熵延拓。固定系数时两个差都为 $O(1/S)$，符合式 (8)。

## 把开关和远端传到谱公式

在下述各极限中，先在固定墙、固定 $\epsilon$ 处理远端，再令 $\epsilon\downarrow0$。此节只处理壁面功，余下的 $\zeta$ 通量另证。

对式 (6) 所在的区域，$d\mu=M\,dp\,dq$。令 $s=\operatorname{arcosh}Y$、$s_0=\operatorname{arcosh}d$。在 $u\ge0,v\ge1$ 的过去支，$0\le p\le e^{-s}$，$q=2Y-p$。积分 $p$ 给

$$
-M\int_d^\infty \omega(Y)
\big[g_1Y-dg_0-g(\mathcal L)U_\epsilon\big]\,dY,\qquad
\omega(Y)=e^{-2s}.
\tag{9}
$$

有限远端须先对**整个括号**截尾。以 $\log b$ 的光滑窗平均 $v\le b$，写 $p=w e^{-s}$，有

$$
v=e^s\frac{S[1+(1-w)e^{-2s}]}
 {c+\sqrt{c^2-S^2w[1+(1-w)e^{-2s}]}},\qquad 0\le w\le1 .
$$

因此有限远端在 $\omega$ 上乘了一个截尾函数 $\gamma_b(s)$。它由 $2w\,dw$ 平均而成，在 $\log b+O_c(1)$ 的带内由一过渡到零，各固定阶 $s$ 导数一致有界。

**质量积分。** 对单质量，开关结束以后，括号 $B_{\lambda,\epsilon}$ 满足齐次方程，

$$
z(s)=\sinh s\,B_{\lambda,\epsilon}(\cosh s),\qquad
z''+(\lambda-1)z=0 .
$$

固定 $c,\epsilon$ 的初值来自有限时间段的光滑驱动，$\lambda\ge2$ 时 $z$ 至多有多项式界，$0<\lambda\le2$ 时 $|z|\le C_{c,\epsilon}(1+s)e^s/\lambda$。前者用正弦核，后者用相应的双曲正弦核和常数源的 $1/\lambda$。把 $\int (1-\gamma_b)e^{-2s} z\,ds$ 对大质量用 $z''=(1-\lambda)z$ 反复分部积分，得任意固定 $N$ 的 $O_{c,\epsilon,N}(b^{-2}\lambda^{-N})$ 界。小质量为 $O_{c,\epsilon}((1+\log b)/(b\lambda))$。对局部多项式，超过开关区后括号为零。常数核的尾为 $O_c(1/b)$。因此对[共同减除](harmonic.md)所允许的多项式增长正谱，式 (9) 不用假定裸的大质量积分逐点收敛。

**缩小开关。** 写 $U=(Y-d)_+$、$D_\epsilon=U_\epsilon-U$，其支集在 $[d,d+\epsilon/S^2]$。对任何单质量及任何局部多项式，

$$
\langle\omega,g(\mathcal L)D_\epsilon\rangle
=g(3)\langle\omega,D_\epsilon\rangle .
\tag{10}
$$

因为 $\mathcal L^*\omega=3\omega$，紧支分布在下端按整份导数配对，质量响应在上端满足刚才的齐次方程。也可先在 $Y>1$ 用光滑紧支逼近 $D_\epsilon$。对截谱加多项式后式 (10) 仍成立，且 $g(3)$ 已由一次球谐固定。因而开关对式 (9) 的影响为 $M g(3)\langle\omega,D_\epsilon\rangle=O_c(\epsilon^2)$。这一步没有对谱质量逐项要求统一的尖点估计。

再用 $(\mathcal L-3)U=3d\mathbf1_{Y>d}+e^2\delta_d$，以及

$$
3d\int_d^\infty\omega\,dY=1-\rho,\qquad e^2\omega(d)=\rho,
$$

对 $(g(z)-g(3))/(z-3)$ 同样作伴随配对，得到

$$
\lim_{\epsilon\downarrow0}\ \text{式 (9)}
=\mathcal A'(3)+(1-\rho)(A_0-A_1)/3
=\mathcal R-\rho(A_0-A_1)/3 .
\tag{11}
$$

例如 $g(z)=z$ 时位于下端的 $e^2\delta_d$ 正贡献 $M\rho$。$g(z)=z^2$ 时三项为 $(3d^2+2e^2)\delta_d+2de^2\delta'_d+e^4\delta''_d$，符号按 $-B$ 取，结果为 $3M(1+\rho)$。没有半权 delta 的选择。

## 共同远端的一个充分判据

对式 (2) 和式 (5) 相减，需要控制

$$
\partial_\alpha\langle K_\zeta(\mathscr C_b)\rangle_{\alpha,\epsilon}
 \big|_0 .
\tag{12}
$$

静态 boost $B_b:(P,Q)\mapsto(bP,Q/b)$ 将 $\mathscr C_b$ 送到 $\mathscr C_1$，且 $(B_b)_*\zeta=b^{-1}\zeta$。因此若拉回的端部应力一阶矩阵元在固定窗口内为 $o(b)$，式 (12) 的窗口极限就是零。下面给出不直接假定这个尾界的一种证明。所用假设均在固定 $c,\epsilon$ 下，无须对 $\epsilon\downarrow0$ 保持统一。

1. 静态真空 $\Omega$ 由保墙等距群酉保持。远端一阶局域态变化由某一固定向量 $\Psi_\epsilon$ 与 $\Omega$ 的矩阵元之和给出。它在所需远端小邻域内对作用在 $(T,X)$ 上的 $SO^+(1,2)$ 不变。这里的局部不变性只针对该片，不要求 $\Psi_\epsilon$ 是全局群不变向量。
2. 静态应力和墙矩的紧支光滑插入作用于 $\Omega$ 给出 Hilbert 空间向量。体应力在正则点 $o=(T,X,Z,C)=(0,0,0,1)$ 的两个插入有以下局部界，某个 $8<\beta<10$ 即可。两个点限制在 $O(\delta)$ 小球内，对按 $\delta$ 缩放后有界的光滑测试张量，二点配对为 $O(\delta^{8-\beta})$。另在同样小球内、缩放后两点保持严格类空间隔的紧集上，二点函数逐点为 $O(\delta^{-\beta})$。这是容纳四维标度四应力及对数的一组界。这里把离光锥界单列，不由标度次数自动推出它。
3. 远端通量按应力分布的几何插入取值，允许先把 $\log b$ 平滑化、用态的上述局部对称性平均非光滑的横向截止，再取分布极限。若有不在该应力中的独立端面荷，须另外估计。下文也列出两类可处理的交角荷。

### 制备向量

第一条可在以下线性制备模型中验证。假定在同一静态 Hilbert 空间中，光滑墙形变的一阶制备由欧氏半球内的完整位移插入、随后真实时间的同一驱动给出，面连接已如上处理。光滑球面位移的连通核在非重合点有[正质量分解](spectral.md)，其实时间边界值也取同一分解。只需一次插入生成的子空间。因此只要用每个 KG 质量的单粒子范数检验这个向量积分，整个理论不需要是高斯的。

先说明过去的紧支截止。对原壁 $T<0,\ Z\le c$，若 $|T|\ge 4c$，则

$$
u=\frac{T+Z}{c+R}
\le \frac{c-|T|}{c+\sqrt{c^2+T^2}}<-1/2 .
$$

把 $c$ 换成界住 $Z$ 的稍大常数即可包含式 (4) 的开关带。取 $\epsilon$ 小于一个固定正数。远端和后面用到的旋转后邻域均有 $u\ge-O_c(1/b)$。指向未来时 $u$ 不减。所以对式 (4) 的过去支，在足够负的 $T$ 上另乘光滑截止不影响端部响应。远端所在整个紧片的 $T$ 随 $b$ 一致趋于负无穷，处在该截止之前。于是可以用同一早期静态态来读出全部响应。光滑真实制备和不加这一远过去截止的开关都保持 $(T,X)$ 上的 $SO^+(1,2)$，局部因果性给出第一条所需的不变性。

以壁面全球 dS 时间 $\eta$（$T/S=\sinh\eta$）来算静态制备向量。写 $f$ 为负的图形变，过去为 $-\phi_\epsilon$ 乘上刚才的截止。它在赤道邻域等于 $Y-d$，在固定早期切片之前为零。对质量 $\lambda$，实的线性场响应 $F_\lambda$ 满足

$$
(\lambda-\Box_{\rm dS})F_\lambda=f .
$$

在赤道附近初值由欧氏半球给出，恰为 $Y/(\lambda+3)-d/\lambda$ 及其时间导数。取截止之前的 Cauchy 数据，按静态齐次方程演化回赤道，记所得数据为 $(a_\lambda,b_\lambda)$。这对实数据给出的正频向量即为所求切向量在该质量上的分量。具体地，线性驱动的归一化真空变化在单粒子子空间由场与共轭动量的两份实矩阵元唯一确定。欧氏插入给出上述初值，实时间插入由交换子推进，因而得到该齐次解。把各质量的插入做直积分是等距的，因为起始内积就是位移二点函数。

令 $\Lambda_\lambda$ 为单位三球半球上 $-\Delta+\lambda$ 的 Dirichlet 到 Neumann 正算子。该质量赤道数据的单粒子范数平方正比于

$$
\langle a_\lambda,\Lambda_\lambda a_\lambda\rangle
 +\langle b_\lambda,\Lambda_\lambda^{-1}b_\lambda\rangle .
$$

可由半球二次作用把给定边值分成齐次延拓和零边值两部分得到，边值的真空高斯波函数为 $\exp(-\langle a,\Lambda_\lambda a\rangle/2)$。对偶的动量位移乘以相位。由迹估计和固定的光滑领内延拓，

$$
\Lambda_\lambda\ge c_1\min(1,\lambda),\qquad
\langle a,\Lambda_\lambda a\rangle\le C_1(1+\lambda)\|a\|_{H^1}^2,\qquad
\langle1,\Lambda_\lambda 1\rangle\le C_1\lambda .
$$

末式只需取常数试延拓。小 $\lambda$ 时，从 $F_\lambda$ 中去掉 $-d/\lambda$ 这个常数，余下解的初值、驱动以及在有限时间段上的任意固定阶空间 Sobolev 范数均有界。齐次演化回赤道时作相同减除，余下的驱动也只多一个有界常数。因此范数平方为 $O(1/\lambda)$。

大 $\lambda$ 时，在受驱动段减去任意有限阶的局部近似

$$
\sum_{j=0}^{N-1}\lambda^{-j-1}\Box_{\rm dS}^j f .
$$

赤道处这就是精确初值的渐近展开，早期截止处它和所有导数为零。余量方程的源为 $\lambda^{-N}\Box_{\rm dS}^N f$。用[全局有限时间能量界](causal.md#两个独立的类光截断)及其角导数版本，早期数据和齐次演化回赤道的数据均以任意幂衰减。因 $f$ 已光滑，这里不需要对尖点源声称能量可积。合并两端便可用 $\int_0^1d\rho/\lambda<\infty$ 和谱在无穷远的多项式增长。常数核给一个另行保留的有限方差向量。在固定迹上纯相位不影响态变分。此论证用到了实际制备的插入规则，若增添独立缝合自由度，应另外给出它们的向量实现或端部估计。

### 远端探针

只取式 (12) 的 $\log b$ 光滑窗口平均。用 $B_b$ 拉回全部窗口后，除了 $b^{-1}$ 因子，剩下的是以下形状的固定紧支探针

$$
\mathbf1_{u\ge0}\,F^{AB},\qquad
F^{AB}=k(v)\nabla^{(A}v\,\zeta^{B)} ,
\tag{13}
$$

其中 $k$ 光滑，支在 $0<v_-<v<v_+<\infty$，可吸收 $1/v$ 或窗口权的平滑因子。墙的分布应力要同时作用。到此处还不能用向量范数估计，因 $\mathbf1_{u\ge0}$ 是锐截止。

按第一条，在原图上对保持 $Z,C$ 的 $(T,X)$ boost 作小旋转平均，快度向量为 $a/b$，$a\in\mathbb R^2$ 按固定小邻域的光滑单位质量密度平均。回到式 (13) 的图上，该群元素的逆作用在坐标 $(C,Q,X)$ 中为

$$
\widetilde X=X+\tfrac12 Q a+O(b^{-2}),\qquad
\widetilde Q=Q+O(b^{-2}),\qquad
\widetilde C=C .
$$

符号可用 $a\mapsto-a$ 交换。所有固定阶导数具有同样的界，$Q$ 在紧正区间。因而以 $\widetilde X$ 代替 $a$ 是局部光滑换元。截止变为 $|\widetilde X|^2\le C^2-1$。对该圆盘积分后，探针在 $C>1$ 处光滑，包括物理墙。靠近 $C=1$，它有形式

$$
\mathbf1_{C>1}(C^2-1)
\left[A_b^{(A}\nabla^{B)}C+(C-1)B_b^{AB}\right]
\tag{14}
$$

且系数在固定紧集内各阶有界。为看这一点，圆盘平均的展开只含偶次半径，常数项取 $\widetilde X=0,C=1$。此时 $\tilde u=0$，$\zeta=\partial_v$ 与 $\nabla C$ 平行，因而一个张量指标上必有 $\nabla C$。平均用到的等距变换保持 $C$，这项可完整带出来。这个指标对局部标度估计有用。

### 体中央的壳估计

在 $C-1\asymp\delta^2$ 作二进光滑分割，再按 $a_0=X/Q$ 划成直径 $\delta$ 的平面小片。每壳有 $O(\delta^{-2})$ 片。用保持 $Q$ 的零旋转 $X\mapsto X-Q a_*$ 把一片的中心 $a_*$ 移到零，$P$ 由 $PQ+|X|^2=C^2-1$ 决定。此时 $X=O(\delta),\ P=O(\delta^2)$。再以 $B_{1/\delta}$ 把它送到 $o$ 的 $O(\delta)$ 邻域。

在这个标架中 $\nabla C=O(\delta)$，一个平滑向量被上述等距变换至多放大 $O(\delta^{-1})$，二阶张量至多 $O(\delta^{-2})$。因此式 (14) 的整片权为 $O(\delta^2)$，按 $\delta$ 缩放后各固定阶导数仍有此界。每片四维体积为 $O(\delta^4)$。对本片和相邻片用第二条的分布界，任一对的二点配对为 $O(\delta^{12-\beta})$。

若两片的中心距离为 $D\gg\delta$，则在共同标架中改用 $B_{1/D}$，两片都落入 $O(D)$ 球。它们有可比于 $D$ 的类空间隔。事实上环境距离平方在这两片上为

$$
QQ'\left|\frac XQ-\frac{X'}{Q'}\right|^2+O(\delta^2).
$$

式 (14) 的权仍为 $O(\delta^2)$，因为此时 $\nabla C=O(D)$。故两片配对为 $O(\delta^{12}D^{-\beta})$。对任一片，在二进距离 $D$ 上至多有 $O((D/\delta)^2)$ 片。合并近邻与远片，整壳作用于真空的向量范数平方为

$$
O(\delta^{10-\beta}) .
$$

严格的 $\beta<10$ 使范数按壳可和。远离 $C=1$ 的部分连同物理墙只用紧支光滑插入，故式 (13) 经平均后的真空向量范数一致有界。这里可先截掉 $C-1$ 的小壳，再用上述范数极限定义余下插入。在固定 $b,\epsilon$ 时若实际一阶应力期望在体内正则，这与原有的几何通量积分一致。此步骤并未把一个未经平均的未界单侧荷当成有界算符。

由 Cauchy–Schwarz 和固定的 $\Psi_\epsilon$，式 (12) 的窗口平均为 $O_{c,\epsilon}(b^{-1})$。这个结论不要求没有不变向量，也没有对一阶变化使用大 boost 的混合性。

### 内部断点的附加项

若 $\mathscr H_{1,b}$ 和 $\mathscr C_b$ 的内部衔接还含算符，须先把式 (2)、(5) 的同一算符相减。仅通过法向二平面的 boost 系数乘一个面算符的项，在两者之差中严格为零。在 $u=0$，$\zeta=\partial_v$，而 $d\zeta^\flat$ 在法向 $du,dv$ 平面上的投影为零，可用 $g_{uv}=2R^2/(1-uv)^2$ 直接验证。

还可控制差为 $b^{-1}$ 乘拉回的标量面插入的情形。设该标量在体内有上述第二条的界，标度次数改为 $2<\beta_{\rm face}<6$。窗口平均后探针为 $\delta(u)$ 乘光滑系数。作同一群平均，相应圆盘积分变成对 $\delta(C^2-1-|\widetilde X|^2)$ 的积分，故在 $C=1$ 处只剩 $\mathbf1_{C>1}$ 乘光滑系数。每片权由 $O(\delta^2)$ 改成 $O(1)$，同一求和给壳范数平方 $O(\delta^{6-\beta_{\rm face}})$，仍可和。光滑权下沿 $\partial_v$ 的标量导数可先移到窗口上。这些估计不包括任意法向导数的交角荷。

## 校准与零频

将式 (3)、(5)、(8)、(11)、(12) 合并。对[流原函数](primitive.md)取完整的圆墙 $N_\partial^\gamma$，并用静态校准 $J=E_c(1)=W-F W_x$。若不存在额外未配对的端部项，则

$$
\begin{aligned}
\dot E
 &=\mathcal R-\rho(A_0-A_1)/3+\mathfrak e_c,
 \qquad \mathfrak e_c=\lim_{\epsilon\downarrow0}\mathfrak e_{c,\epsilon},\\
E_c(1)+E'_c(1)
 &=\left[1-\left(\frac23(d+d^{-1})
         +\frac{2}{3cS(c+1)}\right)\partial_x
       +\frac13\partial_x^2\right]W
       +\mathcal R+\mathfrak e_c .
\end{aligned}
\tag{15}
$$

这里 $F=(1-\rho)/(3d)$、$A_0=-W_{xx}$、$A_1=-3dW_x$。第二行来自 $\dot E=E_c'(1)+d J_x$，其中 $dF=(1-\rho)/3$。若式 (3) 只有所需方向的变分界，等号相应改为下界。若静态校准有误差 $r_c$，则须另加 $r_c-d\,\partial_x r_c$。在更换原函数之前，所有随 $c$ 变的周长系数都应两处同步更换。

**零频检验。** 考虑固定块迹权 $w_i$ 的纯墙常数模型，$W_i=B_i S^3$，$W=-\log\sum_i w_i e^{-W_i}$，$p_i=w_i e^{-W_i+W}$。视界上的 $T_{vv}$ 为零，但静态未归一模荷有 $K_i=W_i$。在临界切上

$$
N_i(1)=\rho W_i,\qquad
\dot N_i=-\rho S B_i,\qquad
\dot p_i=-3d^2 p_i(W_i-\langle W_i\rangle).
$$

所以

$$
\dot E=-\rho S\langle B_i\rangle
  +3d^2(1-\rho)\operatorname{Var}(W_i).
$$

后一项恰是常数核的贡献 $(1-\rho)\operatorname{Var}(3d W_i)/3$。它来自 $\sum_i\dot p_i(N_i-K_i)$，而非 Lorentz 交换子。若直接舍去式 (2) 的静态共同端部，这个系数会错。这个例子只检验加权迹的代数，不把任意真空混合当成原题的合格端点。

## 适用边界

* 本文用的是带共同远端的实际单侧荷输入。仅有半侧模包含和留存代数的识别，仍未得到式 (2) 在所需矩阵元上的等式。
* 对固定光滑开关，需要共同迹的一阶定律、源历史的协变法向 Ward 等式和同一位移插入的实时间延拓。式 (4) 使开关的所有初始导数消失，只在光滑源上求导。它没有从闭合球面振幅推出任意开放核的绝对归一。
* 式 (8) 和远端的标度界是可以各自检查的充分条件。有限墙上若出现非局域切口连接、不可用局域系数表达的中心项、或超出标度界的应力改进，仍需另行处理。本文未从全称题设排除这些情况。
* 这一步不证明[一阶转递](transport.md)所需的体内混合增量、外领估计或小帽校准。所求原题还须这些独立输入。
