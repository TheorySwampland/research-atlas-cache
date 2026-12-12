# 零面上的应力迹与法向二阶交换子

本页采用 [08 实时间应力](../operator.md)、[推进荷 (4)–(6)](../ward/charge.md)、[有界通量 (1)](../ward/flux.md)、[抛物线域 (3)–(8)](../ward/domain.md)、[模差识别](../ward/equality.md)及其上游候选输入。坐标为 $2du\,dv-dy^2$，$a,b,-k$ 依次是 $u,v,y$ 的平移生成元，$B$ 为将 $v$ 乘 $e^s$ 的推进生成元，$Q=b(Y^2+\kappa)$，$Y=i\partial_k$，$2ab=k^2+H$，$H=\mathsf M^2$ 为内部质量平方。内积右线性。应力的 Lorentz 迹是 $\Theta=2T_{uv}-T_{yy}$。

## 有序极限

取实 $\chi\in C_c^\infty(\mathbb R)$，在零附近恒一，置
$$
    f_R(y)=y^2\chi(y/R),\qquad g_R(y)=f_R''(y)/2=g_1(y/R).
$$
故 $g_1$ 是紧支光滑窗，在零附近恒一，允许换号。取实 $\zeta\in C_c^\infty$ 在零附近恒一。设 $x=A\Omega,\ c=C_0\Omega$ 来自两侧楔内有界、紧局域、经小的紧支 Poincaré 卷积的算子。$A$ 在 $u<0<v$，$C_0$ 在对楔。先对 Hermitian 情形，后取复张成。取支撑足够靠近 $u=0$ 的实光滑紧支窗 $h$。则
$$
 \boxed{\begin{aligned}
 \mathcal P_h(c,x)&=
   \lim_{R\to\infty}\lim_{S\to\infty}
       \int h(u)g_R(y)\zeta(v/S)
               \langle c,\Theta(u,v,y)x\rangle\,du\,dv\,dy,\\
 \mathcal P_h(c,x)&=2\left(\int h\right)\langle c,a x\rangle
      -\frac12\int h''(u)\langle c,e^{iua}Q e^{-iua}x\rangle\,du .
 \end{aligned}}                                                     \tag{1}
$$
不使用任意两份无界态之间的零动量限制。读出 $u=0$ 时最后才使 $h$ 趋向单位点质量。记此极限为 $\mathcal P$。按下面的图延拓，在正紧 $b$ 带、外部光滑紧波及内部紧长度、质量光滑波之间，
$$
 \boxed{\quad
   8 b\,\mathcal P=[H,[H,\kappa]]+8H .
  \quad}                                                           \tag{2}
$$
左端可把 $b$ 移到第一槽。右边读成伴随配对，见[压力判据 (1)](criterion.md)，不假定 $\kappa$ 保持 $H$ 的算子域。

## 纵向截断

