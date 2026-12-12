# 链结角响应与双曲热谱

**状态**　#107 的两项纸面推导，尚待复核。第一项算出光滑度量响应的一个有限双差，并独立算出自由标量在另一种锥处方下的差别。第二项在明确的静态谱与高温匹配条件下，给出球面自由能的正矩公式。式 (5)、(7) 给出附加对数积分假设下的最优矩判据，末节用临界向量鞍点说明五个矩的局限。两项均留下实质不等式，尚未证明普适界或 Ising 界。

记 $W=-\log|Z|$，$F=W(S^3)$，$\nu=\pi^4 C_T/6$，$k_s=(4\pi^2\log 2-6\zeta(3))/3$。全部量使用同一理论的总应力和全局归一。

## 两条链结大圆

单位 $S^3\subset\mathbb C^2$ 取坐标 $(\sin u\,e^{i\tau},\cos u\,e^{i\phi})$。对两项角度量分别乘

$$
[1+(p-1)f_\epsilon(u)]^2,\qquad
[1+(q-1)f_\epsilon(\pi/2-u)]^2,
$$

其中 $f_\epsilon$ 光滑，在 $[0,\epsilon]$ 等于零，在 $[2\epsilon,\pi/2]$ 等于一，值落在 $[0,1]$。轴 $L_1$、$L_2$ 分别在 $u=0,\pi/2$，组成 Hopf 链环。对每个 $\epsilon$ 先在 $(1,1)$ 取导，最后令 $\epsilon\downarrow0$。此过程只需光滑流形上的泛函。

$$
\begin{aligned}
P_\epsilon(p,q)&=W_\epsilon(p,q)-qW_\epsilon(p,1)-pW_\epsilon(1,q)+pqF,\\
\lim_{\epsilon\to0}\partial_p\partial_qP_\epsilon(1,1)
&=F-\frac{\pi^4}{12}C_T.
\end{aligned}
\tag{1}
$$

双差消去 $p b(q)$ 或 $q c(p)$ 型的项，包括孤立锥轴沿另一角度的局域长度项。常数拓扑因子 $F_{\rm top}$ 在 (1) 中按原值保留。单独要求 (1) 非负会排除自由标量。令 $P_{12}$ 表示 (1) 的极限，则原题等价于 $P_{12}\ge (k_s-\pi^4/12)C_T$。这给出一个同时包含绝对值和响应的具体量。

### 二点积分

采用圆球实部二阶变分由共形应力二点分布给出的标准 Ward 处方。圆球一阶变分为零。分离点核按弦距从平直空间共形搬运，用维数解析延拓定出对角分布。实部没有可加的奇宇称相位项。局部平直坐标中的宇称偶同质核次数为 $-6$，三维中可能的三阶导数接触项与其宇称不合。角切向单位矢量 $e_1(x),e_2(y)$ 分属两个正交实平面。记 $z=x\cdot y$。由于 $\partial_p g=2 e_1^\flat e_1^\flat$ 和 $\partial_q g=2 e_2^\flat e_2^\flat$（暂省略光滑截断），两次源变分的 $1/2$ 恰好抵消。混合导数等于 $-C_T J(3)$，其中

$$
J(\Delta)=\int_{S^3\times S^3}
\frac{dV_xdV_y}{[2(1-z)]^\Delta}
\left[\frac{(e_1(x)\cdot y)^2(e_2(y)\cdot x)^2}{(1-z)^2}-\frac13\right].
$$

两个源的非光滑集是相离的轴。可用固定分割把对角附近分成一源光滑的三块，在每块先用分布核作用于光滑一侧。所得函数在另一侧光滑，后者有界且几乎处处收敛。远离对角直接支配收敛。因此无截断核的解析延拓值等于所述光滑极限。这一步不交换非零锥角与去截断的次序。

