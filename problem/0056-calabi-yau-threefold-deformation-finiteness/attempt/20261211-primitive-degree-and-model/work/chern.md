# 最小除子次数、第三 Chern 数与有理曲线

本次纸面推导。取[题定三维簇](../../../problem.md) $X$ 和任意 ample 整线丛 $H$。记

$$
 d=H^3,\qquad c=c_2(X)H,\qquad
 l=\min_{P\text{ 素除子}}H^2P .
$$

由 Riemann–Roch、Kodaira 消没及 $c\ge0$，$H$ 有非零截面，故 $1\le l\le d$。若 $\rho(X)=1$ 且 $H$ 原始，则 $l=d$。该等式一般不适用于高秩，也不适用于原始生成元的任意倍数。

## 结论

设 $E$ 是秩 $r$ 的 $H$-斜率半稳定自反层。置

$$
 \widehat{\operatorname{ch}}(E)=
 \operatorname{ch}(E)\exp(-c_1(E)/r),\qquad
 b=-H\widehat{\operatorname{ch}}_2(E)\ge0,\qquad
 z=\int_X\widehat{\operatorname{ch}}_3(E),\qquad
 \lambda=\operatorname{length}\mathcal E xt^1(E,\mathcal O_X).
$$

取 $h=12$，若 $H$ 自由亦可取 $h=3$。令 $K=2\sqrt{h+1}$ 及 $A(b)=K b\max\{\sqrt{b/l},b/l\}$。则

$$
 \boxed{\lambda-A(b)\le z\le A(b),\qquad \lambda\le2A(b).}     \tag{1}
$$

