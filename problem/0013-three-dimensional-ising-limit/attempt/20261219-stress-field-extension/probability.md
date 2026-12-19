# 应力响应和格点随机变量

沿用[应力涨落](../20261216-stress-observable/fluctuation.md)的符号。定义 $e(v)=(Dv+Dv^{\mathsf T})/2$，$\mathcal D_v f=-\operatorname{div}(vf)+(\Delta_\sigma/3)(\operatorname{div}v)f$。一次 Ward 作用以 $\sigma(\mathcal D_v f)$ 替换一枚 $\sigma(f)$ 并对所有磁槽求和。区分三个测试范围，分别是二次磁多项式、带任意格点权重的固定阶多项式和有界光滑柱函数。

## 为什么对任意非零紧支位移都成立

设 $v$ 非零、光滑、紧支。其无迹应变 $e(v)^\circ$ 必在某处非零。若 $e(v)^\circ=0$ 处处成立，将第一轴旋转到频率 $\xi$ 的方向，方程的 Fourier 变换给出每个 $\xi\ne0$ 处 $\widehat v(\xi)=0$。记 $k(z)=\lvert z\rvert^{-2\Delta_\sigma}$，一对分离磁点的响应为

$$
(v(x)-v(y))\cdot\nabla k(x-y)
+\frac{\Delta_\sigma}{3}
 (\operatorname{div}v(x)+\operatorname{div}v(y))k(x-y).
$$

除以 $k(x-y)$ 后沿方向 $n$ 令 $y\to x$，极限为 $-2\Delta_\sigma n^{\mathsf T}e(v)^\circ(x)n$。因此可取一块小区域和一束方向，使响应同号且绝对值有正下界。这样就核对了本题采用的磁接触约定。全尺度协变和 $2\Delta_\sigma<3$ 排除白接触项，因为非零、齐次且仅支撑于原点的分布的齐次度至多为 $-3$。