取 $x,y$ 独立均匀，$a=|x_1|^2,b=|y_1|^2$ 为两个独立的 $[0,1]$ 均匀变量，两角差 $v,w$ 也独立均匀。此时

$$
z=\sqrt{ab}\cos v+\sqrt{(1-a)(1-b)}\cos w,\qquad
N=(e_1(x)\cdot y)^2(e_2(y)\cdot x)^2=b(1-a)\sin^2v\sin^2w .
$$

奇矩消失。展开偶次幂并用 $\mathbb E[\cos^{2j}v\sin^2 v]=(2j)!/[2\cdot4^j j!(j+1)!]$，角幂次 $2j,2(k-j)$ 对应的径向积分为 $\mathrm B(j+1,k-j+2)\mathrm B(j+2,k-j+1)$。每项乘二项式系数后与 $j$ 无关，故

$$
\mathbb E[Nz^{2k}]=\frac{(k+1)(2k)!}{4\cdot4^k [(k+2)!]^2}.
$$

先在 $0<\Delta<3/2$ 作绝对收敛积分，再延拓得

$$
\begin{aligned}
\mathbb E\frac{N}{(1-z)^{\Delta+2}}
&=\frac1{16}\,{}_3F_2\left(2,\frac{\Delta+2}2,\frac{\Delta+3}2\,;\,3,3\,;\,1\right),\\
\mathbb E(1-z)^{-\Delta}
&=\frac{2^{3-\Delta}}{\pi}\mathrm B(3/2-\Delta,3/2).
\end{aligned}
$$

在 $\Delta=3$，第一式的参数余量为 $-3/2$，避开延拓的非正整数极点。可先把第三个上参数独立记作 $b$，在 $b=3$ 的收敛子域中消去一对 $b,3$，再沿该超平面延拓。Gauss 求和给 $\ {}_2F_1(2,5/2;3;1)=8/3$ 的延拓值。第二式为零。故 $J(3)=(2\pi^2)^2 2^{-3}/6=\pi^4/12$，证得 (1)。

### 另一个锥处方的严格检验

直接令两个角周期成为 $2\pi p,2\pi q$，对自由实标量取离轴共形耦合和 Friedrichs 正则模，轴上不加曲率的分布势。记结果为 $W_{\rm Fr}$。径向方程用 $(\sin u)^{|l|/p}(\cos u)^{|m|/q}$ 提出端点幂后为 Jacobi 方程，故本征值为

$$
L^2-\tfrac14,\qquad
L=1+2a+|l|/p+|m|/q,\quad a\ge0,\ l,m\in\mathbb Z.
$$

这里 $a$ 为非负整数。标量的 $\tfrac12\log\det$ 可在 zeta 处方下分解成 $L\pm1/2$ 的两个半对数行列式。理由是 $\operatorname{Tr}e^{-tL}=\coth(t/2p)\coth(t/2q)/(2\sinh t)$ 在零处只有奇次 Laurent 幂，$\operatorname{Tr}L^{-s}$ 在正偶数无极点。对两种分解作 $1/(2L)$ 二项展开，$s=0$ 处一阶系数逐项相同，高次尾因 $L\ge1$ 一致收敛。

在 $p=q=1$ 时令 $g_n=\sum_{L=n}|lm|$，于是

$$
\sum_{n\ge1} g_n t^n=\frac{4t^3}{(1-t)^5(1+t)},\qquad
g_n+g_{n+1}=\frac{n(n-1)(n+1)(n+2)}6.
$$

对两条 zeta 级数在收敛域取混合导数，得到 $s(s+1)\sum_n(g_n+g_{n+1})(n+1/2)^{-s-2}$。再延拓到零，记 $r=n+1/2$，有

$$
\partial_p\partial_q W_{\rm Fr}(1,1)
=-\frac1{12}\sum_{n\ge0}^{\zeta}
\left(r^2-\frac52+\frac9{16r^2}\right)=-\frac{3\pi^2}{128}.
$$