在这里 $\lambda=0$ 等价于局部自由。任意多个点的理想层说明不能无条件改成无挠层。与 [Douglas–Reinbacher–Yau](https://arxiv.org/abs/math/0604597) 的丛问题有联系，这里没有声称其存在性猜想。检索到的 [Chuang–Lai 1510.04474](https://arxiv.org/abs/1510.04474) 已因消没缺口撤回，本文不使用其结论。[Li–Liu–Perry–Zhao 2610.18595v1](https://arxiv.org/pdf/2610.18595v1#page=2) 的 Theorem 1.1 用 Frobenius 处理 tilt 半稳定对象，保留依赖 $(X,H)$ 的常数。本文用斜率半稳定与自反性，另行证明对最小素除子次数的依赖。

取 $E=T_X$，由 Ricci-flat 度量给出的多重稳定性可得

$$
 |e(X)|\le 2K c\max\{\sqrt{c/l},c/l\},                         \tag{2}
$$

其中 $e(X)=\int_X c_3(X)$。由此有两个对原题的选择结论。

* 若 $e(X)\ne0$，则 $l\le K^2c^3$。事实上 $e(X)=2(h^{1,1}-h^{2,1})$ 为偶数。若 $c>l$，估计直接成立。
* 若 $X$ 上有一条光滑有理曲线 $C$，记 $q=HC$，则
$$
 l\le 9K^2(c+q)^3.                                          \tag{3}
$$
  第二条不需要 $e(X)\ne0$。

特别地，若 $\rho=1$ 且 $H$ 原始，则 $e\ne0$ 与 $c$ 有界，或 $c$ 与某条光滑有理曲线的 $H$ 次数同时有界，均足以得到题定变形有限性。若 $d\to\infty$ 且 $c=o(d^{1/3})$，最终必须 $h^{2,1}=1$，任何光滑有理曲线都必须满足 $HC\ge d^{1/3}/(3K)^{2/3}-c$。没有假设任意三维簇都含有光滑有理曲线。

## 大特征上的准备

与[双有理判据](birational.md)相同，对固定 $X,H,E$、所需光滑曲线与辅助线丛作有限型展布并缩小底，按任意趋于无穷的可用素特征 $p$ 在几何闭纤维上计算。取 $B=E$ 或 $E^\vee$，记相应的规范化三次特征数为 $z_B$。光滑三维簇上的自反层在有限集 $\Sigma$ 外局部自由且有长度至多一的局部自由分解。把 $E$ 及其对偶的分解一起展布，利用泛平坦性保持其正合性、对偶及 $\mathcal E xt^1$ 的形成，必要时再缩小底使奇异集相对有限且 Ext 长度不变。$\Omega_X^1$ 和 $B$ 的半稳定性由开性保留。由 [Langer, Corollary 6.3 与 Theorem 3.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf) 和[勘误](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n3-p10.pdf)，$p\ge3$ 时所有 $H$-半稳定层都强半稳定，且其判别式与 $H$ 的交非负。记绝对 Frobenius 为 $F$。

缩小底后所有几何闭纤维上的有效非零除子也都有 $H^2$ 次数至少 $l$。事实上取 $10H$ 嵌入，任一更小的素除子会给支撑在纤维内、次数 $1$ 至 $100(l-1)$ 的有效二维循环。相对 Chow 参数空间在固定次数下射影，故这些有限多个次数的像为闭集，并且都避开几何泛点。这里只需下界。$10H$ 很 ample 的三维结论见 [Wilson, §1](https://arxiv.org/html/1706.01268v8#S1)。取 $R=hH$，则 $H^1(\mathcal O_X(R))=0$ 也由特征零消没和上半连续性得到。

对于任何素除子 $P$，有一个 $T_X(R)$ 的截面沿 $P$ 泛横截。事实上由 [Kawamata, Theorem 3.1](https://arxiv.org/html/alg-geom/9510004#S3) 得 $4H$ 自由。四个一般截面给出次数 $64d$ 的有限态射 $f:X\to\mathbf P^3$。固定该态射再展布，取 $p>64d$。$P\to f(P)$ 的函数域次数至多 $64d$，因为 $X$ 是有限域扩张中的正规化，余维一上的剩余次数不超过总次数。因此该限制可分，在 $P$ 的一般点切向微分秩二。拉回 $\Omega_{\mathbf P^3}^2(3)$ 的全局截面可在此切平面上非零。经 $\Omega_X^2(12H)=T_X(12H)$ 这就给出所需的横截性。此处没有要求有限映射处处浸入。若 $H$ 自由，直接用 $H$ 替代 $4H$，得到 $h=3$。

对每个线丛 $L$，全局截面 $v\in H^0(T_X(R))$ 均能提升为从 $L$ 到 $L(R)$ 的一阶微分算子。主符号短正合列的核为 $\mathcal O_X(R)$，这就是上述消没的用处。它又给出
$$
 F^*B\otimes L\longrightarrow F^*B\otimes L(R)               \tag{4}
$$
的一阶算子，只需在局部自由开集的 Frobenius 标架中逐项使用，标架转移矩阵的各项都是 $p$ 次幂。算子在素除子 $P$ 处若符号横截 $P$，就将 $1$ 至 $p-1$ 阶的极点恰提高一阶。其余素除子上的极点至多提高一阶，不引入新极点，以上均相对各自的线丛标架而言。

## 消没

允许一个附加的局部试验。通常取 $U=X\setminus\Sigma,\ Q=0,\ M=b$。做局部试验时只处理局部自由的 $B$，令 $C\subset X$ 为固定的整局部完全交曲线，取 $U=X\setminus C,\ Q=HC,\ M=b+Q$。以下假设 $M>0$，零情形可将 $M$ 换为任意正数上界再趋于零。设

$$
 x=M/l,\quad t>K\max(\sqrt x,x),\quad
 \theta=\min(\sqrt{x},1)/\sqrt{h+1},\quad n=\lfloor p\theta\rfloor,\quad
 G_j=F^*B\otimes(\det B)^{-\lfloor p/r\rfloor}
                 \otimes\mathcal O_X((-\lfloor pt\rfloor+hj)H)
               \quad(0\le j\le n).
$$

声称通常情形有 $H^1(U,G_0)=0$，从而 $H^1(X,G_0)=0$。这里 Frobenius 平坦，拉回与双对偶交换，故 $G_j$ 仍自反。在曲线试验中则有

$$
 u\in H^1(U,G_0),\quad I_C^{\lfloor p/4\rfloor}\operatorname{loc}(u)=0
             \quad\Longrightarrow\quad u=0.                 \tag{5}
$$

这里 $\operatorname{loc}$ 取值于 $H^2_C(X,G_0)=H^0(\mathcal H_C^2(G_0))$，低于二次的局部上同调层均消失。

先考虑 $G_j$ 的任意一类，在局部试验中要求其局部像被 $I_C^p$ 消去。把相应的扩张从 $U$ 作自反延拓，得

$$
 0\longrightarrow G_j\longrightarrow \mathcal V
 \longrightarrow I_Z\longrightarrow0,\qquad
 [Z]_1=w[C],\quad 0\le w\le p^2 .
$$

通常情形中 $Z$ 至多支撑在 $\Sigma$ 上，二次 Chern 特征无贡献，下文 $wQ=0$。曲线试验时像理想恰为局部类的零化子，含 $I_C^p$，故泛长度至多 $p(p+1)/2$。详见[小极点论证](birational.md#the-small-pole-bound)。

用 $H^2$ 斜率，设 $\mu(G_j)=-d k_j$，则 $k_j=pt-hj+O(1)\ge pt/2-O(1)$，且 $G_j$ 半稳定。$\mathcal V$ 的 HN 斜率处于 $[-dk_j,0]$。按秩计重数写成 $-d k_j u_i$，则 $\sum_i(1-u_i)=1$。各半稳定因子 $V$ 的判别式不等式和 Hodge 指标给出
$$
 2H\operatorname{ch}_2(V)\le
 \frac{Hc_1(V)^2}{\operatorname{rk}V}\le
 \frac{\operatorname{rk}V}{d}\mu(V)^2 .
$$

另一方面 $G_j$ 的规范化二次 Chern 特征为 $p^2\widehat{\operatorname{ch}}_2(B)$，其平均一阶类与 $-k_j H$ 之差是有界的 $H^2$ 正交类。因此

$$
 d k_j^2\sum_i u_i(1-u_i)
 \le 2p^2 b+2wQ+O(1)\le2p^2 M+O(1).                       \tag{6}
$$

这里以及下文的 $O(1)$ 均对固定复模型及固定 $t$ 而言，关于 $j$ 一致。写 $\gamma=l/d\le1$、$a_j=k_j/p$。由 $a_j\ge t-h\theta+o(1)$，有
$$
 \theta(a_j-\gamma\theta)>x,\qquad a_j>3\theta
$$
且不等式有与 $p,j$ 无关的正余量。事实上当 $x\le1$ 时 $t>2(h+1)\theta$，而 $x\ge1$ 时 $t>2x(h+1)\theta$。令 $y_j=\gamma\theta/a_j<1/3$。由 (6)，
$$
 \sum_i u_i(1-u_i)\le2\gamma x/a_j^2+o(1)<2y_j(1-y_j)<1/2 .
$$
由于 $\sum_i(1-u_i)=1$，最小的 $u_i$，记为 $u$，小于 $1/2$，且只能出现一次。其余的 $1-u_i$ 之和为 $u$，故上式左边至少为 $2u(1-u)$，于是 $u<y_j$。

第一个 HN 层是饱和秩一自反层，非平凡映入 $\mathcal O_X$，写成 $\mathcal O_X(-E_j)$。除以该映射给出有理分裂。因此原类可由若干亚纯局部截面的差表示，极点共同由有效除子 $E_j$ 控制，且
$$
 H^2 E_j=d k_j u< p l\theta .                              \tag{7}
$$

若类非零，必有一个实际极点。取其素除子 $P$，以 (4) 中沿 $P$ 一般点横截的符号反复求导，依次从 $G_j$ 到 $G_{j+1}$。在局部试验中，零化幂每次至多增加一，因为算子与乘法的交换子是正则主符号作用在乘数上，故始终可用 (7)。

每步所得的表示与下一步的小极点表示相差一个正则上链及一个全局有理截面，后者的极点界为 $2E_j+E_{j+1}$。这个论断可在共同仿射细分上对差上链取 coboundary 直接检查，见[极点比较](birational.md#pole-growth)。即使新类为零也适用。由 (7)，该界的 $H^2$ 次数至多 $3 p l\theta<d k_{j+1}$，故半稳定性和余维二延拓排除任何这样的非零全局有理截面。因而在 $P$ 处的实际极点不会被替换表示消掉。

但 (7) 将任一素除子上的极点阶数严格限制在 $p\theta$ 以下。初始阶数加 $n$ 小于 $p$，因为 $2\theta\le1$，所以每次实际提高一阶。最后的极点阶数至少 $1+\lfloor p\theta\rfloor>p\theta$，矛盾。这证明 (5) 和通常的 $H^1$ 消没。

## 顶次截面计数

这里需要精确的最高次系数。对 $G_0^\vee$ 有
$$
 h^0(X,G_0^\vee)\le \frac{r d t^3}{6}\,p^3+O(p^2).           \tag{8}
$$

在特征零先由 [Mehta–Ramanathan 限制定理](https://repository.ias.ac.in/20414/1/308.pdf) 选 $S\in|aH|$ 与 $D\in|a'H|_S$ 为高次光滑完全交，避开 $\Sigma$，使 $B^\vee|_D$ 半稳定。固定它们再展布。半稳定性在缩小后的底上保持。曲线上 Frobenius 拉回的最大斜率比平均斜率至多高 $(r-1)\max(0,2g(D)-2)$。事实上 HN 相邻斜率差若大于 $\max(0,2g(D)-2)$，相应的真前段的第二基本形式必为零，故由 Cartier 下降成为原丛的真子丛，违反半稳定性。将各差相加给所述界。

于是 $G_0^\vee(-jH)|_D$ 的最大斜率至多为 $(pt-j)H D+O(1)$。在曲线上逐点消去直至最大斜率为负，截面数至多
$$
 r\max(0,(pt-j)aa'd+O(1)).
$$
逐次用 $S,D$ 的限制列，先对 $X$ 上的扭转以 $a$ 为步长求和，再在 $S$ 上以 $a'$ 为步长求和。负向充分远处的截面为零，所得上界为
$$
 \sum_{\nu,\nu'\ge0}r\max(0,(pt-a\nu-a'\nu')aa'd+O(1))
     =r d(pt)^3/6+O(p^2).
$$
末式是平面正象限上截断线性函数的积分，网格误差至多二阶。这就证明 (8)。

用 (5)、$H^0(G_0)=0$、Serre 对偶和三维 Riemann–Roch 得

$$
 \begin{aligned}
 h^2(X,G_0)
 &=\chi(X,G_0)+h^0(X,G_0^\vee)\\
 &\le p^3\left(z_B+tb-\tfrac16 rdt^3\right)
     +\tfrac16 p^3 rdt^3+O(p^2).
 \end{aligned}                                               \tag{9}
$$

一阶类取整的误差只进入二阶项。注意正负两个体积项恰抵消，因此对低 Chern 次数可保留趋于零的上界。

## 自反层的孤立奇点

通常情形由 $H^1(U,G_0)=0$ 得 $H^2_\Sigma(X,G_0)\hookrightarrow H^2(X,G_0)$。各奇点处[局部对偶](https://stacks.math.columbia.edu/tag/0A81)给出源维数等于 $\mathcal E xt^1(G_0,\mathcal O_X)$ 的长度。Frobenius 平坦且在光滑三维簇上秩 $p^3$，故该长度为 $p^3\lambda_B$，其中 $\lambda_B$ 是 $B$ 自己的 Ext 长度。由 (9) 得
$$
 \lambda_B\le z_B+tb .
$$
自反层的长度一分解对偶化给 $\operatorname{ch}(E^\vee)=\operatorname{ch}(E)^\vee+\lambda[\mathrm{pt}]$ 于数值环，右侧对 Chern 特征的对偶指奇次项变号。故 $z_{E^\vee}=-z+\lambda$，再用一次公式与 $E^{\vee\vee}=E$ 即得 $\lambda_{E^\vee}=\lambda$。对 $E,E^\vee$ 各用一次上界，并令 $t$ 降到阈值，就得 (1)。

## 光滑有理曲线的贡献

取 $E=T_X$，选 $B$ 使 $z_B=-|z|$，故 $b=c$，并在 (5) 使用 $C$。若 $l>9K^2(c+q)^3$，则 $x<1$，可取足够接近阈值的 $t$ 使
$$
 K\sqrt{(c+q)^3/l}< t(c+q)<1/3.
$$
取 $\eta=\theta$，$y=1-\eta$，$k=\lfloor yp\rfloor$。此时 (5) 可用 $k$ 代替 $\lfloor p/4\rfloor$，因为 $k+n\le p$，所有中间的零化子条件仍然成立。由 (5)，局部 Ext 的整体截面
$$
 H^0\!\left(\mathcal E xt^2_X(\mathcal O_X/I_C^k,G_0)\right)
 \longrightarrow H^2(X,G_0)
$$
单射。因为 $k\le p$，在这个增厚上 Frobenius 经 $C$ 分解。$T_X|_C$ 含 $T_C$，$\Omega_X^1|_C$ 含次数二的秩二余法丛，所以 $B|_C$ 要么有一个次数至少二的线直和项，要么有两个次数至少一的线直和项。对余法丛看其行列式到 $\bigwedge^2 B|_C$ 的单射即可。每个这样的次数 $a_0$ 直和项经 Frobenius 拉回给增厚上的实际直和项。沿理想幂过滤，其 Ext 贡献的第 $i$ 层为
$$
 \mathcal O_C(pa_0-\lfloor pt\rfloor q)\otimes
       \det N_{C/X}\otimes\operatorname{Sym}^i N_{C/X}
       \qquad(0\le i<k).
$$
由于 $\deg N_{C/X}=-2$，该层欧拉数是 $(i+1)(pa_0-\lfloor pt\rfloor q-1-i)$，末层允许为负。对整条过滤相加，用一维支撑层的欧拉数作截面数下界，未要求过滤在各层分裂。层的计算见[局部贡献](birational.md#a-local-contribution-that-survives-globally)。置 $U_0=tq$，求和得

$$
 \liminf_{p\to\infty}p^{-3}h^2(X,G_0)
 \ge\min\left\{\frac{(2-U_0)y^2}{2}-\frac{y^3}{3},
                 (1-U_0)y^2-\frac{2y^3}{3}\right\}
 =(1-U_0)y^2-\frac{2y^3}{3}.
$$

此值减去 $1/3-U_0$ 等于 $(2-\eta)\eta U_0-\eta^2+2\eta^3/3>0$，因为 $U_0\ge t>2(h+1)\eta$。这与 (9) 的上界 $tc-|z|<1/3-U_0$ 矛盾，故 (3) 成立。

## 限径情形

对秩一原始 $H$，设 Ricci-flat 度量的 Kähler 形式按 $[\omega]=d^{-1/3}H$ 归一化，直径不超过 $D$。则存在仅依赖 $D$ 的常数 $C_D$ 使

$$
 c/d^{1/3}=\int_X c_2(X)\wedge\omega\le C_D,\qquad
 |e(X)|\le2K\max\{C_D^{3/2},C_D^2\}.
$$

第一式由 Ricci-flat 的 Chern–Weil 恒等式和 [Jiang–Naber 的曲率平方积分界](https://annals.math.princeton.edu/2021/193-1/p02) 得到。可将距离除以 $2(D+1)$，整个流形在单位球中，球体积下界来自 $\int\omega^3=1$，再按六维尺度律还原。第二式用 (2)、$l=d$ 和 $d\ge1$。故即使[度量二分法](analytic.md)中原始次数逃逸，仍只有有限多个中间 Betti 数可取。此推论不控制整三次交形式。

## 原始方向的检验

若一个整除子 $D$ 满足 $H^2D=0$，令 $q_0=-HD^2\ge0$。对半稳定丛 $\mathcal O_X(D)\oplus\mathcal O_X^{r-1}$ 有 $b=(r-1)q_0/(2r)$、$z=(r-1)(r-2)D^3/(6r^2)$。对固定的 $X,H,D$ 在 (1) 中令 $r\to\infty$，

$$
 |D^3|\le 3K q_0\max\{\sqrt{q_0/(2l)},q_0/(2l)\}.
$$

此处需要整类，不能任意缩放实方向来消去第二项。

## 大判别式的检验

在固定光滑五次三维簇取超平面类 $H$，此时 $d=l=5$。取光滑 $S\in|H|$，以 $S$ 上三个独立且无公共零点的 $kH$ 截面定义
$$
 E=\ker\big(\mathcal O_X^3\to i_*\mathcal O_S(kH)\big),\qquad k\ge1 .
$$
该核局部自由且稳定。若有秩一或二的破坏稳定性的子层，其行列式次数系数应当非负，嵌入平凡丛又迫使它至多为零。因此行列式平凡，Plücker 坐标为常数，子层的泛纤维是常值子空间。到此还不能仅由泛纤维断言整个子空间丛在核内。但子层到相应平凡丛的行列式非零且为常数，故在余维一同构，沿双对偶延拓便有非零常数截面落在 $E$ 中，违背三个截面的独立性。

由 $\operatorname{ch}(E)=3-e^{kH}+e^{(k-1)H}$ 得
$$
 b=(k-1/3)d,\qquad z=-d(k^2/2-k/6+1/27).
$$
于是 $|z|/(b^2/l)\to1/2$，不能在 (1) 中对任意 $b$ 仅保留 $b^{3/2}/\sqrt l$ 这一项。

## 接口

上述结论把小 $c$ 而原始 $d$ 逃逸的秩一情形缩到 Euler 数为零且不存在低次光滑有理曲线的对象。仍未证明这种对象不存在，也没有给 $c$ 一致上界。当 $l$ 很小而 $H^3$ 很大时，(1)–(3) 只探测低次除子，不能把 $l$ 当作三维体积。本文未采用物理预期的稳定性或曲线存在性。