合用[小磁对阵列](https://github.com/TheorySwampland/ising-model-cache/blob/32ac470471d9bb07576fec4ae0cb7997cb7271a0/research/critical-3d-ising-stress-scale-path/work/magnetic-metric.md#L23-L60)和[指数范数估计](https://github.com/TheorySwampland/ising-model-cache/blob/32ac470471d9bb07576fec4ae0cb7997cb7271a0/research/critical-3d-ising-stress-scale-path/work/entropy-cost.md#L5-L22)。分辨率 $r$ 下，把这些乘积的平均除以均值再中心化，所得 $P_r$ 的响应绝对值有正下界，却有 $\|P_r\|_{\exp L}=O(1/\log(1/r))$。与 $L\log L$ 对偶即得障碍，适用于实现全部两磁测试的变量，也适用于任意联合概率空间上的代表。先固定 $r$ 取 $a\downarrow0$，再令 $r\downarrow0$。对数下界的参数是探针分辨率，不能直接把它换成格距 $a$。

## 固定局域张量

取任意固定有限程、中心化、翻号偶、中心反演偶的对称无迹张量 $B$，要求它实现[非退化的移动格点二点极限](../20261216-stress-observable/covariance.md#从移动格点到可求和的界)。对光滑紧支测试 $H$，记 $H_0$ 为其对称无迹部分，取 $x_0$ 使 $A=H_0(x_0)\ne0$。沿 $A$ 的一个特征向量 $n$ 有 $I_n A I_n=A$，故 $A:B$ 在该方向的连续二点系数为 $C_T(A:A)>0$。

1. 把 $A:B$ 展开成不同站点自旋的单项式，按非空站点集的平移轨道分组。若各组系数和都为零，由[轨道和估计](../20261212-ising-trace-ward/virial.md#L44-L55)和 [$q_R=o(R^{-1})$](../20261212-ising-trace-ward/infrared.md#L3-L20)，协方差为 $o(R^{-6})$，与正系数矛盾。
2. 选取一个系数和非零的轨道。在 $Z_a(H)$ 中，该单项式平移至 $x_0$ 附近后的系数，由邻近的 $H_0$ 值和固定系数作有限求和得到。由连续性，在一个小盒内所有充分小格距共享同一个绝对值正下界。
3. 在小盒内放入 $\asymp a^{-3}$ 个互离的固定大小格块。每块含上述单项式，距边界大于模板直径。块间距离使任一相互作用或模板都碰不到两块。给定补集后，每块每种自旋图样的概率都有统一正下界。内部单项式的系数不受外部条件影响，故各块贡献有界、条件独立，条件方差有统一正下界。
4. 对这些块应用[小频率估计](../20261216-stress-observable/fluctuation.md#L45-L63)。移动二点极限又给出[协方差绝对可和性](../20261216-stress-observable/covariance.md#L5-L24)，用于方差上界。因此[固定模板的区间概率界和方差阶](../20261216-stress-observable/fluctuation.md#固定格点模板不紧)对这一类模板也成立。常数可依赖 $B,H$。

## 更强的测试类

若 Ward 等式要求覆盖**所有有界且各阶导数有界的光滑柱函数**，则连有限有号测度也无法表示其导数。令 $\Phi_t$ 为 $v$ 的流 $\varphi_t$ 对磁场的作用，含正权 $\lvert\det D\varphi_t\rvert^{\Delta_\sigma/3}$。线性测试上的导数正是本页约定的 $\mathcal D_v$。若零时导数由有限测度 $\rho$ 表示，对 $F\circ\Phi_t$ 应用该公式和流的群性质，得到

$$
\left|\mathbb E[F(\Phi_t\sigma)]-\mathbb E[F(\sigma)]\right|
 \le |t|\,\|\rho\|_{\mathrm{TV}}\|F\|_\infty .
$$

有限维逼近使这类柱函数足以检测总变差。只要某点无迹应变非零，一切充分小的非零时间该点的微分就有不同奇异值。这与[局部互奇异性](https://github.com/TheorySwampland/ising-model-cache/blob/32ac470471d9bb07576fec4ae0cb7997cb7271a0/research/critical-3d-ising-stress-scale-path/work/magnetic-metric.md#L56-L60)矛盾。此加强明确使用了更大的测试类。

## 为什么要保留固定模板

若只检验固定阶磁多项式、一枚应力与磁接触及分离的多应力乘积，以下修改会保留这些极限，却让每个固定紧支测试下的格点应力依概率趋零。这里允许模板及其数值上界随格距变化。

每个锚点旁选一组固定形状的平移副本，含 $m=\lceil\log^2(1/a)\rceil$ 个互不相邻且避开原模板的站，距锚点 $O(m)$。给定其补集后条件律 $\pi$ 是乘积，有常数 $p<1$ 使每个图样的概率至多为 $p^m$。取 $k=\lfloor\sqrt m\rfloor$。次数至多 $k$ 的矩向量属于图样向量的凸包。由有限维凸包定理，它可由支撑于至多 $1+\sum_{j=0}^k\binom mj=\exp(o(m))$ 个图样的概率 $\pi'$ 实现。对有限种边界图样分别选取即可。

将 $B(x)$ 乘以在该块上取值的密度 $\pi'/\pi$。对次数不超过 $k$ 的任意自旋多项式，取条件期望可精确消去权重。宏观互离的应力点对应的块和边界互离，可以逐个消权。把标量权重在翻号与立方群下平均，保留上述等式及对称性。每个锚点权重非零的概率至多为 $C\exp(-cm)$。任意固定紧集上 $O(a^{-3})$ 个锚点的并集概率仍趋零。这个构造的物理支撑半径趋零，但权重没有统一上界，与熵障碍相容。

## 有限方差版本可只用有限个不同中心

补充一条便于形式化的路线，沿用[固定剪切的多窗计算](../20261216-stress-observable/fluctuation.md#任何两磁-ward-实现的固定剪切障碍)。不需要先估计随分辨率加密的阵列，也不需要 Orlicz 空间。

取首节得到的同号开球和方向锥。给定 $m$，先在开球内放 $m$ 个不同中心。每个中心放同形的两窗，质量一，间距 $s$，半径为 $s$ 的一小固定倍数，沿选定方向。取 $s$ 足够小，使所有跨窗向量都位于同号锥且不同中心的窗互离。设 $F_{i,s}$ 是第 $i$ 个磁窗乘积，$b_s=\mathbb E F_{i,s}=b_1s^{-2\Delta_\sigma}$，置

$$
V_{m,s}=\frac{1}{m b_s}\sum_{i=1}^m F_{i,s}-1 .
$$

第一节的核响应给出 $|W_v(V_{m,s})|\ge c_v>0$，其中 $W_v(1)=0$。单个 $F_{i,s}/b_s$ 的二阶矩由磁场伸缩律和同形窗的四阶矩统一控制，常数独立于 $m$。不同中心间的协方差由两种跨中心二点乘积之和控制。固定 $m$ 后，这些二点只在正距离上取值，故

$$
\mathbb E[V_{m,s}^2]\le C/m+C_m s^{4\Delta_\sigma}.
$$

这里 $C_m$ 不需一致有界。先取 $m$ 大，再取 $s$ 小，响应仍有固定非零下界。对任何中心化的 $Y$，若 $\mathbb E[Y F_{i,s}]=W_v(F_{i,s})$，则 $c_v^2\le\mathbb E[Y^2]\mathbb E[V_{m,s}^2]$，矛盾。证明只需一有限测试族即可排除任一给定的二阶矩上界。

原格版对同一有限测试族将磁场换成 $X_a$。按给定 $m,s$ 固定 $b_s$ 和常数项。二、四阶矩收敛使平方期望趋于上式，所要求的混合矩收敛使响应趋于同一个非零数。给定任意待排除上界 $M$，先要求 $\mathbb E V_{m,s}^2<c_v^2/(8(M+1))$，再取足够细的所有正格距，使平方期望小于 $c_v^2/(4(M+1))$ 且响应绝对值大于 $c_v/2$。遂有 $\mathbb E[Y_a^2]>M$。此顺序证明趋于无穷，未宣称一个关于 $a$ 的具体发散速率。

## 两个可独立检查的简化

* **以剪切区为先。** 若只考虑局部等于 $(x_1,-x_2,0)$ 的速度，方向锥直接取第一轴附近，不需要 Fourier 论证。对任意非零紧支速度，可由两点距离变分在某一小球内非零推出同样的同号估计，见首节。两者应在结论中区分。
* **无迹应变的另一种证明。** 若 $e(v)^\circ=0$，则对 $\partial_i v_j+\partial_j v_i=2\delta_{ij}\operatorname{div}v/3$ 先对 $i$ 求导并求和，得 $\Delta v_j=-\partial_j\operatorname{div}v/3$。再取散度得 $\Delta\operatorname{div}v=0$。紧支调和函数为零，代回得每个 $v_j$ 也为零。更短的积分形式为
$$
2\int |e(v)^\circ|^2=\int|Dv|^2+\tfrac13\int|\operatorname{div}v|^2 .
$$

最后一式由紧支分部积分将 $\int\partial_i v_j\partial_j v_i$ 的求和换成 $\int|\operatorname{div}v|^2$。
