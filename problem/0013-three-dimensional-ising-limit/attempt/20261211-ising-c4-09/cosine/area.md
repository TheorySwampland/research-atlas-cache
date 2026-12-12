# 两窗四角实压、模比积分和混合零点

采用[差窗模比较](difference.md)与[双条带稿](strip.md)。有限图上只用有限零场铁磁输入。实际磁切线上另用 [t13s 严格次二次增长 (5)][ray]、[热力学极限的相对密度界 (4)][mix] 以及固定源指数矩传递。以下候选推导待独立审读。

## 陈述

$x,y$ 非零非负，有限图为站窗，实际切线为光滑紧支窗。简记
$$
 Z(z,w)=E\exp(zX(x)+wX(y)),\quad P(s,t)=\log Z(s,t),\quad
 c(s,t)=\partial_{st}P(s,t)\ge0 \qquad (s,t\ \text{实}) .
$$
令 $a_*=1/F(x), b_*=1/F(y)$。假设实交叉积分有限，
$$
   \Omega=\iint_{\mathbb R^2} c(s,t)\,ds\,dt<\infty.
$$
有限图上两窗支撑不交即可，实际切线上例如内窗和有足够间隔的外壳窗。对 $0<a<a_*,\ 0<b<b_*$ 写
$$
 \begin{aligned}
 H_{a,b}(s,t)&=\log\left|
                  \frac{Z(s+\mathrm i a,t-\mathrm i b)}
                       {Z(s+\mathrm i a,t+\mathrm i b)}\right|,\\
 L(a,b)&=\iint_{\mathbb R^2} H_{a,b}(s,t)\,ds\,dt,\qquad
 E(a,b)=2ab\Omega-L(a,b) .
 \end{aligned}
$$
这里 $E(a,b)$ 表示函数，期望号 $E$ 后不带这一参数对。

**结论。** $H_{a,b}\ge0$，分母为零时取 $+\infty$。$E(a,b)$ 连续、非负、联合凸，对每个坐标非减。具体地

$$
 \boxed{\quad
 E(a,b)=2\pi\int_{\mathbb R}
          \sum_{\substack{Z(z,t+\mathrm i b)=0\\0<\Im z<a}}
                          (a-\Im z)\,dt .
        \quad}                                                       \tag{1}
$$

根按重数计，交换两窗有对称公式。且
$$
                 \boxed{\quad E(a,b)=0\iff F(ax+by)\le1.\quad}        \tag{2}
$$
因此在整座正窗首根矩形内，$H$ 的积分有双线性上盖。由两窗合成后有无提前的首根，精确决定上盖是否取到。

## 实轴积分

在 $[-R,R]^2$ 上积分得
$$
   \int_{[-R,R]^2}c=2P(R,R)-2P(R,-R).
$$
若两区联合律相对于边际乘积的密度有正上下界，四角各自减去两边的实压后有统一上盖和下盖，于是 $\Omega$ 有限。实际场这里仅用[相对密度界][mix]可传递的几何，在每个有限 $R$ 先传格极限。有限图若支撑不交，设将两组正支撑分别接成两站后的零场二点为 $d$，则
$$
                       \Omega=4\operatorname{arctanh} d .
$$
确实 $R\uparrow\infty$ 时四角分别只剩两组自旋各自钉满相应符号的概率，确定性指数因子抵消。这里没有把连续场的强度极限未经证明地换到格极限之前。

## 每条水平线上的零点扣除

固定 $b,t$，置
$$
 f(z)=Z(z,t+\mathrm i b)/Z(z,t-\mathrm i b).
$$
它在 $0<\Im z<a_*$ 内全纯且模不超过一，实轴上模一，均由[差窗比较](difference.md)。记
$$
   W(s,u)=-\log|f(s+\mathrm i u)|,\qquad
   D(s,t)=\partial_u W(s,0)=2\Im\partial_z\log Z(s,t+\mathrm i b) .
$$
实 $s$ 下，$v\mapsto\Im\partial_z\log Z(s,v)$ 是宽 $b_*$ 条带中的非负调和函数，实边界值零，在较窄闭条带上一致有界，见 [合并稿 (2)](combine.md)。取 $b<d<b_*$。在虚高 $b$ 和在零处取导，分别用[双条带稿](strip.md)的一变量上边 Poisson 核 $P_d$ 和 $k_d/d$，它们对实坐标积分分别为 $b/d$ 和 $1/d$。由 Tonelli，
$$
       \int D(s,t)\,dt=2b\int c(s,t)\,dt,\qquad
                  \iint D(s,t)\,ds\,dt=2b\Omega .                \tag{3}
$$

对几乎每个 $t$ 有 $\int D(s,t)\,ds<\infty$。任取 $0<u\le a$，有
$$
                      \int W(s,u)\,ds\le u\int D(s,t)\,ds.           \tag{4}
