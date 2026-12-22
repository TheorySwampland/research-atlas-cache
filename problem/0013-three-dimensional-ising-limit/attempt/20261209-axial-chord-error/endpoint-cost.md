# 边际指数要求负弦差在原尺度上积累多快

记 $P(N)=\sum_{2\le n\le N}(\log n)(-c_n)_+/n$、$p_*=\liminf[-\log q(n)]/\log n$，令

$$
g(T)=\sqrt{\log T\,\log\log T}\quad(T>e),\qquad
K=\tfrac12\log 2\,\log(3/2).
$$

沿用仓内标记电流的振幅记录下界后，原来的严格幂判据可放宽为

$$
P(N)=o\big(g(\log N)\big)\quad\Longrightarrow\quad
p_*<3/2. \tag{1}
$$

这允许所问的单侧部分和缓慢发散。严格幂分支继承原稿的非高斯子列，且此增长条件仍给全尺度协方差唯一性。下文估计没有验证 (1) 的前件。[旧稿的有界部分和判据](https://github.com/TheorySwampland/ising-model-cache/blob/d372d2292e33532965ff7c5309aaf8621546666d/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md) · [分离四窗的严格幂分支](../20261205-four-source-bubble/four-point.md)

## 无需假定指数存在的振幅上界

用真实轴转移写 $Q(r)=\int z^r\,d\nu(z)$，使 $Q(n)=q(n)$，置 $f(t)=\log Q(e^t)$。设 $b=\log2$、$d=\log3$，三角核 $k(u)$ 在 $[0,b]$ 为 $(1-\theta)u$，在 $[b,d]$ 为 $\theta(d-u)$，其余为零。面积为 $K$。给定 $p\in[1,2]$，令

$$
V_p(t)=K^{-1}\int_0^d k(u)[f(t+u)+p(t+u)]\,du,\qquad
D(t)=(1-\theta)f(t)+\theta f(t+d)-f(t+b).
$$

积分两次分部给 $K V_p''=D$。正轴矩与 $q(n)\gtrsim n^{-2}$ 给 $|f(t)|+|f'(t)|\le C(1+t)$ 于 $t\ge1$。例如 $|f'|$ 等于倾斜能量 $-e^t\log z$ 的期望，由半尺度指数矩分割尾部得到此界。因此 $D$ 与其一阶导数均为 $O(1+t)$。在 $[\log n,\log(n+1)]$ 上用左端点和长度 $1/n$ 计算 $t(-D(t))_+$ 的积分，单格误差为 $O((1+\log n)^2/n^2)$。末格部分区间和固定初段只付有界误差。特别地，任意 $t\ge t_0=1$ 都满足

$$
V_p(t)-tV_p'(t)
 =V_p(t_0)-t_0V_p'(t_0)-K^{-1}\int_{t_0}^t sD(s)\,ds
 \le C+K^{-1}P(\lfloor e^t\rfloor). \tag{2}
$$

这一步在积分前保留了所需符号，并允许 $P$ 发散。[原轴正转移，命题 A.6](https://arxiv.org/html/1912.07973v4#A1.SS3) · [旧稿的三角核与分格误差](https://github.com/TheorySwampland/ising-model-cache/blob/d372d2292e33532965ff7c5309aaf8621546666d/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md)

取 $p=p_*$ 时，$\limsup V_p(t)/t=0$。确实，$f$ 非增，所以 $V_p(t)$ 夹在 $pt+f(t+d)$ 与 $pt+f(t)+pd$ 之间。下指数给后者除以 $t$ 的上极限为零，前者在实现 $p_*$ 的整数半径往左平移 $d$ 后亦达到此上极限。离散取整的误差由上述导数界支付。对 (2) 使用 $-(V_p(t)/t)'=(V_p-tV_p')/t^2$，从 $T$ 积至一列 $V_p(t)/t\to0$ 的右端，得到

$$
\log(n^{p_*}q(n))
\le C+\frac{T}{K}\int_T^\infty
            \frac{P(\lfloor e^s\rfloor)}{s^2}\,ds,\qquad T=\log(n/3)\ge1. \tag{3}
$$

左边用 $V_p(T)\ge f(\log n)+p\log n-pd$。当右端积分无穷时，该式只给平凡上界。由于 $T\int_T^\infty g(s)\,ds/s^2\sim g(T)$（由 $Tg'(T)/g(T)\to0$ 分部积分），(3) 给出同一整数半径下的比较

$$
\limsup_{N\to\infty}\frac{P(N)}{g(\log N)}
\ \ge\ K\limsup_{n\to\infty}
            \frac{\log(n^{p_*}q(n))}{g(\log n)}. \tag{4}
$$

若左端有限，先以任意大于它的常数乘 $g$ 上盖全部晚积分，再令常数下降。左端无穷时 (4) 自动成立。

可以在显式序列上核对符号与 $K$。若晚半径恰取 $q(n)=n^{-p}(\log n)^a$，其中 $a>0$，把 $\log(t+u)$ 在 $u=0$ 处展开，得 $c_n=-aK/t^2+O(t^{-3})$，$t=\log n$。因此 $P(N)=aK\log\log N+O(1)$。只知道点值的渐近等价时，次领先振荡还可能贡献同阶负部。[具有固定领先振幅的原尺度对照](comparison-kernel.md)

## 与真实电流的振幅记录合用

仓内标记宽环估计给出，对所有充分大的整数 $X$，

$$
\log\!\left(2+\max_{3\le r\le X} r^{3/2}q(r)\right)
     \ge c\,g(\log X). \tag{5}
$$

该式是关于临界原格的研究手稿输入，依赖宽环上四源电流交点的下尾估计。这里只使用其陈述。令 $r$ 实现最大值。沿 $X\to\infty$ 有 $r\to\infty$，且 $g(\log r)\le g(\log X)$，故在 $p_*=3/2$ 时 (4) 的右边严格为正。公开的 Duminil-Copin–Panis 估计另给 $p_*\le3/2$，因为任何全尾 $q(n)\le n^{-3/2-\delta}$ 经 MMS 壳求和都会违反定理 1.3。因此 (1) 成立。若 (1) 的前件成立，则分部求和还给 $\sum (-c_n)_+/n<\infty$，这里使用 $\int^\infty g(s)\,ds/s^2<\infty$。旧稿的不带对数权的单侧判据随即给出协方差唯一性。[标记宽环及轴向记录，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md) · [Duminil-Copin–Panis，定理 1.3、式 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1)

还有一个每个截止都成立的估计。固定 $0<\alpha<1$，取 $T=\log N$。在同一项手稿输入 (5) 下，

$$
 P(N)+C T^{\alpha-1}[\log(N^{3/2}q(N))]_+
       \ge c_\alpha g(T) \qquad(N\text{ 充分大}). \tag{6}
$$

为证，取 $p=3/2$ 并在 $[t_0,T]$ 对 $V_p$ 减去连接两端的直线。在任意内点 $s$，由一维 Dirichlet Green 函数，其高于直线的部分至多 $K^{-1}\int_{t_0}^T t(-D(t))_+dt$。确切地，Green 核为 $(\min(s,t)-t_0)(T-\max(s,t))/(T-t_0)$，在该区间介于零和 $t$ 之间。令 $X=\lfloor\exp(T^\alpha)\rfloor$，在 (5) 中选取 $r\le X$，取 $s=\log(r/3)$。前段的单调夹逼给 $V_p(s)\ge\log(r^p q(r))-O(1)$，$V_p(T)\le\log(N^p q(N))+O(1)$。直线的右端权至多 $C T^{\alpha-1}$，且 $g(\log X)/g(T)\to\sqrt\alpha$。合并分格误差即得 (6)。它说明一次很大的历史振幅可以由截止处的当前振幅支付，所以 (4) 给出的端点下界保留上极限量词。
