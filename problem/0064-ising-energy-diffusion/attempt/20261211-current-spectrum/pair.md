# 两段能量对 Gibbs 曲率的谱下界

2026-12-12 UTC，atlas-64。纸面推导。二阶 Gibbs 系数非零而一阶为零的局域源，在下述任一代价上界下都有 $m_G(\eta)\gtrsim\eta^{-1/2}$。不假定零动量流的 Green–Kubo 极限。代价上界尚未证明，也尚未从原题的热核极限推出。

* [有限区间比较](#陈述)只需在长度 $O(\eta^{-1/2})$ 内把流原像变分代价控制到 $O(\eta^{-1/2})$，允许在两个方向上延伸。嵌套的两个区间用来消去未知的端点修正。此法还给出[扩散动量窗口内的估计](#扩散动量窗口内的局域源)和高阶结论。
* [半线比较](#不截断跨度的半线比较)允许任意远尾。通过在两个方向上接合半线能量，(10) 将额外代价定位到同一字内多个可用切口。[带权变分界](#弱化切割代价) (19) 只按长间隙数的平方根或更细的间距权重付出代价。
* [式 (21)](#仅利用无权半线代价) 给出只依赖普通半线代价的无条件界，幂次较弱。

## 陈述

沿用[曲率稿](curvature.md)的未归一化密度与流，

$$
q_x=Z_x Z_{x+1}+gX_x+h Z_x,\quad b_x=-2gZ_xY_{x+1},\quad
\delta q_x=b_{x-1}-b_x,\quad \delta=i[H,\cdot].
$$

下标 $\tau$ 表示普通乘积迹二范数，下标 $0$ 表示零动量涨落范数。$T$ 为右移。$L_0=-i\delta_0$ 为零动量自伴生成元。取无迹局域源 $G$ 满足

$$
\Gamma_1(G)=0,\qquad \Gamma_2(G)\ne0,\qquad
\Gamma_j(G)=[u^j]\frac{\tau_\Lambda(G^\dagger e^{uH_\Lambda})}{\tau_\Lambda(e^{uH_\Lambda})}.
$$

系数在足够大的开盒中稳定，见[固定权重稿](weight.md#gibbs-系数)。例如 $G=XX$ 有 $\Gamma_2=g^2$。若先压去能量，需对压缩后的局域源检验上述条件。记

$$
\begin{aligned}
m_G(\eta)&=\left\langle G,\frac{\eta}{\eta^2+L_0^2}G\right\rangle_0,\\
a_n(\eta)&=\min_{\operatorname{supp}F\subset[-n,n]}
\left(\|F\|_\tau^2+\eta^{-2}\|\delta F-b_0\|_\tau^2\right) .
\end{aligned}
$$

这里 $n\ge2$ 为整数，$\delta F$ 包含区间外的输出。可取 $F$ 自伴无迹，且不增加代价。与[有限区间稿](interval.md)相比，这里既允许左右两侧的支撑，又把流的归一化还原了，故 $a_n(\eta)\le\chi m_n(\eta)$。

**无条件比较。** 存在 $c_G>0$，对所有 $n\ge2$ 和 $\eta>0$ 有

$$
\boxed{\displaystyle
m_G(\eta)\ \ge\ \frac{c_G}{\eta\,[n+a_n(\eta)]}.}
\tag{1}
$$

因此若能取 $n=O(\eta^{-1/2})$ 使 $a_n(\eta)=O(\eta^{-1/2})$，则

$$
\boxed{\displaystyle m_G(\eta)\ \gtrsim_G\ \eta^{-1/2}.}
\tag{2}
$$

这只需区间内的一个上界，不要求[有限区间判据](interval.md#定义与结果)中两个变分量的差趋于相应的最小值。反向看，若某一这样的 $G$ 沿子列满足 $\sqrt\eta\,m_G(\eta)\to0$，则对每个固定 $C>0$，沿同一子列 $\sqrt\eta\,a_{\lfloor C/\sqrt\eta\rfloor}(\eta)\to\infty$。

## 修正区间能量

固定任一自伴无迹候选 $F$，令 $R=\delta F-b_0$。取整数 $M\ge M_0(G)$，同时满足

$$
M\ge n+\|F\|_\tau^2+\eta^{-2}\|R\|_\tau^2 .
\tag{3}
$$

对区间 $I=[a,b]$ 令

$$
A_I=M^{-1/2}
\left(\sum_{x=a}^{b}q_x+T^bF-T^{a-1}F\right).
$$

于是

$$
\delta A_I=M^{-1/2}(T^b R-T^{a-1}R).
\tag{4}
$$

取 $I_1=[-2M,2M-1]$，$I_2=[-10M,10M-1]$，写 $A=A_{I_1}$、$B=A_{I_2}$。它们支撑长度均为 $O(M)$。由 $q_x$ 在普通迹中正交及 (3)，

$$
\|A\|_\tau+\|B\|_\tau\le C,\qquad
\|\delta A\|_\tau+\|\delta B\|_\tau\le 4\eta .
\tag{5}
$$

$A$ 支撑在 $[-4M,4M]$，$\delta B$ 的两项支撑在 $[-8M,8M]$ 外。$B$ 在这段内部恰是 $M^{-1/2}$ 倍原相互作用，不含 $F$。这些缓冲区宽度均可随 $M$ 线性增长。

直接使用 $AB$ 会遇到重叠处两个二范数不能控制乘积二范数的问题。固定一个足够小的实数 $t>0$，令

$$
E=e^{itB},\qquad
c=\frac{\tau(AE)}{\tau(E)},\qquad
U=(A-c)E .
\tag{6}
$$

由 $|\tau(E)-1|\le t\|B\|_\tau$ 可使 $|\tau(E)|\ge1/2$，因此 $|c|\le C$。$U$ 无迹，且 $\|U\|_\tau\le C$。下面证明

$$
\|\delta U\|_\tau\le C\eta,\qquad
\liminf_{M\to\infty}|\langle G,U\rangle_0|>0,
\tag{7}
$$

其中极限下界对 (3) 中的候选一致。长度 $O(M)$ 的无迹算子 $Y$ 有 $\|Y\|_0^2\le CM\|Y\|_\tau^2$，因为只有 $O(M)$ 个平移有重叠。由此及[谱对偶](curvature.md#记号与对偶)得到

$$
m_G(\eta)
\ \ge\
\frac{|\langle G,U\rangle_0|^2}{\eta\|U\|_0^2+\eta^{-1}\|\delta U\|_0^2}
\ \ge\ \frac{c'_G}{\eta M}.
$$

取 $F$ 为极小元，$M=\lceil M_0+n+a_n(\eta)\rceil$ 得 (1)。

## 通过缓冲区的导数估计

对选定的若干个不同内键，在 $B$ 中把每个 $M^{-1/2}Z_jZ_{j+1}$ 乘独立参数 $\theta_j\in[0,1]$，记所得算子为 $B(\boldsymbol\theta)$。其余项保持不变。对 $r$ 个不同参数各微分一次，$e^{isB(\boldsymbol\theta)}$ 的混合导数算子范数不超过 $(|s|/\sqrt M)^r$。这是迭代 Duhamel 公式，$r!$ 种次序与单纯形体积中的 $1/r!$ 抵消，中间的指数都酉。对涉及 $d$ 个此类指数的乘积，若各时间绝对值至多 $t$，同样得到 $(dt/\sqrt M)^r$ 乘其它因子的相应范数。

令 $Y$ 为 (4) 中组成 $\delta B$ 的某个端点项，含 $M^{-1/2}$。对 $0\le s\le t$ 考虑

$$
\|(A-c)e^{isB}Y\|_\tau^2
=\tau\big(Y^\dagger e^{-isB}(A-c)^\dagger(A-c)e^{isB}Y\big).
$$

在 $A$ 与该 $Y$ 之间选 $r=M$ 个内键。对变化的 $B(\boldsymbol\theta)$，这里的 $c$ 和 $Y$ 都保持原值。任一选定键断开时，上式按两侧迹分解，值恰为 $\|A-c\|_\tau^2\|Y\|_\tau^2$。两边之差在每个坐标零面上消失，故可对全部 $r$ 个变量各用一次微积分基本定理。差的绝对值不超过

$$
(2t/\sqrt M)^M\,\|A-c\|_\infty^2\,\|Y\|_\tau^2 .
$$

这里 $\|A-c\|_\infty^2\le 2^{8M+1}\|A-c\|_\tau^2$，由有限维归一化迹即可，前面的因子使这个损失可忽略。因此 $\|(A-c)e^{isB}Y\|_\tau\le C\|Y\|_\tau$。对 $\delta E$ 使用 Duhamel 公式，再加上 $(\delta A)E$，便由 (5) 得到 (7) 的第一式。整个论证没有给待求的 $F$ 加上与 $M$ 无关的算子范数假设。

## 连通配对的局域化

记

$$
\mathcal C_E(X,Y)
=\frac{\tau(XYE)}{\tau(E)}
 -\frac{\tau(XE)\tau(YE)}{\tau(E)^2}.
$$

这只是复参数下的代数式，不需要正性。按 (6) 有

$$
\frac{\langle G,U\rangle_0}{\tau(E)}
=\sum_x \mathcal C_E((T^x G)^\dagger,A) .
\tag{8}
$$

以下两条估计说明，可以在 (8) 中先将外区修正从计算里移去，再在内区平移各项。

* 如果 $r$ 个内键位于 $X,Y$ 的支撑间，切开其中任一键都会把两者分到两侧。分子 $\tau(XYE)\tau(E)-\tau(XE)\tau(YE)$ 因子分解后为零。故
    $$
    |\mathcal C_E(X,Y)|\le 8(2t/\sqrt M)^r\|X\|_\infty\|Y\|_\tau .
    $$
    其中未求导的最终分母至少为 $1/4$。分子在参数变化期间无需除法。
* 若 $E'=e^{itB'}$，$|\tau(E')|\ge1/2$，$B,B'$ 只在同一侧远区不同，选 $r$ 个共同内键使其中任一断开后 $X,Y$ 所在侧的两个生成元一致。把 $\mathcal C_E-\mathcal C_{E'}$ 同乘 $\tau(E)^2\tau(E')^2$，任一键断开后所得多项式为零。由相同的混合导数估计，
    $$
    |\mathcal C_E(X,Y)-\mathcal C_{E'}(X,Y)|
    \le C(4t/\sqrt M)^r\|X\|_\infty\|Y\|_\tau .
    $$
    若两侧都要改变，先改一侧，再改另一侧。各中间算子取长度 $O(M)$ 区间上的缩放哈密顿量，或把一侧边界修正截去，二范数均一致有界。起初可统一选小 $t$ 使这些指数的迹模长均不低于 $1/2$。

首先考虑 $A$ 中 $M^{-1/2}T^j F$ 的两项，$j=2M-1,-2M-1$。对 $|x-j|>2M$，若 $T^x G$ 与 $E$ 支撑相离则配对为零，其余位置有 $O_G(M)$ 个，可用第一条估计和 $r\ge M/2$ 个缓冲键忽略。对 $|x-j|\le2M$ 使用第二条估计和 $r\ge M$ 个缓冲键，可把 $B$ 换成 $T^j H_{[-5M,5M]}/\sqrt M$，其中 $H$ 为开盒。这样得到的两个和经平移完全相等，而在 (8) 中符号相反。因此所有内区端点修正对 (8) 的净贡献为 $o(1)$。

现在取 $Y=q_y$，$y\in I_1$。对每个 $y$，前述估计给出

$$
\sum_x\mathcal C_E((T^xG)^\dagger,q_y)
 = 2it\,\Gamma_2(G)/\sqrt M+O_G(1/M).
\tag{9}
$$

具体而言，固定 $d$ 使 $G$ 支撑于 $[-d,d]$。当 $|x-y|>d+6$ 时，$T^xG$ 与 $q_y$ 之间至少可用四个内键，故即使按 $O_G(M)$ 个位置求和，误差也至多 $O_G(M^{-1})$。其余有限个 $x$ 可先以四个缓冲键把 $B$ 换成 $y$ 附近一个固定大小开盒上的 $H/\sqrt M$，再在该盒对 $u=it/\sqrt M$ 取一阶 Taylor 展开。常数项求和为 $\Gamma_1(G)=0$。一次项来自 $\sum_x\tau((T^xG)^\dagger q_y H)$。平移 $G$ 回零点，对 $x$ 求和等于把 $q_y$ 换成所有位置的 $q$ 之和，另一因子也是同一总能量。此处只须有限个与 $G$ 相连的位置，开盒可先取得足够大。故系数为 $2\Gamma_2(G)$。这证明 (9)。

由 $|I_1|=4M$，(8) 为 $8it\Gamma_2(G)+o(1)$。结合 $|\tau(E)|\ge1/2$ 得到 (7) 的第二式，完成证明。

### 更高阶局域源

同一嵌套区间证明有一个固定阶推广。若 $p\ge2$ 固定，$\Gamma_1(G)=\cdots=\Gamma_{p-1}(G)=0$ 且 $\Gamma_p(G)\ne0$，则

$$
m_G(\eta)\ \gtrsim_{G,p}\ \frac1{\eta\,[n+a_n(\eta)]^{p-1}} .
\tag{9a}
$$

为此在 (9) 中把可用的缓冲键数从四个增加到 $p+4$ 个，扩大固定的局部盒子。远处有 $O_G(M)$ 个位置，总和误差为 $O_{G,p}(M^{-p/2})$。对其余有限个位置，把有限盒的连通配对展开到 $u^{p-1}$。此时恰有
$$
\sum_x\mathcal C_E((T^x G)^\dagger,q_y)
=p\Gamma_p(G)(it/\sqrt M)^{p-1}+O_{G,p}(M^{-p/2}).
$$
解释每一阶的一致性时，先在固定的 $y$ 附近盒子中取所需系数。到 $p-1$ 阶，凡与标记 $G,q_y$ 不相连的独立分支都由分母和连通减项消去。两标记间若无相连路径，该阶也为零。这可以给相互作用各自加变量，再令未出现的变量为零来验证。因此逐个 $x$ 可先取系数稳定值再平移，求和转成固定 $G$ 对全部 $q_y$ 的连通配对。有限开盒中把第二个标记加成 $H_\Lambda$，该配对即为对 $u$ 的普通导数，因为 $H_\Lambda$ 与自己的指数对易。盒子边缘与 $q_y$ 求和的差异不影响所取阶数。由此得到上式的系数 $p\Gamma_p(G)$。

(8) 中内区两端修正仍相消至任意固定幂次。于是右侧为 $4p\Gamma_p(G)(it)^{p-1}M^{1-p/2}+O_{G,p}(M^{(1-p)/2})$。使用 (7) 中的导数估计，按原步骤代入谱对偶即得 (9a)。在 (2) 的局域代价假设下，三阶源有正的常数下界，四阶源有 $\eta^{1/2}$ 级下界，两者都不在 $L_0$ 的 Hilbert 空间像内。

## 扩散动量窗口内的局域源

恢复开头的二阶假设。设 $s(k)=\|e_0\|_k^2$，$Q_k$ 压去题定对称能量 $e=e_0$，$K_k=Q_kL_k Q_k|_{e^\perp}$，并按[曲率稿](curvature.md#非零动量的投影浴)定义
$$
m_G^\perp(k,\eta)
=\left\langle Q_k G,\frac{\eta}{\eta^2+K_k^2}Q_k G\right\rangle_k .
$$

在 (2) 的**同一个局域代价假设**下，存在 $c,C>0$，使得

$$
\begin{aligned}
m_G^\perp(k,\eta)&\ge c\,\eta^{-1/2}
&&(|k|\le c\,\eta^{3/4}),\\
\int_{|k|\le C\sqrt\eta\log(1/\eta)}
m_G^\perp(k,\eta)\,\frac{dk}{2\pi}&\ge c .
\end{aligned}
\tag{9b}
$$

在真正的扩散动量 $k=x\sqrt\eta$ 上也有如下趋于满测度的下界。对每个有界区间 $I$ 和 $\varepsilon>0$，
$$
\boxed{\displaystyle
\lim_{\eta\downarrow0}
\big|\{x\in I:m_G^\perp(x\sqrt\eta,\eta)<\eta^{-1/2+\varepsilon}\}\big|=0 .}
\tag{9c}
$$
外层竖线表示 Lebesgue 测度。它允许例外位置随尺度移动，不保证每个固定 $x$ 的下界。这里讨论的是 $G=XX$ 等具有非零二阶系数的局域源。电流本身不满足这个条件。

取上面的 $M\asymp\eta^{-1/2}$ 和 $A,U$。考虑恰好消去能量分量的向量
$$
V_k=\frac{\langle e,A\rangle_k\,U-\langle e,U\rangle_k\,A}{\sqrt M},\qquad
H(k)=\langle G,V_k\rangle_k .
$$
所有系数乘在第二变量，故 $Q_k V_k=V_k$。由支撑和 (5)、(7)，对所有 $k$ 有
$$
\|V_k\|_k\le C\sqrt M,\qquad
\|K_k V_k\|_k\le C\eta\sqrt M,\qquad
m_G^\perp(k,\eta)\ge\frac{|H(k)|^2}{C\eta M}.
\tag{9d}
$$
在 $V_k=0$ 时不等式也成立。由于 $[A]=4\sqrt M[q_0]$ 在零动量精确成立，$\langle e,A\rangle_0=4\chi\sqrt M$，$\langle G,A\rangle_0=0$，所以 $|H(0)|\ge c>0$。且 $H$ 是次数至多 $d=O(M)$ 的三角多项式，$\|H\|_\infty\le C\sqrt M$。三角多项式的 Bernstein 导数不等式给出 $\|H'\|_\infty\le C M^{3/2}$。这就证明 (9b) 的第一行。

为证第二行，令 $p=\lceil C_1\log M\rceil$，$N=\lfloor M/p\rfloor$，$D_l(k)=\sum_{|j|\le l} e^{ijk}$。用再生核
$$
J(k)=D_{d+pN}(k)\left(\frac{D_N(k)}{2N+1}\right)^p.
$$
其 Fourier 系数在 $[-d,d]$ 上为 $1$，因后一个因子次数至多 $pN$，在零点取值 $1$。故 $\int H J\,dk/(2\pi)=H(0)$，而 $\|J\|_2\le C\sqrt M$。当 $C_2p/M\le|k|\le\pi$ 且 $C_2$ 充分大，$|D_N(k)|/(2N+1)\le1/2$。取 $C_1$ 足够大，则这一区域的贡献至多为 $CM^{3/2}2^{-p}=o(1)$。Cauchy–Schwarz 给其余窗口上 $\int |H|^2\,dk/(2\pi)\ge c/M$，代入 (9d) 即得。

为证 (9c)，在固定区间 $I$ 及零点上把 $H(x\sqrt\eta)$ 的每个指数项作 $l=\lceil C_3\log M/\log\log M\rceil$ 阶 Taylor 截断，记多项式为 $B_l$。各缩放频率至多 $d\sqrt\eta=O(1)$，且 $H$ 的 Fourier 系数绝对和由 Parseval 至多为 $CM$。故一致误差不超过 $CM C_I^{l+1}/(l+1)!\le M^{-3}$，取 $C_3$ 足够大即可。特别地 $B_l(0)=H(0)$。

若有测度至少 $\sigma>0$ 的集合 $E\subset I$ 满足 (9c) 内的严格不等式，(9d) 给出 $|H(x\sqrt\eta)|\le C\eta^{\varepsilon/2}$ 于 $E$。可在 $E$ 内取 $l+1$ 个两两间距至少 $\sigma/(4l)$ 的点，每选一点排除长度至多 $\sigma/(2l)$。按递增次序编号 $0,\ldots,l$，在零点作 Lagrange 插值。第 $j$ 项分母的绝对值至少为 $(\sigma/(4l))^l j!(l-j)!$，分子不超过 $(1+\sup_{x\in I}|x|)^l$。相加得到
$$
|B_l(0)|\le C_{I,\sigma}^l(C\eta^{\varepsilon/2}+M^{-3})=o(1).
$$
这与零点下界矛盾，故例外集合的测度趋零。

由于 (9d) 的第二个范数上界对未压缩的 $L_k V_k$ 也成立，(9b)、(9c) 同样适用于未压缩的 $G$ 在 $L_k$ 下的响应。对未压缩响应在全部动量积分，就是 $G$ 在普通迹空间中的局域 Abel 响应。故 (9b) 也给这个响应一个严格正下界。

在固定倍数而无对数放大的窗口内，任意固定 $c_0>0$ 还有
$$
\int_{|k|\le c_0\sqrt\eta}m_G^\perp(k,\eta)\,\frac{dk}{2\pi}
\ \gtrsim_{c_0,G}\ \frac{\log\log(1/\eta)}{\log(1/\eta)} .
$$
事实上，在 $[-c_0,c_0]$ 上用归一 Legendre 多项式展开 $B_l$。每个正交归一基元在零点的值一致有界，因为标准 Legendre 多项式奇阶在零点为零，偶阶的零点值绝对值为 $4^{-j}\binom{2j}{j}=O((1+j)^{-1/2})$，归一化只增加 $O_{c_0}(\sqrt{1+j})$ 倍。由 Cauchy–Schwarz，$\int_{-c_0}^{c_0}|B_l(x)|^2dx\gtrsim_{c_0}|B_l(0)|^2/(l+1)$。再用一致逼近和 (9d) 即得。

对 (9a) 的固定阶 $p$，改用 $|H(0)|\gtrsim M^{1-p/2}$，并把 Taylor 误差降至 $M^{-p-3}$。同一插值证明给出 (9c) 中把 $\eta^{-1/2+\varepsilon}$ 替换成 $\eta^{(p-3)/2+\varepsilon}$ 的结论。

## 不截断跨度的半线比较

这里是另一种条件，允许解在演化的线性传播尺度甚至更远处有尾。令 $F$ 为[半线稿](half-line.md#定义)的极小元乘 $\sqrt\chi$，即在支撑于 $[1,\infty)$ 的普通迹 Hilbert 空间中极小化
$$
\|F\|_\tau^2+\eta^{-2}\|R\|_\tau^2,\qquad R=\delta F-b_0 .
$$
记最小值为 $m$，所以 $m$ 是该稿中 $m$ 的 $\chi$ 倍。$R$ 支撑于 $[0,\infty)$。两者皆可取为自伴，且 $F$ 无迹。

对非空字 $v$ 令 $n_\ell(v)$ 为首末占据点之间长度至少 $\ell$ 的极大连续恒等字串的个数。令 $\nu_\ell(v)=1+n_\ell(v)$，按 Pauli 系数平方加权定义绝对位置的范数 $\|\cdot\|_{\tau,\nu_\ell}$。可固定充分小的 $c>0$，使

$$
\ell=\left\lfloor c\,\frac{\log(1/\eta)}{\log\log(1/\eta)}\right\rfloor,\qquad
m^{\rm gap}=\|F\|_{\tau,\nu_\ell}^2+\eta^{-2}\|R\|_{\tau,\nu_\ell}^2
$$

在 $\eta$ 充分小时满足

$$
\boxed{\displaystyle m_G(\eta)\ \gtrsim_G\ \frac1{\eta\,m^{\rm gap}}.}
\tag{10}
$$

特别地，若 $m^{\rm gap}=O(\eta^{-1/2})$，则得到 (2)。这里对大跨度的稠密字不征收按跨度增长的代价。该加权上界及其无权版本都未证明。记 $w=\|\mathbf1_{\{0\}}(L_0)j\|_0^2$，其中 $j$ 是题定对称能量的流。半线稿的 Euler 极限在 $w=0$ 时给出 $m=o(1/\eta)$，还不能推出所需量级。

### 单侧近守恒向量的端点控制

下面的估计对远端有任意平方可和尾的向量成立。若 $Y$ 支撑于 $[0,\infty)$、无迹，$\|Y\|_\tau\le C_0$，$\|\delta Y\|_\tau\le C_0\eta$，则对上述 $\ell$ 有

$$
\big\|\mathbf1_{\{\text{首点}\le\ell+2\}}Y\big\|_\tau
\ \le\ C\eta^{3/4}.
\tag{11}
$$

取左侧单字 $A=Y_{-1}$，此式中的 $Y_{-1}$ 表示 Pauli $Y$。有 $\|[\alpha_t(A),Y]\|_\tau\le2 C_0\eta|t|$，因为 $A$ 与广义向量 $Y$ 的对易为零，且 $\alpha_{-t}Y-Y$ 在迹范数下由生成元估计。这里与有界局域算子取对易只涉及迹 Hilbert 空间上的左右乘法。

长度为 $r$ 的逐次非零局域对易路径，每一步必须触及一个已有占据点，故 $\|\delta^r A\|_\infty\le C_1^r r!$。在固定小区间 $[-a,a]$ 上，以 $p=\lceil C_2\log(1/\eta)\rceil$ 阶 Taylor 多项式逼近 $[\alpha_t(A),Y]$，取 $a C_1<1/2$，$C_2$ 充分大，余项在迹 Hilbert 范数中为 $O(\eta)$。对该多项式应用区间上的 Markov 导数不等式，逐次求导并用 Hilbert 空间对偶，有

$$
\|[\delta^r A,Y]\|_\tau\le C\eta(Cp^2)^r,\qquad 0\le r\le p .
\tag{12}
$$

记 $D_j$ 为第 $j$ 点三种单字与 $Y$ 的对易范数的最大值。令 $r_j=2j+1$ 和 $a_j=2^{2j+1}g^j$。从 $A$ 到首次占据 $j\ge0$ 至少使用 $r_j$ 步，必须依次出现键 $(-1,0)$、第 $0$ 点横场、键 $(0,1)$、第 $1$ 点横场，依此到键 $(j-1,j)$。因为新占据的最右字母为 $Z$，继续外延先要横场将其激活。达到最短长度时只有这一条路径，输出为左边一串 $X$ 接 $Z_j$，系数绝对值为 $a_j$。在 $r_j+1$ 步中，能以 $Y_j$ 结尾的只有此路径再加第 $j$ 点横场，系数绝对值 $2g a_j$，还不可能有 $X_j$ 或更右占据点。

对 $r_j\le r\le p$，到达过 $j$ 的路径权重绝对和不超过 $a_j(Cp^2)^{r-r_j}$。指定上述必经子序列后，每个额外操作选择插入位置及局域作用项至多 $Cp^2$ 种，每项系数有统一界。对任何一个输出字，其对易范数由各占据点的 $D_i$ 之和控制，负位置均不贡献。在第 $r_j$ 行孤立 $Z_j$，在第 $r_j+1$ 行孤立 $Y_j$，并用 $X_j$ 正比于 $Y_j Z_j$。设 $B=Cp^2$ 充分大，则由 (12) 依次得到

$$
\begin{aligned}
a_j\|[Z_j,Y]\|_\tau
&\le C\eta B^{r_j}+C\sum_{i<j}a_i B^{r_j-r_i}D_i,\\
a_j D_j
&\le C\eta B^{r_j+1}+C\sum_{i<j}a_i B^{r_j+1-r_i}D_i .
\end{aligned}
$$

第一式中孤立最短字时，左侧前缀的对易误差已计入 $i<j$ 的项。第二式中以 $Z_j$ 结尾的项用第一式估计。对 $j$ 归纳即得 $D_j\le C\eta B^{4j+4}$，因为 $r_j+1-r_i=2(j-i)+1\le3(j-i)$，且 $a_i/a_j\le1$。令 $c$ 足够小，$r_{\ell+2}+1\le p$ 且 $\sum_{0\le j\le\ell+2}D_j^2\lesssim\eta^{3/2}$。在一点非恒等的每个 Pauli 字至少与该点两个单字反对易，其系数平方由这三个对易范数平方之和控制。求和即得 (11)。

### 半线向量与空间尾

设 $q=q_0$，令
$$
W=q+F-T^{-1}F,\qquad \delta W=(1-T^{-1})R .
$$
由[半线稿的图正交性](half-line.md#空间平移的正交性)，以绝对位置首点作 Fourier 变换，记 $z=e^{ik}$，则几乎处处
$$
\|W(k)\|^2+\eta^{-2}\|\delta W(k)\|^2=\chi,\qquad
|1-z|^2\big(\|F(k)\|^2+\eta^{-2}\|R(k)\|^2\big)\le4\chi .
\tag{13}
$$
第二式在直和空间中用三角不等式。于是 (11) 适用于 $W$。以 $F_i,R_i,W_i$ 表示各自首点为 $i$ 的锚定系数向量，有
$$
F_i=q-\sum_{j=0}^{i-1}W_j\quad(i\ge1).
\tag{14}
$$
特别地，对每个固定 $i$，$F_i\to q$ 是包括任意远尾的强收敛。

还有一个用来正当化拼接和短间隙估计的粗指数权。设 $N_+$ 为右端最远占据点的位置，取 $N_+\ge0$。存在 $\gamma>0$ 使

$$
\|e^{\gamma\eta N_+}F\|_\tau^2+
\eta^{-2}\|e^{\gamma\eta N_+}R\|_\tau^2\lesssim m,\qquad
m\lesssim\eta^{-1}.
\tag{15}
$$

第二式可试 $F=\sum_{j\ge1}e^{-\eta j}q_j$。为证第一式，令 $D$ 为从首点 $\ge1$ 的空间到首点 $\ge0$ 的 $\delta$，取自然闭定义域。极小方程写成

$$
\begin{pmatrix}\eta&-D^\dagger\\D&\eta\end{pmatrix}
\binom{F}{-R/\eta}=\binom0{b_0}.
$$

矩阵是 $\eta$ 加斜自伴算子，逆范数不超过 $1/\eta$。用两个分量上相同的有界截断权 $e^{\gamma\eta\min(N_+,M')}$ 共轭，只有最右端增减一格的有界操作改变。扰动范数 $\le C\gamma\eta$，选择 $\gamma$ 使逆算子乘扰动的范数小于 $1/2$。源 $b_0$ 是权重的本征向量且特征值一致有界，故加权解的范数至多为未加权解的固定倍数。有限字上的对易公式由有界端点操作延伸到闭定义域，也适用于伴随。令 $M'\to\infty$ 得 (15)。

由 (15) 和 $W$ 的定义有 $\|e^{\gamma\eta N_+}W\|_\tau\lesssim1+\sqrt m$。将其与 (11) 以指数 $1/16$ 插值，得
$$
\big\|e^{\gamma\eta N_+/16}\mathbf1_{\{\text{首点}\le\ell+2\}} W\big\|_\tau
\lesssim \eta^{2/3}.
\tag{16}
$$

### 反向拼接

令 $\mathcal R$ 为关于 $1/2$ 的反射。定义
$$
F_L=\mathcal RF+Z_0Z_1,\quad R_L=\mathcal RR,\quad
W_R=T W,\quad W_L=\mathcal R W_R .
$$
因此
$$
\delta F_L=-b_0+R_L,\quad
W_L=q_0+T^{-1}F_L-F_L,\quad
W_R=q_1+TF-F,\quad
\delta W_R=(T-1)R .
$$
这里 $\delta(Z_0Z_1)=-b_0-\mathcal R b_0$，不能直接省去跨键项。

将 $[X]$ 记为删去恒等项后的零动量平移类，$\circ$ 为 Jordan 乘积。试探向量为
$$
U=\left[\tfrac12 q_0^2+q_0\circ F+ F_L\circ W_R\right].
$$
导数具有精确消去

$$
\boxed{\delta_0 U=[R_L\circ W_R+W_L\circ R].}
\tag{17}
$$

确实，前两项的导数为 $[b_0\circ W_R+q_0\circ R]$。最后一项的导数中有 $[-b_0\circ W_R+R_L\circ W_R]$，另有 $[F_L\circ (T-1)R]=[(W_L-q_0)\circ R]$。这些等式可以先取有限跨度，再用 (15) 通过极限。每次乘法只在固定有限位置可能重叠，远端分别向左、向右伸展，故乘积在迹二范数中由两因子二范数乘固定常数控制。映到零动量后最多还有下文给出的输出跨度重数。一次求导在跨度 $s$ 内的代价至多为 $C(s+1)$，被指数尾吸收。

由 (14)，$\langle G,U\rangle_0\to\Gamma_2(G)$。第一项和第二项趋向[曲率稿式 (4) 前的完整配对](curvature.md#二阶截断和精确常数)，因为 $q_0$ 的零点非恒等因子始终保留，故对局域 $G$ 只涉及有限位置。第三项中 $\mathcal RF$ 与 $W_R$ 分居零点和一点两侧，任何短输出都只涉及固定首点范围，且 $W$ 在这些首点上趋零。$Z_0Z_1\circ W_R$ 总保留零点，结论相同。

### 计算切割重数

令 $X=F$ 或 $R$。需要估计 $[(\mathcal R X)\circ W_R]$。锚定字 $u,v$ 由 $X_i$ 和 $W_j$ 提供。左段反向，右段正向，左段的最右点为 $1-i$，右段的最左点为 $1+j$。当 $i+j\ge1$ 时两段互不相交，内部恒等间距为 $i+j-1$。指定一个切口，先合并所有 $i+j=s$ 的系数，得到

$$
C_s(u,v)=\sum_{i+j=s}X_i(u)W_j(v).
$$

若 $s\ge\ell+1$，合成字中可作该切口的长间隙数恰为 $1+n_\ell(u)+n_\ell(v)$。Cauchy–Schwarz 后，对 $s,u,v$ 平方求和，允许增添其余 $s$ 的非负项。由 Parseval，长间隙部分范数平方至多为

$$
\int_{-\pi}^{\pi}
\big(\|X(k)\|_{\nu_\ell}^2\|W(k)\|^2+
     \|X(k)\|^2\|W(k)\|_{n_\ell}^2\big)\,\frac{dk}{2\pi}.
\tag{18}
$$

右侧的 $n_\ell$ 加权半范数在 $q$ 上为零，故 $\|W(k)\|_{n_\ell}^2=|1-z|^2\|F(k)\|_{n_\ell}^2$。结合 (13)，将 $X=F$ 和 $X=R$ 的 (18) 分别乘 $1,\eta^{-2}$ 相加，上界为 $C m^{\rm gap}$。这里没有将 $F$ 的空间 Fourier 范数换成缺乏控制的上确界。

若 $1\le s\le\ell$，固定 $i,j$ 后，同一合成字有至多等于其跨度的切口数。对长度为 $D$ 的输出使用 $D\lesssim\eta^{-1}e^{\gamma\eta D/8}$。$D$ 不超过两个输入最远位置之和加固定常数，故这对 $i,j$ 的拼接范数至多为

$$
C\eta^{-1/2}\,
\|e^{\gamma\eta N_+/16}X_i\|_\tau
\|e^{\gamma\eta N_+/16}W_j\|_\tau .
$$

此式中的 $N_+$ 按未重锚前的位置计算，$X_i,W_j$ 也可直接视为保留该首点的向量。对 $i,j$ 求和，由 (15)、(16) 得 $C(1+\ell)\eta^{1/6}\sqrt m$，$X=R$ 时还多一个 $\eta$。当 $s=0$，只可能为 $X=R$ 且 $i=j=0$。$R_0$ 的所有字以 $ZX$ 或 $ZY$ 开始，因为零点的输出来自跨键对易和 $b_0$。反射后一点的 $Z$ 若遇 $X,Y$，Jordan 乘积为零，遇 $Z$ 则两者消去。后者仍在零点有 $X$ 或 $Y$，故由该占据点及右侧余字可恢复两段，重数仍至多为输出跨度。即使右侧余字为空也成立。上述粗界同样适用。

剩余的固定接触项 $[q_0^2/2+q_0\circ F]$、$[Z_0Z_1\circ W_R]$ 的范数至多为 $C(1+\sqrt m)$，因为除了第一项固定向量，其余的零点非恒等因子始终保留。由 (14) 有 $m\ge c'>0$ 对充分小 $\eta$ 成立。综上 (17) 及其镜像给出
$$
\|U\|_0^2+\eta^{-2}\|\delta_0 U\|_0^2\lesssim m^{\rm gap}.
$$
应用谱对偶即证 (10)。

## 弱化切割代价

(10) 可以改为对所有右半线试向量取下确界，而且只需计长间隙数的平方根。还可对小于扩散长度的间距降低其权重。以下的证明同样不假设扩散。

设 $L\ge2$ 为任意实长度。令 $s$ 表示**相邻占据点的距离**，即中间恒等字数加一。取
$$
p_L(s)=\min\left\{1,\ \frac{s}{L}\big(1+\log_+(L/s)\big)^2\right\},\qquad
a_L(v)=1+\sum_{s>\ell} p_L(s),
$$
求和遍历字 $v$ 内所有相邻占据点对，$\ell$ 如 (11)。可选择以下两组正权函数中的任一组
$$
(h_1(x),h_2(x))=(\sqrt x,\sqrt x)
\qquad\text{或}\qquad
(h_1(x),h_2(x))=\big(x(1+\log x)^2,1\big),\qquad x\ge1 .
$$
第一组对两个向量都只计平方根权。第二组不需要对残差加权。定义
$$
M_L=\inf_{\operatorname{supp}F\subset[1,\infty)}
\left(\|F\|_{\tau,h_1(a_L)}^2+
\eta^{-2}\|\delta F-b_0\|_{\tau,h_2(a_L)}^2\right).
$$

则有
$$
\boxed{\displaystyle m_G(\eta)\ \gtrsim_G\
\frac{1}{\eta(M_L+L)}.}
\tag{19}
$$

特别地，取 $L=\eta^{-1/2}$，只要有一族试向量能把上述任一代价控制到 $O(\eta^{-1/2})$，就得到 (2)。若直接取 $p_L\equiv1$，即 $a_L=\nu_\ell$，则 (19) 分母中的 $+L$ 可以去掉。

### 带权图正交

在两个带权空间之间取 $D=\delta$，用有限字闭包。逐字作用后权重比 $h_2(a_L(\mathrm{out}))/h_1(a_L(\mathrm{in}))$ 有统一上界，因为一次操作只改变固定多个间隙，每个间隙权不超过一。以右端点截断时，跨层操作只有有界的最右端伸缩，故任意具有这两个有限范数的定义域向量也可以用有限字作图逼近。带权闭图中存在唯一极小元，以下 $F,R,W$ 都改用这个极小元。两组权都不区分平移，$q$ 的权恒为一。对任意整数 $j\ge1$，把 $F$ 换为 $\sum_{i=1}^j T^i q+T^j F$，残差变为 $T^j R$，代价增加 $j\chi$。极小性和勾股定理给出
$$
\left\|\sum_{i=1}^j T^i (W,\delta W/\eta)\right\|^2=j\chi
$$
（直和使用相应二权）。以 $j$ 取二阶差分，各不同平移的内积为零，因为自伴实系数使内积为实。故 (13) 中两个分量的范数分别可取 $h_1(a_L)$、$h_2(a_L)$ 加权范数。(15) 同样适用，将 $D^\dagger$ 改为带权伴随。最右端的权重比有前述统一上界，故有界截断权的对易估计在这两个带权空间之间仍成立。$q$ 的平滑几何和仍给 $M_L\lesssim\eta^{-1}$。因权不小于一，(11)、(14)、(16) 及 (17) 的短间隙和固定接触论证不变，涉及 $m$ 的上界改用 $M_L$。

### 逐个切口与间距前缀

固定一个输出字。把它的长间隙从左到右列出，写 $p_j=p_L(s_j)$，令 $x_j=\sum_{i<j}p_i$，$y_j=\sum_{i>j}p_i$。对两组权都有
$$
\sum_j\frac{p_j}{h_2(1+x_j)h_1(1+y_j)}\le C.
$$
事实上，令 $a=\sum p_j$。因 $0<p_j\le1$，该和受 $\int_0^a [h_2(1+x)h_1(1+a-x)]^{-1}dx$ 的固定倍数控制。第一组用 $\int_0^a dx/\sqrt{x(a-x)}=\pi$，第二组用 $\int_1^\infty dx/[x(1+\log x)^2]=1$。用 $h_1$ 替换左段的 $h_2$ 仍成立。

对 (18) 前的拼接系数 $C_s$，令 $K_s$ 为下列两项之和。

* $X=F$ 时 $\|C_s\|^2$，左右两段的权重为 $h_1(a_L)$ 和 $h_1(a_L)$。
* $X=R$ 时 $\eta^{-2}\|C_s\|^2$，左右两段的权重为 $h_2(a_L)$ 和 $h_1(a_L)$。

上一不等式与加权 Cauchy–Schwarz 表明，长间隙拼接代价至多为 $C\sum_{s>\ell}K_s/p_L(s)$。带权图正交和 Parseval 给
$$
\sum_{s\ge0} K_s\le\chi M_L,\qquad
\sum_{0\le s\le r} K_s\le 4\chi^2(r+1)\quad(r\ge0).
\tag{20}
$$
第一式用 $C_s$ 是 $(F(k),R(k)/\eta)\otimes W(k)$ 的 Fourier 系数。第二式中，只计算 $s\le r$ 时，第一因子可先截断到首点 $\le r$。该截断的范数平方至多为 $4\chi(r+1)$，因为向量
$$
-\left(\sum_{j=1}^{r+1}z^j\right)\big(W(k)-q,\delta W(k)/\eta\big)
$$
等于 $(1-z^{r+1})(F(k),R(k)/\eta)$，在所需首点范围内与原向量一致。另一个因子 $W(k)$ 的逐点带权范数平方至多为 $\chi$。

现在按 $2^{-b-1}L<s\le 2^{-b}L$ 分组，$b\ge0$。$1/p_L(s)$ 至多为 $1+C2^b/(1+b)^2$，由 (20) 第二式，除去第一项后的各组贡献至多为 $CL/(1+b)^2$。合并第一项及 $s>L$ 的贡献即得 $O(M_L+L)$，证明 (19)。

### 仅利用无权半线代价

令 $p_L(s)=\min\{1,s/L\}$，其余定义相同。(20) 的证明不变，现在 $\sum_{s>\ell}K_s/p_L(s)\lesssim M_L+L\log(2L)$。对第一组权，任意字的 $a_L$ 不超过一加其跨度除以 $L$。用原先的无权极小元作试探，(15) 与 Cauchy–Schwarz 给
$$
M_L\le C m\big(1+(\eta L)^{-1/2}\big).
$$
设 $B=1+\log(1/\eta)$，取 $L=(m^2/(\eta B^2))^{1/3}$（充分小的 $\eta$ 下 $L\ge2$）。因 $1\lesssim m\lesssim\eta^{-1}$，得到
$$
\boxed{\displaystyle
m_G(\eta)\ \gtrsim_G
(\eta m)^{-2/3}\big(1+\log(1/\eta)\big)^{-1/3}.}
\tag{21}
$$
例如若 $m=O(\eta^{-1/2})$，则有 $\eta^{-1/3}(1+\log(1/\eta))^{-1/3}$ 级的下界。这个推论不需要假设零动量流 Abel 响应有界，但幂次仍未达到 (2)。[半线稿](half-line.md#对数下界)从原题给出的是 $m$ 的下界，不能将不等号反向代入这里。

## 尚缺的估计

原题的能量 Fourier 相关极限只给定尺度上的二点函数。它已经借零动量流原子消失给出 $m_G(\eta)\to\infty$，见[曲率稿](curvature.md)。本篇达到 (2) 的两个充分条件分别涉及有限区间的流原像代价和带权半线代价。它们保留了长时传播在 Pauli 字上的支撑信息。目前没有从原题证明这些上界，也没有证明只凭能量的扩散极限就能使这个二阶源达到 (2)。即使 (2) 成立，它本身也没有给出电流的联合扩散极限。
