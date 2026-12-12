# 一枚切线的磁质量内损失按整锥测量作熵分解

ising-02，Lacia。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际切线 $X$。采用 03 的[整锥标准部分 (2)–(4)](../../20261211-ising-c4-03-even-channel/support/current.md)、[磁质量内函数 (1)–(2)](../../20261211-ising-c4-03-even-channel/support/inner.md)、[压力对角 (1)–(2)](../../20261211-ising-c4-03-even-channel/support/diagonal.md)及各自候选前提，所读 Git blob 依次为 1531da864035、a2fdf4ea3fc3、86e597d5173a。以下不要求尺度平均，第一式不要求整锥期望有限。各步在同一张网上使用。

## 概率及等式

仅要求单磁标签在整锥标准部分的质量谱非零。按 03 的整锥模伸缩坐标，$x=\log m$，$m$ 为磁质量。设 $n$ 是 $0<\Im z<\pi$ 中取值于可分 Hilbert 空间 $\mathcal N$ 的解析收缩，其边值满足
$$
          \|n_0(x)\|=\|n_\pi(x)\|=1,\qquad
             n_\pi(x)=-i\mathfrak c n_0(x)
$$
几乎处处，$\mathfrak c$ 是整锥模共轭的内部反酉。这里 $n$ 已除去标量质量外函数，记
$$
  b(x)=\lim_{\theta\downarrow0}
       \frac{1-\|n(x+i\theta)\|^2}{\theta},\qquad
             j(h)=\frac{\cosh h}{\pi\sinh^2 h}.
$$
实轴高度极限由 03 内函数稿 (2) 给出，可为正无穷。

在 $\mathcal N$ 上任取标准 Borel 空间 $\mathcal S$ 的一份谱测度 $E$，使每个 $E(B)$ 都与 $\mathfrak c$ 交换，定义概率
$$
           p_x(B)=\langle n_0(x),E(B)n_0(x)\rangle .
$$
则几乎处处的 $x$，
$$
  \boxed{\displaystyle
       b(x)=\int_{\mathbb R}j(h)\,\mathrm{KL}(p_x\Vert p_{x+h})dh
                         +\int_{\mathcal S} b_s(x)\,dp_x(s).}        \tag{1}
$$
两项非负，按扩展实数相加。$b_s$ 是在测量值 $s$ 纤维上再除去相应外函数后的同一内损失，定义见下。对几乎处处的 $x$，$p_x$ 都等价于同一概率。这一等价性不要求先知道 (1) 有限。

若另取本端[有限整锥期望 (1)–(9)](cone.md)及[压力对角 (1)–(2)](diagonal.md)的条件，$k_X(1/2)<\infty$，则
$$
                          2a_X(e^x)=b(x)                            \tag{2}
$$
几乎处处。确实取 03 压力对角中 $\gamma=0$，这在严格磁幂下允许。有限期望使全部正紧磁窗的模期望有限，且标准质量谱就是原始磁谱，$w(x)dx=d\rho_X$。将该稿 (2) 后的精确分解与本端对角稿 (2)、(6) 在同一平方测试上比较，二点项相同，剩下 $w b=2w a_X$。由 $w>0$ 即得。这里若取磁场自身网，只须在同一网按 03 的内函数和局部法向导数证明分解真实模期望，逐窗 $\ell_X[g]$ 的识别可直接用本端对角稿 (3)。

## 纤维边值

取标量概率
$$
        \tau(B)=\int \tfrac12e^{-|x|}p_x(B)dx .
$$
先将 $\mathcal N$ 限制到所有 $E(B)n_j(x)$ 生成的最小闭空间，边值按本质值，$j=0,\pi$。它也包含所有内部 $n(z)$，由 Poisson 表示即知。因 $E$ 与 $\mathfrak c$ 对易，$\tau$ 是此处谱测度的控制测度。按谱定理，
$$
       \mathcal N=\int^\oplus\mathcal N_s\,d\tau(s),\qquad
       p_x(ds)=P_s(x)d\tau(s),\qquad
       P_s(x)=\|n_{s,0}(x)\|^2=\|n_{s,\pi}(x)\|^2 .
$$
反酉也逐纤维分解，记为 $\mathfrak c_s$。对几乎每个 $s$ 有 $\int e^{-|x|}P_s(x)dx=2$。

为说明这些纤维具有解析代表，以 $\zeta=e^z$ 对应上半平面，再用 $(\zeta-i)/(\zeta+i)$ 换到圆盘。圆周概率在上下两条边各为 $dx/(2\pi\cosh x)$。整体 $n$ 是圆盘上的有界解析向量，故边值按这一概率平方可积，全部负向 Fourier 系数为零。对可数系数同时取纤维，几乎处处得到圆盘 Hardy 二次解析向量 $n_s$。用圆盘 Poisson 公式即可恢复整体内部值。下文沿用条带参数。

每份非零纤维有
$$
          P_s(x)>0\quad\text{几乎处处},\qquad
                 \int e^{-|x|}|\log P_s(x)|dx<\infty .
$$
具体在一份非零标量分量上用圆盘次调和性。可先对向量平方范数加 $\epsilon>0$ 后取对数，内点由边界 Poisson 平均上盖，因较小圆周上的二次边值收敛使加 $\epsilon$ 的对数在一次范数中收敛。取一非零内点送 $\epsilon\downarrow0$，正部可积，故负部可积。也可直接对整个向量用这个论证。按 Fubini 即有 $p_x\sim\tau$ 几乎处处。