$$
确实 $W$ 是非负超调和函数。以 $0,u$ 为条带边界，在上边用任何不超过 $W(\cdot,u)$ 的非负紧支连续函数 $l$，下面取零。对应的 Poisson 积分不超过 $W$，由大矩形比较再用积分的横向衰减。实轴向内法导数亦不超过 $D$，积分给 $u^{-1}\int l\le\int D$。用截断和扩大支撑得 (4)，上边的孤立对数奇点不影响逼近。

取 $0\le\chi_R(s)=\chi(s/R)\le1$，光滑紧支，随 $R$ 增长至一。由 $\Delta W=-2\pi\sum\delta_{z_j}$，乘 $\chi_R(s)(a-u)$ 在 $0\le u\le a$ 分部，得
$$
 \begin{aligned}
 \int\chi_R(s)W(s,a)\,ds
    &=a\int\chi_R(s) D(s,t)\,ds
        -2\pi\sum_{0<\Im z_j<a}\chi_R(\Re z_j)(a-\Im z_j)\\
    &\quad-\int_0^a(a-u)\int \chi_R''(s) W(s,u)\,ds\,du .
 \end{aligned}
$$
在固定 $R$ 的紧盒上可逐个减去零点的对数奇性再积分；顶边恰有零点时按高度取极限，局部对数积分连续，顶边零点权为零。末项由 (4) 和 $\|\chi_R''\|_\infty=O(R^{-2})$ 消失。送 $R$ 到无穷，再对 $t$ 积分，(3) 给 (1)。交换两窗时分子的模按共轭相同，得到对称公式。这也给出分别凸、非减和局部有界，故联合连续。

若 $F(ax+by)\le1$，$0<u<a$ 时首根凸性给 $F(ux+by)<1$，故 $Z(s+\mathrm i u,t+\mathrm i b)$ 对实 $s,t$ 非零。反之，$F(ax+by)>1$ 而 $F(by)<1$，沿 $u$ 增加遇到严格内部的一个根 $Z(\mathrm i u,\mathrm i b)=0$。固定一个小闭圆盘含此根，边界无零，完全落在开条带中。对所有足够小的实 $t$，Rouché 给至少一根仍在该盘里，所以 (1) 为正，得 (2)。

## 联合凸性

令
$$
 P_\pm=\log|Z(s+\mathrm i a,t\pm\mathrm i b)|,\qquad
 U_-=P_- -P(s,t),\qquad H=P_- -P_+.
$$
在任意内紧宽度范围 $U_-$ 一致有界，由[差窗稿 (1)](difference.md)。另有
$$
    \lim_{R\to\infty}\frac1{R^2}
        \int_{[-R,R]^2}|U_-|\,ds\,dt=0                              \tag{5}
$$
对这些宽度一致。确实，实场倾斜下令 $Y=aX(x)-bX(y)$，则
$1-|E_{s,t}e^{\mathrm iY}|\le\operatorname{Var}_{s,t}Y/2$，由先减去均值再取实部。模有统一正下界，故 $|U_-|\le C(P_{ss}+P_{tt})$。有限图上 $P$ 一阶导数有界。实际切线上由 [严格次二次增长 (5)][ray] 对 $x,y$ 的共同正包络与有号源的绝对值比较，$0\le P(s,t)\le C(1+|s|+|t|)^{4/3}$。凸性以距离 $R$ 的割线给大盒内一阶导数的绝对值为 $O(R^{1/3})$。积分二阶导数遂得 (5)。同一平均估计也对 $H$ 成立，因为 $0\le L(a,b)\le2ab\Omega$。

对任意实 $p,q$，用算子 $D=p\partial_a+q\partial_b$。复直线上的对数模在无零处调和，在可能有零处次调和。因此按分布
$$
 D^2 H\le -(p\partial_s-q\partial_t)^2 P_-
                  +(p\partial_s+q\partial_t)^2 P_+
          = -(p\partial_s+q\partial_t)^2 H+4pq\partial_{st}P_- .
$$
例如可先将 $P_+$ 换成 $\frac12\log(|Z|^2+\epsilon)$ 取相应次调和式再传分布极限，局部可积性也由 $H$ 的总量界给出。对 $s,t$ 用 $\chi_R(s)\chi_R(t)$ 积分。所有作用在 $H$ 与 $U_-$ 的实变量二阶导数都可移到截断上，以 (5) 消去。$\partial_{st}P=c$，故在宽度开矩形上 $D^2 L\le4pq\Omega$。这正是 $D^2 E\ge0$。由连续性得联合凸性。

本稿的零点积分精确，未控制不同格距取极限时的四角实压差，也没有证明 $E$ 的尺度演化具有单调性。

[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
