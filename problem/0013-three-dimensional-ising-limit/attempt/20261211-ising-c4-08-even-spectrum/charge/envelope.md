# 非孤立位置原子的权重

本页取伸缩不变概率及增广网，使用 07 的[乘积式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)、[互异读数 (2)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/density.md)、[有限散度秩判据 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rank.md)，以及 02 的[法向增益 (1)](../../20261211-ising-c4-02-entropy/audit/quarter.md)和[带权反向旋转 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md)。均按候选前提。以下不假定角联络 $C$ 为算子或 $Cd=0$。

## 结论

以 $p=p_\omega$ 表示内部位置测度 $\mu$ 的共同交换谱上的概率，$\sigma$ 是有限控制测度。写 $w(p,x)=p(\{x\})$。称本页所用的近邻条件为
$$
     p\{y:0<|y-x|<s\}=O_{p,x}(s^\alpha)\quad(s\downarrow0)
                    \quad\text{对某个 }\alpha>2/3 .                \tag{1}
$$
令 $d\pi_m=\sigma(d\omega)p^{\otimes m}(d\mathbf x)$，$1\le k\le m$。限于各 $x_i$ 互异，$p$ 不支在 $\{x_i:1\le i\le m\}$，且前 $k$ 个点是满足 (1) 的原子的层。则
$$
   \boxed{\quad
     (x_1,\ldots,x_m,w(p,x_1),\ldots,w(p,x_k))_*\pi_m
                    \ll \mathrm{Leb}_{m+k}\quad\text{在上述限制后}.\quad} \tag{2}
$$
因而可同时读取无限支撑概率的任意有限组这类原子的位置与权重。先按条件独立取样得到 (2)，再除去读到指定原子组时的严格正概率即可。允许把 $\sigma$ 换为绝对连续的向量权，故也适用于 $Z=\sqrt{\pi/2}\,d/\lambda$ 在每个正长度紧带上的权。原子附近允许有别的原子聚积，也允许有局部有界密度的背景。孤立原子已经由 07 的互异读数稿处理。

## 内部图

置 $M$ 为物理质量，$J=MS$ 取 07 的自旋方向，$D=(1+M^2)^{1/2}$，$\mathcal H^s$ 为 $D^s$ 给出的 Hilbert 级。对任意固定的 $1/2<\gamma<1$，可在 07 的乘积稿中取普通范数稠密的一族 $u$，使得 $u\in\operatorname{Dom}M^2\cap\operatorname{Dom}J$，并对任意 $g\in C_c^\infty(\mathbb R)$ 有
$$
       M^2 G(g)u,\ JG(g)u\in\mathcal H^{-\gamma},
                         \qquad G(g)=\mu(g).                        \tag{3}
$$

这里说明内部化时为何可取 $\gamma<1$。取 $r=\gamma/2>1/4$，在纵向动量 $b$ 正紧带上工作。对 07 的推进 Gaussian 局域测试 $x$，写 $\psi=H_f x$，$H_f=bG(f(Y+\cdot))$，$f$ 光滑紧支。以 $a$ 为法向能量，$k$ 在本段为横向动量，$2ba=k^2+M^2$，$G_{\rm sh}=bY$。由 02 的法向增益，$(1+a)^{1-r}\psi$ 是向量，也可把 $x$ 换成 $G_{\rm sh}x$。后者只需对原测试作群导数，并将推进 Gaussian 核乘固定实指数，完成平方后就是另一中心的 Gaussian，可把平移后的中心吸收到原局域测试。于是 $(1+a)^{-r}aG_{\rm sh}\psi$ 在本带有界于 Hilbert 范数。$kB\psi$ 由推进齐次性及横移对易式控制，$B$ 是楔推进。再用 02 的带权反向旋转及 07 的[自旋式 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)，
$$
       J=bN+kB-aG_{\rm sh},
       \qquad \mathbf1_I(b)(1+a)^{-r}J\psi\in\mathcal H .
