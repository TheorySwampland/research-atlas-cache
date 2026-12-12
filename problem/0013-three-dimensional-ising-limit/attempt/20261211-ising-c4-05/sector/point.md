# 未平均的单轴响应只诱导真空态

**ising-05，Lacia，候选证明。** 沿用[固定轴底态判据](ground.md)及其前提。另采用 07 [单轴动量 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)、[点型 (2)–(5)](../../20261211-ising-c4-07-radial-comparison/massless/point.md)、[有限乘积 (1)](../../20261211-ising-c4-07-radial-comparison/massless/word.md)、[磁乘积夹取 (7)](../../20261211-ising-c4-07-radial-comparison/commutator/bridge.md)及[真空完整零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)，依赖各处所列上游。以下在单一固定轴及不含角变量的序列空间工作。

## 命题

取 [07 单轴模型](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)的整个响应子空间 $\mathcal J\subset\mathcal L$。即沿 $\delta_j\downarrow0$ 搬运实际切线 $X$ 到 $Y_j\to Y$，由 $\delta_j^{-1/2}H_{n,f}W_{\delta_j}\psi$ 的等价类闭张成，不取角平均。则
$$
   \boxed{\quad \langle \zeta,\pi(A)\xi\rangle
       =\langle\zeta,\xi\rangle\langle\Omega_Y,A\Omega_Y\rangle,
       \qquad \zeta,\xi\in\mathcal J,\quad A\in\mathfrak A_Y .\quad} \tag{1}
$$
即使沿光线另作一列任意发散的平移，同一结论仍成立。这里没有证明 $\mathcal J=0$。

沿用[底态稿](ground.md)的 $B=Q_n$、$D=D_n^{\rm far}$，记 $a=P\cdot d$、$k=-P\cdot e$。要用的模型数据恰为
$$
      H_{n,g}'=l g(y),\qquad B=l>0,\qquad D=\beta,\qquad
      P=(\beta+l)d+q e+\frac{q^2}{2l}n,\qquad q=-i\partial_y .      \tag{2}
$$
横向一份是完整的 $L^2(dy)$，其余变量及重数任意。该空间约化平移、$B,D$ 和原轴的各光线荷。故证明也适用于任意具备 (2) 的子空间。按 (2)，沿 $n$ 逐项平移的酉，无论距离如何随 $j$ 变，都保持序列能量紧性并与整个平移及原轴的全部剖面荷强交换，所以平移后的子空间依然满足 (2)。

## 零端的谱限制

