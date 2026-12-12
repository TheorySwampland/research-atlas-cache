# 加权延拓中的奇谱和式

**结论与层级**　[ising.md](ising.md) 的能量外态和式 (14) 与归一化 (15) 可以从局域加权延拓的体内正则对易关系推出。本节给出这一替代证明。只在延拓内部使用等时对易，边界极限另证。这样避开了直接交换长程场方程与红外极限的问题。存在具有下列性质的延拓、长程分支的球面匹配以及跨分支维数和谱隙仍是短程 Ising 应用的物理输入。

## 延拓与假设

沿用 $1/2<x<3/4$，$s=3-2x$，$y=3-x$，$S=4\pi$，$G(z)=|z|^{-2x}$，$\varphi=\sqrt R\,\phi$，$\phi$ 两点单位归一。令

$$
\kappa=\frac{\Gamma(x)}{2\pi^{3/2}\Gamma(1-s/2)},\qquad
w(\theta)=\sin^{1-s}\theta\cos^2\theta,
\qquad 0<\theta<\pi/2.
$$

考虑四维半空间 $(z,\xi)\in\mathbb R^3\times\mathbb R_+$ 上的 Caffarelli–Silvestre 延拓，体作用量为 $\frac\kappa2\int d^3z\,d\xi\,\xi^{1-s}(\nabla\Psi)^2$，相互作用在 $\xi=0$。长程模型的这种写法参见 [Paulos 等，arXiv:1509.00008v3](https://arxiv.org/abs/1509.00008v3) 的 Caffarelli–Silvestre 小节。边界动能的傅里叶系数为 $\kappa 2^{1-s}\Gamma(1-s/2)|p|^s/\Gamma(s/2)=|p|^s/c(x)$，正好使无相互作用边界协方差为 $G$。这个系数由半空间衰减解 $2^{1-s/2}u^{s/2}K_{s/2}(u)/\Gamma(s/2)$，$u=|p|\xi$，在 $u=0$ 的加权外法向导数得到，$K_{s/2}$ 在此为修正贝塞尔函数。

令 $(z,\xi)=e^t(n\cos\theta,\sin\theta)$，$n\in S^2$，$\Phi=e^{xt}\Psi$。代回体作用量，在丢掉径向时间全导数后，圆柱的动能权重为 $\kappa w$，质量平方为 $x^2$。只讨论对 $n$ 平均的标量扇区，平均带 $1/S$。以 $|A\rangle$ 为单位归一的旋转标量外态，能量 $0\le a<y$。能量正交基记作 $|j\rangle$，$E_j\ge0$，$\omega_j=E_j-a$，简并态分开计。写

$$
F_j(\theta)=\langle j|\bar\Phi(0,\theta)|A\rangle,
\qquad \langle f,g\rangle_w=\int_0^{\pi/2} w(\theta)\overline{f(\theta)}g(\theta)\,d\theta.
$$

使用以下明确假设。

* 体内自由场方程成立，且 $F_j$ 在 $\pi/2$ 正则，因而
  $$
  L F_j=\omega_j^2 F_j,\qquad L=-w^{-1}\partial_\theta w\partial_\theta+x^2.
  \tag{A}
  $$
  $F_j(0)$ 为边界算符 $\bar\varphi$ 对应矩阵元。通量 $X=\kappa\lim_{\theta\downarrow0}w\partial_\theta\Phi$ 在标量平均后给出 $\bar X$ 的矩阵元。假设 $\varphi,X$ 是边界共形标量，维数分别为 $x,y$。
* 谱离散且有限能量下只有有限多态。对紧支撑于开区间的光滑实函数 $f$，有正则等时对易的能量展开
  $$
  \sum_j 2\omega_j |\langle f,F_j\rangle_w|^2=\frac1{\kappa S}\|f\|_w^2.
  \tag{B}
  $$
  其来源为 $\langle A|[\bar\Phi[f],[H,\bar\Phi[f]]]|A\rangle$，其中 $\bar\Phi[f]=\int w f\bar\Phi$，$H$ 是径向哈密顿量。这里仅要求体内涂抹场满足 (B)，容许 $\omega_j<0$ 的有限多项。

以下从 (A)、(B) 导出边界恒等式。把这两条当作能量展开假设，就无需先定义未涂抹场的等时乘积。它们不属于 Atlas 对一般局域三维理论的公理。

## 最低 Dirichlet 模

取 $f_D(\theta)=\sin^s\theta$，有 $L f_D=y^2 f_D$，$w f_D'=s\cos^3\theta$。记

$$
I_D=\|f_D\|_w^2=\tfrac12 B(1+s/2,3/2),\quad
q_j=\sqrt{\kappa S/I_D}\,\langle f_D,F_j\rangle_w,\qquad
g=s\sqrt{\kappa S/I_D}.
$$

这里 $B$ 表示欧拉贝塔函数。解在 $\theta=0$ 的两个分支分别是 $1+O(\theta^2)$ 和 $\theta^s(1+O(\theta^2))$，故 $F_j\in L^2(w)$ 且 $wF_j'$ 有有限极限。Green 恒等式给出

$$
(y^2-\omega_j^2)q_j=g F_j(0).
\tag{C}
$$

符号来自上端的零边界项和下端的 $w f_D'F_j\to s F_j(0)$。因此 $\omega_j=y$ 时边界场矩阵元必为零。由于 $a<y$，$\omega_j=-y$ 不可能。把 (B) 中有限多负项移到右边，正频系数映射为 $L^2(w)$ 到 $\ell^2$ 的有界映射，故可由稠密性代入 $f_D$。极化后得

$$
\sum_j 2\omega_j|q_j|^2=1,\qquad
\sum_j 2\omega_j\Re(\overline{q_j} F_j(\theta))=\frac{f_D(\theta)}{\sqrt{\kappa S I_D}}.
\tag{D}
$$

第二式暂为开区间上的弱恒等式。下段证明其在 $\theta=0$ 也成立。

## 边界换序

对大正频 $\omega_j$，设 $\lambda_j^2=\omega_j^2-x^2\ge1$，定义

$$
M_j(\theta)=|F_j|^2+|F_j'|^2/\lambda_j^2.
$$

(A) 给出 $M_j'=-2(w'/w)|F_j'|^2/\lambda_j^2\ge0$，用到 $s>1$。固定内点 $\theta_*$，在包含该点的任意固定内部紧区间上，$0\le M_j'\le C M_j$，所以 $M_j$ 与 $M_j(\theta_*)$ 一致可比。选非负光滑内点截断 $\eta$，在 $\theta_*$ 的邻域等于一。下列估计的常数可依赖截断和固定区间，却与大频率无关：

