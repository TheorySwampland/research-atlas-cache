# 只用一次上包络的低温判据

本节区分固定质量极限、去质量时可能的尖点和低温系数。它放宽了[旧有序计数定理](../../20261027-gibbs-confinement/work/ordered-counting-pressure.md)中需要上下压力或谱熵具有同一个残余常数的条件。没有预设固定质量的压力收敛，也没有把题卡中依赖温度的质量阈值改成统一阈值。

## 记号与输入

逆温在射线 $J=(\beta_*,\infty)$ 上，$s=m^2$。记本题的能量、压力为 $u_N(\beta,s),p_N(\beta,s)$，以及
$$
 S_N(x,s)=N^{-2}\log\big(1+\operatorname{Tr}_{\rm singlet}
      \mathbf1_{[0,N^2x]}(H_{N,m})\big).
$$
加一只避免计数为空时取负无穷。对无限秩子集 $R\subset\{2,3,\ldots\}$，$P_R^\pm(\beta), S_R^\pm(x)$ 先取 $R$ 内的秩上、下极限，再取 $s\downarrow0$。由于 min–max，外层对这两类量是单调极限。能量不作这样的单调假设。定义
$$
 \operatorname{osc}_{N}u_N=\limsup_N u_N-\liminf_N u_N.
$$

除各固定正质量的谱论和 $u_N=-\partial_\beta p_N\ge0$ 外，使用以下两个有明确来源的界。