$$
$N$ 是反向零旋转。用 $k\psi=H_f kx-iH_{f'}x$ 得同样的 $k$ 权估计，因 $J$ 与 $k$ 强对易。由
$$
         (1+M^2)^{-2r}\le C_I(1+k^2)(1+a)^{-2r}
$$
得到 $\mathbf1_I(b)D^{-\gamma}J\psi$ 的所需界。$D^{2-\gamma}\psi$ 用法向增益直接得到。随后在 $b,Y$ 分解，按 07 乘积稿「原测试的带权自旋」的闭图定理、可数支撑盒及 Fourier 模取共同满测纤维。只需将该稿的单个图范数换成以上两项与原图范数之和。$x$ 的平移光滑性允许再要求 $u\in\operatorname{Dom}M^2$，上述稠密性由 07 的[共同图稠密性](../../20261211-ising-c4-07-radial-comparison/wave/product.md#内部测试的图稠密性)给出。

## 包络

固定 $2/3<\alpha<2$。取 $\psi_0$ 为 $[0,\infty)$ 上实光滑非增函数，$0\le\psi_0\le1$，$\psi_0(0)=1$，在 $[1,\infty)$ 为零。对 $0<t\le2$ 定义
$$
   f_{t,x}(y)=\psi_0((y-x)^2/t^{2/\alpha}),\quad
   b(t)=p(f_{t,x}),\quad b(0)=p(\{x\}),\qquad
   F(p,x)=\max_{0\le t\le2}\big(b(t)-c t\big).
$$
取 $c\ge1$。函数 $b$ 在零点也连续。若 $p\{0<|y-x|<s\}\le c_0 s^\alpha$ 对全部正 $s$ 成立且 $c_0<c$，则唯一极大点为零，$F=w(p,x)$。对任意固定的 $p,x$，除至多可数个 $c$ 外极大点唯一，因为 $F$ 关于 $c$ 凸，两个不同极大点给出不同支撑斜率。由 Fubini 可固定趋于无穷的一列 $c$，使每个 $c$ 在 $\pi_m$ 几乎所有样本的各前 $k$ 个槽上都有唯一极大点。以下固定其中一个。

对 $0<\delta\ll1$，取 $t_0=\delta^\alpha$，$\tau=\delta^{2\alpha}$，置
$$
   F_\delta=\tau\log\left(\frac1{2-t_0}
                     \int_{t_0}^2 e^{(b(t)-ct)/\tau}\,dt\right).
$$
记 $\theta$ 为同一指数权归一化所得的 $t$ 概率。则
$$
 \begin{aligned}
    0\le F-F_\delta&\le C_c\delta^\alpha,\\
    \int p(|\partial_y f_{t,x}|^2)d\theta(t)&\le C_{c,\alpha}\delta^{\alpha-2}.
 \end{aligned}                                                       \tag{4}
$$
第一式由 $b$ 单调，去掉 $[0,t_0)$ 的最大损失为 $ct_0$。截掉后的极大点对小 $\delta$ 都离二有固定余量，因为 $b\le1$ 且 $b(t_0)-ct_0\ge-ct_0$。从该极大点向右取长度 $\tau$ 的区间积分，至多再损失 $C_c\tau+\tau\log(2/\tau)$。

第二式由
$$
    |\partial_y f_{t,x}|^2\le
         2\alpha\|\psi_0'\|_\infty t^{1-2/\alpha}\partial_t f_{t,x},
    \qquad
    \int b'(t)d\theta(t)\le c+
       \frac{\tau e^{(b(2)-2c)/\tau}}{\int_{t_0}^2e^{(b(t)-ct)/\tau}dt}
       \le c+1 .
$$
第二个不等式对充分小 $\delta$ 用同一极大点区间即可。特别 $|\partial_x F_\delta|\le C\delta^{\alpha/2-1}$，因为 $\partial_x f_{t,x}=-\partial_y f_{t,x}$。

## 两个运动方向

对实 $g\in C_c^\infty$ 写
$$
   a_g(y)=g'(y)-p(g'),\quad
   c_g(y)=y g'(y)-g(y)+p(g),\qquad d_g(y)=-a_g(y).
$$
07 的质量和自旋二重对易子对单次读数 $G(h)$ 给出的导数分别是
$$
    p(a_g h'),\qquad p(c_g h'+d_g h) .
$$
于是取样位置 $x$ 本身在两方向的速度分别为 $a_g(x),c_g(x)$，自旋式还要加取样测度变化 $d_g(x)$。把 $F_\delta(p,x)$ 作为一个附加坐标，连同 $x$ 一起运动，速度是
$$
 \begin{aligned}
  A_\delta(g)&=\int p\big((a_g(y)-a_g(x))\partial_y f_{t,x}(y)\big)d\theta(t),\\
  C_\delta(g)&=\int p\big((c_g(y)-c_g(x))\partial_y f_{t,x}(y)
                                     +d_g(y) f_{t,x}(y)\big)d\theta(t).
 \end{aligned}                                                       \tag{5}
$$
两份都对 $p,x,\delta$ 一致有界，因为 $|y-x||\partial_y f_{t,x}(y)|\le C$，且 $a_g,c_g$ 有统一 Lipschitz 上盖。对固定 $p,x$，两个被平均式连续延到 $t=0$，值分别为 $0,d_g(x)w(p,x)$，用有界收敛即可。极大点唯一时 $\theta$ 弱趋于该点的点质量。确实离开极大点后有固定正差，而分母有 (4) 证明中的下界。故两份速度都有逐点极限。在上述 $c_0<c$ 的层，其值为
$$
             \boxed{\qquad A(g)=0,\qquad
                    C(g)=-(g'(x)-p(g'))w(p,x).\qquad}               \tag{6}
