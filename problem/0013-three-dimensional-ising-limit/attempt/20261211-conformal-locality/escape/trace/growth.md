# 大球径向熵的线性下界

采用[径向方向得分 (1)](current.md)的候选输入，沿用[短距一阶调和矩](../length/short.md)的 $b_X,\mathcal B_X$。置
$$
         c_X=\frac{8\pi^2}{3}\mathcal B_X
               =\frac{8\pi^2}{3}\int_0^\infty u^4 b_X(u)\,du .
$$
该常数有限，在 $P\ne Q$ 时严格正。则对 $R\ge0$、$L>0$ 一致有
$$
 \boxed{\qquad
       \Phi(R+L)-\Phi(R)
          \ge c_X L-C\int_0^\infty
                             \min(u,L)u^4 b_X(u)\,du .
 \qquad}                                                           \tag{1}
$$
余量在 $L\ge1$ 时至多 $C_X(1+\log L)$。特别 $\liminf_{R\to\infty}\Phi(R)/R\ge c_X$。若 $\int_1^\infty u^5b_X(u)\,du<\infty$，则 (1) 的余量可取与长度无关的常数。

还可用固定实 $a\in C_c^1((0,\infty))$ 作平滑平均，有
$$
  \boxed{\quad
       \int_0^\infty a(r/L)^2\big(c_X-\Phi'(r)\big)\,dr
          \le C_a L\int_0^\infty
                           \min\big((u/L)^2,1\big)u^4 b_X(u)\,du .
  \quad}                                                           \tag{2}
$$
右侧在 $L\ge1$ 时一致有界，若 $u^6 b_X(u)\to0$ 当 $u\to\infty$，则为 $o(1)$。此处 $\Phi'$ 是按半径求导，和对数半径的 $\phi'$ 不同。本页未得匹配的上界。

## 截断对数

先取 $R>0$，令 $h(t)$ 为 $t$ 截到 $[\log R,\log(R+L)]$。可在略大的紧段内以光滑逼近导数，恒有上盖一。代入[方向得分 (1)](current.md)，右边恰为 $\Phi(R+L)-\Phi(R)$，左边按 $m<\infty$ 和至少一端在固定球内作支配收敛。

写 $y=x+z$、$u=|z|$。只保留
$$
            R+2u<|x|< R+L-u .
$$
在这一区域两端都未截断且 $u/|x|\le1/2$。取 $x=r\omega$，在 $\omega\in S^2$ 上平均，对任一单位向量 $e$，
$$
   \int_{S^2}\log^2|\omega+v e|\,d\omega
                         =\frac{4\pi}3 v^2+O(v^4),
                                \qquad 0\le v\le1/2 .
$$
这是由光滑性、反向对称及 $\int(\omega\cdot e)^2d\omega=4\pi/3$ 得到。乘 $r^2$ 再积分 $r$，主项至少 $\frac{4\pi}3 u^2(L-3u)_+$，余项用 $\int_{2u}^\infty u^4 r^{-2}dr=O(u^3)$。若 $L<3u$ 直接用零下界。因此
$$
    \int_{\mathbb R^3}(h(\log|x+z|)-h(\log|x|))^2 dx
             \ge \frac{4\pi}3 u^2L-Cu^2\min(u,L).
$$
乘 $\tfrac12 b_X(u)$ 积分 $z$ 即得 (1)。送 $R\downarrow0$ 由[径向熵的零端极限](radial.md)。大 $u$ 用 $b_X(u)\le C u^{-6}$，即得余量上盖。

## 平滑权的余量

在方向得分式取 $h'(t)=a(e^t/L)$。令 $F(x)=\int^{|x|}a(r)\,dr/r$，积分常数使函数在足够远处为零。则 $h(\log|x|)=F(x/L)$，$F$ 在原点邻域是常数。对 $0\le v\le1$ 有
$$
    \int |F(x+ve)-F(x)|^2 dx
            \ge v^2\|\partial_e F\|_2^2-C v^4\|\partial_e^2 F\|_2^2 ,
$$
由 $2-2\cos z\ge z^2-C z^4$ 和 Plancherel。又 $\|\partial_e F\|_2^2=\frac{4\pi}3\int_0^\infty a(r)^2dr$。在 $v=u/L$ 代入，乘缩放因子 $L^3$，超出范围时再次只用零下界，得到 (2)。令 $u=Lv$，右边由 $u^6 b_X(u)\le C$ 和 $\min(1,v^{-2})$ 可积控制。另一种尾假设下用支配收敛即可。
