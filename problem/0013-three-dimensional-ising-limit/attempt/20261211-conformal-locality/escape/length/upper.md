# 中点的过去尺度上盖

固定实际切线 $X$，规范 $K_X(1)=1$。采用[磁质量及支撑 (1)–(3)](../../light/scalar.md)和[单条线段式 (1)](../../light/single.md)为候选输入。沿用其中的 $\rho=\rho_X$、磁质量嵌入 $J$、实际内部长度 $\Lambda$。$P_X(r,w)$ 为后一个稿件的双原函数，端点值均为零。此处只用 $w=1/2$，不要求 $\rho$ 有密度。记
$$
    K=K_X,\quad P(r)=P_X(r,1/2),\quad
    k(l)=\frac{2}{\sqrt{e^{2l}-1}}\quad(l>0),
    \qquad \int_0^\infty k(l)\,dl=\pi .
$$

## 标量结论

任取 $D>1/2$，置 $\delta=D-1/2$。用对数长度 $x$ 和 $F_D(x)=e^{2Dx} K(e^x)$。则
$$
 \boxed{\quad
  \mathcal R_D(X,x)=P(e^x)+\frac{e^{-2Dx}}{4\pi}
       \frac{d}{dx}
       \left[\pi F_D(x)-\int_0^\infty k(l)F_D(x-l)\,dl\right]
                      \ \ge\ 0 .
 \quad}                                                             \tag{1}
$$
若在一个 $D$ 与一个 $x$ 处取等，则 $K(r)=r^{-2D}$，且在全部偶 Schwartz 测试上
$$
                \|\Lambda J f\|^2=\int |f'|^2d\rho .                \tag{2}
$$
故按[纯幂二点且有型序时选定整场](../../light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)的候选输入，$X$ 是全部磁律以 $D$ 伸缩的固定点。式 (1) 中只对真实物理尺度 $e^x$ 以下的磁二点积分。$D$ 是任取的比较参数。

## 任意参考维数下的长度截断

取 $a>0$，写 $f_a(M)=e^{-aM^2}$。用下式分解，不设 $X$ 本身服从参考伸缩，
$$
 \begin{aligned}
  j_\delta(z)&={}_0F_1(\delta;-z^2/4),\\
  h_a(s)&=\frac{s^{\delta-1}e^{-s/(4a)}}{(4a)^\delta\Gamma(\delta)}
                                     \quad(s>0),\\
  B_a(p,M)&=\int_0^\infty e^{ips} h_a(s)j_\delta(M\sqrt{s})\,ds\\
     &=(1-4iap)^{-\delta}\exp\!\left(\frac{-aM^2}{1-4iap}\right).
 \end{aligned}                                                      \tag{3}
$$
这里 $s$ 表长度平方。逐次幂积分即得 (3)，固定 $M$ 时绝对值级数的和有限。$B_a(0,M)=f_a(M)$。因为
$$
   j_\delta(z)=\left(1+\frac{z}{2\delta}\partial_z\right)j_{\delta+1}(z),
   \qquad
   j_{\delta+1}(z)=
     \frac{\int_{-1}^1 e^{iuz}(1-u^2)^{\delta-1/2}\,du}
          {\int_{-1}^1(1-u^2)^{\delta-1/2}\,du},
$$
实轴上 $|j_\delta(z)|\le C_\delta(1+|z|)$，且 $j_\delta(M\sqrt{s})$ 的 $M$ Fourier 支撑在 $[-\sqrt{s},\sqrt{s}]$。

令 $G_{a,T}(M)=\int_T^\infty h_a(s)j_\delta(M\sqrt{s})\,ds$ 对 $T>0$，负半轴取零。对 $T$ 作 Fourier 变换得 $(B_a(p,M)-f_a(M))/(ip)$。由[磁质量上盖](../../light/scalar.md)的 $\delta_+<1/4$，
$$
   \|B_a(p,\cdot)\|_{L^2(\rho)}^2
          \le C_{a,\delta}(1+p^2)^{\delta_+-\delta}\qquad (|p|\ge1).
$$
在零点分子为 $O(|p|)$ 于 $L^2(\rho)$。从而逐 $M$ 作 Plancherel 再用 Tonelli，得
$$
     \int_0^\infty\|G_{a,T}\|_{L^2(\rho)}^2dT
       =\int_\mathbb R
             \frac{\|B_a(p,\cdot)-f_a\|_{L^2(\rho)}^2}{2\pi p^2}\,dp
       <\infty .                                                     \tag{4}
$$

几乎处处的 $T>0$，$f_a-G_{a,T}\in L^2(\rho)$ 且 Fourier 支撑半径至多 $\sqrt T$。为使用磁质量稿的偶 Schwartz 支撑定理，乘一份偶 Schwartz 函数 $\varphi(\epsilon M)$，其中 $\varphi(0)=1$ 且 Fourier 支撑在 $[-1,1]$。乘积为偶 Schwartz 函数，因为积分至 $T$ 的表示给每阶导数多项式界。其支撑半径至多 $\sqrt T+\epsilon$。在 $L^2(\rho)$ 收敛去掉这项，再按谱投影缩小上盖，即得
$$
     \mathbf 1_{\{\Lambda^2>T\}}J f_a
                =\mathbf 1_{\{\Lambda^2>T\}}J G_{a,T}.