$$

## 质量图与极限

记 $z_\delta=(\mathbf x,F_\delta(p,x_1),\ldots,F_\delta(p,x_k))$，$z$ 为其极限。对 $\varphi\in C_c^\infty(\mathbb R^{m+k})$ 实，置
$$
        H_\delta=\int \varphi(z_\delta)\,dp^{\otimes m},\qquad
        H=\int \varphi(z)\,dp^{\otimes m}.
$$
由 07 互异读数稿的 (3)，$d\pi_{m,u}=\|u(\omega)\|^2d\pi_m$，有
$$
 \begin{aligned}
  \int \nabla\varphi(z_\delta)\cdot V_{g,\delta}\,d\pi_{m,u}
       &=\Re\langle H_\delta u,M^2 G(g)u\rangle
         -\Re\langle M^2 u,G(g)H_\delta u\rangle,\\
  \int\left(\nabla\varphi(z_\delta)\cdot W_{g,\delta}
            +\varphi(z_\delta)\sum_{j=1}^m d_g(x_j)\right)d\pi_{m,u}
       &=2\Re\langle H_\delta u,J G(g)u\rangle
                    -2\Re\langle Ju,G(g)H_\delta u\rangle .
 \end{aligned}                                                       \tag{7}
$$
其中 $V_{g,\delta}$ 先放 $a_g(x_i)$，再放各个 $A_\delta(g)$，$W_{g,\delta}$ 相应采用 $c_g,C_\delta(g)$。固定 $\delta$ 时，对 $t$ 作 Riemann 和，再把 $f_{t,x}(y)$ 在 $x,y$ 上用紧支光滑张量积逼近，所需的 $x$ 在 $\varphi$ 支撑的固定紧盒，$y$ 也只需稍大的紧盒。逼近可以连同一阶导数一致作出，固定 $\delta$ 时指数积分严格正且有统一下界。因此对有限光滑柱函数的链式法则适用，取极限后给 (7)。图收敛可用下述质量型公式对两次逼近之差。

有
$$
   \|H_\delta u\|_{\mathcal H^1}\le C_u \delta^{\alpha/2-1}\|\varphi\|_{C^1},
   \qquad
   \|(H_\delta-H)u\|\le C_u\delta^\alpha\|\varphi\|_{C^1}.            \tag{8}
$$
后一式用 (4)。前一式中，质量型作用于 $H_\delta u$ 的平方等于
$\Re\langle M^2 u,H_\delta^2u\rangle$ 加 $H_\delta$ 的速度方差在 $u$ 上的期望。根据 07 互异读数稿 (4) 后的公式，该方差就是将位置从 $y$ 向任意方向移动时的一阶系数在 $L^2(p)$ 中减去均值的平方范数。具体对 $l\in L^2(p)$，位置变成 $y+\epsilon l(y)$，在零点取导。样本位置直接贡献 $l(x_i)$，额外坐标贡献
$$
       \int p\big((l(y)-l(x_j))\partial_y f_{t,x_j}(y)\big)d\theta(t).
$$
先对有界 $l$ 验证，再用 (4) 和 Cauchy 不等式，把取样积分后的导数以上界
$C\|l\|_{L^2(p)}\delta^{\alpha/2-1}\|\nabla\varphi\|_\infty$ 延拓。此界即给所需方差上盖。它对逼近的适用性也很直接，固定 $\delta$ 的一次导数一致收敛会使上述线性泛函在 $L^2(p)$ 的对偶范数中一致收敛。