$$
\|\eta F_j\|_{L^2}^2\ge c M_j(\theta_*),\qquad
\|\eta F_j\|_{H^1}^2\le C\lambda_j^2 M_j(\theta_*).
\tag{E}
$$

第二式直接成立。对第一式，取更小的截断 $\rho$，支撑在 $\eta=1$ 的区间并在更小的邻域为一。以 $\rho^2\overline F_j$ 乘 $-(wF_j')'=\lambda_j^2 w F_j$ 积分，吸收交叉项得 $\int\rho^2|F_j'|^2\le C\lambda_j^2\int_{\{\eta=1\}}|F_j|^2$。左侧再除以 $\lambda_j^2$，加上相应的零阶范数，使用内点可比性便得 (E)。

在整个有限区间取普通的实正弦正交基 $e_m$，对 (B) 代 $f=\eta e_m/w$。各 $\|f\|_w$ 一致有界，故乘 $(1+m^2)^{-1}$ 求和得到

$$
\sum_{\omega_j\gg1}\omega_j\|\eta F_j\|_{H^{-1}}^2<\infty,
$$

其中负 Sobolev 范数与 Dirichlet 谱范数等价。由 $\|v\|_{L^2}^2\le\|v\|_{H^{-1}}\|v\|_{H^1_0}$ 及 (E)，

$$
\sum_{\omega_j\gg1}\frac{M_j(\theta_*)}{\omega_j}<\infty.
\tag{F}
$$

由单调性，$\sup_{0\le\theta\le\theta_*}|F_j(\theta)|^2\le M_j(\theta_*)$。再由 (C)，(D) 第二式的第 $j$ 项绝对值在该闭区间上至多为 $C M_j(\theta_*)/\omega_j$。所以级数一致绝对收敛，弱恒等式可延至边界。特别地，边界谱重 $p_j^A=|F_j(0)|^2/R$ 自动满足 $\sum_j p_j^A/(1+E_j)<\infty$（设 $R>0$）。

## 两个矩

把 (C) 代入 (D)，在 $\omega_j=y$ 处跳过已经为零的 $p_j^A$。定义

$$
H_A(z)=\sum_j p_j^A\left(\frac1{\omega_j-z}+\frac1{\omega_j+z}\right).
$$

代入边界式，因 $f_D(0)=0$，得

$$
H_A(y)=0,\qquad
\frac{g^2R}{2y}H_A'(y)+2y\sum_{\omega_j=y}|q_j|^2=1,
\qquad
\frac{g^2}{2y}=-S^2 K_0 .
\tag{G}
$$

最后一式由 $I_D$ 的贝塔函数值和 (1) 的 $K_0$ 直接约去伽马因子。这样 $A=\epsilon$ 给出 [ising.md](ising.md) (14)。$A=\phi$ 且无通量共振给出 (8)。在 $\omega_j=y$ 处，(A) 的上端正则解正比于 $f_D$，所以 $\langle j|\bar X|A\rangle=(g/S) q_j$。以下核对通量两点归一。

### 真空

取 $A=0$ 表示真空，$a=0$。单位归一边界两点函数在圆柱上的平均为 $S^{-1}\int d\Omega\,[2(\cosh t-n\cdot n_0)]^{-x}$。它与 [ising.md](ising.md) (5) 的圆柱逆核卷积给出 $\delta(t)/S$，故 $H_{0}(z)=1/(S k(z))$。这一步只使用已知的两点函数，未对四点函数应用非局域场方程。在 $z=y$ 处，$\mathrm{Res}\, k=-S K_0$，从而 $(g^2/2y)H_0'(y)=1$。由 (G)，

$$
2y\sum_{E_j=y}|q_j|^2=1-R,\qquad
C_X=\sum_{E_j=y}|\langle j|\bar X|0\rangle|^2
=-(1-R)K_0.
\tag{H}
$$

这也推出 $R\le1$。第二式使用 $X$ 为维数 $y$ 的初级态，其在真空上的最低能量投影的模方和就是两点系数。

### 三点

$u=\cos^2\theta$ 使 (A) 成为高斯超几何方程，$\theta=\pi/2$ 的正则解正比于

$$
{}_2F_1((x-\omega_j)/2,(x+\omega_j)/2;3/2;u).
$$

在 $u=1$ 的连接公式给出常数项和 $\sin^s\theta$ 项的系数，分别正比于

$$
\frac{\Gamma(3/2)\Gamma(s/2)}{\Gamma((y-\omega_j)/2)\Gamma((y+\omega_j)/2)},\qquad
\frac{\Gamma(3/2)\Gamma(-s/2)}{\Gamma((x-\omega_j)/2)\Gamma((x+\omega_j)/2)}.
$$

因此在非共振频率，通量系数等于边界值乘 $-k(\omega_j)$。对 $A=\epsilon$、$|j\rangle=|\phi\rangle$，取 $\omega_j=x-a$，代 (H)，得到

$$
\frac{|\lambda_{\phi\chi\epsilon}|^2}{|\lambda_{\phi\phi\epsilon}|^2}
=\frac{R k(a-x)^2}{-(1-R)K_0},
\qquad \chi=X/\sqrt{C_X}.
\tag{I}
$$

这就是 [ising.md](ising.md) (15)。它只要求 $0<R<1$ 且分母的 OPE 系数非零。$R=1$ 的点无需用此比值。

## 允许少量低于阈值的奇谱

以下数值均为有理不等式。令 $t=x-1/2$，$h=3/4$，$x_0=27/50$。在 [ising.md](ising.md) (12)–(20) 的分支、维数、归一化和谱权假设下，用 (A)、(B) 代替带外态的非局域场方程。这里要求外态为真空、$\phi$ 和 $\epsilon$ 时均有这些性质。给出一个放宽奇谱下界的版本，另加两项输入。

* $R$ 在 $[x_0,h]$ 连续，$R(h)=1$。
* $\bar\phi|\phi\rangle$ 在 $E<3$ 只含真空和 $\epsilon$。在三维幺正谱中，如果 $\phi\times\phi$ 只含一个相关偶标量 $\epsilon$，则 $a\ge2x>1$ 保证其第一个标量后代已经高于三，自旋初级态也不能带来能量低于三的标量后代。

把 $\bar\phi|\epsilon\rangle$ 中两族以外的能量下界放宽为

$$
E\ge a+y-\tau,\qquad \tau=\frac{1}{2000}.
\tag{J}
$$

其余维数与谱条件可以只在 $[x_0,h)$ 上几乎处处成立。则仍有 $F_{\rm SR}>F_s-1/320$。证明不需要掌握每个次阈值态的 OPE 系数和个数。

### 以能量差控制谱权

写 $u=a-x$，$r(z)=z/(y^2-z^2)$，$\lambda=\lambda_{\phi\phi\epsilon}$。先在外态 $A=\phi$ 用 (G) 的第一式。真空项为 $2x/(3s)$，$\epsilon$ 项为 $-2\lambda^2 r(u)$，高于三的项非负，所以

$$
\lambda^2r(u)\ge\frac{x}{3s}\ge\frac3{32}.
\tag{K}
$$

再在 $A=\epsilon$ 令 $J$ 为 [ising.md](ising.md) (21) 中的加权遗漏量，即对两族之外满足 $0<\omega_j<y$ 的态求和。将 (C) 代入，得

$$
J=\frac{1}{2g^2 R\lambda^2 r(u)}
\sum_{\rm extra}^{0<\omega_j<y}
2\omega_j (y^2-\omega_j^2)|q_j|^2 .
$$

危险的小分母已经抵消。由 (J)，括号至多为 $2y\tau$。此时唯一负频来自 $E=x$，因为 (J) 排除了其它两族外的负频，且 $x+2>a,\ y>a$。以 (D) 控制全部正频，得到

$$
\sum_{\omega_j>0} 2\omega_j|q_j|^2
=1+\frac{2u g^2 R\lambda^2}{(y^2-u^2)^2}.
$$

这里使用了 (C) 与 $p_x^\epsilon=\lambda^2$。利用 $g^2=192 y b/\pi^2$，

$$
\boxed{bJ\le \tau\left[\frac{\pi^2}{192R\lambda^2r(u)}+\frac{2yb}{y^2-u^2}\right].}
\tag{L}
$$

用 $b\le\pi^2t/8<5/16$、$0<u\le1$、$y\ge9/4$ 和 (K)，可得

$$
R\ge\tfrac18\ \Rightarrow\ bJ<5\tau=\frac1{400},
\qquad
R\ge\tfrac12\ \Rightarrow\ bJ<\tfrac32\tau=\frac3{4000}.
\tag{M}
$$

### 排除小振幅分支

记

$$
D=\frac12-2t,\quad P=D^2(1+D)^2,\quad
U=\frac{\pi^2P}{96},\quad
\rho(t)=\frac{(1-2t/3)(1+t)(1-4t/7)}{(1+2t)^2(1-4t/3)}.
$$

由 [ising.md](ising.md) (16)–(19) 保留 $bV\le\rho U$ 及 $W\le U$ 的差异可得

$$
b(1-R)\le(1-R)(\rho U+bJ)+R U.
\tag{N}
$$

在 $0\le t\le1/4$，$1-\rho\ge3t/2$，在 $0\le t\le2/25$ 还可用 $1-\rho\ge2t$。具体地，以 $B=(1+2t)^2(1-4t/3)$ 乘 $1-\rho-3t/2$ 再除 $t$，结果为 $59/42-94t/21-26t^2/7+8t^3$，舍去最后一项后在 $1/4$ 仍为正。同样处理 $1-\rho-2t$ 得 $19/21-122t/21-64t^2/21+32t^3/3$，前面三项在 $2/25$ 处和为正。

利用 $\tan(\pi t)\ge\pi t$，

$$
b\ge b_-:=\frac{\pi^2t}{8}(1-2t)(1-2t/3)(1-t).
$$

$b_-$、$tP$ 都是正仿射函数的积，在任一闭子区间可取端点的较小值作为下界，理由是对数凹性。对 $tP$ 在 $t=1/4$ 的零值用连续延拓。下面的粗界逐个由端点代值和 $9<\pi^2<10$ 得到。

* 在 $2/25\le t\le1/4$，$b>8/125$ 且 $U<11/500$。若 $R$ 从高斯端连续降到 $1/2$，由 (M)、(N) 取 $R\downarrow1/2$ 的极限会要求 $b/2\le U+3/8000$，矛盾。故全段 $R>1/2$。取极限时只用 $R,b,U$ 的连续性，沿满足谱条件的满测集从右侧趋近最右一次取等点即可。
* 在 $1/25\le t\le2/25$，$2tU>1/400$，且 $U/b\le741027/859648<7/8$。后一分数是 $U/b_-$ 在 $1/25$ 的值，$P$ 递减且该小区间两端 $b_-$ 的较小值在左端。若 $R\ge1/8$，则 (M) 给出 $bJ<(1-\rho)U$，于是 (N) 蕴含 $b(1-R)\le U$。从右区间接入，同样的最右取等点论证排除 $R=1/8$，故全段适用。
* 在 $2/25\le t\le4/25$，$3tU/2>3/4000$。由第一项与 (M)，同样得到 $b(1-R)\le U$。
* 在 $4/25\le t\le1/4$，$U<1/200$，(M)、(N) 先给 $(b-3/4000)(1-R)\le U$，故 $1-R<1/12$。再代回 (N)，得 $b(1-R)\le U+1/16000$。

因此 [ising.md](ising.md) (20) 的自由能损失上界只需附加最后一段的积分误差，

$$
F_s-F_{\rm SR}<
\frac{1907398141}{612500000000}+\frac{9}{1600000}<\frac{1}{320}.
$$

这仍需要控制额外奇谱的位置，(J) 是一个有定量余量的充分条件。它与只假设偶标量维数上界没有逻辑等价关系。

## 体内等时条件与一阶角动量

若有反射正的径向展开，体内另满足普通高斯分布方程，则 (B) 也可由欧氏式获得。具体设 $G_{f,g}(t)=\langle A|\mathrm T\bar\Phi[f](t)\bar\Phi[g](0)|A\rangle$，$G_{Lf,f}$ 在零附近局部可积，且

$$
-G_{f,f}''+G_{Lf,f}=\delta(t)\|f\|_w^2/(S\kappa).
$$

$G_{f,f}$ 是偶函数，方程给出 $G_{f,f}'(0+)=-\|f\|_w^2/(2S\kappa)$。在径向谱中把有限个负频项分离，对正频部分以单调收敛取右导即得 (B)。

[角动量消去式](angular.md) 所需 $j=1$ 的双通道留数同样能用延拓获得。对一个 $S^{-1}\int Y_j^2=1$ 的实球谐投影，例如 $Y_1=\sqrt3 n_1$，旋转不变性使之与 $L_1$ 投影的权重相同。算子、最低 Dirichlet 模与系数替换为

$$
\begin{aligned}
L^{(j)}&=L+j(j+1)\sec^2\theta, &
f_{D,j}&=\sin^s\theta\cos^j\theta,\\
I_{D,j}&=\tfrac12\mathrm B(1+s/2,j+3/2),&
\frac{g_j^2}{2(y+j)}&=-S^2K_0\frac{(y)_j}{(3/2)_j},
\qquad g_j=s\sqrt{\kappa S/I_{D,j}}.
\end{aligned}
$$

直接代入有 $L^{(j)} f_{D,j}=(y+j)^2 f_{D,j}$。上端正则解为

$$
\cos^j\theta\,
{}_2F_1\left(\frac{x+j-\omega}{2},\frac{x+j+\omega}{2}; j+\frac32;\cos^2\theta\right).
$$

在边界换序的证明中，将大频率参数 $\lambda^2$ 改为 $\omega^2-x^2-j(j+1)\sec^2\theta$。对固定的内部截断及其左侧，大频时该量正且与 $\omega^2$ 一致可比。$M'$ 多出 $-(\lambda^2)'|F'|^2/\lambda^4\ge0$，其余估计不变。共振时通量仍为 $g_j q/S$，由 (G)、(H) 的归一便得到 [angular.md](angular.md) 式 (1)。以上要求相应球谐的体内方程、对易与正则性。

## 临界端点的另一种写法

若 $x\downarrow\delta$ 时仅一个标量能量 $E_*(x)\to3^+$，删去该项的 $H_{\rm reg}(y)$ 趋于 $H_\delta<0$ 且 $H'_{\rm reg}(y)$ 有界，由 $H_\phi(y)=0$ 得

$$
p_*=-H_{\rm reg}(y)\frac{(E_*-3)(E_*+s)}{2E_*+s-3},
\qquad
H'_\phi(y)=H'_{\rm reg}(y)-H_{\rm reg}(y)\frac{2y}{(E_*-3)(E_*+s)} .
$$

无混合标量共振时 $bR/(E_*-3)\to-\pi^2/(96H_\delta)$。若同时满足 [angular.md](angular.md) 式 (11) 的假设，则

$$
\frac{\gamma}{E_*-3}\longrightarrow
-\frac{\delta(3-\delta)}{80\pi^2 C_T H_\delta}.
$$

这些关系只是端点的一致性检验，不能替代分支的全程估计。