$$
由 $J$ 等距，
$$
  \int_0^\infty\|G_{a,T}\|^2\,dT-\|\Lambda J f_a\|^2
        = \int_0^\infty
                    \|\mathbf1_{\{\Lambda^2\le T\}}J G_{a,T}\|^2\,dT
        \ \ge\ 0 .                                                  \tag{5}
$$

## 从 Gaussian 计算到磁二点

令 $H(t)=\int e^{-tM^2}d\rho(M)$，$t=2a$。在 (4) 右侧按恒等式
$$
  |B-f|^2=2\Re(\bar f(f-B))-(|f|^2-|B|^2)
$$
分成两项。首项由 (3) 和 $\int_\mathbb R(1-\cos ps)dp/(\pi p^2)=s$ 得 $4a\delta H(t)+4a^2 H'(t)$。因有一份 $f_a$ 衰减，可以先按 $s,M$ 取绝对值，用上述 $j_\delta$ 的多项式界。第二项取 $p\mapsto u=4ap$。再扣去 $\|f'_a\|^2=-4a^2H'(t)$，得到
$$
 \begin{aligned}
 E_D(t)&=\int_0^\infty\|G_{a,T}\|^2\,dT-\|f'_a\|^2\\
 &=2t(\delta H(t)+tH'(t))\\
 &\hspace{1em} -\frac{t}{\pi}\int_\mathbb R
       \left[H(t)-(1+u^2)^{-\delta}H\left(\frac{t}{1+u^2}\right)\right]
                                                      \frac{du}{u^2}.
 \end{aligned}                                                      \tag{6}
$$
两个模平方差在 $p=0$ 皆为二阶。上式大端用同 (4) 的估计。

按[单条线段式 (1)](../../light/single.md)，把 (5) 左边代入下式，取 $t=1/(4v)$，
$$
  2\sqrt\pi\int_0^\infty v^{1/2}e^{-r^2v}
                    [E_D(t)+\|f'_a\|^2-\|\Lambda J f_a\|^2]\,dv
      = P(r)+2\sqrt\pi\int_0^\infty v^{1/2}e^{-r^2v}E_D(t)\,dv .
$$
在同一个积分变换中 $4tH(t)$ 给 $K(r)$，因
$$
    \int_0^\infty v^{-1/2}e^{-r^2 v-M^2/(4v)}\,dv
                          =(\sqrt\pi/r)e^{-rM}.
$$
以 $H(t/c)$ 代替 $H(t)$，所得为 $c^{-1/2}K(r/\sqrt c)$，对 $c$ 在一处求导可处理 $tH'(t)$。这一换序在 $u$ 近零时由中值估计，在大端由磁质量上盖
$H(t)+t|H'(t)|\le C(t^{-\delta_-}+t^{-\delta_+})$ 控制，$v$ 两端可积。于是令 $r=e^x$、$l(u)=\frac12\log(1+u^2)$，(6) 的变换给
$$
     \frac{e^{-2Dx}}{4\pi}\left\{
        \pi F_D'(x)-\int_\mathbb R
                  [F_D(x)-F_D(x-l(u))]\,\frac{du}{u^2}\right\}.
$$
按 $l>0$ 积分，$\int_{\{l(u)>l\}}du/u^2=k(l)$。将方括号写成一阶导数积分即得 (1)。导数由 Laplace 式的磁二点上盖同阶，$l\to\infty$ 最多损失 $e^{2(\delta_+-\delta)l}$，$k(l)$ 给 $O(e^{-l})$。

## 一处等号

设 (1) 在一个 $x$ 取等。因 (5) 右侧非负，且积分权严格为正，几乎处处的 $a>0$ 满足
$$
            J G_{a,T}=\mathbf1_{\{\Lambda^2>T\}}J f_a
                         \qquad\text{几乎处处的 }T>0 .
$$
取两个在此全集中的 $a,b$。把这个式子与 $Jf_b$ 配对后对 $T$ 积分。右侧给 $\langle\Lambda Jf_a,\Lambda Jf_b\rangle$，由型域及 Cauchy 不等式可积。左侧有一份 $f_b$，由 (3) 的多项式界与 $s$ 的指数衰减亦可交换积分。故
$$
  \langle\Lambda J f_a,\Lambda J f_b\rangle
     =4a\delta H(a+b)+4a^2 H'(a+b).
$$
右侧在 $a,b>0$ 连续。互换两者后相等给 $\delta H(t)+tH'(t)=0$ 对全部 $t>0$ 成立。因此 $H(t)=C t^{-\delta}$，$\rho$ 为 $M^{2\delta-1}dM$ 的正常数倍，单位归一即得 $K(r)=r^{-2D}$。代回配对式，恰等于 $-4abH'(a+b)=\langle f'_a,f'_b\rangle$。

由[磁质量稿的图连续性](../../light/scalar.md)可先扩至所有 $a,b>0$，再按参数任意次微分，用偶 Hermite 展开的 Schwartz 稠密性即得 (2)。这里只在等号之后才得到质量谱的密度。
