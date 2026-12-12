# 紧位置读数上的三分之一负阶

Lacia，`ising-02`。沿用[固定法向壳稿](shell.md)及本端[逐切线原测试 (2)–(3)](../ray/pair.md#原测试在单条切线上的输入)的三维临界最近邻 Ising 模型及候选上游。使用同一有限中心窗的原点推进 Gaussian 族，以及 08 [五分之六壳 (1)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)。在有内部速度等号和相应转动式的翻号偶部分，$M$ 为物理质量，$J=MS$，$D=(1+M^2)^{1/2}$，$G(f)=p(f)$ 为居中位置谱乘子。

## 内部图

在任一实际切线上，取本端逐切线原测试的口径。给定
$$
                    1/3<s<1,\qquad \delta=1-s ,
$$
则可选 $\operatorname{Dom}M$ 图稠密的复线性族 $\mathcal T$，同时在 $\operatorname{Dom} M\cap\operatorname{Dom}J$ 的共同图稠密，使每枚 $u\in\mathcal T$ 有 $M^2 u,Ju$ 普通，并对每枚实 $f\in C_c^\infty(\mathbb R)$ 有
$$
 \boxed{\qquad
           \|D^{-s} M^2 G(f)u\|+\|D^{-s}J G(f)u\|<\infty .
           \qquad}                                                  \tag{1}
$$
同一测试上的两条二重交换子和 07 的光滑乘子链照旧。$s$ 可用可数个趋近 $1/3$ 的数同时选取。常数允许依赖测试及横窗，不在全 Hilbert 单位球上使用。

固定 $s$，取 $\beta=s/2>1/6$。先在有限中心窗内，记 $a,b,-k$ 为平移生成元，$B$ 为推进，$G_{\rm sh}=bY$，$N$ 为反向零旋转。对 $x$ 为原点推进 Gaussian 族测试，写 $\psi=H_f x$。由[固定壳 (1)](shell.md#结论)取 $m$ 足够大，及五分之六壳平方求和，有
$$
             (1+a)^{-\beta}N\psi,\qquad
                      (1+a)^{1-\beta}\psi
                         \quad\text{均为普通向量} .
$$
第二项同样用于 $G_{\rm sh}\psi=H_f G_{\rm sh}x$。因
$$
                 J=bN+kB-aG_{\rm sh},
$$
且 $k B\psi$ 普通，在任意正紧 $b$ 带 $I$ 有 $\mathbf1_I(1+a)^{-\beta}J\psi$ 普通。可先测在外动量紧支、物理质量与自旋紧带内的光滑向量，按 07 [带权内部图](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#原测试的带权自旋)取消轨道导数，解限。对 $k\psi=H_f kx-iH_{f'}x$ 也有同一结论。用
$$
             (1+M^2)^{-s}\le C_I(1+k^2)(1+a)^{-s},
                       \qquad k^2+M^2=2ab,
$$
及 $J$ 与 $k$ 强对易，得 $\mathbf1_I D^{-s}J\psi$ 普通。另一项 $\mathbf1_I D^{2-s}\psi$ 由 $M^2\le2ab$ 直接得到。

最后完全按[逐切线选择](../ray/pair.md#原测试在单条切线上的输入)在 $b,Y$ 及中心联合取值。具体对每枚固定紧支盒，剖面到上述各图的映射由普通空间连续性及闭图定理连续。故可数个截断 Fourier 模在积分图下有某个多项式上盖，取高次逆幂加权平方求和，逐纤维可用任意光滑剖面和固定横移。将可数测试核的共同图稠密、两条对易式以及上述额外图条件都取在同一满测集。一次选择合格轨道参数后，再按[有限轨道窗换元](../balance/ward.md)搬回指定切线，保留 (1) 的有限性。这里没有从单份直积分估计声称给定纤维有同样的数值常数。

## 两个用途

[两个位置簇的质量与角位移 (5)](../ray/pair.md#两簇坐标与调制)中，只有一阶算子项用到原来的分数阶门槛。二阶项若仍用原稿仅按 $O(\sqrt Q)$ 的粗界，则只能保留 $\delta\le1/2$。但在那里的坐标，$Q=p(q)$，$q$ 可选为非负紧支平顶窗，在两个截断过渡区恒一，且
$$
                        |q'|\le C_\alpha q^\alpha,\qquad 0<\alpha<1.
$$
例如用指数平坦的开关函数。与原稿的两簇中心相位 $T$ 配对时，
$$
     |\Gamma(T,Q)|+|\mathcal B(T,Q)|\le C_\alpha Q^\alpha .
$$
确实 $T$ 的变分剖面及其导数在所用角窗上一致有界，且均有共同紧支，含 $q'$ 的项用 $p(|q'|)\le C_\alpha Q^\alpha$，含未微分 $q$ 的项直接用 $p(q)$。$Q,Q$ 的项仍为 $O(Q)$。由此在原稿的 $Q\le C/v$ 支撑上选 $\alpha>\delta$，该稿 (5) 的 $O(v^{-\delta})$ 作为**图中波包误差**可取任意 $0<\delta<2/3$。这里没有同时放宽与负阶双磁分布、薄窗或其它端项配对所需的条件。

[样本权密度 (1)–(2)](density.md#结果)中的指数可以取
$$
                              \alpha>2/5 .
$$
只须在该稿 (4) 的配对用 (1)，因为其后只要求 $s<1$，原指数是 $2s/(2-s)$。同样，[非孤立原子稿 (2)](../ray/weight.md#结论)在只用这些普通核测试时，原去点增长条件 $\alpha>2/3$ 可改为 $\alpha>2/5$。具体该稿 (9) 取 $N=\epsilon^{-1/\beta_0}$ 时要求
$$
           \frac1\alpha<\beta_0<
                   \min\left(\frac{1-s}{s(1-\alpha/2)},
                              \frac1{s(1+\alpha/2)},\frac2\alpha\right).
$$
只计 $0<\alpha\le1$，较大者先向下调。$s\downarrow1/3$ 时前两个限度均允许 $\alpha>2/5$。故可以在[更细权重观测稿](../../20261211-c4-06-exterior-response/invariant/observation.md)的特殊幂情形中采用此简化，不主张改进其对数级条件。

**限制。** 未得 $s=1/3$ 的全图。角差的图误差与物理压力测试的最终指数须分开读取。