* (W) 有某个 $0<\beta_w<\beta_*$ 使 $P_{\rm all}^+(\beta_w)<\infty$。这是[旧稿全空间物理热迹估计](https://github.com/TheorySwampland/bfss-matrix-model/blob/c45a2abd2b4a6be62133d1b745aed043fb39ada8/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md)的直接推论。这里沿用其原证据等级。
* (G) $\lim_{s\downarrow0}\limsup_N N^{-2}\inf\sigma(H_{N,\sqrt s})=0$。可用[宏观块云试探态](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/macrocloud-vacuum.md)或更早的稀疏分块上界。只用趋零。它给 $P_R^-\ge0$，并保证每个固定 $x>0$ 在足够小的固定质量下最终有物理能级。

(W)、(G) 已经给出原能量上极限的线性低温界。固定 $\beta>\beta_*$ 有
$$
 0\le\limsup_{s\downarrow0}\limsup_N u_N(\beta,s)
 \le \frac{P^+_{\rm all}(\beta_w)}{\beta-\beta_w}.
\tag{1}
$$
这是 $p_N$ 的左割线。以下若只谈有界逆温子区间上的聚点，(G) 可以换成固定高斯试探的统一有限下界。

## 去质量时的导数选择

考虑比原题第一个极限弱的条件
$$
 \lim_{s\downarrow0}\operatorname{osc}_{N}u_N(\beta,s)=0
 \qquad\text{对几乎每个 }\beta\in J .
\tag{D}
$$
题卡第一步若成立，则 (D) 对每一个 $\beta$ 成立，因为在各自的 $s_0(\beta)$ 下内层振幅已经恒等于零。以下并不要求这些阈值在任何邻域有正下界。

**命题一。** 在 (D) 下存在唯一的凸非增函数 $Q:J\to[0,\infty)$，满足 $Q(\infty)=0$，且对每一无限 $R$，
$$
 P_R^\pm(\beta)=a_R^\pm+Q(\beta),\qquad
 a_R^\pm=\lim_{B\to\infty}P_R^\pm(B).
\tag{2}
$$
两个常数可以不同。更强地，每一紧区间 $I\subset J$ 满足
$$
\lim_{s\downarrow0}\limsup_N
 \sup_{\beta,\gamma\in I}
 |p_N(\beta,s)-p_N(\gamma,s)-Q(\beta)+Q(\gamma)|=0 .
\tag{3}
$$
由此
$$
 -Q'_+(\beta)\le \liminf_{s\downarrow0}\liminf_N u_N(\beta,s)
 \le\limsup_{s\downarrow0}\limsup_N u_N(\beta,s)\le -Q'_-(\beta).
\tag{4}
$$
还得到在 $I$ 上的有序 $L^1$ 结论
$$
 \lim_{s\downarrow0}\limsup_N \int_I |u_N(\beta,s)+Q'(\beta)|\,d\beta=0.
\tag{5}
$$
所以在原题第一步成立的前提下，第二步在至多可数的逆温集合外自动成立。尖点处 (4) 的区间不能直接缩成一点。

**证明。** 对固定 $s>0$，固定质量的振子界、非负性和高斯下界保证 $p_N$ 在包含 $I$ 的开邻域上局部一致有界，故凸性给局部等度连续。固定一个 $I$ 内基点 $\gamma_0$，令 $F_N=p_N-p_N(\gamma_0,s)$。在 $I$ 内
$$
\limsup_{N,M\to\infty}\|F_N-F_M\|_\infty
\le \int_I \operatorname{osc}_N u_N(\beta,s)\,d\beta .
\tag{6}
$$
确实先取 $N,M\ge k$ 的上确界，再令 $k\to\infty$，固定 $s$ 可用有限的能量上界支配。对 $s\downarrow0$，由 (1) 的割线证明在取秩上极限后直接得到与 $s$ 无关的局部支配，只需用高斯下界替代零。由 (D) 和支配收敛，右侧趋零。

于是对 $R$ 中任一上或下包络，固定 $s$ 时将 $p_N(\beta,s)-p_N(\gamma_0,s)$ 替换成两个同号秩包络之差，最坏秩上极限误差不超过 (6) 的右侧。理由是差的上下极限夹住任一同号包络之差。再取单调的 $s\downarrow0$ 极限，得所有 $P_R^\pm$ 的差分相同。取全秩上包络减去其无穷远极限为 $Q$，这个上包络由凸性仍凸，(W)、(G) 保证各常数有限且非负。由逐点的同一差分及紧集上等度连续得 (3)（也可用有限网及共同割线界）。在 $\beta$ 两侧先取固定的小割线，再去掉割线宽度得 (4)。凸函数在一维的尖点至多可数，(4) 在其余点给共同极限。固定 $s$ 先对 $N$ 用反向 Fatou，随后对 $s$ 用支配收敛即得 (5)。反过来 (3) 单独配合凸性也给 (4)，从而给 (D)。整个论证没有交换能量导数与未知的压力极限。

## 一个子列的一侧计数足够

令 $A_0=\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}$，
$$
 \nu=9/5,\qquad \alpha=\frac{\nu}{1+\nu}=\frac9{14},
 \qquad B_0=A_0/\nu,\qquad D_0=A_0^{1-\alpha}/\alpha.
$$

**命题二。** 假设 (W)、(G)、(D)。下列命题等价。

1. $Q(\beta)=B_0\beta^{-\nu}+o(\beta^{-\nu})$。
2. $\displaystyle \lim_{\beta\to\infty}\limsup_{s\downarrow0}\limsup_N\big|\beta^{1+\nu}u_N(\beta,s)-A_0\big|=0$。
3. 对每个无限 $R$，同时有 $S_R^\pm(x)=a_R^\pm+D_0x^\alpha+o(x^\alpha)$。
4. 存在一个无限 $R$ 和一个常数 $a$，有 $S_R^+(x)=a+D_0x^\alpha+o(x^\alpha)$。

特别是这里可以只寻找某一无限秩子列的上计数系数。若已经解决题卡第一步与命题一中剩余的尖点选择，则条件 4 与题卡最后一步等价。若尚未解决这两项，条件 4 对它们不作承诺。

**从 1 到 2。** 对任意 $0<h<1$，用 $Q$ 在 $(1-h)\beta,\beta,(1+h)\beta$ 处的割线夹住 (4) 的两端。乘 $\beta^{1+\nu}$ 后取 $\beta\to\infty$，再令 $h\downarrow0$，两端均给 $\nu B_0$。这在尖点也成立。

