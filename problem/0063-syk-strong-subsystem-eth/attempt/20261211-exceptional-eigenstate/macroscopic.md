# 宏观二次极化的一致消失

**结论**　对 [#63](../../problem.md) 的四次模型，以指数高概率，在物理半宽 $c/\log N$ 的所有能窗内，任意相干叠加的单粒子偏差矩阵，其迹范数除以 $N$ 后一致趋零。允许在选态之后再优化整个 Majorana 正交基。证明用[反对易子方程的四次转移界](retarded.md)，在两次高斯求和之间分别追踪列方差与行方差。结论容许少数方向有常数偏差，原题的固定局部趋零仍待证。

## 陈述

在整个自旋空间使用 $h=\sqrt N H/4$、$\alpha_t(A)=e^{\mathrm i th}Ae^{-\mathrm i th}$。对实斜对称矩阵 $B$ 定义

$$
 Q(B)=\frac{\mathrm i}{N}\sum_{i<j} B_{ij}\gamma_i\gamma_j,\qquad
 F_T(B)=\left\|\frac1T\int_0^T \alpha_t(Q(B)^2)\,dt\right\|^{1/2}.
$$

本文 $Q$ 含 $1/N$，与 [bootstrap.md](bootstrap.md) 中的归一化不同。无下标范数均为算符范数。存在常数 $c,c_0,C>0$，使对 $T=c_0\log N$，以至少 $1-Ce^{-cN}$ 的概率，

$$
 \boxed{\quad
 \sup_{B^{\mathsf T}=-B,\ \|B\|\le1} F_T(B)
 \le \frac{C}{(\log(2+T))^{1/4}} .
 \quad}
 \tag{1}
$$

$F_T$ 是线性映射 $B\mapsto [\psi\mapsto (\alpha_t(Q(B))\psi)_{0\le t\le T}]$ 的算符范数，输出的时间测度是 $dt/T$。特别地它有三角不等式。记 $P=\mathbf1_{[E-b,E+b]}(h)$，同一事件上对任意 $E\in\mathbb R$ 和 $bT\le1$，

$$
 \boxed{\quad
 \sup_{\|B\|\le1,\ B^{\mathsf T}=-B}\|P Q(B)P\|
 \le \frac{C}{(\log(2+T))^{1/4}} .
 \quad}
 \tag{2}
$$

对任意支撑在该窗的态 $\omega$，定义实斜对称矩阵 $S_{ij}=\omega(\mathrm i\gamma_i\gamma_j)$（$i\ne j$），$S_{ii}=0$。则

$$
 \boxed{\quad
 \frac{\|S\|_{\rm F}^2}N\le\frac{\|S\|_{\rm tr}}N
 \le \frac{C}{(\log\log N)^{1/4}} .
 \quad}
 \tag{3}
$$

这里分别用未归一化 Frobenius 范数和奇异值之和。确实 $I-\mathrm i S$ 是 Majorana 的 Gram 矩阵，半正定且其复共轭也半正定，所以 $\|S\|\le1$。而 $\sup_B |\omega(Q(B))|=\|S\|_{\rm tr}/(2N)$，可用实斜对称标准形直接取到。结论也适用于所有平稳态，因为可以对不同能量的态取凸组合。

## 矩形高斯列的两侧方差

设 $X=\sum_i x_i A_i$ 是矩形矩阵，定义域维数为 $D$，$x_i$ 独立标准实高斯。给定两侧方差上界

$$
 \sum_i A_i^\ast A_i\preceq u I,\qquad
 \sum_i A_i A_i^\ast\preceq v I,\qquad 0<u\le v .
$$

令 $Z=X^\ast X$。对每个整数 $p\ge2$，

$$
 \boxed{\quad
 (\mathbb E\|X\|^{2p})^{1/p}
 \le D^{1/p}\left(u+2\sum_{j=1}^{p-1}
         v^{j/(p-1)}u^{1-j/(p-1)}\right).
 \quad}
 \tag{4}
$$

特别地，括号内至多 $C v(1+p/\log(2+v/u))$。这个对数因子是下面使上界趋零的关键。

**证明**　从 $\operatorname{Tr} Z^p=\sum_i x_i\operatorname{Tr}(A_i^\ast X Z^{p-1})$ 分部积分。导数作用在第一个 $X$ 上的贡献至多 $u\,\mathbb E\operatorname{Tr} Z^{p-1}$。余项对 $a,b\ge0$、$a+b=p-2$ 求和，来自 $\partial_i Z=A_i^\ast X+X^\ast A_i$。其中第二项给出

$$
 T_{ab}=\sum_i\operatorname{Tr}
     \big(A_i^\ast(XX^\ast)^{a+1} A_i Z^b\big).
$$

第一项给出 $\sum_i\operatorname{Tr}(A_i^\ast X Z^a A_i^\ast X Z^b)$，绝对值至多 $(T_{ab}+T_{ba})/2$，这是对 $Z^{b/2}A_i^\ast X Z^{a/2}$ 及交换 $a,b$ 后的矩阵作 Hilbert–Schmidt 内积估计。于是两项对全部位置的总贡献至多 $2\sum_{a+b=p-2}\mathbb E T_{ab}$。

在左右奇异向量基中，以 $\sum_i |(A_i)_{jk}|^2$ 作非负权，对两个奇异值幂用 Hölder 不等式，得到

$$
 \begin{aligned}
 T_{ab}
 &\le \left(\sum_i\operatorname{Tr}(A_i A_i^\ast(XX^\ast)^{p-1})\right)^{(a+1)/(p-1)}
       \left(\sum_i\operatorname{Tr}(A_i^\ast A_i Z^{p-1})\right)^{b/(p-1)} \\
 &\le v^{(a+1)/(p-1)}u^{b/(p-1)}\operatorname{Tr} Z^{p-1}.
 \end{aligned}
$$

$b=0$ 时直接用第一因子。最后用 $\mathbb E\operatorname{Tr} Z^{p-1}\le D^{1/p}(\mathbb E\operatorname{Tr} Z^p)^{1-1/p}$ 得 (4)。若 $v/u\ge2$，按等比数列求和至多付 $1+(p-1)/\log(v/u)$，其余情况逐项取上界 $v$ 即可。

## 两次高斯求和

以下先给定一个满足 [retarded.md (2)](retarded.md) 的样本。记 $n_2=\binom N2$，用 $I,J$ 表示二元组，$\Gamma_{\{i,j\}}=\mathrm i\gamma_i\gamma_j$（$i<j$）。定义自伴矩阵

$$
 C_{IJ}=\frac1{2T}\int_0^T\alpha_t(\Gamma_I\Gamma_J+\Gamma_J\Gamma_I)\,dt.
$$

有 $C_{IJ}=C_{JI}$、$C_{II}=I_{\rm spin}$。两个标号对只交一根时为零，不交时为一个四次单项式时间均值乘符号。因此

$$
 \left\|\sum_{I,J} C_{IJ}^2\right\|
 \le n_2+6\binom N4(4/T+N^{-a})\le C_1 N^4/T,
 \qquad \|[C_{IJ}]_{I,J}\|\le n_2 .
 \tag{5}
$$

第二个估计只用每块范数至多一。两个估计的差异不能在求高斯矩之前抹去。

取独立于样本的标准实高斯 $x_J$。令 $X$ 为从自旋空间到 $n_2$ 份自旋空间直和的列算符，第 $I$ 个分量为 $X_I=\sum_J x_J C_{IJ}$。其列方差为 (5) 第一式的平方和矩阵，行方差为块矩阵 $[C_{IJ}][C_{IJ}]^\ast$。故 (4) 可取 $u=C_1N^4/T$ 和 $v=C_2N^4$，其中 $C_2\ge\max(C_1,1)$。取 $p=N$，定义域维数 $D=2^{N/2}$，得到

$$
 \mathbb E_x\|X\|\le C N^2\sqrt{N/\log(2+T)} .
 \tag{6}
$$

再取独立副本 $y_I$，给定 $x$。因为 $X_I$ 自伴，$\|\sum_I X_I^2\|=\|X\|^2$。用 (4) 的两侧等方差情形，

$$
 \mathbb E_y\left\|\sum_I y_I X_I\right\|\le C\sqrt N\,\|X\|.
$$

设 $Z(x)=\sum_{I,J} x_I x_J C_{IJ}$。由 Jensen 不等式，$\mathbb E\|Z(x)-\mathbb E Z(x)\|\le \mathbb E\|Z(x)-Z(y)\|$。将 $x,y$ 同时换成 $(x+y)/\sqrt2,(x-y)/\sqrt2$，利用 $C_{IJ}=C_{JI}$，右侧恰是 $2\mathbb E\|\sum_I y_I X_I\|$。又 $\mathbb E Z(x)=n_2 I_{\rm spin}$，故

$$
 \mathbb E_x\|Z(x)\|\le C N^3/\sqrt{\log(2+T)} .
 \tag{7}
$$

令实斜对称高斯矩阵 $B_x$ 在上三角有独立元 $x_{\{i,j\}}/\sqrt N$。按定义 $F_T(B_x)^2=N^{-3}\|Z(x)\|$，于是 (7) 给

$$
 \mathbb E_x F_T(B_x)\le C(\log(2+T))^{-1/4}.
 \tag{8}
$$

这只是对高斯方向取平均。不能在 (8) 左侧直接改成对全部确定方向取上确界。

## 从随机方向到每个确定方向

$\|Q(B)\|\le \|B\|/2$，由实斜对称标准形即得。$B_x$ 的算符范数二阶矩一致有界，可在实单位球取半径 $1/4$ 的网，对每个双线性型 $u^\mathsf T B_x v$ 用方差至多 $1/N$ 的高斯尾界。因此在 (8) 除去的坏样本上也有 $\mathbb E_x F_T(B_x)\le C$。令 $\mathcal F(B)=\mathbb E_g F_T(B)$，其中 $g$ 表示原四次样本。由 (8) 及其指数高概率事件，

$$
 \mathbb E_x\mathcal F(B_x)\le C(\log(2+T))^{-1/4}.
 \tag{9}
$$

在全自旋空间上每次实正交变换都由 Clifford 自同构实施，且四形式的系数律不变，所以 $\mathcal F$ 在正交共轭下不变。这里使用全空间，可允许行列式为负的变换。令 $J_0$ 由 $N/2$ 个相同的标准二阶斜对称块组成。任一实斜对称收缩都属于 $J_0$ 的正交共轭轨道的凸包。确实，标准形的参数都在 $[0,1]$，把每个参数写成随机正负号的均值即可。因此 $\mathcal F(B)\le\mathcal F(J_0)$。

对 $B_x$ 的标准形，把非负块参数随机置换再取均值，由凸性有

$$
 \mathcal F(B_x)\ge \frac{\|B_x\|_{\rm tr}}N\,\mathcal F(J_0).
$$

又 $\|B_x\|_{\rm tr}\ge\|B_x\|_{\rm F}^2/\|B_x\|$。由卡方分布及上面的网估计，$\|B_x\|_{\rm F}^2\ge cN$ 和 $\|B_x\|\le C$ 同时成立的概率有固定正下界。故 $\mathbb E_x \|B_x\|_{\rm tr}/N\ge c$。由 (9) 得对每个确定的实斜对称收缩 $B$，

$$
 \mathcal F(B)\le C(\log(2+T))^{-1/4}.
 \tag{10}
$$

## 同时性所需的集中

以下给出在原四次高斯变量上的 Lipschitz 界，只要求比较的两个样本中有一个满足条带估计。用 $F_T(B;g)$ 显式标出样本。记 $h(g)$ 为 [retarded.md](retarded.md) 的物理 Hamiltonian，令

$$
 \Gamma(v)=\sum_{|I|=4}v_I\gamma_I,\qquad
 h(v)=-\frac{\Gamma(v)}{2\sqrt{\binom{N-1}3}},\qquad |v|_2=1 .
$$

四次纯态权界给 $\|\Gamma(v)\|\le C N$，见 [time.md (5)](time.md)。假设 $g$ 属于 [retarded.md 的条带事件](retarded.md)。对 $0\le t\le T$，可同时将所有 $\alpha_t^g(\gamma_I)$ 以最高阶

$$
 l\le C e^{C T}\log N
$$

的 Clifford 多项式逼近，单项误差 $O(N^{-6})$。这是因为 [retarded.md (5)](retarded.md) 中第 $k$ 个系数范数至多 $16$、最高阶至多 $4+2k$，且 $1-|\tanh(\pi t/(4\rho))|\ge c e^{-C T}$。按几何尾项求和即得，$c_0$ 取充分小的固定正数。故 $Y=\alpha_t^g(\Gamma(v))$ 可写为 $Y_{\le l}+Y_{\rm err}$，其中

$$
 \|Y_{\rm err}\|\le C N^{-4},\qquad \|Y_{\le l}\|\le C N.
$$

前一式用 $\|v\|_1\le\sqrt{\binom N4}$，后一式用的是原算符的实时间范数。

若 $B$ 在 $J_0$ 的共轭轨道中，沿 $NQ(B)$ 共轭，每个 Majorana 都只产生频率 $\pm2$，可由逐对旋转直接检查。故共轭 $Y_{\le l}$ 得到最高次数至多 $2l$ 的三角多项式。对每个单位向量矩阵元用三角 Bernstein 不等式，以全算符范数作圆周上界，得到

$$
 \|[Q(B),Y_{\le l}]\|\le (2l/N)\|Y_{\le l}\| .
$$

由凸包表示，对所有斜对称收缩也成立。加回误差并除以物理归一化系数，得到

$$
 \sup_{\|B\|\le1,\ 0\le t\le T}
       \|[Q(B),\alpha_t^g(h(v))]\|
 \le C e^{CT}N^{-3/2}\log N.
 \tag{11}
$$

同一证明适用于负时间。对任意另一实样本 $g'$，由 Duhamel 公式

$$
 \alpha_t^{g'}Q(B)-\alpha_t^g Q(B)
 =\mathrm i\int_0^t\alpha_s^{g'}
     \big([h(g'-g),\alpha_{t-s}^g Q(B)]\big)\,ds .
$$

外层和内层均为实时间演化，把内层反向共轭就可用 (11)。由 $F_T$ 的列范数表示，

$$
 |F_T(B;g')-F_T(B;g)|
 \le L_N |g'-g|_2,\qquad
 L_N=C e^{C T}N^{-3/2}\log N .
 \tag{12}
$$

无需沿两样本间的线段保持条带估计。

令 $\eta=(\log(2+T))^{-1/4}$。固定 $B$。由 (10) 和 Markov 不等式，$F_T(B;g)\le C'\eta$ 且满足条带估计的样本集有高斯概率至少 $1/2$。若某个样本 $g'$ 满足 $F_T(B;g')>(C'+1)\eta$，由 (12) 它到该集合的距离至少为 $\eta/L_N$。标准高斯等周不等式给出

$$
 \Pr\{F_T(B;g')>(C'+1)\eta\}
 \le \exp(-c\eta^2/L_N^2).
 \tag{13}
$$

可固定 $c_0>0$ 足够小，使 (13) 中的指数绝对值至少为 $N^{9/4}$，并保持 (5) 使用的时间范围。实斜对称矩阵单位球在算符范数下有半径 $1/2$、大小至多 $5^{N(N-1)/2}$ 的网。对网求并，再用 $F_T$ 的三角不等式，连续球上的上界至多再付因子二。这证明了 (1)。此处不存在需随网重复支付的 $e^{-cN}$ 失败项，条带事件只用于确定每个网点的起始集合。

## 回到谱窗

由 Cauchy–Schwarz，

$$
 \left\|\frac1T\int_0^T \alpha_t(Q(B))\,dt\right\|\le F_T(B).
$$

压缩到 $\operatorname{ran}P$，记 $\mathcal L X=[(h-E)P,X]$ 在这个空间的算符上作用，则 $\|\mathcal L\|\le2b$。压缩后的平均为 $e^{\mathrm iT\mathcal L/2}\operatorname{sinc}(T\mathcal L/2)(P Q(B)P)$，其中 $\operatorname{sinc}(z)=\sin(z)/z$。实时间共轭保范数，$1/\operatorname{sinc}(z)$ 的幂级数在 $|z|\le1$ 绝对收敛。故 $bT\le1$ 时可在算符范数下以固定常数反演该平均，得到 (2)。这一步不依赖窗口内的态数。

例如任给 $r$ 对互不相交的正交方向，均允许依赖样本和所选初态，令 $b_j$ 为相应二次单项式的期望。由 (3) 得 $\sum_{j=1}^r|b_j|\le C N(\log\log N)^{-1/4}$。这排除了任意正比例数目的模式同时保有固定极化，仍然允许一个或次线性多个极化方向。特别地，(3) 不能直接推出 [#63](../../problem.md)。
