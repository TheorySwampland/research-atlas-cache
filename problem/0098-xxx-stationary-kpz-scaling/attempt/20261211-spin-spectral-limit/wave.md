# 快度波形与必然的异号抵消

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待外部复核。使用[快度过程](rapidity-process.md)的极限测度、[时间极限](limit.md)的频率律及下述轨道正则性。本文在这些输入下给出波形表示、正负面积的平均抵消率及频率二阶矩发散的定量下界。它们没有识别题定 KPZ 剖面。

## 输入与结论

记快度为 $y$，$\mathfrak m$ 的实坐标为 $p_y$，边缘为 $dp/(2\pi p^2)$。采用[轨道正则性](path.md)中 $p_y$ 的局部绝对连续版本，几乎处处 $p'_y=-2\Omega_y$。这里导数按快度取。由[时间极限](limit.md)式 (1)–(5) 及快度平移，在 $\mathfrak m$ 下给定 $p_y$ 时 $\Omega_y/|p_y|^{3/2}$ 的条件律为 $\mathcal L_*$，对两种符号相同。记 $q_*=9/8$，则 $\mathcal L_*$ 有有限 $q_*$ 阶绝对矩。

存在一个波形概率 $H$，样本 $\phi$ 是实值、局部绝对连续且绝对可积的函数。以下恒等式均只涉及实过程的推前测度，
\[
 \boxed{\displaystyle
 p_y=R^2\phi(R(y-u)),\qquad
 d\mathfrak m=\frac{2}{\pi}\frac{dR}{R^2}\,du\,H(d\phi),\qquad
 \int_{\mathbb R}|\phi(t)|dt=1 .}
 \tag{1}
\]
这里 $R>0$，$u\in\mathbb R$，$|\phi(t)|dt$ 的中位点为零。频率律可按下式抽取，
\[
 \boxed{\displaystyle
 X=-\frac{\phi'(t)}{2|\phi(t)|^{3/2}},\qquad
 \operatorname{Law}_{H(d\phi)|\phi(t)|dt}(X)=\mathcal L_* .}
 \tag{2}
\]
在导数不存在或分母为零的零测集可任取值。令 $s(\phi)=\int_{\mathbb R}\phi(t)dt$。则
\[
 H\{s=0\}=0,\qquad
 \boxed{\displaystyle \int |s|\,dH=\frac12.}
 \tag{3}
\]
因此 $H$ 下严格超过一半的波形同时取正负值。由这种内部零点得到
\[
 \boxed{\displaystyle
 \lim_{M\to\infty}\frac{\int_{|v|\le M}v^2\,d\mathcal L_*(v)}
                         {\log^2 M}=+\infty .}
 \tag{4}
\]
特别地 $\int v^2/\log^2(e+|v|)\,d\mathcal L_*(v)=\infty$。

还有一个只需正锥和轨道正则性的临界下界。某个常数 $c>0$ 使一切充分大的 $M$ 都满足
\[
 \boxed{\displaystyle
 \int_{|v|>M}|v|\,d\mathcal L_*(v)\ge c M^{-1/3},
 \qquad \int |v|^{4/3}d\mathcal L_*(v)=\infty .}
 \tag{4a}
\]
两条尾部结论控制的分别是截断二阶矩和尾部一阶矩。二者均不直接给出逐阈值的尾概率等价式。

## 由正锥直接证明临界下界

此节独立于 (1)–(4)。先证明存在固定正标签 $A=(\alpha,\beta)$，使 $p_0,p_1$ 在 $\mathbb P_A$ 下以正概率严格异号。设反之，对所有 $A$ 这两个坐标同号几乎处处。置
\[
 D_A(y)=\alpha^2+(y-\beta)^2,\qquad X=D_A(0)p_0,\qquad Y=D_A(1)p_1 .
\]
由[快度过程](rapidity-process.md)式 (4)，$X,Y,(X+Y)/2$ 在 $\mathbb P_A$ 下各为标准中心 Cauchy 变量。在同号假设下，$|X|,|Y|,(|X|+|Y|)/2$ 也同律。对 $x\ge0$ 上的有界严格凸函数 $e^{-x}$ 用中点不等式，两侧期望相同，迫使 $|X|=|Y|$，进而 $X=Y$ 几乎处处。

现在让 $\beta=0$，$\alpha$ 遍历 $[1,2]$。各密度 $d\mathbb P_A/d\mathfrak m$ 的严格正值集都有正测度，其中至少有两个交于正测度集。确实，$\mathfrak m$ 是 $\sigma$ 有限测度，若交集均为零测集，则在每个有限测度块上，与此块相交的测度大于 $1/n$ 的集合至多有限个，再对块和正整数 $n$ 取可数并即矛盾。然而同号假设下，每一个 $\mathbb P_A$ 都集中在 $p_0\ne0$、$p_1/p_0=\alpha^2/(\alpha^2+1)$ 的集合上。两个不同标签在上述重叠区几乎处处要求不同的比值，故同号假设不成立。

固定一个得到严格异号的 $A$。存在 $\epsilon_0,d>0$ 使 $\mathbb P_A$ 下以至少 $d$ 的概率，端点异号且 $|p_0|,|p_1|>\epsilon_0$。对 $0<\epsilon<\epsilon_0$，绝对连续路径在 $|p_y|\le\epsilon$ 内必须积累至少 $2\epsilon$ 的变差。因此
\[
 2d\epsilon\le\int_0^1
       \mathbb E_A\!\left[|p'_y|\mathbf1_{\{|p_y|\le\epsilon\}}\right]dy .
 \tag{4b}
\]
记 $V_y=\Omega_y/|p_y|^{3/2}$。在 $|V_y|\le M$ 部分，$|p'_y|\le 2M\epsilon^{3/2}$，并且 $\mathbb P_A\{|p_y|\le\epsilon\}\le C_A\epsilon$ 对 $y\in[0,1]$ 一致成立，故贡献至多 $C_A M\epsilon^{5/2}$。在 $|V_y|>M$ 部分用 $d\mathbb P_A\le 3\alpha^{-2}d\mathfrak m$，由条件律知贡献至多
\[
 \frac6{\alpha^2}
 \int_{|p|\le\epsilon} |p|^{3/2}\frac{dp}{2\pi p^2}
 \int_{|v|>M}|v|d\mathcal L_*(v)
 \le C_A\sqrt\epsilon \int_{|v|>M}|v|d\mathcal L_*(v).
\]
取 $M=c_0\epsilon^{-3/2}$，$c_0>0$ 小到使第一部分至多为 $d\epsilon$。于是尾部一阶矩至少为常数乘 $\sqrt\epsilon$，得到 (4a) 的第一式。若 $4/3$ 阶矩有限，则 $M^{1/3}\int_{|v|>M}|v|d\mathcal L_*(v)\to0$，矛盾。这个论证还给出 $\limsup_{M\to\infty}M^{4/3}\mathcal L_*\{|v|>M\}>0$，因为否则用尾积分公式就有 $\int_{|v|>M}|v|d\mathcal L_*=o(M^{-1/3})$。

## 路径的可积性

由[轨道正则性](path.md)式 (2)，对长为 $T$ 的区间 $I$ 和 $L>0$，
\[
 \mathfrak m\{\sup_{y\in I}|p_y|>L\}
 \le C\big(L^{-1}+T L^{-1/2}\big).
 \tag{5}
\]
以下一切路径事件可在局部一致拓扑的连续函数空间上定义。固定快度处的边缘无零原子，Fubini 还给出几乎每条路径的零点集长为零。

对于正标签 $A=(\alpha,\beta)$，用[快度过程](rapidity-process.md)式 (2)、(4) 的概率 $\mathbb P_A$。可取可数多个这样的概率覆盖 $\mathfrak m$ 的零测判断。事实上，令 $\xi_n\downarrow0$，若某事件在各 $\mathbb P_{(\xi_n,0)}$ 下均为零，则该事件上所有 $Z_{\xi_n,0}=1$ 几乎处处。由该文式 (14) 取 $t=1$ 得事件上 $e^{ip_0}=1$ 几乎处处，而这一集合本身的 $\mathfrak m$ 测度为零。

取 $T=2^n$，$I_T=[T,2T]\cup[-2T,-T]$。由 (5) 及可和性，对 $\mathfrak m$ 几乎所有路径，充分大的 $n$ 均有 $\sup_{I_T}|p|\le T^3$。对任意 $4/5<q<1$，在每个固定 $\mathbb P_A$ 下，$p_y$ 是尺度 $1/(\alpha^2+(y-\beta)^2)$ 的中心 Cauchy 变量，所以
\[
 \mathbb E_A\sum_{n\ge1} T^{3(1-q)}\int_{I_T}|p_y|^qdy
 \le C_{A,q}\sum_{n\ge1} T^{4-5q}<\infty .
\]
这给出 $R=\int_{\mathbb R}|p_y|dy<\infty$，先对每个 $\mathbb P_A$ 成立，再按上述可数覆盖传回 $\mathfrak m$。连续性和 $p_0\ne0$ 给 $R>0$。

另由正锥特征函数，$\int_{-L}^L p_y\,dy$ 在 $\mathbb P_A$ 下是尺度 $\int_{-L}^L(\alpha^2+(y-\beta)^2)^{-1}dy$ 的中心 Cauchy 变量。先在有限区间取正权 Riemann 和，再用绝对可积性令 $L\to\infty$，得到全线积分仍为中心 Cauchy 变量，尺度 $\pi/\alpha$。因此 $\int p_y\,dy\ne0$ 在 $\mathfrak m$ 下几乎处处成立。

## 平移与膨胀的分解

令 $u$ 是 $|p_y|dy/R$ 的中位点。因路径零点集长为零，中位点唯一。写 $\phi(t)=R^{-2}p_{u+t/R}$，得到可测、可逆的坐标变换，且 $\int|\phi|=1$。在[快度过程](rapidity-process.md)式 (13) 中，平移把 $u$ 变为 $u-h$，膨胀把 $(R,u)$ 变为 $(cR,u/c)$，两者均保持 $\phi$。这些等式在连续路径空间上由可数坐标确定。

说明测度分解时无需预设 $R,u$ 的矩形有有限测度。记新坐标的测度为 $\mu$。取非负积分为一的函数 $g$，对任意非负可测 $F$，由 Tonelli 和平移不变性，
\[
 \begin{aligned}
 \int F\,d\mu
 &=\int db\int g(u+b)F(R,u,\phi)\,d\mu\\
 &=\int g(u)\left(\int F(R,u-b,\phi)\,db\right)d\mu .
 \end{aligned}
\]
故 $\mu=du\,\lambda(dR,d\phi)$，其中 $\lambda$ 由 $g(u)d\mu$ 推前。膨胀后总测度乘 $c^2$，$du$ 的推前贡献 $c$，故 $(R,\phi)\mapsto(cR,\phi)$ 把 $\lambda$ 变为 $c\lambda$。于是 $R\,d\lambda$ 在 $\log R$ 上平移不变。用同一积分论证得 $\lambda=R^{-2}dR\,\eta(d\phi)$。

在 $\{|p_0|>1\}$ 上，代换 $t=-Ru$ 给
\[
 \frac1\pi
 =\int\eta(d\phi)\int dt\int_0^\infty
   \frac{\mathbf1_{\{R^2|\phi(t)|>1\}}}{R^3}\,dR
 =\frac{\eta(1)}2 .
\]
这给出 (1)，$H=(\pi/2)\eta$。同一计算中插入 $-p'_0/(2|p_0|^{3/2})$ 的任意有界可测函数即得 (2)。此处固定点的导数可由平移不变性及 Fubini 确认为几乎处处存在，和 $\Omega_0$ 的对应也可先在几乎处处的 $y$ 处用平移计算。因为 $\int p_y\,dy=R s(\phi)$，已得 (3) 的第一式。

## 正权的精确边缘

对任意紧支有限正测度 $\gamma$，置 $P_\gamma=\int p_y\,d\gamma(y)$。有
\[
 \boxed{\displaystyle
 \mathfrak m\{|P_\gamma|>a\}=\frac{\gamma(\mathbb R)}{\pi a},
 \qquad a>0 .}
 \tag{6}
\]
先令 $\gamma=\sum_{j=1}^m c_j\delta_{y_j}$，$c_j\ge0$。对任意 $\theta\ge0$，取 $n_j=\lfloor N\theta c_j\rfloor$。按[载体共谱](cayley.md)式 (2) 及同切口乘积迹，正向序列的位移向量是各个不同槽的归一基本自旋之和，故
\[
 \int\left|1-\prod_j U_{(1,\sqrt N\,y_j)}^{n_j}\right|^2d\rho_N
 =\frac{\sum_j n_j}{N}.
\]
左边被积函数不超过 $C_{\gamma,\theta}\sum_j w_*(p_{y_j}^{(N)})$，其中 $w_*(v)=v^2/(1+v^2)$，由乘积望远镜即可。每个锚点的这个权都给出有限测度弱收敛。除以上述权之和后，比值一致有界，在 $\mathbb R^m\setminus\{0\}$ 上局部一致收敛，且原点是极限加权测度的零集。因此
\[
 \int(1-\cos(\theta P_\gamma))d\mathfrak m
 =\frac{|\theta|}{2}\gamma(\mathbb R).
\]
该恒等式决定去掉零点后的对称边缘为 $\gamma(\mathbb R)\,dv/(2\pi v^2)$。具体地，$\min(1,P_\gamma^2)$ 可积，由各坐标边缘和有限和估计得到。对支撑离开零点的偶光滑紧支测试，Fourier 反演时用 $\cos(\theta v)-1$ 替换 $\cos(\theta v)$，绝对交换由上式和测试的快速衰减保证。实变量共同变号不变性给对称性。

一般 $\gamma$ 取总质量不变且支撑在同一紧区间 $I$ 的正原子逼近。对连续路径，$P_\gamma$ 逐点收敛。对任何固定 $a>0$，当测试支撑在 $|P_\gamma|>a$ 时，全体逼近均由 $\sup_I|p|>a/\gamma(\mathbb R)$ 的指示函数乘常数控制，依 (5) 可积。零测度情形单独显然。这把离零的边缘公式传给 $\gamma$，即得 (6)。

## 连续权的大值尾

取 $0\le f\le1$ 连续，支撑在 $[-1,1]$，积分严格为正。用 (1) 对 $\gamma=f(y)dy$ 计算 (6)，设 $r=a/R$，
\[
 \frac{\int f}{\pi}
 =a\,\mathfrak m\{|P_\gamma|>a\}
 =\frac2\pi\int H(d\phi)\int_0^1 dr\int_{\mathbb R}du\,
  \mathbf1_{\{|\int\phi(x)f(u+rx/a)\,dx|>r\}} .
 \tag{7}
\]
上限取一用到 $\int|\phi|=1$。固定 $\phi,u,r$ 时积分趋于 $s(\phi) f(u)$。等号边界对 $dr$ 为零，所以 $|u|\le5$ 上可以直接传极限，得到 $(2/\pi)(\int |s|dH)\int f$。

下面控制无界的 $u$。固定 $\phi$，令 $d\kappa=|\phi(x)|dx$。在 $2^{-n-1}<r\le2^{-n}$，$n\ge0$，若 (7) 中的事件成立，则区间
\[
 J=\frac a r[-u-1,-u+1]
\]
有 $\kappa(J)>2^{-n-1}$。把实线按 $a2^n$ 等长分格，零点为固定格点。$J$ 长度不超过 $4a2^n$，所以至少一个与 $J$ 相交的格 $I$ 有 $\kappa(I)>c2^{-n}$，绝对常数 $c>0$。若 $|u|>5$，这些格均在 $|x|\ge a$ 中。

对固定 $r$ 和格 $I$，允许 $J$ 与 $I$ 相交的 $u$ 区间长至多 $2+r2^n\le3$。因此 $|u|>5$ 的二重积分至多为
\[
 C\sum_{n\ge0}\ \sum_{\substack{I\text{ 为第 }n\text{ 层格}\\
                   I\subset\{|x|\ge a\},\ \kappa(I)>c2^{-n}}} 2^{-n}
 \ \le\ C'\kappa\{|x|\ge a\}.
\]
最后一步把每项改写成 $\int_I 2^{-n}/\kappa(I)\,d\kappa(x)$。固定 $x$ 所在的格随 $n$ 嵌套增大，首次命中后的比值从至多 $1/c$ 开始每步至少减半。故总和有上述界，即使某些后续格离开限制区也不影响估计。右侧随 $a\to\infty$ 逐点趋零且有常数上界，故对 $H$ 取平均也趋零。将这一结论用于 (7) 即得 (3) 的第二式。

由 $0<|s|\le1$ 几乎处处和 $\mathbb E_H|s|=1/2$，有 $H\{|s|<1\}>1/2$。绝对面积为一的连续函数在 $|s|<1$ 时必同时取正负值，因而有内部零点。

## 频率的截断方差

对 $H$ 几乎所有 $\phi$，设
\[
 \tau(t)=\int_{-\infty}^t|\phi(x)|dx,\qquad
 h(\tau)=\sqrt{|\phi(t(\tau))|},\qquad 0<\tau<1.
\]
路径零点集长为零，故 $\tau$ 严格增加，在有限 $t$ 区间上的逆变换满足 $dt=d\tau/h^2$。精确地，对任意有限 $b<d$，换元给
\[
 \int_{\tau(b)}^{\tau(d)} \frac{d\tau}{h(\tau)^2}=d-b .
 \tag{8}
\]
$h$ 在 $h>0$ 上局部绝对连续，且几乎处处
\[
 |h'(\tau)|=\frac{|\phi'(t(\tau))|}{2|\phi(t(\tau))|^{3/2}} .
\]
零点的像集 $\{\tau(t):\phi(t)=0\}$ 长为零，故由 (2)
\[
 \int H(d\phi)\int_0^1 |h'|^{q_*}d\tau
 =\int |v|^{q_*}d\mathcal L_*(v)<\infty .
\]
这里 $h$ 也在整个 $(0,1)$ 绝对连续。事实上在每个正值分支先对导数积分，再用连续性传到分支端点。跨零点的区间按首尾两个分支估计，仍有 $|h(\tau_2)-h(\tau_1)|\le\int_{\tau_1}^{\tau_2}|h'|d\tau$。两端极限因而存在，由 $\int|\phi|=1$ 均为零。

对有内部零点且满足以上正则性的波形，固定紧区间 $J\subset(0,1)$，其中 $h$ 从零达到某一正值。取小于该值的 $h_0>0$，$M>1$，$\delta=M^{1-q_*}<h_0$。沿路径积分截断后的 $\log h$，有
\[
 \log(h_0/\delta)
 \le \int_{J\cap\{\delta<h<h_0\}}\frac{|h'|}{h}d\tau .
\]
右端 $|h'|>M$ 部分至多为 $\delta^{-1}M^{1-q_*}\int_0^1 |h'|^{q_*}d\tau$，与 $M$ 无关。其余部分至多为
\[
 \left(\int_0^1 \mathbf1_{\{|h'|\le M\}}|h'|^2d\tau\right)^{1/2}
 \left(\int_{J\cap\{0<h<h_0\}}h^{-2}d\tau\right)^{1/2}.
\]
由 (8)，第二因子随 $h_0\downarrow0$ 趋零。先除以 $\log M$ 再令 $M\to\infty$，最后取 $h_0\downarrow0$，得到第一因子除以 $\log M$ 趋于无穷。这样的波形有正 $H$ 概率，对平方应用 Fatou 引理和 (2) 即得 (4)。对数平方加权的发散由 $\log(e+|v|)\le\log(e+M)$ 在截断区间上直接推出。

这些结论说明仅从轨道绝对连续出发无法排除过零。内部零点在此过程下确实出现，式 (4) 仍允许多种不同的高频尾，无法单独判定[时间极限](limit.md)式 (8)。
