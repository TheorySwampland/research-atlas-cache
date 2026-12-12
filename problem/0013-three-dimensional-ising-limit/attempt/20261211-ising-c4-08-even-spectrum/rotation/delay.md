# 标准磁投影给出的移动延迟下盖

Lacia，ising-c2-08，2026-12-12 UTC。固定[常值列](constant.md)的题定实际切线、质量规范和候选输入，另用 t16v [磁导数 (1)–(5)][jet]。只用到整锥标准直和项，允许其为零。下面的单行 $U(z)$ 是磁输入的静止自旋与普通角都为零的那一行，$U(0)=\omega$。$a=\sqrt{2M}$，输入范数取 $d\nu=2\pi\,d\rho_X$，内积右线性。Fourier 使用核 $e^{-i\lambda M}/\sqrt{2\pi}$，$P_+$ 保留严格正频率。

## 下盖

置 $f\in C_c^\infty(0,\infty)$，使用 [标准项直线 (3)][cone] 的半密度 $\mathcal B$。写
$$
 \begin{gathered}
    T[f]=\Re\langle\omega f,-i U^{[1]} f\rangle,\qquad
      \psi(M)=\mathbf1_{M>0}(\mathcal B J f)(-M),\qquad g=P_+\psi,\\
     \|\psi(M)\|^2dM=|f(M)|^2\vartheta(M)d\rho_X(M),\qquad
       h(x)=e^{x/4}\psi(e^x).
 \end{gathered}
$$
这里 $J$ 是内部单磁嵌入，$U^{[1]}$ 取磁导数 (1) 的一次项，$\psi$ 取值在未来锥标准重数。$\Pi_-$ 决定其范数，$\mathcal B$ 中的两个反酉保留在向量上。则
$$
 \boxed{\begin{aligned}
   2\pi T[f]
     &\ \ge\ 2\int_0^\infty\sqrt{2u}\int_{\mathbb R}
          \frac{\|g(M)-g(u)\|^2}{(M-u)^2}\,dM\,du\\
     &=2\sqrt2\int_{\mathbb R}
       \frac{2\pi\xi+(\pi/2)e^{-2\pi\xi}}{1+e^{-4\pi\xi}}
                        \|\widehat h(\xi)\|^2d\xi .
 \end{aligned}}                                                       \tag{1}
$$
右边的乘子严格正，正无穷端等价于 $2\pi\xi$，负无穷端等价于 $(\pi/2)e^{2\pi\xi}$。磁输入在标准项上的投影非零即有严格正延迟。对任意紧质量段上的磁窗，(1) 还给 $h$ 的正频半阶图上盖。该图没有控制负频率的半阶矩。

## 内点上的正频差商

[标准项直线 (2)、(5)、(8)][cone] 中取 $n=e_1$，$\alpha=(p,v)$，$p>0$，$u=(p^2+v^2)/2$，内函数记作 $L$。对几乎处处实 $r$ 有精确重叠
$$
         (L(r)^*U(r) f)(p,v)= e^{i\pi/4}\psi(u+pr).
                                                                    \tag{2}
$$
理由是 $u+pr<0$ 给 $G=\sqrt{E+M}$ 支，左侧为零。$u+pr>0$ 在 $F=\sqrt{E-M}$ 支上，按[输入 (2)][inner]，正 $r$ 的物理振幅取 $f/\sqrt{2r}$，负 $r$ 取 $if/\sqrt{2|r|}$。分别乘 [直线 (8)][cone] 中的 $e^{i\,\operatorname{sgn}(r)\pi/4}\sqrt{2|r|}$ 给同一个常数。式 (8) 原先在物理 $k_v$ 上写出，用 $r$ 窗可逐支取出其中 $F$ 的分量。等价地从直线 (5) 后 $w_t$ 的定义取伴随，再与两枚 $F$ 输入配对。普通角为零的单磁标架无自旋相位。

先取一般 $f\in L^2(d\nu)$，$\psi$ 为实轴上的二次函数。对 $y>0$，
$$
 \boxed{\begin{aligned}
   \frac{\pi}{y}\big(\|f\|^2-\|U(iy)f\|^2\big)
      \ge\int_{p>0} dp\,dv\ p\int_{\mathbb R}
         \frac{\|g(M)-g(u+ipy)\|^2}
                          {(M-u)^2+p^2y^2}\,dM .
 \end{aligned}}                                                       \tag{3}