选择 $1/2<\gamma<1$ 满足
$$
           \epsilon_0=\alpha(1-\gamma)+\gamma(\alpha/2-1)>0 .
$$
这样的选择恰由 $\alpha>2/3$ 保证。相邻二幂 $\delta$ 的两枚 $H_\delta u$ 之差在 $\mathcal H^\gamma$ 的范数由 (8) 和谱插值受 $C_u\delta^{\epsilon_0}\|\varphi\|_{C^1}$ 控制。逐段求和，
$$
       H_\delta u\longrightarrow H u\text{ 于 }\mathcal H^\gamma,
                \qquad \|Hu\|_{\mathcal H^\gamma}\le C_u\|\varphi\|_{C^1}.   \tag{9}
$$
常数不依赖测试的支撑。于是 (7) 按 (3)、(5) 及有界收敛可在两端去掉 $\delta$，记两列极限向量场为 $V_g,W_g$。

## 秩

写 $\eta=z_*\pi_m$。取可数稠密的 $u$ 及实紧支光滑的 $g$，后者在任一紧盒上可作二阶一致逼近并有共同紧支。对每对 $u,g$，两份向量测度
$$
          z_*(V_g\pi_{m,u}),\qquad z_*(W_g\pi_{m,u})
$$
可按总变差由散度为有限测度的向量测度逼近。事实上在 (7) 的极限式中将 $M^2G(g)u$ 或 $JG(g)u$ 以普通 Hilbert 向量在 $\mathcal H^{-\gamma}$ 中逼近。替换后的各项都是 $\varphi$ 与有限测度的配对。误差由 (9) 至多为任意小常数乘 $\|\varphi\|_{C^1}$。在 $(\varphi,\nabla\varphi)$ 的连续消失函数空间中作 Hahn–Banach 延拓和 Riesz 表示，得到一份总变差同样小的标量测度与向量测度。将误差的向量部分从原向量测度减去即得上述逼近。

这里逼近误差不必关于 $\eta$ 绝对连续。将可数份近似的误差变差以严格正可和权加到 $\eta$，得到支配全部测度的有限测度 $\tilde\eta$。上述行在 $\tilde\eta$ 下的密度都属于 07 秩判据的 $\mathcal A_{\tilde\eta}$。该判据给出 $\eta$ 的奇异部分上这些行几乎处处秩亏，因为 $d\eta/d\tilde\eta>0$ 于 $\eta$ 几乎处处。取可测单位正交向量 $e(z)$，在奇异部分的承载零集之外取零。用 $z$ 的有界标量测试乘 $e(z)$，再用全部 $u$ 的稠密性，得到在几乎每个 $\omega$ 上对 $p^{\otimes m}$ 几乎所有样本，
$$
                  e(z)\cdot V_g=e(z)\cdot W_g=0 .
$$
具体地，先对可数生成代数作上述测试，取样积分后是有界乘子，全部 $u$ 的对角元为零使其本身为零。固定 $\omega$ 后，$z$ 保留全部 $x_i$，因此可将等式拆回单一样本。取可数共同满测集，再以连续性扩展到全部 $g$。

在 (6) 的层上，若 $e$ 的位置槽为 $l_i$，第一式给
$\sum l_i\delta_{x_i}=(\sum l_i)p$，因为两侧差的分布导数为零且为有限测度。由 $p$ 不支在样本上及其互异性，全部 $l_i=0$。若权重槽为 $r_i$，第二式同理给
$\sum_{i\le k}r_i w_i\delta_{x_i}=(\sum_{i\le k}r_i w_i)p$，从而全部 $r_i=0$。这与单位向量矛盾。因此该层不贡献推前奇异部分。令 $c$ 沿上述可数列趋无穷，再让 $\alpha$ 遍历 $(2/3,2)$ 的有理数，得到 (2)。

**限制。** 当聚积质量没有 (1) 的衰减时，(8) 的插值尚不足。此页未推出 $Cd=0$，也没从绝对连续性消去 $q_\kappa$。整体取的是概率下的物理输入，未把尚未核实的自旋域结论转到无穷总质量的直积分。
