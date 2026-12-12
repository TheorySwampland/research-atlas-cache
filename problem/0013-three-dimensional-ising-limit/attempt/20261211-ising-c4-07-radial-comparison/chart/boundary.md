# 磁点处逐格幂的无穷小作用

固定一枚实际切线。采用 t16w 的[零面磁点 (1)–(5)](../../20261211-conformal-locality/shellflux/point.md)、[端点剖面图 (3)](../../20261211-conformal-locality/shellflux/profile.md)与 [02 单纤维质量型](../../20261211-ising-c4-02-entropy/review/internal.md)及其候选输入。沿用[奇次荷](odd.md)的物理坐标，全体光线位置概率 $p$ 已加回横向质心 $Y$，$H_g=b p(g)$。这里不能先换成原子子测度。$0<\beta<3/4$ 为磁上幂，实际取 $1/2<\beta<3/4$。

记 $\phi=\phi(0,v,y)$ 为所引磁点稿的型，$\operatorname{ad}_b\phi=[b,\phi]$ 及更高次导数均在 $b$ 有界带上按型读取。取实光滑紧支 $\chi$，$0\le\chi\le1,\ \chi(0)=1$。对 $0<h\le1$ 写
$$
        L_{h,z}=H_{\chi((\,\cdot\,-z)/h)},\qquad
        c_n=\int_{\mathbb R}\chi(t)^n dt,\qquad
        Q_{n,h}(f)=\frac1{h c_n}\int_{\mathbb R}f(z)L_{h,z}^n dz .
$$
以下 $n\ge3$ 为奇数，$f$ 为光滑紧支实窗。

## 两种极限

在 $\operatorname{Dom} b^n$ 的任意固定向量上有强极限
$$
                      Q_{n,h}(f)\longrightarrow
                          Q_n(f)=\sum_y f(y)(b p(\{y\}))^n .         \tag{1}
$$
在 $b$ 的正紧带内取 $K_*=(k^2+M^2)^{1/2}$。设 $\xi,\eta$ 各为真空及有限和 $u(b,Y)=u_0(b)u_1(Y)u_2$ 的线性组合，$u_0$ 支在正紧带，$u_1$ 为 Schwartz，$u_2\in\operatorname{Dom}M^2$。则
$$
 \boxed{\quad
 \left\langle\xi,[Q_{n,h}(f),\phi]\eta\right\rangle
       = f(y)\langle\xi,\operatorname{ad}_b^n\phi\,\eta\rangle
                       +O_{\xi,\eta,\chi,f,n}(h^{1-\beta}) .
       \quad}                                                       \tag{2}
$$
常数与 $v,y$ 无关。也可在各向量上取共同的紧物理平移带，见下文的位置估计。特别地，当 $f=1$ 于 $y$ 附近时，首项给磁点在该零方向的 $n$ 次平移导数，按所用相位为 $i^{-n}\partial_v^n\phi$。

**边界区别。** (1) 是普通范数，(2) 的 $\phi$ 是负阶型。没有把 $[Q_{n,h}(f),\phi]$ 的极限直接认作 $[Q_n(f),\phi]$。即使 $p$ 纯非原子，(1) 右侧为零仍不与 (2) 矛盾。下文最后一节给一项可在原 Hilbert 空间直接使用的后果。

## 有限带上的窄格

在共同正紧 $b$ 带，$K_*$ 与 $\sqrt a$ 有相当的图范数。对任何整数 $m\ge1$，有
$$
       \|L_{h,z}^m\xi\|\le C_m h^{1/2},\qquad
       \|K_* L_{h,z}^m\xi\|\le C_m h^{-1/2}.                        \tag{3}
$$
真空部分为零。为证第一式，取 $g=\chi((\,\cdot\,-z)/h)$。$|p(g)|^{2m}\le p(|g|^2)$。固定内部谱点和 $b$ 以后，积分 $Y$ 时用输入的 $Y$ 上确界，
$$
                     \int p(|g|^2)\,dY=h\int|\chi|^2 .