在 $u$ 的上述区间选一固定从零到一的光滑阶跃 $\rho_0(v)$，其过渡在 $v=0$ 的充分小邻域。用 [08 因果稿 (2)](../ward/causal.md#从局域通量到全光线)的局域分割，对任意应力分量将两端的矩阵元写成
$$
    \rho_0(v)\mathcal I(T(u,v,y)\Omega,C_0 A\Omega)
                         +\langle C_0 A\Omega,T(u,v,y)\Omega\rangle,
     \qquad\mathcal I(j,z)=\langle j,z\rangle-\langle z,j\rangle .
$$
这是因为阶跃上片与 $C_0$ 类空，下片与 $A$ 类空。对固定紧横窗及 $h$，最后一项在 $S\to\infty$ 消失。具体地，[通量稿 (4)](../ward/flux.md#三维薄层)给参考测度
$$
    da\,db\,dk/\sqrt{2ab-k^2},\quad |k|<\sqrt{2ab},\quad a,b>0 .
$$
这里及下文的 $a,b,k$ 在真空谱估计中表示动量值。$T_{uv},T_{yy}$ 的偏振权至多 $C ab$。故真空向量的范数平方至多
$C_R\int a^2 b^2 S^2(1+a+Sb)^{-N} da\,db=O_R(S^{-1})$，其中 $k$ 方向的无权积分为 $\pi$。$T_{vv}$ 的 $Cb^2$ 界也够。阶跃项在 $b>0$ 上的纵窗 Fourier 变换受 $C_N b^{-1}(1+b)^{-N}$ 控制，故前述三种分量都有 Hilbert 极限。因 $h$ 未去掉，法向有迅降。

由守恒
$$
       \partial_u^2 T_{vv}=
          \partial_y^2 T_{yy}-\partial_v\partial_y T_{yu}
                                -\partial_v\partial_u T_{uv}.
$$
在阶跃项积分分部时，落在 $\rho_0'$ 的项与两端都类空，故配对差为零。落在 $S^{-1}\zeta'(v/S)$ 的项在真空上趋零，因其 Fourier 上盖为 $C_N(1+Sb)^{-N}$，其余紧窗给 $a$ 的迅降，$T_{yu}$ 的偏振权为 $O(a\sqrt{ab})$。所以用[有界通量 (1)](../ward/flux.md)先得
$$
  2\lim_{S\to\infty}\int h g_R\zeta(v/S)
              \langle c,T_{yy}x\rangle
        =\int h''(u)\langle c,e^{iua}H_{f_R}e^{-iua}x\rangle\,du .  \tag{3}
$$
这里及下文略去左侧体积元。由共同交换谱的二阶矩，$|H_{f_R}|\le C Q$ 且 $H_{f_R}\to Q$ 于 $\operatorname{Dom}Q$ 强成立。两端小法向平移后仍在固定楔内紧局域，所需 $Q$ 图界由 [08 域 (3)](../ward/domain.md#紧局域向量的-q-域) 一致给出。故可在 (3) 令 $R\to\infty$。

## $T_{uv}$ 的归一

用守恒流 $j_\alpha=T_{\alpha u}$。它的紧时间层混合荷为 $a$，这可直接由[推进荷 (5)](../ward/charge.md#把推进固定在任一有界局域算子上)相减得到。具体地将推进原点沿 $u$ 平移小量 $s$，生成元为 $e^{isa}B e^{-isa}=B+s a$，局部流由 $vT_{\alpha v}-uT_{\alpha u}$ 变成 $vT_{\alpha v}-(u-s)T_{\alpha u}$。两端有严格楔余量，允许给两种推进取同一薄层。若初始时间层的中心不同，可用两时间窗之差的紧支原函数及守恒换成同一层，侧壁与 $A$ 类空。相减除以 $s$ 即得归一。

不妨先取 $h\ge0,\ \int h=1$ 并置 $\theta(u)=\int_u^\infty h(t)dt$。一般实 $h$ 用线性。按[推进荷 (6)](../ward/charge.md#把推进固定在任一有界局域算子上)选 $\rho=\rho_*((u+v)/(\epsilon w(u,y)))$，其中 $w$ 在大紧集上为常数，外部光滑、正、一次齐次且与 $1+|u|+|y|$ 可比。取 $\epsilon$ 充分小。记
$$
                 \xi_R(u,y)=\chi_1(u/R)g_R(y),
$$
$\chi_1$ 实光滑紧支，在零附近恒一。对 $R$ 足够大时
$$
          \langle c,a x\rangle
          =\mathcal I\left(\int\theta\,\xi_R
                  (\partial^\alpha\rho)\,T_{\alpha u}\Omega,
                                       C_0 A\Omega\right).
$$
确实 $d\rho$ 与两小区域有因果交的部分一致有界，在此选定常宽，$h$ 的支撑可使 $\theta$ 对两份因果交分别恒一、恒零。余下片使用局域性。允许 $\xi_R$ 换号，因为这些差都在类空片上。

乘纵向截断后用守恒分部，令 $S\to\infty$ 得上式第一槽为
$$
 \begin{split}
       &\int h(u)\xi_R\rho\,T_{vu}\Omega\\
       &\quad-\int \theta\rho\big(
          (\partial_u\xi_R) T_{vu}-(\partial_y\xi_R) T_{yu}
                               \big)\Omega .
 \end{split}                                                       \tag{4}
$$
纵向远端导数项只有 $T_{uu}$，偏振权 $O(a^2)$，由 $C_{R,N}(1+a+Sb)^{-N}$ 的窗上盖，范数平方 $O_R(1/S)$。余下两项的纵向极限由下节核实。首项中 $\chi_1(u/R)=1$。可把 $\rho$ 换成 $\rho_0(v)$，因为固定 $R$ 时两阶跃之差紧支，且在 $u\in\operatorname{supp}h$ 上其支撑与 $A,C_0$ 都类空。具体地，有界 $y$ 用薄层在紧区的余量，充分大的 $|y|$ 用这里 $|v|\le C(1+|y|)$ 而因果交所需的 $|v|$ 至少是横距平方乘固定正数。由下一节第二项弱趋零，遂得
$$
      \lim_{R\to\infty}\lim_{S\to\infty}
               \int h g_R\zeta(v/S)\langle c,T_{uv}x\rangle
                           =\langle c,a x\rangle .                   \tag{5}
$$
这同 (3) 即给 (1)。

## 平移流的远盖

(4) 第二项在缩放 $R$ 倍后是固定空间尺度真空波乘 $R^{-1}$ 再经酉伸缩送回。导数给 $R^{-1}$，体积与应力次数相消。$\rho$ 在 $\partial\xi_R$ 的支撑上缩放后形状固定，唯一变窄的因子为 $\theta(Ru)$，其过渡宽度为 $O(R^{-1})$。缩放后动量仍暂记 $a,b,k$。对固定大 $N$，去掉外面 $R^{-1}$ 之前的波系数之模至多
$$
 C_N\,\frac{a}{1+a}\left(1+\sqrt{a/b}\,(|k|+b)\right)
                       (1+a/R+b+|k|)^{-N}.                         \tag{6}
$$

为证 (6)，对纵向阶跃先取一次 $v$ 微分再除以 $b$。微分后的变换在 $b=0$ 取常数一，对其余两个变量的各固定阶导数在紧片都一致迅降于 $b$。含 $\partial_y\xi_1$ 的系数在 $k=b=0$ 还为零，因对每个 $u$ 有 $\int\partial_y\xi_1(u,y)dy=0$。这给第二项中的 $|k|+b$。该抵消也成立于充分大的有限纵截断，对支在远端的导数项，阶跃已取常值，纵变换与 $u,y$ 无关，故这一项单有 $|k|$ 即够。对 $u$ 分部一次用 $\theta(Ru)$ 的导数一次范数一致，再分部 $j$ 次的费用至多 $C_j R^j$，上述零点对所有 $u$ 导数都保留。配合 $T_{vu},T_{yu}$ 的偏振权 $O(ab),O(a\sqrt{ab})$ 得 (6)。因此固定 $R$ 时可以支配收敛去掉纵截断。(4) 首项同理只用 $T_{vu}$ 及固定 $R$ 的窗。

最后用
$$
    \int_{|k|<\sqrt{2ab}}\frac{k^2(1+|k|)^{-N}}{\sqrt{2ab-k^2}}\,dk
                         \le C_N\min(ab,(ab)^{-1/2}).
$$
小 $ab$ 直接积分，大 $ab$ 分出 $|k|<\sqrt{ab}$ 并在其余区用迅降。于是 (6) 的平方在 $b,k$ 积分后至多为 $C_N(1+a)(1+a/R)^{-N}$，因为 $\int_0^\infty b^{-1}\min(ab,(ab)^{-1/2})db$ 为常数。再积 $a$ 得 $O(R^2)$。送回物理尺度并乘 $R^{-1}$ 后范数一致有界。在每个固定物理 $b>\delta>0$ 的部分，缩放动量须大于 $R\delta$，由 (6) 的 $b$ 迅降得到范数趋零。真空波无 $b=0$ 分量，故所需弱极限为零。此处正是不能直接丢掉 $|k|+b$ 因子的地方。

## 压力的图延拓

令
$$
    \mathcal G=\left\{x:\ \sum_{j=0}^2
          \left(\|a^j x\|+\|\sqrt Q\,a^j x\|\right)<\infty\right\}.
$$
对小参数群在公共型域内的图连续性使用[域 (5)](../ward/domain.md#法向平移的型估计)。对两端局域测试可直接对 (1) 的第二项取两阶导，因 $a^j x$ 同样属于紧局域群光滑测试的复张成。故先令 $h$ 缩到零点，得到
$$
 \begin{aligned}
   2\mathcal P(c,x)
     &=4\langle c,a x\rangle+
            Q(a^2 c,x)-2Q(a c,a x)+Q(c,a^2 x),
 \end{aligned}                                                      \tag{7}
$$
其中 $Q$ 用作平方根型。此式对 $\mathcal G$ 连续。

两楔各自的局域测试都在 $\mathcal G$ 图中稠密。先在 $\sqrt Q$ 的单一图中作稠密逼近，直接用 [08 域 (4) 的证明](../ward/domain.md#紧局域向量的-q-域)所构造的楔内紧局域群光滑逼近，左楔取楔反射。然后用 $\Phi(a)=\int r(t)e^{ita}dt$ 磨光，$r$ 是固定光滑紧支函数，右楔取负支撑，左楔取正支撑。对每个 $j\le2$，$a^j\Phi(a)$ 从 $\sqrt Q$ 图有界到自身。确实先提取 $(1-ia)^{-1}$，它在该图有界，见 [08 域 (8) 后](../ward/domain.md#半阶交换子)，而且将底空间送到 $\operatorname{Dom}\sqrt a$。余下因子用 $r$ 的有限阶导数和上述公共域群界即可。因此得到 $\Phi(a)x$ 的 $\mathcal G$ 图逼近，磨光后的局域输入仍为同楔紧局域测试，必要时取有限和的图极限。

令 $r$ 沿单侧趋向单位质量时，$\Phi(a)$ 在 $\sqrt Q$ 图上一致有界并强趋恒等。说明其中的一致性。若时间宽为 $\delta\le1$，先提取 $(1-i\delta a)^{-1}$，其 $\sqrt Q$ 图界一致且 $\|\sqrt a(1-i\delta a)^{-1}\|\le C\delta^{-1/2}$。余下积分的时间为 $O(\delta)$，一次范数有界。由 [08 域 (5)](../ward/domain.md#法向平移的型估计) 取该式的 $t$ 为 $1/(4|s|)$，得 $\|\sqrt Q\,e^{isa}v\|\le C(\|\sqrt Q\,v\|+|s|\,\|\sqrt a\,v\|)$，足够支付。强收敛先在公共域成立，再用稠密性。应用于 $a^j x$ 即给 $\mathcal G$ 图收敛。这证明 (7) 给唯一连续延拓。

最后在正紧 $b$ 带上按外部 $k$ 紧支光滑波和内部紧长度的质量光滑波计算。用 $[k^2,[k^2,Y^2]]=-8k^2$，
$$
    [a,[a,Q]]=\frac{[H,[H,\kappa]]-8k^2}{4b}.
$$
各交换子按 (7) 的四项读。内部波的质量平方的各整数次幂仍有紧长度支撑，可由[有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)在零时取导，因而这些测试在 $\mathcal G$。代回 (7) 给 (2)。

**测度和范围。** 以上可在伸缩不变概率上使用。也可在 02 的[有限轨道窗](../../20261211-ising-c4-02-entropy/balance/ward.md)的共同候选条件下进行。该稿 (3) 的一致密度上盖适用于 (3)–(6) 的全部真空范数估计。缩放远盖时源区间改用平移后的区间，$b$ 尾仍有同一上界。采用总质量可无穷的不变测度时，先用有限的中心权。具体可取支在非固定切线开集内的紧集上的有界中心权，再沿轨道用一个紧支光滑时间窗平均，利用不变性把平均写成有限中心片上的有限轨道窗积分。所得非负权可取可数份使其正集穷尽，故得到相应直积分上的型公式。这里应用的是[单纤维二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)及逐纤维公共图界。若同时接入按中心积分的局域测试，须先在上述有限带权空间中作 (1) 的有序极限和 (7) 的图延拓，随后以中心投影穷尽。没有在无穷测度上使用范数为一的全局真空，也未证明任意两端态的无序光面应力迹限制。