**从 2 到 1。** 在 $Q$ 的可微点 (4) 的两端相等，故命题 2 给 $-Q'(\beta)=(A_0+o(1))\beta^{-1-\nu}$，其中对任意给定容差，所有足够大的可微点都满足界。用局部绝对连续性和 $Q(\infty)=0$ 积分即得 1。

**从 1 到 3。** 令 $Y=H_{N,m}/N^2$ 表示 Gibbs 谱测量，给定 $\epsilon\in(0,1)$，$x_\beta=A_0\beta^{-1-\nu}$。正指数 Markov 界给
$$
N^{-2}\log\Pr_\beta\{Y\ge(1+\epsilon)x_\beta\}
\le p_N((1-h)\beta,s)-p_N(\beta,s)-h(1+\epsilon) A_0\beta^{-\nu}.
$$
对左尾则以 $(1+h)\beta$ 取代 $(1-h)\beta$，最后一项改作 $+h(1-\epsilon)A_0\beta^{-\nu}$。由 (3) 和 1，先取足够小的固定 $h>0$ 再取足够大且固定的 $\beta$，两右端在 $s$ 充分小且随后 $N$ 充分大时都至多 $-c_\epsilon\beta^{-\nu}$。关键是 (3) 比较同一秩的压力差，可能不相等的残余常数不会进入指数。

对任意 $x>0$，计数上界来自 $\mathscr N(x)\le e^{\beta N^2 x}Z$，加一后在包络上可用 $P_R^\pm\ge0$，得到 $S_R^\pm(x)\le P_R^\pm(\beta)+\beta x$。取 $x=x_\beta$ 得上侧系数 $D_0$。另一方面，上述谱窗的 Gibbs 概率趋一，故
$$
 S_R^\pm((1+\epsilon)x_\beta)
 \ge P_R^\pm(\beta)+(1-\epsilon)\beta x_\beta.
$$
把自变量写成 $x=(1+\epsilon)x_\beta$，令 $\epsilon\downarrow0$ 得匹配下界。直接代入给 $(B_0+A_0)/A_0^\alpha=A_0^{1-\alpha}/\alpha$。结论 3 显然蕴含 4。

**从 4 到 1。** 固定该 $R$。因 $S_R^+$ 非负，$a\ge0$。任意小的 $x>0$ 均有 $S_R^+(x)>0$，由窗口下界 $P_R^+(\beta)\ge S_R^+(x)-\beta x$，此处非零率允许去掉加一。反向把 $Y\in[0,x_0]$ 划为网距 $d$ 的有限区间，在每段以右端计数、左端 Boltzmann 权估计，$Y>x_0$ 用 $\beta_w$ 下的热迹。先取上包络（有限最大值可以交换），再令 $d\downarrow0$，得
$$
P_R^+(\beta)\le\max\left\{\sup_{0<x\le x_0}[S_R^+(x)-\beta x],\
                   P_R^+(\beta_w)-(\beta-\beta_w)x_0\right\}.
$$
网格误差至多 $\beta d$，无需谱熵连续。对固定小 $x_0$，尾项在大 $\beta$ 可删去。用 $a+(D_0\pm\epsilon)x^\alpha$ 夹住局部计数，优化 $x$ 并令 $\epsilon\downarrow0$ 得 $P_R^+(\beta)=a+B_0\beta^{-\nu}+o(\beta^{-\nu})$。由 (2) 识别 $a=a_R^+$ 并得 1。

## 尖点检验与逻辑边界

即使在正的线性质量形变和普通热迹下，第一步加上正确的谱熵渐近也不自动给第二步的每个温度。下面构造对任一低温射线都有例外点的抽象谱。该例没有 BFSS 相互作用，不是原题的反例。

