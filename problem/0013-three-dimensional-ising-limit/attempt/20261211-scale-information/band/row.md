# 后验协方差的高频行与每个非零动量上的弱精度展开

ising-04，Lacia。沿用 [协方差损失 (1)–(2)](loss.md) 和 [逆后验谱 (1)、(4)、(6)、(7)](../fisher/precision.md)。本页用 [开壳分隔 (1)](../../20261211-tangent-uniqueness/box/markov.md)、[磁点插入末式](../../20261211-conformal-locality/local/point.md) 与 [单行矩 (3)](../intertwine/row.md)。都是对实际切线的候选输入，未逐稿全核。只用**立方开壳**，无需尺度律或球面反演。

## 结论

$X$ 为题定三维最近邻、精确临界、零场、无限体积自由态的一条实际磁切线，探针方差一。$k=\widehat K$ 为磁二点谱。给出单位精度全空间报告，记后验核为 $C_*$。用 $x$ 的任一体积一立方作平均，把 $x$ 也计入下文的概率范数。对 $|p|\ge 1$ 写
$$
       F(x,p)=\int e^{ip\cdot u} C_*(x,x+u)\,du-k(p).
$$
固定 $0<c<C<\infty$，令 $P\to\infty$。对 $F$ 及其任一固定阶动量导数 $H=\nabla_p^j F$，任意固定 $2\le q<\infty,\ \varepsilon>0$，有
$$
 \boxed{\begin{aligned}
    \Big\|\sup_{cP\le |p|\le CP}|H(x,p)|\Big\|_q
                                      &\le C_\varepsilon P^{-3/2+\varepsilon},\\
    \sup_{cP\le h\le CP}
       \left\|\left(\int_{S^2}|H(x,h\omega)|^2d\omega\right)^{1/2}
                         \right\|_q   &\le C_\varepsilon P^{-5/2+\varepsilon},\\
    \sup_{cP\le |p|\le CP}\|H(x,p)\|_2
                                      &\le C_\varepsilon P^{-5/2+\varepsilon},\\
    \sup_{cP\le |p|\le CP}\|H(x,p)\|_4
                                      &\le C_\varepsilon P^{-2+\varepsilon}.
 \end{aligned}}                                                     \tag{1}
$$
常数可依 $j,q,c,C$，对切线一致。$d\omega$ 是单位球通常面积元，张量范数取欧氏范数。

对任意精度 $t>0$，以 $\widehat B_t(p)$ 记随机行的期望，$V_t(p)$ 记其方差，$w_t=V_t/\widehat B_t^2$。令 $p_+=3-2a<2$。在**每个**紧频环 $0<c\le |p|\le C$ 上，对任何 $0<\gamma<(4a-1)/p_+$，一致有
$$
 \boxed{\begin{aligned}
      w_t(p)&=O_\gamma(t^\gamma),\\
      \frac1{\widehat B_t(p)}
             &=\frac1{k(p)}+t+\int_0^t w_u(p)\,du,\\
      0\le \frac{k(p)}{1+t k(p)}-\widehat B_t(p)
             &\le C_\gamma t^{1+\gamma}\qquad(0<t\le1).
 \end{aligned}}                                                     \tag{2}
$$
特别是 [精度差积分 (2)](../fisher/precision.md) 在所有 $p\ne0$ 绝对收敛且成立。这里没有得到不同切线的 $k$ 相等。

## 一个未观测立方中的导数

先说明 $C_s$ 的记号，$0<s\le1$，只给出 $Q_s(z)$ 外的单位精度报告，令 $\mathcal Y$ 为所给资料。若 $|x-z|\ge4\sqrt{3}s$，则 $w\in Q_{s/32}(z)$ 时，对每个整数 $m\ge0$ 有
$$
       \|\nabla_w^m C_s(x,w)\|_{L^q(\Pr)}
                    \le C_{m,q}s^{-m}g(s)^2 .                      \tag{3}
$$
本节暂不在 $x$ 上平均，取几乎处处的 $x$。证明要点是只让开壳上有界的插入与 $x$ 端的条件均值相乘。

