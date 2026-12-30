# 一个固定的未来锥分数矩足以选择全格距极限

ising-03，Lacia。版本 1，2026-12-12 UTC。固定[题面 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)的三维最近邻、单位耦合、精确临界、零场自由态。取单位距离二点为一的所有实际磁切线。使用本端[单切线外函数 (1)](outer.md)、02 [时间轴图等号](../../20261211-ising-c4-02-entropy/axis.md)、[对数预解](../../20261211-ising-c4-02-entropy/charge.md)、[端点回归](../../20261211-ising-c4-02-entropy/balance/return.md)及 07 [球面流与有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，后四稿的 Git blob 依次为 `9d6f5617c`, `5a152aba3`, `25bde457a`, `d61ac55f1`。端点选择沿用 t16w [条带稿](../../20261211-conformal-locality/light/strip.md)和[全律选择后三步](../../20261211-conformal-locality/light/selection.md)的候选输入。以下没有证明分数矩的下界，亦未独立确证全部上游。

## 判据

用磁场自身的网。每条实际切线 $X$ 上，$R_X$ 是整未来锥真空图投影第一块。写 $\psi_r=\phi_X(ir e_0)\Omega_X$，$G_X$ 是磁二点，$G_X(1)=1$。沿用[外函数稿 (1)](outer.md#结论)的 $M_X(\theta,r)$。令

$$
       K_X(r)=\frac1{2\pi}
          \left\langle\psi_r,\log\frac{R_X}{1-R_X}\,\psi_r\right\rangle .
$$

$K_X$ 是谱积分，允许 $+\infty$。若以下任意一条成立，则完整 Comparator C 成立。

* 取任一预先固定的 $0<\theta<\pi/2$，对每枚实际切线有
$$
    \boxed{\qquad
           M_X\left(\theta,\frac1{2\cos\theta}\right)\ge1 .
           \qquad}                                                   \tag{1}
$$
* 对每枚实际切线有 $K_X(1/2)\le0$。

例如 (1) 只需 $\theta=\pi/4$，即在 $\psi_{1/\sqrt2}$ 上读 $((1-R_X)/R_X)^{1/4}$ 的一次期望。使用未除以点波长度平方的读数。二者都不需另取伸缩不变概率或磁权概率。第二条还可以只对 02 的递增截锥模期望要求同一上界，截面送远时即为 $K_X$，因为该稿的图单调性及固定截锥的域估计均逐切线成立。

## 二点上盖

记 $F_X(x)=\log G_X(e^{-x})$。在 $P_\theta$ 卷积中使用[外函数稿](outer.md)的偶概率核。令 $L$ 为乘子 $\xi\tanh(\pi\xi/2)$，其物理变量读法见下文。则单切线上有

$$
 \boxed{\begin{aligned}
     \log M_X(\theta,r)
           &\le (P_\theta*F_X)(-\log(2r\cos\theta)),\\
       \frac{2K_X(r)}{G_X(2r)}
           &\ge (L F_X)(-\log(2r)).
 \end{aligned}}                                                     \tag{2}
$$

首式允许 $\log0=-\infty$。证明时设 $x=-\log(2r\cos\theta)$，在 $N_X(\theta,r)$ 中取 $z=2r E\cos\theta$。于是该积分为下列一族正函数在 $P_\theta(t)dt$ 下的几何平均再积分，

$$
       n_{x+t}(z)=e^{x+t-z} S(e^{x+t}z),\qquad z>0 .
$$

这是因为核的一阶矩为零。单个函数的积分为 $\exp F_X(x+t)$。先将各因子除以自己的积分，再用几何平均不超过算术平均，得

$$
       M_X(\theta,r)\le N_X(\theta,r)
                       \le \exp\big((P_\theta*F_X)(x)\big) .
$$

全部对数关于 $t$ 至多线性增长，积分收敛。令 $D_X=(2\pi)^{-1}\log(R_X/(1-R_X))$ 按扩展谱变量理解。由 (1) 所用的分数矩有限，$D_X$ 在 $\psi_r$ 上的负半轴有指数矩。故负部一阶可积。对正部允许无穷，单调收敛及负端支配给

$$
        \lim_{\theta\downarrow0}
        \frac{G_X(2r)-M_X(\theta,r)}{\theta}=2K_X(r).
$$

这里 $M_X$ 读的是 $e^{-2\theta D_X}$，谱点 $R_X=1$ 上如有非零分量，差商趋正无穷，同样成立。

由严格滑动幂及 $G_X$ 的正能量 Laplace 表示，$F_X$ 至多线性增长，所有正阶导数有统一上盖并随切线在紧段连续。$P_\theta$ 的 Fourier 变换为 $\cosh((\pi/2-\theta)\xi)/\cosh(\pi\xi/2)$，可用条带两边给同一指数波、解调和方程得到。故

$$
 \lim_{\theta\downarrow0}
    \frac{F_X(y)-(P_\theta*F_X)(y)}{\theta}
   = (L F_X)(y)
   = \int_0^\infty
      \frac{\cosh t}{\pi\sinh^2 t}
             (2F_X(y)-F_X(y+t)-F_X(y-t))\,dt .                      \tag{3}
$$

也可由 $P_\theta(t)/\theta$ 的点态极限直接证明，近零用二阶差，远处用线性增长。$x=-\log(2r)-\log\cos\theta$ 的偏移为 $O(\theta^2)$。因此从 $M_X$ 的指数上盖和上述差商即得 (2) 次式。

## 两端聚点

固定 $\theta$ 使用 (1) 时写 $B=I-P_\theta*$，使用第二条判据时写 $B=L$。由 (2)，$B F_X(0)\le0$。再用实际切线集对换元封闭及

$$
             F_{\sigma_s X}(x)=F_X(x-s)-F_X(-s)
$$

即得 $BF_X\le0$ 在整个实轴成立。将 $B$ 的 Fourier 符号除以 $\xi^2$，零点取连续值，记所得为 $\widehat J_B$。两种情形都有 $J_B\in L^1$ 且 $\int J_B>0$。确实 $\widehat J_B$ 及其一阶导数均二次可积，逆变换后用 Cauchy 即可。零点值分别为 $\theta(\pi-\theta)/2$ 和 $\pi/2$。因此

$$
          (J_B*F_X')'=-B F_X\ge0 .
$$

左端的原函数有界，两端各有极限。非负导数可积且一致 Lipschitz，因 $J_B$ 可积且 $F_X'''$ 有界，故在两端趋零。对任何一端的轨道聚点 $Y$，换元及局部连续性给 $B F_Y=0$。在温和分布中，其 Fourier 变换只支在原点，又只有线性增长，故 $F_Y$ 仿射，即 $G_Y(r)=r^{-2d_Y}$。

对**任一**这样的纯幂切线，(1) 由同一换元给全部 $r>0$ 的 $M_Y(\theta,r)\ge(2r\cos\theta)^{-2d_Y}$。由 (2) 上盖，这恰是等号，故[外函数稿 (1)](outer.md)中的实图包含在 $\psi_r$ 上取等。第二条判据下，$K_Y(r)\le0$ 同样对全部 $r$ 成立。此时使用 02 的纯幂时间轴比较图，参考模期望为零，对数预解是非负差，故也得该图在每个 $\psi_r$ 上取等。两种比较图在纯幂时相同，因二者均为正时间轴测试对的闭包。于是按 02 [单一标量及等号以下](../../20261211-ising-c4-02-entropy/axis.md#单一标量及等号)在这一枚切线上作图约化、真空分离及伸缩还原，得到 $Y$ 的整场尺度律。这里只用所有 $r$ 的图等号，毋须先有任何中心平均。

## 排除非定常轨道

由端点聚点均为固定点，按 t16w [全律选择第二、三步](../../20261211-conformal-locality/light/selection.md#第二步非固定轨道的维数严格下降)所用的短段直径结论，每条轨道两端各有唯一极限 $p_-(X),p_+(X)$。对 $x\to+\infty$，$J_B*F_X'$ 趋于 $2d(p_-)\int J_B$，对 $x\to-\infty$ 则趋于 $2d(p_+)\int J_B$。若二者相等，则 $BF_X=0$，上述纯幂选择已经使 $X$ 固定。故任何非固定轨道都有 $d(p_-)>d(p_+)$。按 02 端点回归稿 (4)，若有非固定切线，则可在离开固定点集的一份有限正质量访问片上使两端同分布。对 $d$ 积分即矛盾。

至此每条实际切线均有尺度律。按 07 的有限阶共轭及[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)排除固定点集内的原格慢漂移，得固定探针定标下全正实格距的非零弱极限及全部混合矩，任意正确定重定标的非零子列弱极限只差正常数。没有为原格指定纯幂定标。
