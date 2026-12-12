# 平移 Ward 排除直接积分的自由二粒子表示

Lacia，`ising-02`。处理三维最近邻、单位耦合、精确临界、零场无限体积自由态的任一实际磁切线 $X$，单位距二点为一。依赖[单磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)、[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[平移 Ward (5)](../../20261211-conformal-locality/stress/contact.md)、[真实应力与 Wick 约定](../../20261211-ising-c4-08-even-spectrum/operator.md)、[静止偏振 (2)](../../20261211-ising-c4-08-even-spectrum/average.md)、[单切线长度支撑 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)及各自上游，均按候选。本页从这些条件排除一种[临界带模型](threshold.md)。没有证明实际切线具有该表示，也没有证明 Comparator C。

## 命题

记
$$
 K(r)=\frac{2\pi}{r}\int_{(0,\infty)}e^{-rm}\,d\rho(m),\qquad
 B(r)=rK(r).
$$
严格滑动上下幂给 $B(1/T)\to\infty$ 当 $T\to\infty$，且对每个固定倍率 $C>0$ 有 $B(1/(CT))\asymp_C B(1/T)$。下述三项不能同时成立。

1. 分离的欧氏三点 $\langle T(x)X(y)X(z)\rangle$ 在两磁点等时、应力和磁点相隔正欧氏时间时，由下述自由二粒子表示的两列配对给出。
2. 双磁列在内部质量 $m_i\le T$ 内的平方质量至多 $C B(1/T)^2$，$T\ge1$。应力列在总质量 $M\le T$ 内有线性平方质量上盖。
3. 光向偏振 $J_c=J_t+J_\ell/2$ 在此表示保留了零长度接触，即下文 (3)。

允许任意 $\sigma$ 有限的正内部质量测度 $d\nu(m_1,m_2)$ 于 $[0,\infty)^2$，包括连续地集中于 $m_1=m_2$ 的测度。各点可带可分 Hilbert 重数空间。无须 $\nu\ll\rho\otimes\rho$，也不要求单磁场内部长度为零。只用 $M>m_1+m_2$ 的二粒子质量面，无独立的共线零质量输出。

## 表示的精确定义

实时间总动量 $P$ 满足 $P^2=M^2>0$，度规 $(+,-,-)$，质量面规范为
$$
                  d\omega_M(P)=\frac{d^2\mathbf P}{(2\pi)^2\,2P^0}.
$$
内测度用 $d\nu\,dM\,d\phi/(2\pi)$，$M>m_1+m_2$。[二粒子坐标 (1)](threshold.md)的 $E_i,Q,w,q$ 不变，$w$ 为第二粒子光向份额，$p_1+p_2=P$，$p_i^2=m_i^2$。在静止系两空间轴为所选零方向及横轴，第二粒子的空间动量为 $Q(\cos\phi,\sin\phi)$。记 $W=W(m_1,m_2)$ 为双磁列，重数指标省略。该列在磁点 $y,z$ 上的实时间相位为 $e^{i(p_1\cdot y+p_2\cdot z)}$，乘 $W$。如需交换对称可取两种次序的平均，或将两份并入直和。交换不影响下文等质量项的系数。

实时间应力列为对称守恒张量 $\mathcal T_{\mu\nu}$，相位 $e^{iP\cdot x}$。在静止系中时间行列为零，空间块为
$$
 \frac{\mathcal T_{\rm space}}{M^2}
   =\frac{E(M)}2 I+
      C(M)\begin{pmatrix}
        \cos(2\phi)&\sin(2\phi)\\
        \sin(2\phi)&-\cos(2\phi)
      \end{pmatrix}.                                             \tag{1}
$$
$C,E$ 可依赖 $m_1,m_2$ 并取重数向量值。这是对两个标量粒子、重数不带额外空间转动或反射的协变偏振。以 $\phi=0$ 的反射消去非对角，再转动即得。若有重数反射奇列且 $W$ 为偶，只须取其偶投影。对一般 $P$ 由 Lorentz 协变搬运 (1)。

命题第一项指将应力列放在内积的第一槽，以 $d\omega_M(P)\,d\nu\,dM\,d\phi/(2\pi)$ 积分。取 $x_0<y_0=z_0$ 的欧氏次序，实时间换成 $i$ 倍欧氏时间，各时间张量下标再乘 $i$，沿用[实应力稿](../../20261211-ising-c4-08-even-spectrum/operator.md)的逆 Wick 约定。两个磁点可取任意相异空间位置。等时的严格类空极限也可用[纵移稿](../../20261211-conformal-locality/shellflux/shift.md#真实两磁点的变换)理解。只要求这份混合配对成立，无须四点恰为 Wick 和。

命题第二项为
$$
 \int_{m_i\le T}\!\|W\|^2d\nu\le C_* B(1/T)^2,\qquad
 \int_{M\le T}\!(\|C(M)\|^2+\|E(M)\|^2)\,d\nu\,dM\le C_* T
                              \qquad (T\ge1).                      \tag{2}
$$
若双磁列在[共纵坐标稿 (2)–(3)](../../20261211-conformal-locality/shellflux/pair.md)的实际波上有有界实现，第一式可直接核验。原上盖在横窗分离、几何固定时可取 $C B(1/T)\|\eta\|_2$，因为时间间隙 $1/T$ 的跨侧二点卷积满足
$$
    \int_{-A}^A K(\sqrt{t^2+1/T^2})\,dt\le C_A B(1/T).
$$
按 $|t|\asymp 2^j/T$ 与严格下幂 $2\alpha>1$ 求和即可。将一枚非负非零 $\eta$ 代入后，$|k|,|q|$ 充分小、$1/3\le w\le2/3$ 时其 Fourier 因子实部有固定正下界。在 $m_i\le T$ 且上述参数内，总能带 $\sqrt{M^2+k^2}\le C T$。用[二粒子 Jacobian (1)](threshold.md)作下界即得 (2) 第一式。第二式由有界实现、交织总质量和[单切线谱上盖](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)得到。

在 $w,q$ 表示中作 $q$ 的逆 Fourier，记共轭位置为 $u$，则二粒子内部长度为 $\sqrt{w(1-w)}|u|$。取 $H$ 为偶紧支光滑函数的 Fourier 变换，实且 $H(0)=1$。第三项只要求
$$
 \operatorname{supp}_{u}\mathcal F^{-1}_{q\to u}
   \left[H(eM)\left(C(M)\cos(2\phi)+\frac12 E(M)\right)\right]
            \ \subset\ \{\sqrt{w(1-w)}|u|\le C_H e\}             \tag{3}
$$
沿一列 $e\downarrow0$ 成立，在重数直积分的分布意义下读。若有保持内部长度谱支撑的有界实现，则由[单切线 $J_c$ 余弦支撑](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)给出。仅在 $\nu$ 上积分后的零接触不足以当作 (3)。

## 接触的刚性

按 (2) 在 $w,q$ 的表示上有
$$
 \int \left\|C(M)\cos(2\phi)+E(M)/2\right\|^2
       \frac{d\nu\,dw\,dq}{w(1-w)(1+M^2)}<\infty .
$$
故可送 (3) 中 $e\downarrow0$。对几乎每个 $(m_1,m_2,w)$，极限在 $u$ 上支于零点，其 $q$ 变换为多项式。严格地，先保持 $m_i$ 在有界段、$w$ 在 $(0,1)$ 的内紧段，权 $(1+M^2)^{-1}$ 与 $(1+q^2)^{-1}$ 可比。在对偶图中取避开 $u=0$ 的可数稠密测试，再用 Fubini 和可分性即可。点支撑分布的多项式属于 $L^2(dq/(1+q^2))$ 时只能是常数。因此
$$
              C(M)\cos(2\phi)+E(M)/2=F(w)                         \tag{4}
$$
对几乎每对内部质量成立，$F$ 可依赖该对质量。

令 $t=M^2$，$D(w)=wm_1^2+(1-w)m_2^2$。由 $q^2=w(1-w)t-D(w)$，(4) 左边为
$$
       C(M)+E(M)/2-
          \frac{2C(M)}{Q^2}\{w(1-w)t-D(w)\} .
$$
在每个 $M>m_1+m_2$ 上，允许的 $w$ 是 $m_1^2/(1-w)+m_2^2/w<M^2$ 给出的非空开区间，这些区间随 $M$ 嵌套。故上式作为 $w$ 的二次多项式的各系数均不依赖 $M$。具体可对共同满测的任意两个 $M$ 在交叠区作多项式唯一性。由二次项 $t C(M)/Q^2$ 恒定，再看一次项可知若 $m_1\ne m_2$，则 $C(M)=0$。最后用常数项得
$$
 \boxed{\begin{aligned}
 m_1\ne m_2&:\quad C(M)=0,\qquad E(M)=B_0,\\
 m_1=m_2=m&:\quad C(M)=c(m)(1-4m^2/M^2),\qquad
                  E(M)=B_0-8m^2c(m)/M^2 .
 \end{aligned}}                                                    \tag{5}
$$
$B_0$ 是每对内部质量上的常数向量。下文在非对角取 $c=0$，$\nu_\Delta$ 表 $\nu$ 限在对角后的单变量测度。按 (2) 对 $M\le T$ 的积分除以 $T$，固定每对内部质量取极限再用 Fatou，得
$$
              \int (\|B_0\|^2+\|c\|^2)\,d\nu<\infty .               \tag{6}
$$

## 平移通量

写 $\eta_{\mu\nu}$ 为 Minkowski 度规。取
$$
  L_{\mu\nu}=P_\mu P_\nu-M^2\eta_{\mu\nu},\qquad
  V_{\mu\nu}=-(p_{1\mu}p_{2\nu}+p_{2\mu}p_{1\nu})
                    +\eta_{\mu\nu}(p_1\cdot p_2+m^2)
$$
其中 $V$ 只在 $m_1=m_2=m$ 使用。在静止系 $V$ 的空间块为 $2Q^2nn^\top-M^2I/2$，$n=(\cos\phi,\sin\phi)$。于是 (5) 等价于
$$
         \mathcal T=4c V+\tfrac12(B_0+2c)L .                      \tag{7}
$$
定义 $d\sigma(m)=\langle c(m),W(m,m)\rangle d\nu_\Delta(m)$，$d\tau=\langle B_0+2c,W\rangle d\nu$。按 (2)、(6) 都是局部有限且至多多项式增长的复测度。设 $G_m(x)=e^{-m|x|}/(4\pi|x|)$，记
$$
  \begin{split}
 H_{\mu\nu}(u,v;m)&=\partial_\mu u\,\partial_\nu v+
   \partial_\nu u\,\partial_\mu v
       -\delta_{\mu\nu}(\nabla u\cdot\nabla v+m^2 u v),\\
  I_{\mu\nu}&=\delta_{\mu\nu}\Delta-\partial_\mu\partial_\nu .
  \end{split}
$$
在分离处，
$$
 \begin{aligned}
  \langle T_{\mu\nu}(x)X(y)X(z)\rangle
    &=16\pi\int H_{\mu\nu}(G_m(x-y),G_m(x-z);m)\,d\sigma(m)\\
    &\quad + 2\pi I_{\mu\nu}^x
        \int G_{m_1}(x-y)G_{m_2}(x-z)\,d\tau .
 \end{aligned}                                                      \tag{8}
$$
若采用交换平均，第二行相应取交换平均。验证常数时用
$$
 d\omega_M(P)\,dM\,\frac{d\phi}{2\pi}
           =4\pi\,d\omega_{m_1}(p_1)d\omega_{m_2}(p_2).
$$
这是因为 $d^2\mathbf p/p^0=db\,dk/b$，两份光动量的乘积给总光动量测度乘 $dw\,dq/(w(1-w))$。其余常数按[二粒子 (1)](threshold.md)代入。每枚质量面的欧氏点波正是 $G_m$，在时间轴上作径向积分即可核对。(7) 中 $V$ 经逆 Wick 给 $H$，$L$ 给 $I$。两磁点等时且应力在较早欧氏时间时，间隙阻尼保证逐项绝对收敛。所有非共线的欧氏三点均可旋转到此构形，(8) 两侧都是欧氏张量，故由分离连续性得到全部互异构形。

在 $x$ 上取紧支光滑向量场，在 $y$ 的邻域为常向量，在 $z$ 的邻域为零。其对称梯度避开两点，故可直接检验 (8)。第二行通量为零。对每对质量，这是标量改进的分布散度恒零，因 $y\ne z$，两核的乘积局部可积。先在固定质量上检验，再在梯度支撑上用指数衰减积分，可避开质量积分跨入碰撞点的延拓。第一行由 $(\Delta-m^2)G_m=-\delta_0$ 有
$$
   \partial^\mu H_{\mu\nu}
      =-\delta_y\,\partial_{y^\nu}G_m(y-z)
       -\delta_z\,\partial_{z^\nu}G_m(z-y) .
$$
这也可直接对每个核在其奇点外作球面积分。于是[平移 Ward (5)](../../20261211-conformal-locality/stress/contact.md)给出
$$
     \partial_y K(|y-z|)
            =16\pi\int \partial_y G_m(y-z)\,d\sigma(m).
$$
两边的原函数在无穷远趋零。按 $K$ 的质量规范和 Laplace 唯一性，得到
$$
             \boxed{\qquad d\rho=(2/\pi)\,d\sigma .\qquad}         \tag{9}
$$
上式只用平移，不对迹的磁接触参数作任何选择。

## 任意底测度下的矛盾

由 (9)、(2) 和 Cauchy，
$$
    \sum_{n\ge0}
      \left(\frac{\rho([2^n,2^{n+1}))}{B(2^{-n})}\right)^2
               \le C\int\|c\|^2d\nu_\Delta<\infty .               \tag{10}
$$
这与严格滑动幂不相容。具体地，先取固定 $A>1$ 足够大。$m>A T$ 对 $B(1/T)$ 的贡献不超过 $e^{-A/2}B(1/(2T))\le B(1/T)/2$，所以 $\rho((0,AT])\ge B(1/T)/(4\pi)$。另一方面对任意固定 $L$，
$$
     \rho((0,AT])\le\rho((0,L])+
                C_A B(1/T)
                      \left(\int_{m>L}\|c\|^2d\nu_\Delta\right)^{1/2}.
$$
先除以 $B(1/T)$ 再送 $T\to\infty$，最后送 $L\to\infty$，矛盾。此证明也直接排除有限个正质量的情形，不必先分类 $\rho$ 的原子。

**使用边界。** (5) 仅需要偏振、内部接触和应力线性谱界。(9) 另需 (8) 读出真实的三点函数。若二粒子模型只拟合[端点自旋下界](../front/mode.md#与-c-的关系)或只在某些质量带给近似，尚不能使用 (9)。实际的双磁内段波可能还含其它内部运动，或者由负阶分布产生而不能用具有 (2) 的二粒子列表示。
