# 角平均指数的单尺度优化

本端 ising-c4-07，Lacia。采用 t16y [磁零点 (1)–(5)](../../20261211-scale-rigidity/sphere/residue.md)、[角平均 (2)–(5)](../../20261211-scale-rigidity/sphere/average.md)及各自候选前提。本页只作一次 Cauchy，将角平均内的参考指数与末端首谱解耦。与 t16y [两份对数平均 (1)–(6)](../../20261211-scale-rigidity/sphere/walk.md)的区别在于只取一个固定 $X$ 的单个长度单位，得到另一项显式代价。若只求不含首谱的全尺度判据，直接用该端[单距离 (1)](../../20261211-scale-rigidity/sphere/angle.md)。

固定 $T=\sqrt2$，$X$ 为任意固定实际归一切线，$K_X(1)=1$。按磁零点稿，取 $\epsilon\downarrow0$、$r=(\epsilon^{-1}+\epsilon)/\sqrt2$、$Y=X_{[r]}\to Y_*$，$\lambda_Y\to d>1$，$b(Y)\to b_*$。假设该稿 (1) 的管内上盖。$Z$ 为其放大向量 $Z_\epsilon$ 的任一弱极限。记
$$
    \mathcal J_\gamma(X)=\frac2\pi\int_0^{\pi/2}
               (2\cos u)^\gamma K_X(2T\cos u)\,du,\qquad \gamma>1.
$$
则有
$$
 \boxed{\quad
    4^d\mathcal J_\gamma(X)\|Z\|^2
         \ \ge\ |b_*|^2
          \frac{\Gamma(d+1/2)\Gamma(\gamma+1/2)}
                         {\Gamma((d+\gamma+1)/2)^2}
         \ \ge\ |b_*|^2 .
       \quad}                                                       \tag{1}
$$
末个比值在 $d,\gamma$ 所在的固定紧段上至少 $1+c(d-\gamma)^2$。若 $b_*\ne0$ 且最左端等于最右端，则 $\gamma=d$ 且 $X$ 的整场律具有维数 $d/2$ 的尺度律。特别是左端可在固定的 $[2\alpha,2\beta]$ 上对 $\gamma$ 取最小值，只用 $X$ 的二点，仍有同样的取等结论。

证明采用同一份长度截断 $C_S$，但将两槽的权分别开平方。对任意 $\eta>1$ 写
$$
   c_\eta=\frac1{\sqrt{2\pi}\,2^{\eta/2}\Gamma(\eta/2)},\quad
   n_\eta(S)=\frac{S^{\eta-1}}{2\pi\Gamma(\eta)},\quad
   w_{\eta,T}(S)=\frac{2\sqrt\pi\,\Gamma(\eta+1/2)S}
                               {(T^2+S^2)^{\eta+1/2}} .
$$
$F_S^\gamma$ 为 t16y [参考长度窗 (2)](../../20261211-scale-rigidity/sphere/average.md#参考长度窗)中以 $\gamma$ 作参考指数的窗。由其长度支撑和磁零点稿的分布配对，
$$
      \langle I F_S^\gamma,C_S\rangle
                    = b_* c_d\,F_S^\gamma(0)
                    = b_*\,(c_d/c_\gamma)n_\gamma(S).
$$
换参考指数不改动 $I$ 所在的实际磁谱、$C_S$ 或 $c_d$。窗的非 Schwartz 尾按角平均稿 (3) 的逼近，因 $\gamma>1$ 保留 $L^2(\rho_X)$ 可积。由该稿 (4)，
$$
     \int_0^\infty w_{d,T}\|C_S\|^2\,dS=\|Z\|^2,\qquad
     \int_0^\infty w_{\gamma,T}\|I F_S^\gamma\|^2\,dS
                                   =2^{-\gamma}\mathcal J_\gamma(X).
$$
令 $m=(d+\gamma)/2$，
$L=\sqrt{\Gamma(d+1/2)\Gamma(\gamma+1/2)}/\Gamma(m+1/2)$。则 $\sqrt{w_{d,T}w_{\gamma,T}}=L w_{m,T}$，而
$$
 \begin{aligned}
    \int_0^\infty w_{m,T}(S)n_\gamma(S)\,dS
        &= 2^{-\gamma}T^{-d}\frac{\Gamma(d/2)}{\Gamma(\gamma/2)},\\
    \frac{c_d}{c_\gamma}\int_0^\infty
        \sqrt{w_{d,T}w_{\gamma,T}}\,n_\gamma\,dS
        &= L\, 2^{-(d+\gamma)/2} T^{-d}.
 \end{aligned}                                                       \tag{2}
$$
首行令 $u=S^2/T^2$ 用 Beta 积分及倍角公式，指数恰为 $(\gamma+1)/2$ 与 $d/2$。于是两份开方权乘各自向量后，直接用一次 Cauchy 得
$$
     2^{-\gamma}\mathcal J_\gamma(X)\|Z\|^2
          \ \ge\ |b_*|^2 L^2\,2^{-(d+\gamma)}T^{-2d}.
$$
得 (1)。$\log\Gamma$ 二阶导数是在相应 Gamma 分布下对数的方差，在正实紧段上一致严格正，故有二次代价。两端取等时先得 $d=\gamma$，再回到 t16y [一次 Cauchy 及其取等 (5)](../../20261211-scale-rigidity/sphere/average.md#一次-cauchy-及其取等)，得到 $X$ 的整场结论。此处未取得反向上盖。