$$
对上确界的平方再按内部谱和 $db/b$ 积分，可用 $Y$ 的一次 Sobolev 上盖，即 $\|\xi\|^2+\|k\xi\|^2$ 的固定倍数。因此也适用于紧物理能带输入。同理 $\langle \xi,p(|g'|^2)\xi\rangle\le C_\xi/h$。第二式用带回质心的质量型
$$
 \begin{aligned}
  \|K_* p(g)^m u\|^2
     &=m^2\langle u,p(g)^{2m-2}p(g'^2)u\rangle
                                   +\Re\langle K_*^2u,p(g)^{2m}u\rangle .
 \end{aligned}
$$
取 $u=b^m\xi$ 即得。此式在每个固定 $h$ 的光滑窗上成立，不要求 $K_*^2 p(g)^m u$ 存在。所有向量都可再乘 $b$ 的任意固定非负幂。

## 两端都有一份窄格

对任意 $m,d\ge1$，
$$
        |\langle L_{h,z}^m\xi,\phi L_{h,z}^d\eta\rangle|
                             \le C_{\xi,\eta,m,d}h^{1-\beta}.       \tag{4}
$$
确实由[点型稿 (3)](../../20261211-conformal-locality/shellflux/point.md#点型的构造)，在共同正紧 $b$ 带两端取 $K_*\le R,\ R\ge1$ 时，夹在两端的磁点范数至多 $C R^\beta$。在每个 $K_*\asymp R$ 的二幂带，向量由 (3) 有上盖 $C h^{1/2}\min(1,(Rh)^{-1})$。为避免低带的对数损失，先将 $K_*\le1/h$ 合为一带，以上才按二幂段分。双和用较大截止量的 $\beta$ 次幂，因 $\beta<1$，高端可和，得 (4)。对每个固定 $h$，各向量已在点型的两槽域中，故级数确实是该型的配对。

## 从单格到整个窗

在 $b$ 有界带，剖面乘子 $L=L_{h,z}$ 满足
$$
                    (\operatorname{ad}_L)^n\phi
                  = \chi((y-z)/h)^n(\operatorname{ad}_b)^n\phi.      \tag{5}
$$
这是[磁点完整共轭](../../20261211-conformal-locality/shellflux/point.md#结论)对实参数作 $n$ 次微分。每个固定 $h$，$L,b$ 在该带的点型图域上都是有界乘子，前者用剖面图估计及 $K_*$ 与 $\sqrt a$ 的等价性。若 $\chi((y-z)/h)=0$，则已在一次导数得到 $L$ 与 $\phi$ 按型交换，故 $[L^n,\phi]=0$，无需使用 (4)。其余 $z$ 的总长度至多 $C_\chi h$。在该段上，(5) 的两端极项是 $[L^n,\phi]$，因为 $n$ 奇。中间项全由 (4) 上盖。乘 $f(z)/(h c_n)$ 积分，$f$ 在 $y$ 点的近似单位误差为 $O(h)$，得 (2)。

对 (1)，逐谱点从 $p^{\otimes n}$ 积分表示 $Q_{n,h}$。积分核
$$
              \frac1{h c_n}\int f(z)
                             \prod_{i=1}^n\chi((y_i-z)/h)\,dz
$$
按 Hölder 不超过 $\|f\|_\infty$，趋于同点指标乘 $f(y_1)$。故由支配收敛得 (1)。$n=1$ 时同一证明给完整的 $H_f$，不应只保留原子。

## 一项可直接传递的下界

以下在全物理空间有磁场及相应剖面输入时使用。取 $0<b_0<b_1$，$u$ 在此 $b$ 带并有紧物理能量支撑。对 $0\le g\le1$ 光滑紧支且 $g=1$ 于某一开区间 $J$，记 $p_{h,y}=p(g((\,\cdot\,-y)/h))$，假定 $0\in J$。取 $0<\delta<1$ 固定。若 $\langle u,\phi(0,v,y)\Omega\rangle$ 在某一有限横窗 $I$ 上模至少为 $c>0$，则
$$
         \|\mathbf1_{\{p_{h,y}>1-\delta\}} u\|^2
                                   \ge c' h^{2\beta}
                          \qquad(0<h\le h_0,\ y\in I).              \tag{6}
$$
为证，取 $0\le F\le1$ 光滑，在一附近为一，支在 $(1-\delta,2)$。由真空腿的剖面身份，
$$
            \langle F(p_{h,y})u,\phi(0,v,y)\Omega\rangle
                     =\langle u,\phi(0,v,y)\Omega\rangle .
$$
事实上固定 $h,y$ 时，$p_{h,y}$ 是负阶中该真空腿的特征值一的乘子。可先由 (5) 的一次式在正紧带除掉 $b$，再用 Fourier 演算。令 $m_y=\|\mathbf1_{\{p_{h,y}>1-\delta\}} u\|$。沿用 (3) 的质量式，以 $F$ 换取幂，得
$$
         \|K_*F(p_{h,y})u\|^2
              \le C h^{-2} m_y^2+C\|K_*^2 u\|m_y.
$$
确实二次速度为 $F'(p_{h,y})^2p(h^{-2}g'((\,\cdot\,-y)/h)^2)$，由 $F'$ 的支撑给第一项。链法则可由多项式在 $[0,1]$ 上按 $C^1$ 逼近，由同一质量式作用于多项式之差得质量图收敛。若 $m_y<h^2$，右端为 $O(h^2)$，从点型连续性得 $c\le C h$，对充分小的 $h$ 不成立。故 $\|K_*F(p_{h,y})u\|\le C h^{-1}m_y$。再按 (4) 的单端求和法，在 $R=h^{-1}$ 上下分带，得
$$
                       c\le C h^{-\beta}m_y .
$$
这给 (6)。若 $I$ 正长度，积分再用 $\int p_{h,y}\,dy=h\int g$，得
$$
       \left\|\mathbf1_{\{\exists y\in I:\ p_{h,y}>1-\delta\}}u\right\|^2
                                  \ge c'' h^{2\beta-1}.             \tag{7}
$$
其中 $I$ 可取开窗，存在性由一列稠密中心判定。这里的估计只说明在固定磁波向量上任意小横窗都要有接近全部光向动量的事件，没有推出该事件在 $h=0$ 仍有正质量。
