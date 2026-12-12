# 四元数异常的传递

**状态。** 本次推导，尚未经独立复核。[奇维例](odd-seed.md)的主证明采用[逐次二阶扩张](quaternion-orbifold.md)，不依赖这篇笔记。

沿用[奇维例](odd-seed.md)的 $K,L,F,Q,s,p,a$。作用的异常指带指定 $\operatorname{Rep}(G)$ 子范畴的模扩张所确定的三阶上同调类。只需检验其是否为零。

## 作用的提升

下文用 $D_{96}=\{z\in\mathbb Z^{96}:\sum_i z_i\text{ 为偶数}\}$。令 $J$ 在每个四元数块右乘 $s/\sqrt3$，故是与 $Q$ 交换的实正交变换。$J(\sqrt3D_{96})\subset D_{96}$，因为每行的系数和为奇数。$J(p+a)$ 各坐标均为半奇整数。故
\[
 L=J^{-1}\big(D_{96}\cup(J(p+a)+D_{96})\big)
\]
是一个 $D_{96}$ 的自旋陪集扩张经正交变换所得的偶幺模格。该陪集与 $D_{96}$ 都被 $Q$ 保持。$L$ 和 $K$ 同时包含
\[
 \sqrt3D_{96}\ \cup\ (p+a+\sqrt3D_{96}),
\]
此子格在两边的指数均为 $3^{48}$，由体积可见。因而 $F=L\cap K$ 在两边都为奇指数。

先在 $JL$ 坐标中提升 $Q^{24}$，它在 24 个四元数块上独立左乘。$(V_{JL})_1$ 的 Lie 代数是 $\mathfrak{so}_{192}$，因为自旋陪集最短平方长为 24，平方长二的根恰为 $D_{96}$ 根。权一零模的作用在每个有限维分次上积分到 $\operatorname{Spin}(192)$，零模的导子性质使所得作用保持 VOA。取实 192 维空间中 96 个坐标二平面的旋转环面作为 Cartan 环面。

每四个二平面写成 $\langle p_\ell,r_\ell\rangle$，$\ell=1,i,j,k$。对 $g\in Q$，写 $g\ell=\epsilon \ell'$，作用为
\[
 p_\ell\longmapsto p_{\ell'},\qquad r_\ell\longmapsto\epsilon r_{\ell'} .
\]
这在 Cartan 上正是所需的带符号置换。两个四维作用都能同态提升到 $\operatorname{Spin}(4)$。$r$ 空间是四元数左乘，取 $(g,1)$。$p$ 空间是 $Q/\{\pm1\}$ 的正则表示，实正交等价于四元数共轭作用，取 $(g,g)$。这里使用 $\operatorname{Spin}(4)=\operatorname{Sp}(1)\times\operatorname{Sp}(1)$，正交换基可取定向保持的。各正交子空间的偶 Clifford 元互相交换，故给出 $Q^{24}$ 在 VOA 上的同态提升，在 Cartan 上已忠实。各块用同一提升，置换 24 块的定向保持正交矩阵的 Spin 原像也就按置换共轭这些提升。取对角 $Q$ 并经 $J$ 拉回即得 $V_L$ 上的作用。

此作用保持 $V_F$，能同态延到 $V_K$。事实上，对每个 $Q$ 元素，先取其格等距在 $V_K$ 上的任一提升。在 $V_F$ 上与所给提升相差一个格特征，后者能延拓为 $K$ 的特征，因为 $\mathbb C^\times$ 可除。修正后所有这样的匹配提升组成扩张
\[
 1\longrightarrow\operatorname{Hom}(K/F,\mathbb C^\times)
 \longrightarrow\widetilde Q\longrightarrow Q\longrightarrow1 .
\]
核为奇数阶阿贝尔群，故扩张分裂。这里默认同一格子代数 $V_F$ 在两边都采用相容的格基。具有相同交换子的格二余圈相差余边界，故总能这样选取。

## 范畴判据