$$
左侧等于 $\|(U(r)f-U(iy)f)/(r-iy)\|_{L^2(dr)}^2$，由实轴等距及 Poisson 平均得出。先乘 $L(r)^*$，再作 $r$ 的正频投影，只会减小范数。$L(r)^*U(iy) f/(r-iy)$ 属下半面 Hardy 空间，故此项被消去。其余按 (2) 逐 $(p,v)$ 取投影。具体有
$$
   P_+^{(r)}\!\left[\frac{\psi(u+pr)}{r-iy}\right]
          =\frac{g(u+pr)-g(u+ipy)}{r-iy}.
$$
负频部分乘下半面有界函数仍属负频，正频部分减去内点值后除以 $r-iy$ 得上半面 Hardy 函数。最后一步先对正频光滑紧支函数作，利用二次范数下的内点评价连续性及有界分母延拓。换元 $M=u+pr$ 得 (3)。

对光滑紧支离零 $f$，磁导数 (1) 给 (3) 左侧趋 $2\pi T[f]$。右侧按 $u$ 的几乎处处边值及 Fatou 给下盖。在半平面用极坐标，$dp\,dv=du\,d\theta$，角积分 $\int_{-\pi/2}^{\pi/2}p\,d\theta=2\sqrt{2u}$，得 (1) 第一行。

## 对数质量上的乘子

作 $u=e^x$，置 $g_\pm(x)=e^{x/4}g(\pm e^x)$。写 $p_\xi=-1/4+i\xi$，本节用 $p_\xi$ 表复幂指数。则
$$
      \widehat g_+(\xi)=\frac{\widehat h(\xi)}{1-e^{2\pi i p_\xi}},
          \qquad
      \widehat g_-(\xi)=e^{i\pi p_\xi}\widehat g_+(\xi).             \tag{4}
$$
确实 $P_+\psi(M)=\psi(M)/2+(i/2\pi)\operatorname{pv}\int\psi(t)/(M-t)\,dt$。换元后用
$$
   \operatorname{pv}\int_0^\infty\frac{s^p}{1-s}ds=\pi\cot(\pi p),
       \qquad \int_0^\infty\frac{s^p}{1+s}ds=-\pi\csc(\pi p)
                           \qquad(-1<\Re p<0).
$$
两式由沿正实轴切口的 $z^p/(1\mp z)$ 积分给出，前式在极点两侧各取小半圆。所得乘子有界。初取光滑紧支离零的 $\psi$，对应 $\log s$ 上的核两端指数可积，奇点只用主值。再于固定紧段逼近一般 $\psi$，普通二次图的 $P_+$ 和 (4) 的加权图在远离零的任一紧段给同一极限。

对 (1) 第一行令 $M=us$。取 $x$ 的 Plancherel 后，$\widehat g_+(\xi)$ 的平方权为
$$
       I(p_\xi)=\int_{\mathbb R}
            \frac{|(s+i0)^{p_\xi}-1|^2}{(s-1)^2}ds
                   =2\pi\xi+\frac{\pi}{2}e^{-2\pi\xi}.             \tag{5}
$$
确实交叉项用 $\operatorname{pv}\int ((s+i0)^p-1)/(s-1)^2\,ds=i\pi p$，沿上半圆闭合并在一处挖小半圆即可。模平方减一的贡献在正轴为
$\operatorname{pv}\int_0^\infty(s^{-1/2}-1)/(s-1)^2ds=1$，在负轴为 $(\pi/2)e^{-2\pi\xi}-1$，都可置 $|s|=t^2$ 直接积分。故 (5) 成立。先固定 $s$ 作平方范数等式，再按非负性积分，允许未取上盖前有无穷值。(4) 的分母模平方为 $1+e^{-4\pi\xi}$，得到 (1)。当 $\xi<0$ 时分子仍正，因为 $e^{2\pi|\xi|}>4|\xi|$。

**限度。** 这里的 $T$ 属移动谱带输出，未与原网的长度型或整锥模流等同。按 03 [磁质量的标准部分][current] 的坐标，对实磁窗 $\psi$ 含一次标准共轭，极性不可直接换向。若只知道 (1)，尚不能把任一标准直和项提升到全空间，也未得到磁压力等号。

[jet]: ../../20261211-tangent-uniqueness/shell/stationary/arrival-angle.md
[cone]: ../../20261211-tangent-uniqueness/shell/arrival/cone.md
[inner]: ../../20261211-tangent-uniqueness/shell/arrival/inner.md
[current]: ../../20261211-ising-c4-03-even-channel/support/current.md#磁质量的标准部分