这里用了 $\zeta(-2,1/2)=\zeta(0,1/2)=0$ 与 $\zeta(2,1/2)=\pi^2/2$。光滑源的结果为 $-\pi^2/128$。差值 $-\pi^2/64$ 恰好等于两个轴算符 $B_i=2\pi\xi\int_{L_i}\phi^2$ 的负连通协方差。事实上 $\xi=1/8$，轴间弦距恒为 $\sqrt2$，Wick 收缩给 $\langle B_1B_2\rangle_c=(2\pi\xi)^2(2\pi)^2\,2/(4\pi\sqrt2)^2=\pi^2/64$。这也解释了为何不能把正规锥的链结振幅直接代作 (1)。单锥类似的边界项见 [Herzog–Stergiou (20)](https://arxiv.org/html/2610.33179v1) 和 [Lewkowycz–Maldacena](https://arxiv.org/abs/1312.5682)。

## 双曲柱的高温正矩

以下另用一组条件。令 $q=\beta/(2\pi)$，$y=q^{-2}$，$Y(y)=W_H(q)$ 为单位 $H^2$ 上热圆柱的重整化 $-\log|Z|$。记 $V_{\rm ren}(H^2)=-2\pi$。只用 $0<q\le1$。需要以下输入。

* 全局扇区和局域反项按题面匹配，$Y(1)=F$，$Y'(1)=0$，$Y''(1)=\nu/4$。后两项来自圆球应力一阶消失和 [球形 Rényi 一阶公式](https://arxiv.org/abs/1308.1083)。要求高温侧极限与这些量相符。
* $Y$ 在 $[1,\infty)$ 二次连续可微，$Y(y)=Ay+B+O(y^{-1})$，$Y'(y)=A+O(y^{-2})$。若降维热理论有隙且仅有局域热有效作用 $\int\sqrt{\hat g}(-f+c_1\hat R+\cdots)$，则 $A=f/(2\pi)$ 和 $B=4\pi c_1$。同一系数在 $\log Z(S^2\times S^1_{2\pi q})=2Ay-2B+O(y^{-1})$ 出现。这里用了两个空间标量曲率 $\mp2$、体积 $-2\pi,4\pi$ 和 [热作用的约定 (20)](https://arxiv.org/html/2611.35090v1)。若另有常数扇区，$B$ 须保留实际常数。周期自由标量的静态零模会产生对数项，因此不满足上述展开。
* 在固定 $q$ 下，沿时间圆积分的空间应力有下述守恒正谱表示。取 $D_{ab}=\nabla_a\nabla_b-g_{ab}\Box+g_{ab}$，$G_\Delta$ 为 $(-\Box+\Delta(\Delta-1))^{-1}$ 的衰减核。要求在分离点

    $$
    \langle T^{\rm red}_{ab}(X)T^{\rm red}_{cd}(X')\rangle_c
    =D_{ab}D'_{cd}\int G_\Delta(X,X')\,d\rho_y(\Delta),\qquad
    d\rho_y\ge0,\quad\Delta>1 .
    $$

    取实部，取 $\int d\rho_y/[\Delta(\Delta-1)]$ 有限。要求右侧的分布延拓缩放度至多五，静态度量 Hessian 同样满足此界。其自然量级来自时间积分后的 $|X-X'|^{-5}$。允许 $\Delta=2$ 的无迹守恒贡献，不能只看分离点的迹核。相关的 $AdS_2$ 应力谱技术见 [arXiv:2305.11209v2 §3.1](https://arxiv.org/html/2305.11209v2#S3.SS1)。该文研究相关变形下的流，尚不能直接保证本题每个热降维理论满足这些条件。
* 等比缩放空间半径的两次变化可由静态核在常数函数上的作用乘 $V_{\rm ren}$ 得到。需无额外无穷远边界贡献，或已另行匹配。此条件与仅有局域两点正性不同。

在这些条件下，令 $M(y)=\int d\rho_y(\Delta)/[\Delta(\Delta-1)]$，则

$$
\boxed{
Y''(y)=\frac{2\pi}{y^2}M(y)\ge0,\qquad
A=2\pi\int_1^\infty \frac{M(y)}{y^2}\,dy,\qquad
F=B+2\pi\int_1^\infty \frac{M(y)}{y}\,dy .
}
\tag{2}
$$

### 证明

对空间度量变化使用 $\delta W_H=\tfrac12\int\sqrt g\,\langle T^{ab}_{\rm red}\rangle\delta g_{ab}$。在当前半径处减去固定常数 $P$ 乘空间面积，使剩余泛函驻定。空间度量乘 $e^{2s}$ 等价于 $q\mapsto q e^{-s}$，故 $2P V_{\rm ren}=-qW_H'(q)$。驻定泛函的 Hessian 由微分同胚 Ward 恒等式在两侧均无散度。分离点的 $4\delta^2(W_H-P\operatorname{Area})/(\sqrt g\sqrt{g'})$ 是负连通应力核。

