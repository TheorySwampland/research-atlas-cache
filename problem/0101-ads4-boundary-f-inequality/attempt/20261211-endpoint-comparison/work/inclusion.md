# 半侧模包含推出圆切凸性

## 结论与动机

[一阶转递](transport.md)需要两个圆切之间的混合变分。对紫外理论同一表示中的正规态，可以从半侧模包含直接推出圆切凸性。以下定理不要求一般形变的应力积分公式，不要求全模生成元对任意两种非圆形变可加，也不需要假定圆切处的形状导数是线性的。边界原子和体内测度在同一证明中处理。

复用旧单元的[半侧模包含构造](https://github.com/TheorySwampland/ads-boundary-flow/blob/b38f4039355b664e14c8ad4c2687880e6c3a895c/research/ads4-boundary-f-inequality/work/algebraic-qnec.md)、[最小零能量与自然锥公式](https://github.com/TheorySwampland/ads-boundary-flow/blob/b38f4039355b664e14c8ad4c2687880e6c3a895c/research/ads4-boundary-f-inequality/work/localized-entropy-deficit.md)。本节新增的是两个方向的模平移乘法、一个有圆方向的混合增量、协变的线性化以及闭圆盘上的转递。一般零面模荷与 Markov 性的物理论证参见 [Casini–Testé–Torroba](https://arxiv.org/abs/1703.10656)。这里不以该 Markov 结论作前提。

**范围。** 先不把流态认作这样的正规态。尤其当所有绝对相对熵都是无穷时，最后的数值不等式没有直接给出其有限部。末节区分几种可用的延伸。

## 抽象输入

令 $D$ 为闭单位二维圆盘，$y=(y_0,\mathbf y)\in\mathbb H^2$，$n=\mathbf y/y_0$。用实函数 $f(n)$ 记光锥仿射切口 $h(y)=y_0 f(n)$。以下称

$$
 a(n)=a_0+\mathbf a\cdot n
$$

为几何方向。$a\ge0$ 当且仅当 $a_0\ge|\mathbf a|$。静态参考面 $f=0$，半径比为 $1/v$ 的圆切为 $f=v$，它们的等距像为相应的类时几何方向。取 $G=SO^+(1,2)$，写

$$
 g(1,n)=j_g(n)(1,g\cdot n),\qquad
 (T_g f)(n)=j_g(n) f(g\cdot n).
\tag{1}
$$

作用为仿射函数 $h$ 的拉回。$j_g$ 处处正，且为几何方向。先只对光滑函数使用代数输入。

设有共同 Hilbert 空间中的 von Neumann 代数 $M_f$，共用循环分离向量 $\Omega$。要求以下几何关系。

* $f\le g$ 时 $M_g\subset M_f$。静态模群 $\Delta_0^{is}$ 把 $M_f$ 送至 $M_{\lambda f}$，$\lambda=\exp(-2\pi s)$。反向取锥时可同时反转所有模参数。
* 对几何方向 $a$，保持 $\Omega$ 的时空平移群 $V_a(t)$ 把 $M_f$ 送到 $M_{f+ta}$。它满足 $\Delta_0^{is} V_a(t)\Delta_0^{-is}=V_a(\lambda t)$。平移对方向可加。只需相关切口范围内的几何协变。
* $G$ 由保持 $\Omega$ 的等距变换实现，对切口的作用为 (1)。

这是**未截断的 UV 楔**的几何。在嵌入坐标的 $Z=C$ 上，保持锥的零旋转令 $C=Z$ 增加 $t(a_0 y_0+\mathbf a\cdot\mathbf y)$，而 $y$ 不变。静态 $Z,C$ boost 给锥的整体缩放，$T,X_1,X_2$ 的 Lorentz 群给 (1)。固定有限墙通常没有全部对称。沿用该构造所需的物理前提是 UV 真空的几何模作用、带边界的楔与切口代数的包含和循环分离性。

## 模平移与一个几何方向的可加性

对 $f\ge0$，$M_f\subset M_0$ 满足半侧模包含条件。用 [Wiesbrock–Araki–Zsidó 定理](https://arxiv.org/abs/math/0412061)及[模平移的约定](https://arxiv.org/pdf/1809.03358#page=5)，记平移为 $U_f(t)=\exp(itP_f)$，$P_f\ge0$。有

$$
 M_{t f}=U_f(t)M_0U_f(t)^*\quad (t\ge0),\qquad
 \Delta_f^{is}\Delta_0^{-is}=U_f(1-\lambda).
\tag{2}
$$

第二式由 $M_f=U_f(1)M_0U_f(-1)$、$U_f(1)\Omega=\Omega$ 和模缩放关系得到。这也证明 $a\ge0$ 为几何方向时 $U_a=V_a$，因为后者直接满足同一式。

**乘法引理。** 任意 $f\ge0$ 与几何 $a\ge0$ 满足

$$
 [U_f(s),V_a(t)]=0,\qquad U_{f+a}(t)=U_f(t)V_a(t).
\tag{3}
$$

证明。用 $M_{f+a}=V_a(1)M_f V_a(-1)$ 计算 (2)。令 $z=1-\lambda<1$，可得

$$
 U_{f+a}(z)=V_a(1)\,U_f(z)\,V_a(z-1).
$$

把右侧在 $z,z'$ 的乘积与 $z+z'$ 的式子相比，约掉两端，得到 $V_a(z) U_f(z')=U_f(z') V_a(z)$。只需 $z,z',z+z'$ 在零的一个小邻域，群律给出全实轴结论，代回即证。整个论证使用有界酉算符，不需要先比较两个无界对数的定义域。

于是 $P_{f+a}=P_f+P_a$ 为强交换意义的和。对 $f\ge0$，沿任意正几何方向 $a$ 的嵌套族 $M_{f+t a}$ 都是 $M_{t a}$ 以 $U_f(1)$ 作的同一共轭，平移生成元仍为 $P_a$。对任意正几何基点 $h$，$M_{h+t f}$ 的平移生成元同样是 $P_f$。没有使用两个任意非圆方向之间的交换性。

## 混合增量

对同一正规态 $\omega$ 记相对于 $\Omega$ 的 Araki 相对熵为 $D_\omega(f)$。只在数值有限的区间使用相对熵差。对生成元 $P$ 和代数 $M$，令

$$
 \theta(P,M)=\inf_{\xi:\,\omega_\xi|_M=\omega|_M}
                     \|\sqrt P\,\xi\|^2.
$$

依 [Faulkner 定理 1、引理 8、12 及其积分公式](https://arxiv.org/html/2611.11920v1#S3)，对半侧平移族有

$$
 D_\omega(f)-D_\omega(f+a)
 =2\pi\int_0^1\theta(P_a,M_{f+t a})\,dt .
\tag{4}
$$

这里 $a\ge0$ 为几何方向，$f\ge0$ 可为任意形状。因为约束代数越小可选向量越多，(3)–(4) 直接给

$$
 \boxed{D_\omega(f)-D_\omega(f+a)
 \ \ge\ D_\omega(g)-D_\omega(g+a)
 \qquad(0\le f\le g,\quad a\ge0\text{ 几何}).}
\tag{5}
$$

这个混合差不要求 $\omega$ 有任何对称性。特别地，对几何基点 $H\ge h\ge0$，任何 $b\ge0$ 都满足

$$
 D_\omega(H+b)-D_\omega(H)
 \ \ge\ D_\omega(h+b)-D_\omega(h).
\tag{6}
$$

也可直接在 $h+t b,H+t b$ 上用 (4) 的 $P_b$ 版本和同一包含。此时积分中的不等式**逐点**成立。

## 正的形状测度

设 $\omega$ 在所用区域中 $G$ 不变，且 $D_\omega(v)$ 在圆切半径参数的某个开区间 $I\subset(0,\infty)$ 中有限。以下只取 $v\in I$ 和它的 $G$ 轨道 $h=T_g v$。小的形状邻域也有有限相对熵，因为可将其夹在同一轨道上略大略小的两个圆之间。

对光滑 $b\ge0$，令

$$
 L_h(b)=-\partial_{t,+}D_\omega(h+t b)|_{t=0}
       =2\pi\theta(P_b,M_h).
\tag{7}
$$

圆切处所有这些量有限。事实上，先对 $b=h$ 用区间内的凸性和单调性，再用 $0\le b\le C h$ 及包含关系。式 (7) 用积分公式和 $\theta$ 的右连续。根据自然锥代表 $\xi_h$ 的能量公式，$L_h(b)=\pi\|\sqrt{P_b}\xi_h\|^2$。同一 $\xi_h$ 适用于所有方向。故

$$
 L_h(b+a)=L_h(b)+L_h(a)\qquad (a\ge0\text{ 几何}).
\tag{8}
$$

对任意有符号光滑函数，先加足够大的常数，再用 (8) 扣除。$L_h$ 因而为单调的正齐次泛函，在几何方向上为线性，对加任意仿射函数满足 (8)。由单调性和常数平移，Lipschitz 常数不超过 $L_h(1)$，故唯一延拓到 $C(D)$。由 (5) 对 $f=h+t b,\ g=h+t b'$ 取右导数，

$$
 H\ge h \quad\Longrightarrow\quad
 L_h-L_H\text{ 也是单调泛函}.
\tag{9}
$$

这里先取 $0\le b\le b'$，再用共同常数平移与连续性去掉限制。尤其 (9) 比单有 $L_h(b)\ge L_H(b)$ 对非负 $b$ 成立要强。协变性为 $L_{T_g h}(T_g b)=L_h(b)$。

尚未证明 $L_h$ 在任意形状上都是线性的。以下构造在不改变任何几何方向值的前提下同时线性化所有 $L_h$。

### 仿射函数取商后的高斯律

取闭圆盘上中心实高斯场 $X$，协方差为

$$
 K(n,m)=(1-n\cdot m)\log(1-n\cdot m)+n\cdot m
       =\sum_{k\ge2}\frac{(n\cdot m)^k}{k(k-1)} .
\tag{10}
$$

在 $n\cdot m=1$ 连续取值。每项由 $k$ 次对称张量幂给出正核，级数一致收敛。$r=|n-m|$ 很小时，增量方差为 $O(r(1+|\log r|))$，由 $x\log x$ 在 $[0,2]$ 上的连续模即得。高斯高阶矩和 Kolmogorov 连续性定理给连续版本，且 $\mathbb E\|X\|_\infty<\infty$。还可直接在二进网格上用最大高斯增量之和证明最后两条。

由

$$
 1-(g\cdot n)\cdot(g\cdot m)
 =\frac{1-n\cdot m}{j_g(n)j_g(m)}
$$

知 $T_g X$ 和 $X$ 的协方差之差为

$$
 -(1-n\cdot m)(\log j_g(n)+\log j_g(m))
      +j_g(n)j_g(m)-1 .
$$

每一项在至少一个变量中为仿射。故在 $C(D)$ 对仿射函数取商后，两个高斯随机变量同律。此恒等式同时覆盖内部与边缘。

### 线性化

定义

$$
 \mu_h(b)=\left.\frac{d}{dt}\mathbb E L_h(X+t b)\right|_{t=0}.
\tag{11}
$$

先取多项式 $b$。仿射部分由 (8) 直接取出。其余每个单项式都可由 (10) 中一个独立标准高斯坐标的非零平移实现，因为 $(n\cdot m)^k$ 的二项展开包含所有 $k$ 次单项式。只对这有限组高斯密度作平移求导，得到存在的线性导数。支配性来自 Lipschitz 界和高斯矩。于是 $|\mu_h(b)|\le L_h(1)\|b\|_\infty$，由多项式稠密唯一延拓到 $C(D)$。同一 Lipschitz 界对所有非零 $t$ 的差商都成立，故 (11) 在连续方向也成立。

单调性给 $\mu_h\ge0$，由 (9) 得 $\mu_h\ge\mu_H$。由 (8)，$\mu_h(a)=L_h(a)$ 对所有几何方向成立。式 (11) 的差商在 $X$ 加任何仿射函数时都不变，故商上的高斯不变性和 $L$ 的协变性给

$$
 \mu_{T_g h}(T_g b)=\mu_h(b).
\tag{12}
$$

从而各 $\mu_h$ 为闭圆盘上满足相同几何约束的有限正 Borel 测度。这一步没有向场论引入随机源。高斯场只用来线性化连续泛函。

## 转递与端点

记 $\mu_v$ 为圆切的测度，它旋转不变。令 $v\in I$、$w\ge1$ 且 $wv\in I$。所有快度不大于 $\log w$ 的 $g$ 都满足 $T_g v\le wv$，故 $\mu_{wv}\le\mu_{T_g v}$。在开圆盘上按[一阶转递的证明](transport.md#精确变换)取 $K_{h_v}(y_0\chi)=-\mu_v(\chi)$，逐点以快度 $\operatorname{arsinh}(w\sinh\rho)-\rho$ 的等距变换作比较。得

$$
 \mu_{wv}(\operatorname{int}D)\le w^{-2}\mu_v(\operatorname{int}D).
$$

这里只需同一球轨道的协变测度和序，不需要 $\mu$ 来自真正的线性形状导数。严格说先用非负紧支截断，再单调趋于一。

在圆周上写 $d\mu_v=b_v d\varphi/(2\pi)$。圆周 Möbius 变换的线元变换因子为 $j_g(n)^{-1}$，由 (1) 中零向量 $(1,n)$ 的 Minkowski 线元直接算得。因此 (12) 给 $d\mu_{T_g v}=b_v j_g(n)^{-2}d\varphi/(2\pi)$。取快度 $\log w$，密度最小值为 $b_v/w^2$，故 $b_{wv}\le b_v/w^2$。两项合并，得

$$
 -D_{\omega,+}'(wv)=\mu_{wv}(1)
 \le w^{-2}\mu_v(1)=-w^{-2}D_{\omega,+}'(v).
\tag{13}
$$

因此以 $r=1/v$ 为变量，$D_\omega(1/r)$ 凸。这里的 $D_\omega(v)$ 沿圆切本已局部 Lipschitz，且沿几何方向的导数在有限区间内连续，也可只用单侧导数及绝对连续性。若 $v>1$ 时有限，$D_\omega(\infty)=0$，则 $D_\omega(w)\le D_\omega(1^+)/w$。无需边界形变核的缩放度条件。

## 范围与下一步

* 只用正几何方向的混合差 (5) 对非对称、有限相对熵的辅助态也成立。若两端都在同一方向上有有限最小能量，可直接比较 (6) 的最小能量积分，正如旧单元的形式域延拓。一般的截断熵差与该积分的对应尚须证明。
* 原题的真流态未必给出 UV 共同表示中的正规态。即使正规，$D_\omega(v)$ 也可能处处为无穷。证明 (13) 后不能直接在两个无穷量中减掉形式周长。一个可能的使用方式是以在光锥附近光滑关掉边界源的正规态作辅助，再单独比较有限差或局部条件熵。
* 本定理仅处理光锥排序，不把熵常数等同于配分函数。临界切的因果功和归一化在[另一份推导](critical.md)中。