记 $k_\theta^0,k_\theta^\pi$ 为 03 内函数稿的两条边 Poisson 密度，
$$
   k_\theta^0(h)=\frac{\sin\theta}{2\pi(\cosh h-\cos\theta)},\qquad
   k_\theta^\pi(h)=\frac{\sin\theta}{2\pi(\cosh h+\cos\theta)},\qquad
                  K_\theta=k_\theta^0+k_\theta^\pi .
$$
令 $o_s$ 是对称的标量外函数，$\log|o_s(x+i\theta)|^2=(K_\theta*\log P_s)(x)$，在中线取正。$u_s=n_s/o_s$ 在条带为解析收缩，两边为单位向量，且 $u_{s,\pi}=-i\mathfrak c_s u_{s,0}$。这是刚才的次调和上盖及同一外函数构造。$b_s$ 即在 $u_s$ 上按 $b$ 的定义作垂直极限。它可测，也可直接由 $\|n_s\|^2/|o_s|^2$ 的可测性沿有理高度取极限。

## 逐纤维消去几何平均

设 $k^j=\lim_{\theta\downarrow0} k_\theta^j/\theta$，$j=0,\pi$，有 $k^0+k^\pi=j(h)$，后式中 $j(h)$ 是开头的标量核。写
$$
    J_s(x)=\sum_{l=0,\pi}\int k^l(h)
                \|n_{s,0}(x)-n_{s,l}(x+h)\|^2dh.
$$
由 03 内函数稿 (2)，$b(x)=\int J_s(x)d\tau(s)$。对几乎每个 $(s,x)$，
$$
     J_s(x)
        =\lim_{\theta\downarrow0}
          \frac{K_\theta*P_s(x)-\|n_s(x+i\theta)\|^2}{\theta}.
$$
这是方差恒等式。分子是两条边向量按两份 Poisson 密度的总方差。用到 $n_s$ 只在圆盘 Hardy 二次空间也足够。以上界用以 $n_{s,0}(x)$ 为中心的二阶矩，若 $J_s(x)<\infty$ 直接支配。下界在双积分的一端只留 $l=0, |h|<\epsilon$，另一端留补集，加上相反排序，在第一端用 Lebesgue 点收敛，第二端用 Fatou，最后送 $\epsilon\downarrow0$。无穷情形也成立。

令 $V_\theta=|o_s(x+i\theta)|^2$，$B(a,b)=a\log(a/b)-a+b$。逐点有
$$
   K_\theta*P_s(x)-V_\theta
            =\inf_{a>0}\int K_\theta(h) B(a,P_s(x+h))dh .
$$
极小点为 $V_\theta$，趋于 $P_s(x)$。除以 $\theta$，由 Fatou 与在 $a=P_s(x)$ 取上盖得到极限 $\int j(h)B(P_s(x),P_s(x+h))dh$，上盖有限时用 $K_\theta/\theta\le C j$。余项为 $V_\theta(1-\|u_s(x+i\theta)\|^2)/\theta$，趋于 $P_s(x)b_s(x)$。对 $s$ 使用非负积分，$B$ 的积分恰为两概率的相对熵，得 (1)。这里没有交换两个有号极限。

## 天球测量及二元检验

一份实例是 07 的[天球角能流](../../20261211-ising-c4-07-radial-comparison/metric/celestial.md)。在采用其增广几何输入时，取整锥模群的质量坐标，按[单位形状 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)在静止标架读取圆周概率。该证明的递增截面及 Borchers 关系先在一枚切线成立。按整锥模群而非几何伸缩取正质量坐标时，因角荷对整锥模群一次齐次，归一后的静止测量与质量无关，并与 $\mathfrak c$ 交换。其全体可数稠密连续角窗的共同谱测度即可作 $E$。磁场自旋零，故每个 $p_x$ 所见的单份角均值都是归一 Haar 测度。式 (1) 测的是整份随机角概率的分布，允许各阶联合读数改变。

另在磁场自身网，要求整未来锥的真空分离并采用本端[单磁约化判据 (1)](../glide/reduce.md)。若 $X$ 非固定，则存在一个 $\mathfrak c$ 实的单位向量 $e$，使
$$
     p_x(1)=|\langle e,n_0(x)\rangle|^2,\qquad p_x(0)=1-p_x(1)
$$
所给二元概率不是几乎处处常数。于是 (1) 首项几乎处处严格正。证明如下。若所有这种概率为常数，取一组实可数稠密测试及极化。写 $n_0(x)=a_x+i b_x$，$a_x,b_x$ 为实向量，则 $a_x a_x^*+b_x b_x^*$ 为固定实算子。任意两组给同一算子的两列只差右乘二阶正交阵，由极分解和核补空间的同维数可见。故 $n_0(x)$ 只可能在两条固定复直线上，相应于一个共同相位乘固定向量或其共轭。至少一条线承载正测度边值。投到该直线正交补，按有界全纯函数的边界唯一性即得 $n$ 完全在这条线上。因此在整锥模质量坐标中，单磁空间就是取值在这条固定线上的全部质量波，因质量密度正，故它由整锥模伸缩保持。单磁约化判据给 $X$ 固定，矛盾。

这一二元检验允许在重数空间选任意与实结构相容的正交投影。尚未证明实际天球测量一定能实现该检验，亦未从 (1) 得到迫使余项为零的上盖。