以下取格 VOA $V$ 和有限可解群 $G$，作用保持 Heisenberg 空间。所用各格正定、偶、幺模。由 [Carnahan–Miyamoto](https://arxiv.org/abs/1603.05645) 的可解群不动点正则性和 [Möller 命题 1.3、4.2](https://arxiv.org/pdf/1803.03702#page=3)，$V^G$ 强有理，除真空外所有简单模最低权为正。后一结论所需的格提升条件可逐元验证。写有限阶元为环面元乘标准提升，环面参数在格等距的非不动空间中的分量可用环面共轭消掉。余下的环面元与标准提升交换，二者的积与标准提升均为有限阶，故余下的环面参数可取有理。

由 [Dong–Ng–Ren 定理 5.1、6.1–6.3、7.1](https://arxiv.org/pdf/2108.05225#page=15)，有
\[
 \operatorname{Rep}(V^G)\simeq Z(\mathrm{Vec}_G^\alpha)
\]
对某个 $\alpha\in H^3(G,\mathbb C^\times)$，$V$ 中出现的简单模组成指定的 $\operatorname{Rep}(G)$，在右侧即单位元次数的对象。$V^D$ 对应其中的函数代数 $\mathbb C^{G/D}$，$D\le G$。下述两个事实将用到 [Davydov–Simmons 定理 2.11、推论 2.21 和注 2.22](https://arxiv.org/pdf/1603.04650#page=13)。

* $\operatorname{Rep}(V^D)$ 等价于 $\mathbb C^{G/D}$ 的局部模范畴，即 $Z(\mathrm{Vec}_D^{\alpha|_D})$，其中单位元次数的子范畴恰对应 $V$ 中出现的简单 $V^D$ 模。确实，取 $D\in G/D$ 处的纤维将单位元次数的局部模送到 $\operatorname{Rep}(D)$，并将 $V$ 对应的 $\mathbb C^G$ 送到 $\mathbb C^D$，后者含全部简单表示。局部模与 VOA 模的对应使用 [Huang–Kirillov–Lepowsky 定理 3.4](https://arxiv.org/pdf/1406.3420#page=16) 及其[张量形式](https://arxiv.org/abs/1705.05017)。
* $Z(\mathrm{Vec}_G^\alpha)$ 中的 Lagrangian 代数由子群 $D\le G$ 和 $\alpha|_D$ 的平凡化给出。相应代数的支撑为 $D$ 的各共轭的并，单位元次空间为 $\mathbb C^{G/D}$。特别地，存在与 $\operatorname{Rep}(G)$ 只共有一个真空的 Lagrangian 代数，当且仅当 $\alpha=0$。这里“只共有一个真空”指在分解代数对象时，落在指定子范畴内的直和项恰为一份张量单位。

因此拿同一作用的子群分别在不同的大群中使用第一条时，限制类的消失与否完全由子群对应的不动点范畴及其中来自 $V$ 的子范畴决定。无需比较不同模型中的三余圈代表元。

## 对角子群

在 $V_L$ 上取 $Q^{24}$ 与一个块置换的提升生成的群 $G_0$，块置换由三个不交八轮换组成。该提升的阶整除十六，正规化 $Q^{24}$，故 $G_0$ 为有限可解群。令 $\alpha_0$ 对应 $V_L^{G_0}$。断言
\[
 \alpha_0|_{\Delta Q}=0 .
\]

事实上任意 $\alpha_0\in H^3(G_0,\mathbb C^\times)$ 都满足此断言。它限制到 $Q^{24}$ 后在块置换下不变。按正次数所占的坐标子集分解
\[
 H^3(Q^{24},\mathbb C^\times)
 =\operatorname{Hom}\big(H_3(Q^{24},\mathbb Z),\mathbb C^\times\big).
\]
可用各坐标置为单位元的交换幂等映射及其补映射作此分解。$H_1(Q,\mathbb Z)=(\mathbb Z/2)^2$，$H_2(Q,\mathbb Z)=0$，后一式因为 $Q$ 自由左乘 $S^3$，故 $S^3/Q$ 的二阶同调即群的二阶同调，而这个闭定向三维流形的一阶上同调为零。

Künneth 公式给出三阶同调中恰占两坐标的项为 $\operatorname{Tor}(H_1(Q),H_1(Q))$，恰占三坐标的项为 $H_1(Q)^{\otimes3}$，再多坐标则为零。二、三坐标项的指数均为二。单坐标上同调项被八消去，由有限群转移即得。在对角子群上，同一置换轨道的分量限制相同。单坐标轨道长八，二、三坐标子集轨道长均为偶数，因为非空且大小不足八的子集不可能是八轮换轨道的并。逐轨道相加即得断言。

## 从 $L$ 传到 $K$

令 $N=\operatorname{Hom}(L/F,\mathbb C^\times)$，$N'=\operatorname{Hom}(K/F,\mathbb C^\times)$。这些群以格特征作用。由上面的匹配提升，
\[
 G=N\rtimes Q,\qquad G'=N'\rtimes Q,\qquad
 V_L^G=V_F^Q=V_K^{G'}=:V_0.
\]
设 $\alpha,\alpha'$ 分别是这两个实现给出的三阶类。$G_0$ 中的对角 $Q$ 和 $G$ 中的补群 $Q$ 是 $V_L$ 上的同一个作用。由范畴判据和对角计算，$\alpha|_Q=0$。

在 $\operatorname{Rep}(V_0)=Z(\mathrm{Vec}_G^\alpha)$ 取子群 $Q$ 及其平凡化给出的 Lagrangian 代数 $B_0$。说明它与另一个实现中的 $\operatorname{Rep}(G')$ 只共有一个真空。

1. 两个指定子范畴的交为 $\operatorname{Rep}(Q)$，即 $V_F$ 中出现的简单 $V_0$ 模。事实上 $V_L,V_K$ 作为 $V_F$ 模分别按 $L/F,K/F\subset F^*/F$ 无重分解，两者只交于零陪集，且两个集合均为 $Q$ 稳定。对非全纯格 VOA $V_F$ 使用 [Dong–Ng–Ren 定理 5.1](https://arxiv.org/pdf/2108.05225#page=15)，不同 $Q$ 轨道的简单 $V_F$ 模在 $V_F^Q$ 上无共同简单成分。这里 $V_F^Q=V_0$ 的正则性与正性已由 $V_L^G$ 得到。在 $\operatorname{Rep}(G)$ 一侧，$V_F=V_L^N$ 正对应由 $G/N$ 拉回的正则表示。
2. $\operatorname{Rep}(G')$ 对称，因而其每个对象都与 $\operatorname{Rep}(Q)$ 双编织平凡。用 $G$ 次数看，它们只支撑在 $N$。这是因为对由 $G/N$ 拉回的表示，双编织在 $g$ 次空间上测得 $gN$ 的作用，可取正则表示检验。
3. $B_0$ 支撑在 $Q$ 的各 $G$ 共轭的并上，与 $N$ 只交于单位元。于是 $B_0$ 中属于 $\operatorname{Rep}(G')$ 的成分只可能来自其单位元次，即 $\mathbb C^{G/Q}$，并由第一条属于 $\operatorname{Rep}(Q)$。由于补群 $Q\to G/N$ 为同构，Frobenius 互反说明 $\mathbb C^{G/Q}$ 中从 $G/N$ 拉回的部分恰是一份平凡表示。

所以 $\alpha'=0$。再取子群 $Q\le G'$，由范畴判据，$\operatorname{Rep}(V_K^Q)$ 中存在只含一份未扭真空、其余成分全部来自非单位扭模的 Lagrangian 代数。

## 实现

上述范畴都具有正的范畴维数，在扭双模型中使用相应的标准带结构。特别地，在最后的无扭双 $Z(\mathrm{Vec}_Q)$ 中可直接取 $Q$ 次分解的群代数，$Q$ 用共轭作用，扭转为恒等，范畴维数为八。它是连通可分交换代数，局部模范畴为 $\mathrm{Vec}$。由 [Huang–Kirillov–Lepowsky 定理 3.2、3.4](https://arxiv.org/pdf/1406.3420#page=14)，得到简单全纯扩张 $W$。这里可分性使正则模半单，连通性使其自同态代数为一维，因而简单。正性给出 CFT 型，非零范畴维数和 [McRae 定理 1.2](https://arxiv.org/pdf/2103.07657#page=3) 给出强有理性。由[奇维例的式 (5)](odd-seed.md#临界分次) 与扭模最低权，$\dim W_4$ 奇。$W$ 含 $V_K^Q$，因此保有所构造的 Ising 向量，命题得证。