按上文常数取
$$
 e_j=A_0 j^{-1-\nu},\qquad c_j=D_0 e_j^\alpha,\qquad j=1,2,\ldots
$$
在 $y\in(0,1]$ 上取
$$
 f_j(y)=-\sqrt y+(-1)^j\epsilon\sqrt y\sin(\log y),
 \qquad 0<\epsilon<1/10.
$$
两种曲线均严格递减且严格凸。振荡部分去掉常数后，一阶导中 $y^{-1/2}$ 的系数绝对值至多 $\sqrt5/2$，二阶导中 $y^{-3/2}$ 的系数为 $-(5/4)\sin(\log y)$。每条曲线是其切线的上确界。

在秩 $N$，取 $j=1,\ldots,N$，$y_l=l/N^3,\ 1\le l\le N^3$。设一群能级的能量密度与重数为
$$
 e_j-s f_j'(y_l),\qquad
 \left\lfloor\exp\{N^2[c_j+f_j(y_l)-y_l f_j'(y_l)]\}\right\rfloor .
$$
零重数的群略去，另附一个零能级。质量形变全为非负。若要求严格正，可给所有密度共同加 $s$。以下写未加的版本。固定 $z=\beta s\in(0,1)$，未取整的热迹指数为 $c_j-\beta e_j$ 加切线在 $z$ 处的值。固定 $\beta$ 时
$$
 p_0(\beta)=\max_{j\ge1}(c_j-\beta e_j)>0,
$$
最大值在有限个指标取得，因为 $c_j/e_j\to\infty$ 且 $c_j\to0$。故对该 $\beta$ 的所有足够小 $s>0$，只有固定有限个指标可能竞争，最大指数正且有一致正下界，其余群的总数至多 $N^4$。竞争支的最优切线截距为正。

对固定 $z$，切线损失 $f_j(z)-f_j(y)-(z-y)f_j'(y)$ 只在 $y=z$ 为零，局部为 $\tfrac12 f_j''(z)(y-z)^2+O(|y-z|^3)$。缩放 $v=N(y-z)$，网距 $N^{-2}$，按 Riemann 和可知第 $j$ 支的热迹除以 $N^2\exp[N^2(c_j-\beta e_j+f_j(z))]$ 后，对竞争支极限为 $\sqrt{2\pi/f_j''(z)}$。二阶导有正下界，给出高斯控制。能量密度一阶矩多出连续因子 $e_j-s f_j'(z)$，远离 $z$ 的至多多项式增长被指数压低。取整在最优点附近相对误差指数小，其余项由未取整和控制。因而即使有多个等值支，固定 $\beta$ 和充分小的每个 $s$ 的全秩能量也有极限。

但
$$
 \beta_j=(c_j-c_{j+1})/(e_j-e_{j+1})\in(j,j+1)
$$
由 $D_0\alpha e_j^{\alpha-1}=j$ 得出。严格凹性表明 $\beta_j$ 处恰有第 $j,j+1$ 两条零质量直线同时最优。对每个固定 $j$，当 $s\downarrow0$ 使 $\sin(\log(\beta_j s))$ 交替取 $1,-1$，两条支交替占优，而 $s f_j'(\beta_j s)\to0$，所以全秩能量的去质量极限不存在。例外点延伸到任意低温。

此例满足 (W)、(G)，且上下计数律完全匹配。对每个群 $f_j(y)-y f_j'(y)\le0$，能量密度至少 $e_j$。因此零质量上计数率至多 $\sup_{e_j\le x}c_j$。反之对固定 $e_j<x$，可先选任意小的固定 $y>0$ 使截距任意接近 $c_j$，再令 $s$ 充分小，使该点附近的网格能量密度小于 $x$，得下计数率至少 $\sup_{e_j<x}c_j$。因 $e_{j+1}/e_j\to1$，二者都给 $D_0x^\alpha+o(x^\alpha)$。这也检验了命题二中有序上极限的精确系数与题卡逐点量词之间的差别。