由于 $\operatorname{Ric}_{H^2}=-g$，有 $\nabla^aD_{ab}=0$ 和 $D^a{}_a=2-\Box$。上面的谱延拓自身无散度。两种延拓若有差，只能是至多三阶的对角接触微分算子。其最高次动量符号在两对对称指标上均横向。二维中非零横向符号必为 $(\varepsilon k)_a(\varepsilon k)_b(\varepsilon k)_c(\varepsilon k)_d$ 乘一个标量。四次单项式各分量无公因子，故若符号为多项式，该标量也只能是多项式。次数至少四，与三阶限制矛盾。逐阶下降即得唯一延拓。

现在取常数空间 Weyl 变分。驻定后的二阶导数为

$$
q^2 W_H''+qW_H'-4P V_{\rm ren}
=q^2 W_H''+3qW_H'=4y^2Y''(y).
$$

用谱核计算同一量，两侧迹各给因子二。$\int_{H^2}G_\Delta(X,X')dV'=1/[\Delta(\Delta-1)]$，来自核方程和 $\Delta>1$ 时无穷远通量消失。因此结果为 $-4V_{\rm ren} M(y)=8\pi M(y)$。这证明 (2) 第一式。积分 $Y''$ 与 $yY''$，后者的原函数为 $yY'-Y$，代入两端数据即得其余两式。

特别地，$M(1)=\pi^3 C_T/48$。此处正性约束是 $q^2W_H''+3qW_H'\ge0$，它与通常的正热容 $W_H''\ge0$ 不同。

### 可用的下界及缺口

由 (2) 有 $F\ge A+B$。如果还知道某个函数 $U(y)\ge Y'(y)$，则

$$
F\ge A+B+\int_1^\infty [A-U(y)]_+\,dy .
\tag{3}
$$

这是因为 $Y'$ 递增至 $A$，且 $F-A-B=\int_1^\infty(A-Y')\,dy$。若假设 [Herzog–Stergiou (13)](https://arxiv.org/html/2610.33179v1) 的整个高温热容上包络，$W_H''(q)\le (C_T/C_{T,s})W_{H,s}''(q)$，则从 $q=1$ 向下积一次可取 $U=(C_T/C_{T,s})Y_s'$。只用参考标量的斜率，故其高温对数项不会破坏 (3)。这个上包络本身仍是猜想。

在 Ising 上，即使接受热降维和 [2611.35090v1](https://arxiv.org/abs/2611.35090) 的有限谱拟合，得到的 $f$ 只涉及 $A$，没有同时给出 $B$ 和 $M(y)$ 的严格控制。不能用 $A$ 或热容在一点的归一代替对 $M$ 的加权下界。要从 (2) 完成原题，必须在允许的扇区和谱条件内证明

$$
B+2\pi\int_1^\infty M(y)\frac{dy}{y}
\ \ge\ \frac{48 k_s}{\pi^3} M(1)
$$

并另处理热有效作用失效、相变、轻边界谱与绝对匹配。单独的正性和两个端点不足。若只固定 $A>0$ 和 $Y''(1)>0$，可以取非负光滑 $Y''$ 使总质量为 $A$、端点值固定、支集落在 $[1,1+\delta]$。此时 $F-B\to A$。这些任意曲线没有构成 CFT，也没有满足额外的场论热谱约束。

## 一个带尖锐常数的矩判据

另加一个比 $Y''\ge0$ 强的假设，可以去掉函数未知量，只留下温度端点、三点数据与两个热系数。以下独立于 (2) 的降维谱假设。取 $\nu>0$，沿用 $Y(1)=F,\ Y'(1)=0,\ Y''(1)=\nu/4$，并假设对 $y\ge1$ 有

$$
Y(y)=Ay+B+\int_{[0,1)} \ell_v(y)\,d\mu(v),\qquad
\ell_v(y)=\frac1v\log\left(1+\frac{v}{(1-v)y}\right),\qquad
\ell_0(y)=\frac1y,
\tag{4}
$$

其中 $\mu$ 是有限正测度，积分在一处有限。这个假设把不同温度联系起来，单温度的谱正性不能替代它。等价的一种表述是 $Y-Ay-B$ 为 Stieltjes 积分，除零点原子外的密度为非负递减函数，且符合 (4) 的可积性。事实上 $\log(1+t/y)=\int_0^t du/(u+y)$，交换正积分给出一个方向，另一个方向由递减密度的负分布导数给出。

设 $x=\sqrt y$，$\Psi(x)=(Y(y)+2yY'(y))/\nu$，$\gamma=\Psi''(1^+)$，$a=A/\nu$，$m_j=\nu^{-1}\int v^j d\mu(v)$。有

$$
m_0=a,\qquad m_1=2a-\frac14,\qquad
m_2=3a-\frac{6+\gamma}{16}.
$$

这是因为 $\ell_v'(1)=-1,\ \ell_v''(1)=2-v,\ \ell_v'''(1)=-6+6v-2v^2$，且 $\gamma=6+8Y'''(1)/\nu$。令

$$
\varphi(v)=\frac{-\log(1-v)-v}{v^2}
=\sum_{j=0}^\infty\frac{v^j}{j+2}.
$$

当 $m_1>0$ 时，$r=m_2/m_1$ 落在 $(0,1)$。对概率测度 $v\,d\mu/(\nu m_1)$ 用 $\varphi$ 的凸性得到

$$
\boxed{\frac F\nu\ge \frac B\nu+2a+m_1\varphi(r).}
\tag{5}
$$

在 (4) 这类函数中，给定 $A,B,\nu,\gamma$ 时 (5) 最优。取 $\mu/\nu$ 在 $r$ 处质量 $m_1/r$，在零点质量 $a-m_1/r$ 即取等。后者由 $m_1^2\le m_0m_2$ 非负。若 $m_1=0$，全部质量在零点，(5) 末项按零计。

例如，假定 $B\ge0$，$\gamma\le23/30$ 和 $a\ge103/640$，就有 $m_1\ge23/320$ 且 $r\ge5/6$。由 $\varphi$ 递增，

$$
\frac F\nu\ \ge\
\frac{103}{320}+\frac{23}{320}\frac{36}{25}\left(\log6-\frac56\right)
>\frac{6k_s}{\pi^4}.
$$

末步用 $\log6>1.79,\ \log2<0.694,\ 3.14<\pi,\ \pi^2<9.87,\ \zeta(3)>1.20$ 已足。$\gamma$ 的上界可在满足光滑性、没有维数一标量边界项且适用能流正性的理论中依据 [Herzog–Stergiou (16)–(19)](https://arxiv.org/html/2610.33179v1) 取得。不能把它用于周期自由标量。

### 两项独立检验

[Herzog–Stergiou (28)](https://arxiv.org/html/2610.33179v1) 的自由二分量复 Dirac 谱给

$$
Y_f(y)=\frac{3\zeta(3)}{8\pi^2}y+
4\int_0^\infty \frac{p\log(2\cosh(\pi p/\sqrt y))}{e^{2\pi p}-1}\,dp .
$$

确实，拆开 $\coth(\pi p)=1+2/(e^{2\pi p}-1)$，第一项对应平直热部分。施以 $1+2y\partial_y$ 即回到熵积分。又 $Y_f'(1)=0$，因为 $\tanh(\pi p)/(e^{2\pi p}-1)=1/(e^{2\pi p}+1)$ 及 $2\pi\int_0^\infty p^2 dp/(e^{2\pi p}+1)=3\zeta(3)/(8\pi^2)$。这固定了用熵还原自由能时可能的 $y^{-1/2}$ 项。常数 $B_f=\log2/6$。再用 $\cosh(\pi p/\sqrt y)=\prod_{n\ge0}[1+p^2/(y(n+1/2)^2)]$，即得 (4) 的正测度。取 $t=p^2/(n+1/2)^2$，$v=t/(1+t)$，相应测度是 $4vp\,dp/(e^{2\pi p}-1)$ 的推前再求和。由 $v\le t$ 知总质量有限。

对于 [经典 Einstein 热支 (31)](https://arxiv.org/html/2610.33179v1)，从 $\Psi(x)=(x+\sqrt{x^2+3})^2/9$ 和 $Y'(1)=0$ 解一阶方程得到

$$
\frac{Y_E(y)}{\nu}=\frac{4y}{27}+\frac23+
\frac{2}{27\pi}\int_0^3\frac{(3-t)^{3/2}\,dt}{\sqrt t(y+t)} .
$$

代 $t=3\sin^2\theta$，积分等于 $\pi[(y+3)^{3/2}/\sqrt y-y-9/2]$。密度正且递减，故满足 (4)。此例只涉及该热支的解析函数，没有从鞍点近似推到有限秩。

### Ising 所缺的输入

若 $A=f/(2\pi)$，上述充分区间要求 $f\ge(103/640)(\pi^5/3)C_T$。用 [Ising 应力 bootstrap](https://arxiv.org/abs/2411.15300) 的 $C_T/C_{T,s}$ 约 $0.94654$，这个门槛约为 $0.1476$。[2611.35090v1 (49) 与表中的比较](https://arxiv.org/html/2611.35090v1) 给出 $0.146(2)$ 的拟合，中心值低于门槛，文中列出的 Monte Carlo 和其他估计也不一致。即使 $f$ 较低，正的 $B$ 仍可能使 (5) 足够。这里既没有 (4) 在 Ising 的证明，也没有 $B$ 的严格下界或可用的 $f$ 严格区间。这个判据主要把候选路线变成可证伪的条件。若 $Y(y)$ 在高温区间内有相变，或 $Y-Ay-B$ 的解析延拓在负实轴外有奇点，(4) 就不能适用。

### 再给两个热系数时的最优界

如果在 (4) 下还有 $Y(y)=Ay+B+C/y+D/y^2+o(y^{-2})$，同一个判据可用两个额外的高温系数强化。令 $w=(1-v)^{-1}$，以 $d\mu/(\nu w^2)$ 的推前定义 $[1,\infty)$ 上的测度 $\alpha$。将 $\lambda_j=\int w^j d\alpha$ 写成

$$
(\lambda_0,\lambda_1,\lambda_2,\lambda_3,\lambda_4)
=\left(\frac{2-\gamma}{16},\frac14-a,a,\frac C\nu,\frac{C-2D}\nu\right).
\tag{6}
$$

前三个来自 $m_0,m_1,m_2$。后两个由 $y\ell_v(y)\uparrow w$ 与 $y[w-y\ell_v(y)]\uparrow w(w-1)/2$ 的单调收敛得出。后一单调性可由 $\log(1+t/y)=\int_0^t du/(y+u)$ 逐项验证。

因此矩阵 $(\lambda_{i+j})_{0\le i,j\le2}$ 和 $(\lambda_{i+j+1}-\lambda_{i+j})_{0\le i,j\le1}$ 必须半正定。这是检验 (4) 的必要条件，不先用 $F$。在数据可实现且非退化时，求唯一首一二次多项式 $Q$，使

$$
\int (w-1)Q(w)\,d\alpha=\int w(w-1)Q(w)\,d\alpha=0 .
$$

取 $w_0=1$ 和 $Q$ 的两个根 $w_1,w_2$，由 $\sum_i d_i w_i^j=\lambda_j$（$0\le j\le2$）求权重。则

$$
\frac F\nu\ \ge\ a+\frac B\nu+\sum_{i=0}^2 d_i h(w_i),
\qquad
h(w)=\frac{w^3\log w}{w-1},\qquad h(1)=1.
\tag{7}
$$

证明如下。$Q$ 是 $(w-1)d\alpha$ 的二次正交多项式，若该测度支集有至少三点，则两个根均分离且大于一。否则至多有一个变号点，乘一个适当的一次或常数多项式后在支集上同号且不恒零，与正交性矛盾。若恰有两点，根正是这两点。任意四次以下多项式除以 $(w-1)Q(w)$ 后，商的次数最多一，故三节点求积对四次及以下精确。对每个 Lagrange 基函数的平方求积即知权重非负。

最后有

$$
h(w)=\int_0^1\frac{w^3}{1+t(w-1)}\,dt,\qquad
h^{(5)}(w)=5!\int_0^1\frac{t^2(1-t)^3}{[1+t(w-1)]^6}\,dt>0 .
$$

在 $1$ 处取函数值，在两个内节点各取函数值与导数，四次 Hermite 插值的余项与 $(w-1)Q(w)^2$ 同号。积分并用求积精确性给出 (7)。把 $\alpha$ 换成节点测度再推回 $\mu$ 可达等号，故 (7) 对给定五个矩最优，也不弱于 (5)。若 $(w-1)d\alpha$ 仅支撑一点或为空，原测度已至多有两个点，直接代回即可。式 (6)–(7) 可以在更多可靠热系数出现时使用，目前未对 Ising 代入未受控系数。

### 临界向量模型的高温系数

可在 [Herzog–Stergiou (27)、(32)](https://arxiv.org/html/2610.33179v1) 的临界 $O(N)$ 高温无破缺鞍点上解析取得 (6) 的输入。这是指定鞍点每个实分量的首阶计算，不把它用于 $N=1$，也不假定 (4) 已经成立。

令 $x=\sqrt y$，$b=\pi m/x$，$z=(b^2+\pi^2p^2/y)^{1/2}$，$L(b)=\log(2\sinh b)$。在该鞍点下写

$$
\begin{aligned}
Y(y,b)&=y\,u(b)+2\int_0^\infty \frac{p\,L(z)}{e^{2\pi p}+1}\,dp,\\
u(b)&=\frac{b^3}{3\pi^2}-\frac1{\pi^2}\int_b^\infty v\log(1-e^{-2v})\,dv,\qquad
u'(b)=\frac b{\pi^2}L(b).
\end{aligned}
$$

沿 $b>0$ 的物理解有 $\partial_bY=0$。事实上该导数是文献 (32) 的积分乘 $-xb/\pi$，由 $\tanh(\pi p)=1-2/(e^{2\pi p}+1)$ 直接积分平直部分得到。沿驻点算 $1+x\partial_x$ 时可固定 $m$，故真空线性项消去，余下恰是自由玻色谱的热熵。$x=1$ 时 $m=0$ 与实标量归一接合。

记 $b_0=\log((1+\sqrt5)/2)$，$c=\coth b_0=\sqrt5$，$L(b_0)=0$。对 $b$ 局部一致展开积分得

$$
Y=y\,u(b)+g(b)+h(b)/y+k(b)/y^2+O(y^{-3}),
$$

$$
g=\frac{L(b)}{24},\quad
h=\frac{7\pi^2}{1920}\frac{\coth b}{b},\quad
k=-\frac{31\pi^4}{64512}\left(\frac{\operatorname{csch}^2 b}{b^2}+\frac{\coth b}{b^3}\right).
$$

这里 $\int_0^\infty p^j/(e^{2\pi p}+1)\,dp$ 在 $j=1,3,5$ 依次为 $1/48,7/1920,31/16128$。取 $b$ 在 $b_0$ 的紧正邻域内，关于 $y^{-1}$ 的有限阶导数只引入多项式增长，余项由指数权控制。因 $u''(b_0)=b_0c/\pi^2>0$，驻点为 $b=b_0+b_1/y+O(y^{-2})$，$b_1=-g'/u''=-\pi^2/(24 b_0)$。代回得 $A=u(b_0)$，$B=0$ 和

$$
\begin{aligned}
C&=h-\frac{(g')^2}{2u''}=\frac{\pi^2 c}{360 b_0},\\
D&=k+b_1 h'+\frac12 b_1^2 g''+\frac16 b_1^3u'''
=-\frac{\pi^4(4 b_0+c)}{2835 b_0^3}.
\end{aligned}
$$

右侧函数皆在 $b_0$ 处取值，二阶驻点移动在 $D$ 中的系数 $g'+u''b_1$ 为零。这提供了检验跨温度谱假设的近饱和基准，有限秩修正及 Ising 的独立热数据仍缺。

还可证明，单靠这个鞍点的五个矩，即使加入 (4)，也不能推出锐界。沿用文献的首阶输入 $A=\zeta(3)/(5\pi^2)$、$\nu=\pi^2/64$、$\gamma=23/30$。令 $s_j=\lambda_{j+1}-\lambda_j$。两内节点的和与积为

$$
S=\frac{s_0s_3-s_1s_2}{s_0s_2-s_1^2},\qquad
P=\frac{s_1s_3-s_2^2}{s_0s_2-s_1^2}.
$$

取 $w_1<w_2$，$d_1=(w_2s_0-s_1)/[(w_2-w_1)(w_1-1)]$，$d_2=(s_1-w_1s_0)/[(w_2-w_1)(w_2-1)]$，$d_0=\lambda_0-d_1-d_2$。代入 (6) 可得以下宽有理包围。

$$
\begin{gathered}
3.514<w_1<3.515,\qquad 32.741<w_2<32.742,\qquad a<0.157956,\\
0<d_0<0.07131,\qquad 0<d_1<0.00577,\qquad 0<d_2<0.00001438.
\end{gathered}
$$

这些包围只需在上述有理式中用 $3.14159265358<\pi<3.14159265360$，$1.20205690315<\zeta(3)<1.20205690317$，$2.23606797749<c<2.23606797751$，$0.48121182505<b_0<0.48121182507$，再用二次公式。可用 Machin 公式的前二十项、$\zeta(3)$ 前一万项加积分余项与 $\log t=2\operatorname{arctanh}((t-1)/(t+1))$ 的正项级数加几何余项复现。用 $\log3.515<1.258,\ \log32.742<3.49$ 即有

$$
a+\sum_{i=0}^2 d_i h(w_i)<0.411<0.413<\frac{6k_s}{\pi^4}.
$$

取上述三节点的正测度恰好实现该值。这个比较对象是具有同样五个矩的另一条函数曲线。真实鞍点在这一阶饱和标量界。故要在近饱和区间使用 (4)，还需未被这些矩固定的信息。