由[固定轴底态 (2)](ground.md)，$\ker B$ 中每份向量的态均为真空。以 $Z$ 表 $\mathfrak B$ 的真空中心支撑。按 [07 真空重数](../../20261211-ising-c4-07-radial-comparison/massless/singular.md#中心支撑)和[平移分解](../../20261211-ising-c4-07-radial-comparison/massless/exterior.md#对探测器的含义)，
$$
 \ker B\subset Z\mathcal L=\mathcal H_Y\otimes\mathcal K,\quad
 \pi(A)|_Z=A\otimes1,\quad
 P|_Z=P_Y+P_s,\quad D|_Z=D_s .
$$
此处 $P_s,D_s$ 只作用重数空间且强交换。$Z$ 约化平移是因为一份真空副本经平移仍是同一类副本。$P_s$ 有前向谱，在 $\Omega_Y\otimes\mathcal K$ 上限制即可。记 $a_s=P_s\cdot d$、$b_s=P_s\cdot n$、$k_s=-P_s\cdot e$。在真空第一因子限制 $B$ 得 $C=b_s-D_s\ge0$。于是
$$
       B|_Z=b_Y+C,\qquad \ker B=\mathbb C\Omega_Y\otimes\ker C .
$$
这里用了真空外 $P_Y$ 严格类时。所有以下重数谱投影均在 $Z^\perp$ 上取零，它们与 $\mathfrak B$、$P$ 交换。

令 $F_+$、$F_-$ 分别为 $Z$ 上 $\{C=0,k_s\ge0\}$、$\{C=0,k_s<0\}$ 的投影。则对 (2) 的模型向量，
$$
       F_+\mathbf1_{q<0}\mathcal J=0,\qquad
       F_-\mathbf1_{q>0}\mathcal J=0 .                              \tag{3}
$$
实际上 $F_\pm$ 保持 (2) 中只涉及 $P,B,D$ 的谱关系，特别 $k=q$、$a=k^2/(2B)$。在其像上 $b_Y=B=l>0$。故若投影非零，联合谱须有
$$
     0<P_Y^2=2l(a-a_s)-(q-k_s)^2
                        =2q k_s-k_s^2-2l a_s .
$$
这与 (3) 的任一异号限制矛盾，包括 $k_s=0$。未要求 $F_\pm$ 保持 $\mathcal J$ 或与原轴的 $H_{n,g}'$ 对易。

## 点值不能接到零端

记 $\Phi$ 为序列空间中的磁点型。由 [07 点型 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/point.md#点型与超积)，对 $g\in C_c^\infty$ 实、在零附近为一，有
$$
        [B-H_{n,g}',\Phi(0)]=0                                    \tag{4}
$$
按有界 $b$ 带上法向半阶图中的型理解。这里只用原列点型结论、紧带和 $D$ 的交换。$D$ 与 $\Phi$ 的交换由其酉与 $\mathfrak B,P$ 对易及同一稿的局域夹取逼近给出，对 $F_\pm$ 亦然。$B-H_{n,g}'$ 的指数在固定 $b$ 带上保图，求导依据也是同一稿。此处无须角压缩。

取物理紧带的 $\eta\in\ker B$。分开两项后可假设 $F_+\eta=\eta$ 或 $F_-\eta=\eta$。在模型中取任意内部二次向量 $u$，支在 $l$ 的正紧带和 $\beta$ 的有界带内。以下为关于横向位置的温和分布，
$$
         f\longmapsto \langle\eta,\Phi(0)(u\otimes f)\rangle,
                         \qquad f\in\mathcal S(\mathbb R_y).
$$
因为 $b=l+\beta$ 有界，(2) 表明仅需 $f$ 的一阶 Sobolev 范数。由 $0\le H_{n,g}'\le B$ 对 $0\le g\le1$ 成立，$\eta$ 被 $B-H_{n,g}'$ 消去。在 (4) 另一端代入 $l^{-1}u\otimes f$，得该分布在 $(1-g)f$ 上为零，故支于 $y=0$。于是其横向 Fourier 变换是多项式。另一方面，$F_\pm$ 可换槽，(3) 使此多项式在一条开半轴上恒零。故分布为零。这里也可只用一阶 Sobolev 连续性把点支撑分布缩为 $\delta_0$ 的倍数。

有限和及紧带逼近给出所有物理紧带 $\xi\in\mathcal J$ 的结论，平移协变给任意 $X$，
$$
           \langle\eta,\Phi(X)\xi\rangle=0
                    \qquad(\eta\in\ker B).                         \tag{5}
$$

## 从正带到全代数

现在取任意共同有界能带的 $\xi\in\mathcal J,\eta\in\mathcal L$，$B_\xi\ge c+\gamma$、$B_\eta\le c$，$\gamma>0$。$B_\eta$ 在正带时，[07 点型 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/massless/point.md#两端都落在窄窗)只需要 (2)、(4) 和原网对小窗的两份图界。该处取角和拼接用于建立的正端条件，在这里可先硬截 $B_\eta\ge c'>0$。由 $O(h^{1-\beta_{\rm mag}})$ 的型费用趋零，再送 $c'\downarrow0$，补以 (5)，得磁点对所有低带输出均为零。

由 [07 有限乘积 (1)](../../20261211-ising-c4-07-radial-comparison/massless/word.md)同一半轴频隙归纳，结论传到一切磁场多项式。这里 $\mathcal S_1$ 取整个 $\mathcal L$，因为 $B=b-D$ 对全部磁场实施同一共轭，$\mathcal J$ 约化 $B$ 和平移，且已对所有低带输出证明一次结论。再用 [07 夹取 (7)](../../20261211-ising-c4-07-radial-comparison/commutator/bridge.md#局域列表示中的完整代数)传至 $\pi(A)$，两端去物理能量截断并取弱闭包得[底态条件 (1)](ground.md)。该稿 (2) 极化即本页 (1)。

## 结论的边界

(1) 把未平均单轴响应放进 $\mathbb C\Omega_Y\otimes\mathcal K$，排除所有与真空全局不相交的分量。相应的物理动量可以全部由重数携带。与 [07 普通角真空支撑](../../20261211-ising-c4-07-radial-comparison/massless/singular.md#中心支撑)不同，未平均 $H_{n,g}'$ 暂无从属于 $\mathfrak B$ 的证明。原轴 $B$ 仍有可能含 $C\ne0$，即有界横向窗口中的光向荷来自沿光线逃逸的读数。