令 $\mathcal A$ 为真磁场在 $Q_{s/2}(z)\setminus\overline Q_{s/3}(z)$ 中的资料。条件于 $\mathcal A$ 后内外独立。$u(w)=E[X(w)\mid\mathcal A]$ 在所述内部有平滑代表，且
$$
        \|\nabla^m u(w)\|_\infty\le C_m s^{-m}g(s)
$$
由 [磁点插入](../../20261211-conformal-locality/local/point.md) 对任意远处可积读数的界与对偶性得到。该界只用该稿末段的磁场平移导数。对 $x$ 端，
$$
        v(x)=E[X(x)\mid\mathcal A\vee\mathcal Y],\qquad
        \|v(x)\|_q\le C_q g(s) .                                    \tag{4}
$$
在原格先多给出 $Q_{s/4}(x)$ 外的全部自旋。未读内报告时，中心小邻域均值由正负臂控制在 $C g(s)$ 内，已知的外报告只多给出独立噪声。再读局部报告，逐站实场上盖使中心条件均值鞅的括号至多为
$$
         C\int_{|r|\le C s} K(r)^2\,dr
                       \le C s^3 g(s)^4\le C g(s)^2
$$
的格上一致版本。于是任意固定阶矩有 (4) 的界。这里的上盖对 $x$ 附近足够小的每枚概率窗成立。传极限时先与 $(\mathcal A,\mathcal Y)$ 中有限组固定光滑读数的有界连续函数配对，按原格联合矩收敛及 Hölder，配对至多为 $C_q g(s)$ 乘该函数的共轭指数范数。柱函数稠密后得条件均值的 $L^q$ 界。任意有号测试可按绝对权重积分，得局部 $L^1(dx)$ 到 $L^q(\Pr)$ 的算子界，或对平均窗作弱极限，即得 (4) 的可测核版本。此处没有直接使用未磨光的真场点值。

由开壳分隔及仪器噪声独立，先在两个磁窗上有
$$
        C_s(x,w)=E[u(w)v(x)\mid\mathcal Y]
                    -E[u(w)\mid\mathcal Y]E[v(x)\mid\mathcal Y].
$$
左端按两点核读取，故可让 $w$ 导数全落于 $u$，得到 (3)。所需的 $(s,z)$ 可限制为可数套。对零场核也有
$$
       |\nabla^m K(r)|\le C_m |r|^{-m} g(|r|)^2\qquad(r\ne0).         \tag{5}
$$
在两端相距固定比例的开壳上取条件均值即得。此式在大距离同样成立，未给出任何报告时，(4) 直接用正负臂即可。

## 以任意高阶差分避开未观测区的边缘

取实偶光滑紧支 $\chi$，在 $|u|\le 1$ 内恒一。写
$$
       R_x(u)=C_*(x,x+u)-\chi(u) K(u).
$$
令 $D_h^m$ 表步向量 $h$ 的 $m$ 次向前差分，未除以步长。对每个多重指标 $\lambda$、$q\ge2$ 与每个小 $\varepsilon>0$，可选足够大的固定 $m$ 使
$$
 \left\|\left(\int
        |D_h^m [u^\lambda R_x(u)]|^2\,du\right)^{1/2}
                                     \right\|_q
                         \le C |h|^{3/2-\varepsilon}
                         \qquad(0<|h|<1/2).                         \tag{6}
$$
只需证明 $h$ 足够小时的上盖。以下把 $s$ 取为与 $|h|^{1-\delta}$ 可比的二幂数，$L=|h|^{-\delta}$，$\delta>0$ 在最后按 $\lambda,\varepsilon$ 取小，$m$ 再取大。可令 $m|h|<s/256$。

* $|u|\le 32s$ 时用 [损失 (1)](loss.md)，每个平移项在概率 $q$ 次范数中至多常数，故在 (6) 只花 $C s^{3/2}$。这是用 $C_*-K$ 的关键位置。
* $32s<|u|\le L$ 时，在距 $x+u$ 小于 $s/256$ 处取有理中心 $z$。把差分各项的核同时换为同一 $C_s$。由 [损失 (2) 的补完版](loss.md)，代价在 $L^q$ 中至多 $C_m L^{|\lambda|}s^{3/2} g(|u|)^2$。在 $u$ 上积平方、开根，只须再乘 $C(1+L)^{3/2}$，因为 $4b<3$。在替换后的差分里，(3)、(5) 给出上盖
$$
      C_{m,\lambda} L^{|\lambda|} (|h|/s)^m g(s)^2 .
