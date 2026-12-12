# 反向零旋转的混合对易子

本端 ising-c4-07。以下是有前提的候选证明。使用 [08 增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 的伸缩不变概率，取 [08 的饱和式](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md)、[紧局域抛物线域](../../20261211-ising-c4-08-even-spectrum/ward/domain.md) 及 [02 分离稿](../../20261211-ising-c4-02-entropy/audit/disjoint.md) 的双代表方法。这里只用增广网上的共同假设，不对单条切线另加尺度律。

## 记号及结论

写 $2du\,dv-dy^2$，$W=\{u<0<v\}$，推进 $B$ 把 $v$ 乘 $e^s$。$a,b,-k$ 分别为 $u,v,y$ 平移生成元，$E=1+a+b$。取保持 $v$ 的零旋转 $N$，
$$
 (u,v,y)\longmapsto(u+t y+t^2 v/2,v,y+t v).
$$
实施酉为 $e^{itN}$。光面模荷为 $H_f=b\int f(Y+z)\mu(dz)$，$Y=i\partial_k$，且 $Q=b(Y^2+h)$，$\kappa=\mu(z^2)\le h$。下文生成元的二次型用同一字母表示，内积右线性。

测试 $A_*$ 是紧含于 $W$ 的有界 Hermitian 局域算子，先作小支撑光滑 Poincaré 卷积。允许有限个支撑的并。对任意正宽度取归一实 Gaussian $p(s)$，
$$
               x=\int p(s)e^{isB} A_*\Omega\,ds .
$$
令 $c$ 同样来自对楔，允许独立宽度。以下都可对两端分别作复线性张成。对所有实 $f,g\in C_c^\infty(\mathbb R)$，有
$$
 \boxed{\quad H_f x,\ H_f c\in\operatorname{Dom}|N|^{1/2},\qquad
   \langle c,[H_f,[N,H_g]]x\rangle
           =\langle c,H_{y f'g'-(fg)'}x\rangle .\quad}              \tag{1}
$$
双对易子只按下列四项的和解释，
$$
 B_{c,x}(f,g)=
 \langle H_f c,N H_g x\rangle+\langle N H_g c,H_f x\rangle
 -\langle H_f c,H_g Nx\rangle-\langle H_g Nc,H_f x\rangle .           \tag{2}
$$
前两项按 $N$ 的极分解配对。此式对 $f,g$ 对称，由 $H_f,H_g$ 强对易，且各自受 $b$ 控制。结论先限制在上述测试族上，没把其 Hilbert 稠密性用作无界型的核。

## 两种截断

以下给 [02 的 (12)–(13)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换) 的变宽版本。记 $\delta=2^{-n}$，$\eta=\delta^{3/4}$。取原稿的法向 Gevrey 窗 $\lambda_\delta$，纵向阶跃改用 $\rho_\pm(v/\eta)$，扩楔改成 $W(4\delta,-4\eta)$，对面改成 $W'(-4\delta,4\eta)$。令 $x_\delta=A_\delta\Omega$ 为关于该扩楔推进的同一 Gaussian 卷积，$D_\delta'\Omega=x_\delta$ 为交换子代数中的有界代表，$x_\delta^0$ 是将推进限制到 $|s|\le\frac12\log(1/\delta)$ 的光滑截断。反端同理。支撑余量 $\gtrsim\sqrt\delta$ 足以容纳两种宽度。平移共轭公式给
$$
       \|E^m(x_\delta-x)\|+\|E^m(Nx_\delta-Nx)\|\le C_m\eta.
                                                                    \tag{3}
$$
确实各参数平移量及一阶群导数都只付 $\eta$ 乘推进参数的指数，由 Gaussian 支付。将 $N$ 作用在 $x_\delta$ 时，可逐项移过推进，所得是同类卷积的有限线性组合，原测试换为实群导数乘常数，核乘固定指数 $e^{js}$，系数对 $\delta$ 有界。所有这些卷积仍有同一类的截断尾和有界交换子代表。

定义两个局部流
$$
 F_{f,\delta,L}=\int\lambda_\delta(u)\zeta(v/L) f(y)T_{vv},\qquad
 K^{\rm loc}_{h,\delta,L}=-\int\lambda_\delta(u)\zeta(v/L) h'(y)T_{yv}.
$$
积分测度 $du\,dv\,dy$，$\zeta$ 为 [02](../../20261211-ising-c4-02-entropy/audit/disjoint.md) 的大截断，$h$ 在下标处是任一实光滑有界函数、导数紧支，与内部长度算子 $h$ 分开读。取 $L=d/\delta$，$d>0$ 固定。写
$$
 F_{f,\delta}=\int\lambda_\delta(u) H_f(u)\,du,\qquad
 K_{h,\delta}=-\int\lambda_\delta'(u)H_h(u)\,du,\quad
 H_f(u)=e^{iua}H_f e^{-iua}.
$$
则
$$
 \begin{aligned}
 \|(F_{f,\delta,L}-F_{f,\delta})x_\delta\|
        &\le C_d\delta\|f\|_{L^2(dy)}+O_D(\delta^D),\\
 \|(K^{\rm loc}_{h,\delta,L}-K_{h,\delta})x_\delta\|
        &\le C_d\|h'\|_{L^2(dy)}+O_D(\delta^D).                     \tag{4}
 \end{aligned}
$$
此处及下文 $D$ 可任意大，快速误差只需 $\|h\|_\infty$、相应涂抹窗固定有限个 Schwartz 半范数及 $L$ 按 $\delta^{-1}$ 至多多项式增长。允许 $x_\delta$ 换成 $Nx_\delta$ 或对端。第一式在 $L\ge d/\delta$ 时还可把主项换成
$C L^{-1}(\delta L)^{-1/4}\|f\|_2$。

说明与原稿的差异。对 $K_{h,\delta}$ 先将 $h$ 乘大尺度紧截断，原始通量一侧由 $b$ 上盖支配收敛，守恒后真空波一侧由截断后导数的 $L^2$ 收敛得到。法向及纵向窗固定时，$T_{yv}$ 振幅有 $C b\sqrt{ab}$ 界，故真空波对横窗的 $L^2$ 范数连续。阶跃导数与测试类空，过渡项仍为零。于是 [02 式 (5)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#法向磨光) 适用。其后 Tomita 图恢复中 $B_x$ 的共轭对尺度一坐标 $(u-4\delta)/\delta,(v+4\eta)/\eta$ 仍是两次相反伸缩。故 Gevrey 阶 $\sigma<2$ 的上盖不变，所有低频、尾部损失只改前面的固定逆幂。施以 $\mathbf1_{|B_x|\le c\log^2(1/\delta)}$ 及其补仍得任意次幂误差。有限片交换和交换子代表见同稿 (13a)。最后，纵向尾在 $b>0$ 上以 $b^{-1}(1+Lb)^{-m}$ 上盖。两波分别有振幅 $b,\sqrt{ab}$ 乘 $(1+Lb+\delta a)^{-m}$ 及横窗的 Fourier 变换。对每个固定 $k$ 用 $M\lesssim\sqrt{b/\delta}$ 的有效长度和 $db\,dM/b$ 积分，开方得到 $L^{-1}(\delta L)^{-1/4}$ 和 $(\delta L)^{-3/4}$。这是 (4) 的主项，没取 $L$ 与 $\delta^{-1}$ 不相容的两个极限。

## 反向零旋转

逐个涂抹窗在平移光滑域上有
$$
 i[N,F_{g,\delta,L}]
    =K^{\rm loc}_{h_g,\delta,L}
         -\int\lambda_\delta \zeta(v/L)\,v g'(y)T_{vv}
         +\int\lambda_\delta L^{-1}\zeta'(v/L)\,y g(y)T_{uv},
 \qquad h_g'=y g'-g .                                               \tag{5}
$$
由 $N$ 的坐标作用，原始导数是 $y\partial_u+v\partial_y$ 及两次指标替换 $2T_{yv}$。用 $\partial_u T_{vv}=\partial_y T_{yv}-\partial_v T_{uv}$ 得 (5)。等式可先把 $N$ 的导数放在涂抹窗和两端的光滑向量上，再按群协变性识别强导数。$h_g$ 取有界原函数。

在 $x_\delta$ 上，(5) 后两项的范数分别至多
$$
       C_d(\delta\eta)^{-1/4}\|g'\|_2+O_D(\delta^D),\qquad
       C_d\|yg\|_2+O_D(\delta^D).                                   \tag{6}
$$
对任一项按纵向阶跃分两片，如 [02 的 (13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)，正片与 $D_\delta'$ 交换，负片与截断后的 $A_\delta^0$ 交换。故只估真空波。$v\zeta(v/L)\rho_\pm(v/\eta)$ 的 Fourier 变换至多 $C_m b^{-2}(1+\eta b)^{-m}$，两次分部后导数在尺度 $L,\eta$ 各有统一一次范数。与 $b^2$ 相消，再以 $\sqrt{b/\delta}$ 积质量即得首项。末项的 $\zeta'$ 远离原点，$v$ 窗的变换至多 $C_m(1+Lb)^{-m}$，$T_{uv}$ 给 $C ab$，使用 $L=d/\delta$ 即得。这个计算正是纵向阶跃使用较宽尺度的理由。

## 半阶和局域性

对任一固定 $g$，写 $w_n=F_{g,\delta,L}x_\delta$，$w=H_gx$。有
$$
  \sum_{n\gg1}\left(\delta^{-1}\|w-w_n\|^2+
                         \delta\|N w_n\|^2\right)<\infty .           \tag{7}
$$
事实上令 $d_\delta(v)=\sup_{|u|\le\delta}\|(e^{iua}-1)v\|$，有
$\sum_n\delta^{-1}d_\delta(v)^2\le C\|\sqrt a\,v\|^2$，按谱变量使用 $\min(2,|u|a)$ 求和。对 $F_{g,\delta}x-H_gx$ 的范数用
$$
 C d_\delta(H_gx)+C\delta\|g\|_\infty\|ba x\| .
$$
对 $K_{h_g,\delta} x$ 用同式换成 $h_g$ 后再乘 $C/\delta$。两枚 $H$ 像均在 $\sqrt a$ 域，由 [02 的型估计](../../20261211-ising-c4-02-entropy/metric.md) 或 [分离稿 (2)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#输入的形式)。再用 (3)–(6)，$K_{h_g,\delta}$ 作用在 $x_\delta-x$ 的损失至多 $C\eta/\delta$，$F_{g,\delta,L}Nx_\delta$ 一致有界。两个新误差在乘 $\sqrt\delta$ 后分别受 $C\delta^{1/4}$ 和 $C\delta^{1/16}$ 控制。

对 $|N|$ 的每个二进带 $[\delta^{-1},2\delta^{-1})$，先用 $w-w_n$，再用 $Nw_n$。求和即有 $w\in\operatorname{Dom}|N|^{1/2}$，且 $w_n$ 按该图范数收敛。后一条在 $\{|N|<\delta^{-1}\}$ 用首项，在补集用 $w$ 自身尾与 (7) 的第二项即可。

若 $f,g$ 横向支撑相距正数，令 $d$ 足够小，局部流 $F_{f,\delta,L}$ 与 (5) 右端每个涂抹应力均类空分离。按 [08 从属及公共光滑域](../../20261211-ising-c4-08-even-spectrum/operator.md) 取双对易为零，再分成 (2) 的四项。对两端同时使用 (7)、(3) 及 (4) 对 $Nx_\delta,Nc_\delta$ 的版本，传到极限得
$$
                      B_{c,x}(f,g)=0 .                              \tag{8}
$$
余下从分离性到 (1) 的论证见[仿射稿](affine.md)。
