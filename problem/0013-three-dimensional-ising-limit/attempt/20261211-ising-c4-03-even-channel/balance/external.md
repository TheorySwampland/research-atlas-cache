# 单条切线的外部频率、模预解与压力对角

本端 ising-03，Lacia。2026-12-12 UTC。固定题定三维临界、最近邻、单位耦合、零场、无限体积自由态的一枚实际磁切线 $X$。按 02 [截锥模酉 (2)](../../20261211-ising-c4-02-entropy/loss/limit.md#截锥模酉)取 $4ab=M^2+k^2$，用该稿与[标准部分](../outgoing.md#标准部分)的候选输入。**每次固定同一张网。** 既可取磁场原网，也可另取内菱形增广网。本页末节的平方通量采用 02 [增广网二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)、[内部质量型 (3)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)和本端[作用量 (2)](../action.md)的额外输入，只用于增广网。未识别两网的内部长度或整锥标准投影。

与[内部频率通量](flux.md)不同，本页的频率属于光向动量 $b$ 的对数。在单切线上不要求几何伸缩，不要求无零质量，也不限制翻号扇区。

## 外部预解序

取 $b>0$，$x=\log b$，$B_0=-i\partial_x$。内部空间为 $\mathscr K$，$H=M^2$，$\kappa=\Lambda^2$，$E$ 为整未来锥标准部分的投影，$D$ 是该部分的内部模生成元，即真实整锥模酉为
$$
       \psi(b,k)\longmapsto e^{t/2}e^{itD}\psi(e^t b,e^t k).
$$
$E,D$ 只作用在内部空间，见[内部量 (1)](../action.md#内部量)的证明。同样的论证在原网只用整锥标准部分的 Borchers 关系及 Lorentz 协变。

在 $\mathscr X=L^2(dx;\mathscr K)$ 记
$$
 \begin{gathered}
   \xi_t=e^{-i\kappa/(4t)} e^{-itH},\qquad
   t_x(s)=\frac{s}{4e^x},\qquad
   (\Xi_s\psi)(x)=\xi_{t_x(s)}\psi(x),\\
   F_c(y)=(1+\exp(-2\pi(y-c)))^{-1},\qquad
   P_s(c)=\Xi_s^*F_c(B_0)\Xi_s,\qquad c\in\mathbb R .
 \end{gathered}
$$
对每个 $c$，有随 $s$ 强单调增加的算子族
$$
 \boxed{\quad
   \mathbf1_{\{\Lambda=0\}}F_c(B_0)
        \ \xleftarrow[s\downarrow0]{}\ P_s(c)\
        \xrightarrow[s\to\infty]{}\
                 1-E+F_c(B_0+D)E .
       \quad}                                                       \tag{1}
$$
两端分别记作 $P_0(c),P_\infty(c)$。$B_0+D$ 在 $E$ 上按强交换和读取。

令 $Y=i\partial_k$，$a=(H+k^2)/(4b)$，$Q=b(Y^2+\kappa)$。由截锥模酉公式，$C_s=V_+\cap\{u<s\}$ 的模生成元是
$$
        W_s^* B_0 W_s,\qquad W_s=e^{-iQ/s}e^{-isa}.
$$
确实 $e^{itB_0}$ 把 $b$ 换成 $e^t b$，故共轭所得中间相位为 $e^{i(1-e^t)Q/s}$。用外部酉
$$
        (\mathscr S\psi)(b,k)=b^{-1/2}\psi(b,k/b).
$$
取 $\mathscr G_s$ 为横向 Fourier 变换 $(\mathscr G_s f)(k)=e^{-i\pi/4}\sqrt{s/(4\pi)}\int e^{-iskp/2}f(p)\,dp$。有
$$
        W_s\mathscr S
          =\mathscr G_s e^{iY^2/(sb)}\,\Xi_s.
$$
事实上 $e^{-ibY^2/s}$ 的核是
$\sqrt{s/(4\pi i b)}e^{is(k-k')^2/(4b)}$。乘 $e^{-isk'^2/(4b)}$，再置 $k'=bp$，得 $e^{isk^2/(4b)}\mathscr G_s$。用 $\mathscr G_s^* k^2\mathscr G_s=4Y^2/s^2$ 即得该式。可先在 Schwartz 波用加阻尼的 Gaussian 积分，随后按等距性延拓。

截锥的第一图块递增到整锥第一块，在非标准部分极限为一。对各图块用
$u\mapsto u/(u+e^{2\pi c}(1-u))$，此为 $[0,1]$ 上连续的算子单调函数，由正预解序即可得到。于是 $F_c(W_s^* B_0 W_s)$ 仍单调并有相应强极限。经 $\mathscr S$ 共轭，在 $Y=y$ 纤维成为
$$
         e^{-iy^2/(sb)} P_s(c)e^{iy^2/(sb)} .
$$
固定任意两个正截口，序关系对几乎处处的 $y$ 成立，由强连续可置 $y=0$，证明 $P_s(c)$ 递增。整锥模酉经 $\mathscr S$ 共轭后在标准部分恰为 $e^{it(B_0+D)}$。又 $e^{iY^2/(sb)}$ 强趋一，故在整个横向直积分取极限并抽去一个单位横波，得 (1) 的无穷端。这里未从直积分强极限直接取单个纤维。

零端只须考察 $F_c(B_0)e^{-ie^x\kappa/s}$，因两侧的质量相位强趋一。在 $\kappa=\ell>0$ 的纤维上对紧支光滑标量波取 Fourier 变换。频率 $p\ge p_0$ 时，相位 $-px-e^x\ell/s$ 的导数模在支撑上有下界 $C_{\ell,p_0}(|p|+1/s)$，只须 $s$ 充分小。分部积分即知此半轴的平方积分趋零。$p<p_0$ 取 $p_0$ 充分负，使 $F_c$ 一致小。用等距性和谱支配收敛后，只有 $\ell=0$ 的分量保留，得到 (1) 的零端。

## 两个截口的正定核

写
$$
     k_t(v,w)
       =t\langle Mv,Mw\rangle
          -\frac1{4t}\langle\Lambda e^{-itH}v,\Lambda e^{-itH}w\rangle .
$$
先取以下任一种内部输入的线性空间 $\mathscr D$。

* 在原网或增广网，取 $v\in\operatorname{Dom}H$ 且 $e^{-itH}v$ 在 $\operatorname{Dom}\kappa$ 图中随 $t>0$ 连续。
* 在增广网，也可直接取 $\mathscr D=\mathscr V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$。

若上截口取无穷，再把输入限到 $E\mathscr K\cap\operatorname{Dom}|D|^{1/2}$，置 $k_\infty(v,w)=\langle v,Dw\rangle$，按型读取。对 $v,w\in\mathscr D$ 定义
$$
 \begin{aligned}
    G_s^{v,w}(x,y)
      &=\langle\xi_{t_x(s)}v,\xi_{t_y(s)}w\rangle,\qquad 0<s<\infty,\\
    G_\infty^{v,w}(x,y)
      &=\langle v,e^{i(y-x)D}w\rangle.
 \end{aligned}
$$
对 $0<s<S\le\infty$，在点对 $(x,v),(y,w)$ 上有连续于 $x,y$ 的正定核
$$
 \boxed{\begin{aligned}
    K_{s,S}^{v,w}(x,y)
       &=\frac{i\big(G_S^{v,w}(x,y)-G_s^{v,w}(x,y)\big)}
                    {4\pi\sinh((x-y)/2)}\qquad(x\ne y),\\
    K_{s,S}^{v,w}(x,x)
       &=\frac{k_{t_x(S)}(v,w)-k_{t_x(s)}(v,w)}{2\pi}.
 \end{aligned}}                                                     \tag{2}
$$
约定 $t_x(\infty)=\infty$。正定指对任意有限组点，矩阵半正定。$P_S(c)-P_s(c)$ 在这些内部输入间的核恰是 $e^{ic(x-y)}K_{s,S}^{v,w}(x,y)$。

核验常数。在 $dx$ 的卷积表示下，
$$
      F_c(B_0)(z)=\tfrac12\delta_0(z)+
            \frac{i}{4\pi}e^{icz}\operatorname{pv}\frac1{\sinh(z/2)} .
$$
例如 $F_0'$ 的正号 Fourier 积分为 $z/(2\sinh(z/2))$，可直接缩放[内部频率稿 (2) 前的积分](flux.md#在伸缩轴上作一次交换)并反转符号。对 $P_\infty(c)$ 在标准部分用乘子 $e^{ixD}$ 共轭 $F_c(B_0)$。各项的 $\delta_0$ 相消，剩余分子在 $x=y$ 消失。取第二变量的一阶导数，
$$
        \left.\partial_y G_s^{v,w}(x,y)\right|_{y=x}
                    = i k_{t_x(s)}(v,w).
$$
对第一类输入可直接强微分。第二类用[作用量稿](../action.md#长度型的时间导数)所证两相位在 $\mathscr V$ 上图连续，乘积在 $\mathscr V^*$ 中可微。各单因子在对偶图的微分由 $H,\kappa$ 的谱定理得到，另一因子在图与对偶图均局部一致有界且强连续。配对时可以把差商放在一个对偶图槽，另一槽只用图连续。无穷端用两槽半阶域作谱配对，绝对一次矩由 Cauchy 控制。这些导数都随变量连续，故商连续到对角并给 (2) 的第二行。卷积核可先取两侧对称截断再放开，主值算子强收敛，因近零的 $1/z$ 截断乘子是一致有界的正弦积分。由 (1) 在 $c=0$ 时的算子序，用各点上的紧支近似单位即得正定性。

特别设
$\delta_v(t)=\langle v,Dv\rangle-k_t(v,v)$。取上截口为无穷，将 $x,y$ 改写成任意 $t=t_x(s),u=t_y(s)>0$，得到
$$
 \boxed{\quad
 \left|\langle v,e^{i\log(t/u)D}w\rangle-\langle\xi_t v,\xi_u w\rangle\right|
       \le\frac{|t-u|}{\sqrt{tu}}\sqrt{\delta_v(t)\delta_w(u)} .
       \quad}                                                       \tag{3}
$$
这是 (2) 的二点主子式。频率 $c$ 在此核中只给相位，改变 $c$ 不会增加另一份正定约束。

## 对照磁压力

采用 02 [有限整锥期望](../../20261211-ising-c4-02-entropy/ray/cone.md)、[磁波半阶域 (6)](../../20261211-ising-c4-02-entropy/ray/speed.md#单磁波的半阶正则性)及[压力对角 (1)–(6)](../../20261211-ising-c4-02-entropy/ray/diagonal.md)的候选条件。该端原网版本假定 $k_X(1/2)<\infty$。若换为增广网，则此节还须在增广网上有相应的有限性及所用对角结论。只在各自的网内读 $\mathfrak p_X$ 及 $H_X$。

取 $f\in C_c^\infty(0,\infty)$ 实，$v=Jf$。按对角稿，$v$ 满足第一类输入条件并在整锥半阶域内。此时
$$
 \begin{aligned}
   2\pi K_{s,\infty}^{v,v}(x,x)
       &=\mathfrak p_X[f^2]-k_{t_x(s)}(v,v),\\
   \mathfrak p_X[f^2]
       &=\langle v,Dv\rangle
        = 8\pi^3 \lim_{R\to\infty}
              R\,H_X[f(m)f(n)\eta(R(m^2-n^2))],
 \end{aligned}                                                       \tag{4}
$$
其中 $\eta$ 是任一积分一的 Schwartz 函数。末式直接用压力对角 (1)，实平方使该端 (6) 的导数反对称项消失。故该端 (2) 的显式分布进入 (2)–(3) 的正定约束。该约束直接控制 $\mathfrak p_X[f^2]-k_t(v,v)$，给 $\mathfrak p_X[f^2]$ 的下界。由此尚未得到 $\mathfrak p_X[f^2]$ 的非正上界，也未对沿对角随 $R$ 振荡的测试给出一致估计。

## 增广网的平方通量

此节只取增广网。令 $\mathscr F_x$ 为核 $(2\pi)^{-1/2}e^{-icx}$ 的 Fourier 变换。取 $\psi\in L^2(dx;\mathscr V)$ 具有紧 $x$ 支撑。对每个实 $c$ 和 $0\le s<S\le\infty$ 有
$$
 \boxed{\quad
    \langle\psi,(P_S(c)-P_s(c))\psi\rangle
       =\int_s^S \left\|
            \mathscr F_x\left[\frac{M\Xi_\sigma\psi}{2e^{x/2}}\right](c)
                              \right\|^2d\sigma .
        \quad}                                                     \tag{5}
$$
具体地，(2) 还给出
$$
 \boxed{\quad
    K_{s,S}^{v,w}(x,y)=\frac1{2\pi}\int_s^S
       \left\langle
          \frac{M\xi_{t_x(\sigma)}v}{2e^{x/2}},
          \frac{M\xi_{t_y(\sigma)}w}{2e^{y/2}}
       \right\rangle d\sigma .
       \quad}                                                       \tag{6}
$$
这里 (6) 的输入取 $\mathscr V$，若 $S=\infty$ 则保留 (2) 的附加域，仍要求 $s>0$。

证明。按抛物线型，置 $d=i[H,\kappa]/4$，从 $\mathscr V$ 至 $\mathscr V^*$ 有
$$
     i\partial_\sigma \xi_{t_x(\sigma)}
         =\left(\frac{H}{4e^x}+\frac d\sigma\right)\xi_{t_x(\sigma)} .
$$
确实共轭 $H$ 用 $e^{-ie^x\kappa/\sigma}H e^{ie^x\kappa/\sigma}$
得到 $H+4e^x d/\sigma+4e^{2x}\kappa/\sigma^2$，最后一项与显相位导数相消。$d$ 在两槽相同，故
$$
     \partial_\sigma G_\sigma^{v,w}(x,y)
       =\frac i4(e^{-x}-e^{-y})
           \langle M\xi_{t_x(\sigma)}v,M\xi_{t_y(\sigma)}w\rangle .
$$
直接用 $e^{-x}-e^{-y}=-2e^{-(x+y)/2}\sinh((x-y)/2)$，得 (6) 的有限正截口版。对角用图连续取极限即可，常数也由
$\partial_\sigma k_{t_x(\sigma)}(v,v)=\|M\xi_{t_x(\sigma)}v\|^2/(4e^x)$
复核。若 $S\to\infty$，两槽积分在 (2) 的域内按[作用量 (2)](../action.md#内部量)及 Cauchy 绝对收敛。其值等于 (2) 的无穷端，可对 $K_{s,S}$ 和 $K_{s,\infty}$ 作差，再以 (3) 应用于上方余段，其对角趋零。

有限正截口时，将 (6) 乘 $e^{ic(x-y)}$，先在有限和张量间积分，就得 (5)。固定紧 $x$ 段与紧正 $\sigma$ 段时，质量图界一致，故可在 $L^2(dx;\mathscr V)$ 逼近。再用 (1) 与单调收敛放开两端。由于紧 $x$ 支撑，(5) 的 Fourier 积分为普通 Bochner 积分。对任一固定 $c$，该平方通量读数从上述输入连续延拓为 $\mathscr X$ 到 $L^2(d\sigma;\mathscr K)$ 的收缩。稠密性可由[质量余弦的有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)作用在紧长度截断上得到。延拓后无须逐个 $\sigma$ 有质量型域。

**版本。** 02 截锥模酉、有限整锥期望、增广网二阶矩、内部质量型的 Git blob 依次为 0182759c439f、3e790156e728、39dc20aac097、117ab71c6d9a。本端作用量和标准部分为 ceebb9b6819c、0d606d6fae7f。2026-12-12 08:08 UTC 所读 02 速度、压力对角及本端内部频率通量稿的 SHA256 前缀依次为 497bd35a9a7f、e2c816c294ae、7c287bdec3be。未独立复核全部上游。