$$

此处 $C_s$ 的中心在每组差分中固定。可以取对不同的 $u,x$ 可测的第一枚可用有理中心，所有逐点界在可数交的满测集上成立。

* $|u|>L$ 时按 [远端 (3)](../../20261211-c4-06-exterior-response/information/kernel.md) 或 [行矩尾](../fisher/precision.md#核与尾部) 用 $O_N(L^{-N})$。若只用后者，在每个二幂环带用 $C_*^q\le K^{q-1} C_*$ 后作 Hölder，按任意高阶平均位移矩求和，便得带任意固定多项式权的二次空间尾。

以上各段均先按 Minkowski 在概率上取 $q$ 次范数，再对 $u$ 积平方。取 $\delta$ 使 $\delta(|\lambda|+3)<\varepsilon$，再用 $g(s)^2\lesssim s^{-2b}$ 取足够大的 $m,N$，便得 (6)。对每个固定 $h$ 足够，后面无需遍历不可数步长取满测集。

## 球面迹与点态界

在 $cP/2\le |p|\le2CP$ 上，取三个坐标步长 $h_i=\theta e_i/P$，$0<\theta<\pi/(2C)$ 固定。三个差分乘子的模平方和有正下界。Plancherel 和 (6) 因此给
$$
       \left\|\left(\int_{cP/2\le |p|\le2CP}
                |\nabla^j_p F(x,p)|^2\,dp\right)^{1/2}\right\|_q
                            \le C_{j,q,\varepsilon} P^{-3/2+\varepsilon}.
                                                                    \tag{7}
$$
把 $\widehat{\chi K}$ 换成 $k$ 的代价在非零高频区是任意负幂，由 (5) 对 $u^\lambda(1-\chi)K$ 取足够高阶的可积导数即可。这里 (7) 仍对每个固定阶的动量导数成立。

对单位动量球上的局部 $H^2$ 到 $L^\infty$ 估计，右端均可用 (7) 的大环带支付，故有 (1) 首行。沿半径在 $[h-1,h+1]$ 作一维 $H^1$ 点估计再积球面，右端相对于大环带的平方积分获得 $C P^{-2}$ 的因子，便得第二行。联合旋转不变性使同一半径上的 $E|H|^q$ 不随方向改变，第二行给第三行。对第四行先积分角变量，
$$
      E\int_{S^2}|H|^4\,d\omega
                 \le E\left[\sup_{\omega}|H|^2
                                    \int_{S^2}|H|^2\,d\omega\right]
                 \le C_\varepsilon P^{-8+4\varepsilon}
$$
由前两行及 Cauchy 即得。频率各阶导数的版本可直接在行积分下取得，任意阶位移矩提供支配。

## 转到弱精度

对 $t\downarrow0$ 选 $r=r_t$ 满足 $t\mu_r=1$，用 [逆后验谱 (7)](../fisher/precision.md) 的单位换算，$r\gtrsim t^{-1/p_+}$。故在正紧频环上，真实单行 $A_t(x,p)=\int C_t(x,x+u)e^{ip\cdot u}du$ 有
$$
     E|A_t(x,p)-k(p)|^2
       \le C_\varepsilon t^{-2} r^{-5+\varepsilon}
       \le C_\gamma t^\gamma .                                    \tag{8}
$$
此处 $x$ 按开头作平均，右边第一式在切线 $X^r$ 的单位精度上使用 (1)。因 $k(p)$ 在所取频环上有共同的正下界，(8) 既给 $\widehat B_t\to k$，又给 $w_t$ 的上盖。对 [逆后验谱 (1)](../fisher/precision.md) 在下端取极限，得到 (2)。同稿在精度无穷端的推导逐点适用。

**边界。** 本页给出所有实际切线一致的高频余量，不识别任一固定精度的单行方差函数。精度积分的低端已经可积，仍缺其全部精度值的比较。
