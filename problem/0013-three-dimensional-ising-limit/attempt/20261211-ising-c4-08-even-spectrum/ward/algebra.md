# 有界剖面的模平移

沿用[不变平均](../average.md)、[实时间应力](../operator.md)、[标准实空间](../net.md)及[截锥](../parabola.md)的候选输入。固定任意伸缩不变概率。下文在其直积分中工作，省略帽号。几何采用 [OpenAI 第 2 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/02-foundations.tex#L916-L1307) 的有界剖面法。这里补足代数的选择，并在三维重做所需的比较。此页不使用平移 Ward 公式。

## 增广实空间

对每个楔 $W$ 取磁楔代数的直积分 $\mathcal W(W)$，含全部中心乘法 $L^\infty(\pi)$。开菱形 $Q$ 和开区 $O$ 取
$$
 \mathcal C(Q)=\bigcap_{\bar Q\subset W}\mathcal W(W),\qquad
 \mathcal M(O)=\bigvee_{Q\Subset O}\mathcal C(Q),\qquad
 K(O)=\overline{\mathcal M(O)_{\rm sa}\Omega}^{\,\mathbb R}.            \tag{1}
$$
以下把[截锥](../parabola.md)和[有界定位](../cut.md)里的实空间全换为 $K$，截锥内部算子记作 $h$。没有用到它与原 [net](../net.md) 中较小开区的实空间、截锥算子恰好相同。

* 每个楔用中心和 [t13v 磁网 (5)](../../20261211-ising-kac-fold/modular/energy.md) 的可数稠密生成表表示。按 [net](../net.md) 的面迹逼近及强连续性，这些生成元是共同可测的。交可以只取 Poincaré 参数稠密表中仍严格包含 $\bar Q$ 的楔。任意其余楔是这些楔的群参数极限，按强连续性，若一个算子在所有逼近的楔中，它也在极限楔中。并只需取一族可数内菱形，每个给定 $Q\Subset O$ 均可先微扩张再近似。含中心的可数族可分解代数取并和取交都按纤维进行。对并，取各可数生成表的并再加中心。对交，取交换子代数的并后再取交换子代数，用直积分的交换子定理。故 (1) 逐纤维成立，相应实空间也逐纤维分解，可用有界强星逼近和实 Gram–Schmidt。对固定 $O$ 只需可数个满测条件。楔的模算子和共轭见 [t13v 楔对偶](../../20261211-ising-kac-fold/modular/wedge.md)。
* $\mathcal M(W)=\mathcal W(W)$，因内菱形包含局域磁生成元，小片的乘积给整个楔。严格类空的两枚闭菱形可由对楔分开。在第一枚的上顶和第二枚的下顶间选未来零共向量严格分隔，交换两枚再选一个。两个共向量线性独立，给出所需的两张边界平面。因此 (1) 局域。磁场的小菱形已给循环性，楔包含给分离性。以上只要求 $O$ 非空且含于一楔。所有构造在 Poincaré 群、纵横反射、时间反射及 [net (2)](../net.md) 的伸缩下协变，因各自搬运楔族。
* [实时间稿 (1)–(4)](../operator.md) 在 $\mathcal D_\infty=\bigcap_m\operatorname{Dom}(1+D)^m$ 上给可测的 $T(f)$，$D$ 是实时间能量。确实对两侧柱向量，正间隙配对按 [net](../net.md) 的证明可测，乘回能带指数后得全部有界能带块。在各纤维以共同柱表的整数能带截断取稠密向量，可数有理线性组合为闭包的图核。其图实、虚部及图投影可测。有限能带截断后再取可测简单系数即知整体闭包分解为纤维闭包。若 $\operatorname{supp} f\Subset Q$，其闭包从属于 $\mathcal C(Q)$，按 [实时间稿](../operator.md) 的楔从属性及上面的可数交。故其有界极截断可在 (1) 中使用。一般实 $f$ 支在 $O$，按有限小片分割即得 $T(f)\Omega\in K(O)$。后文需要把若干无界因子作用在 $\mathcal D_\infty$ 上时，按小片作和，仅逐片使用从属性。

因此 [截锥 (1)–(7)](../parabola.md) 的全部论证适用于 (1)，特别是 $Q=b(Y^2+h)$ 和各质量波的谱投影比较。按[系数判据](../criterion.md)由截锥定位到极端配对只用局域性和对楔，仍可照用。对各纤维的菱形代数，(1) 正是 [t13v 楔对偶 (4)](../../20261211-ising-kac-fold/modular/wedge.md) 的内核网。

下文两闭场 $L,S$ 若分别从属于对易的代数且保持光滑域，则在该域上 $LS=SL$。确实 $S_N=S\mathbf1_{[0,N]}(|S|)$ 与 $L$ 强对易，故 $LS_N\psi=S_N L\psi$，两侧按 $L$ 的闭图取极限即可。对锐时磁乘法这类未必保持光滑域的因子只取伴随配对，用两份有界截断的伴随向量收敛。由此能传递应力三点的类空交换性。

## 代数的半侧包含

用 [cut (1)](../cut.md) 的 $W_f$。先取 $f\ge0$ 为光滑有界剖面、正曲率抛物线或二者之和。$W_f$ 含一个小菱形，包含于 $W=\{u<0<v\}$。推进 $e^{isB}$ 将 $W_f$ 送到 $W_{e^sf}\subset W_f$，$s\ge0$。[Araki–Zsidó 定理 2.1](https://arxiv.org/pdf/math/0412061#page=7) 对共同循环分离向量给
$$
 \begin{gathered}
 H_f\ge0,\qquad H_f\Omega=0,\qquad J_W H_f J_W=H_f,\qquad
 e^{isB}H_f e^{-isB}=e^s H_f,\qquad H_{\lambda f}=\lambda H_f\quad(\lambda>0),\\
 \mathcal M(W_f)=\operatorname{Ad}(e^{iH_f})\mathcal M(W),\qquad
 \Delta_f^{-is/(2\pi)}=e^{i(1-e^s)H_f}e^{isB}.                       \tag{2}
 \end{gathered}
$$
不要求相对交换子代数的循环性。$\lambda$ 公式由几何推进及模群唯一性得出。沿 $v$ 的正平移保持两代数的向内包含，按 [截锥 (1)](../parabola.md) 的 Borchers 论证，$H_f$ 与 $b$ 强对易。常数平移共轭最后一式得 $H_{f+c}=H_f+cb$。据此把 (2) 中除正性外的公式延至有下界的有符号剖面。

若 $f\le g$，将二者同加常数取非负。[截锥稿的条带比较](../parabola.md#投影比较) 取恒等嵌入，给 $H_f\le_{\rm sp} H_g$，即源 $H_g$ 的每个低谱空间包含于目标 $H_f$ 的同门槛低谱空间。剥去公共的 $b>0$ 和常数平移即可比较 $H_f/b,H_g/b$。在 $\ker b$ 上夹于两常数之间的有界剖面给 $H_g=0$。正曲率抛物线也在 $\ker b$ 上为零。事实上旋转连续性排除单条非零零射线上的谱向量，于是 $\ker b$ 是零动量空间。[截锥 (2)](../parabola.md) 的剪切关系在此空间上令横向动量为零，得到零旋转生成元为零。变换零方向，生成整个连通 Lorentz 群，故 $B=0$，(2) 的齐次性迫使 $Q=0$。

在 $b>0$ 上，写 $p_d(y)=(y-d)^2$。令 $g$ 为光滑有界实函数，以下 $C_b^\infty$ 还要求每阶导数有界。常数比较与横移分别给
$$
 H_g=b h_g,\qquad \|h_g\|\le\|g\|_\infty,\qquad
 H_{p_d}=b((Y-d)^2+h).                                               \tag{3}
$$
$h_g$ 与 $b$ 及推进强对易，故与 $b$ 变量无关。

## 与抛物线强对易

对任意正曲率抛物线 $q$，由 (3) 的共同谱演算和 (2) 得
$$
 \operatorname{Ad}(e^{itH_{p_d}})\mathcal M(W_q)
                  =\mathcal M(W_{q+tp_d})\quad(t\ge0).
$$
$W_g$ 中每枚紧含的菱形都包含在某个 $W_q$ 中，$q>g$。把菱形下顶向过去微移至一点 $(u_0,v_0,y_0)\in W_g$，取 $q(z)=v_0+(z-y_0)^2/(-2u_0)$ 即可。对 $W_{g+t p_d}$ 作同一构造可要求曲率系数严格大于 $t$，因为其内部点必有 $u_0>-1/(2t)$，这里 $t>0$。减去 $t p_d$ 后恰好仍是严格盖住 $g$ 的正曲率抛物线。按 (1) 取并，得
$$
 \operatorname{Ad}(e^{itH_{p_d}})\mathcal M(W_g)
                 =\mathcal M(W_{g+tp_d}).
$$
共轭 (2) 的模群。写 $Q_d=H_{p_d}$、$\lambda=1-e^s$，整理为
$$
 e^{-itQ_d}e^{i\lambda H_{g+tp_d}}e^{itQ_d}
                     =e^{i\lambda H_g}e^{i\lambda tQ_d}\quad(\lambda<1).
$$
左边是单参数群。右边取两枚近零参数相乘，用群律即得两因子的酉群在零点附近交换，继而对所有参数交换。$Q_d-Q_0=b(-2dY+d^2)$ 在共同谱演算内成立，故 $h_g$ 与 $Y,h$ 强对易。这里未对无界模差作形式微分。

## 二阶误差

设 $C=\|g''\|_\infty/2$。当 $C>0$，在横点 $z$ 处用 $g(z)+g'(z)(y-z)+C(y-z)^2$ 从上盖住 $g$，按谱序及 (3) 得
$$
 h_g\le g(z)+g'(z)(Y-z)+C((Y-z)^2+h).
$$
另一方面 $J_W\mathcal M(W_{-g})J_W\subset\mathcal M(W_g)'$。两区的类空性由 $u=0$ 上的两侧印迹给出，前者的上界为 $g$，后者的下界为 $g$，内部点留严格余量。取标准实空间的模对数序，得 $H_g\ge-H_{-g}$。具体说，实空间包含给 Tomita 算子图包含，故较小实空间的 $\Delta$ 二次型较大。由对数的预解积分，$S=-\log\Delta/(2\pi)$ 在共同算子域上序相反。反酉 $J_W$ 将左空间的 $S$ 变为 $-B-H_{-g}$，交换子右边为 $-B+H_g$。可在 $b$ 紧谱带上的推进光滑向量应用，按 (2) 两边均有定义，消去 $B$ 后取闭包。于是对 $-g$ 也作上比较得到下界。取所有有理 $z$，在 $Y,h,h_g$ 的共同谱表示中令 $z\to Y$，得到
$$
   |h_g-g(Y)|\le C h,\qquad
   \|(h_g-g(Y))\xi\|\le C\|h\xi\|\quad(\xi\in\operatorname{Dom}h).      \tag{4}
$$
$C=0$ 时由常数平移给出。

## 法向半阶域

设 $H_g(-\delta)=e^{-i\delta a}H_g e^{i\delta a}$，$a$ 是沿 $u$ 的正生成元，$C_1=\|g'\|_\infty$。则
$$
 \pm(H_g-H_g(-\delta))\le \delta(a+C_1^2 b/2)\qquad(\delta>0)           \tag{5}
$$
在平移光滑向量上按型成立。确实，定义 $\mathcal L_d f(y)=\sup_z(f(z)-(y-z)^2/(2d))$。完成平方给 $\mathcal L_{d+\delta}=\mathcal L_d\mathcal L_\delta$ 且 $\mathcal L_\delta g\le g+\delta C_1^2/2$，所以 $W_{g+\delta C_1^2/2}$ 沿 $u$ 平移 $-\delta$ 后落在 $W_g$。前者平移后的 $S$ 是 $B-\delta a-H_g(-\delta)-\delta C_1^2b/2$。模对数序消去 $B$ 即得上界。先取平移和推进光滑向量，后用趋于单位的小推进卷积在每个平移图范数中逼近。用 $J_W$ 使平移反向，再平移回去即得下界。

置 $E=1+a+b$。微分 (5) 并极化，得到
$$
 \left|\langle a\xi,H_g\eta\rangle-\langle H_g\xi,a\eta\rangle\right|
                    \le C_g\|\sqrt E\,\xi\|\|\sqrt E\,\eta\|.
$$
此处只用 $H_g$ 的 $b$ 界和两向量的平移光滑性。若 $\eta\in\mathcal D_\infty$，则第二项受 $\|g\|_\infty\|\sqrt b\,\xi\|\|\sqrt b\,a\eta\|$ 控制。再加 $(1+b)$ 项，即有 $|\langle E\xi,H_g\eta\rangle|\le C_{g,\eta}\|\sqrt E\,\xi\|$。以 $H_g\eta$ 的有限能量截断测试，得
$$
                  H_g\mathcal D_\infty\subset\operatorname{Dom}\sqrt E.  \tag{6}
$$
此处仍未使用 $H_g$ 对 $g$ 的线性。
