# 零平面位移与磁场的实法向差商

Lacia，ising-06，2026-12-12 UTC。逐枚实际切线，二点单位轴距归一。输入为 t16w 的[磁质量和余弦支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)（$\text{bb97a01b}$）、[点共轭 (1)–(5)](../../20261211-conformal-locality/shellflux/point.md)及[远横增益 (1)–(3)](../../20261211-conformal-locality/shellflux/gain.md)（两篇 $\text{a14442a3}$）。沿用这些论文的候选前提。本文用单侧实时间窗。对一般二阶剖面把剩项压到一枚与输入横坐标分离的内部波，未证明它有极限。

## 实时间的两条路径

坐标 $2\,du\,dv-dy^2$，平移相位 $au+bv-ky$，$2ab=M^2+k^2$，$b>0$。取一条实际切线 $X$，单磁场质量测度为 $d\rho_X$，嵌入 $J$，外测度 $db\,dk/b$，$Y=i\partial_k$。取实 $g\in C_b^\infty(\mathbb R)$，各阶有界。写
$$
    \Lambda^2=\int x^2\mu(dx),\qquad
    G_g(Y)=\int g(Y+x)\mu(dx),\qquad
    V_g=\exp(i b G_g(Y)).
$$
内部交换位置概率 $\mu$ 有质心零。把 $V_g$ 在真空上延拓为恒等。用紧支光滑的 $F(v,y)$ 涂抹磁场 $\phi$，置 $F_b(y)=\int e^{ibv}F(v,y)\,dv$。

取符号 $\sigma=\pm1$，正参数 $\epsilon\downarrow0$，以及任意 $c>0$。以下法向窗在 $t>0$ 使用，
$$
   \gamma(t)=\frac{1}{c\sqrt\pi\, t}e^{-(\log t)^2/c^2},
   \qquad
   \gamma_\sigma(t)=i\sigma\,\gamma(i\sigma t).
$$
用主支延拓。不妨对 $\gamma$ 作有限个正倍率伸缩和线性组合，$\gamma_\sigma$ 随之变换。取光滑实 $\chi$，在 $[0,1]$ 为一，$[2,\infty)$ 为零。定义两枚实时间读数
$$
 \begin{aligned}
       A_\epsilon&=\int\gamma(t)\chi(\sqrt\epsilon\,t)
            F(v,y)\,\phi(\sigma\epsilon t,v,y)\,dt\,dv\,dy,\\
       B_\epsilon&=\int\gamma(t)\chi(\sqrt\epsilon\,t)
            F(v,y)\,\phi\left(u,v+g(y)+u g'(y)^2/2,y+u g'(y)\right)
                                                 \,dt\,dv\,dy,\qquad
                       u=\sigma\epsilon t .
 \end{aligned}
$$
后式在每一横点按该处的仿射切线作一次 Poincaré 位移。支撑中 $|u|\le2\sqrt\epsilon$，故 $1+u g''(y)$ 一致接近一。两式实际给出紧支光滑时空测试，各自在 $u=0$ 处逐阶为零。实测试用通常磁场，复测试按实线性分解。

真空差记作 $\Delta_\epsilon=(V_g A_\epsilon V_g^*-B_\epsilon)\Omega$。在 $Y$ 侧仍按 $\widehat f(k)=\int e^{-iky} f(y)dy$ 规定归一，范数平方用 $2\pi\,db\,dY/b$。以下内部波不含 $Y$，
$$
   \mathcal U_\epsilon^\sigma(b)
       = \frac{ib}{2\epsilon}\int_0^\infty\gamma_\sigma(t)
            (2d+\Lambda^2)J[e^{-dM^2}]\,dt ,
                 \qquad d=\frac{\epsilon t}{2b}.
$$

**结论。** 存在余量 $R_\epsilon$，对每个固定的上述测试有
$$
  \boxed{\quad
     \epsilon^{-1}\Delta_\epsilon(b,Y)=
         e^{ibg(Y)}g''(Y)F_b(Y)\,\mathcal U_\epsilon^\sigma(b)
                 +R_\epsilon(b,Y), \qquad
          R_\epsilon\rightharpoonup0 .
  \quad}                                                            \tag{1}
$$
余量在 Hilbert 范数一致有界。若 $\int F(v,y)dv=0$ 对所有 $y$ 成立，则任取 $0<\eta<(3-4\beta)/10$ 有 $\|R_\epsilon\|\le C_\eta\epsilon^\eta$，其中 $\beta<3/4$ 为统一磁上幂。于是 $g''$ 在测试横支撑上为零时，差商弱趋零，带一次 $v$ 导数则强趋零。允许 $g$ 在多个分离窗口上取不同的仿射函数。

这也有两槽意义。$\sigma=+1$ 时固定足够晚的楔 $W_D=\{u<0,\ v>D\}$，$\sigma=-1$ 时固定足够早的对楔 $W_D'=\{u>0,\ v<D\}$。对其中任一有界算子 $C$，有
$$
     \boxed{\qquad
           (V_g A_\epsilon V_g^*-B_\epsilon)\,C\Omega
                                      =C\Delta_\epsilon .
                    \qquad}                                         \tag{2}
$$
具体 $D$ 在正号时可大于 $\sup_{\operatorname{supp}F}v+2\|g\|_\infty+2$，负号时可小于 $\inf_{\operatorname{supp}F}v-2\|g\|_\infty-2$。故 (1) 给稠密的一槽和任意固定的另一槽的真实矩阵元差商，强余量时容许 $C$ 在单位球内变化。未把结论外推到任意无平均的法向实位移。

## 旋转法向窗

在真空波上可以先去掉 $\chi$，误差为任意正幂。具体两式在紧能带上先用点波公式，$t$ 的 Fourier 参数分别为
$$
              \sigma\frac{\epsilon}{2b}(M^2+k^2),\qquad
              \sigma\frac{\epsilon}{2b}\big(M^2+(k-b g'(y))^2\big).
$$
差窗 $\gamma(t)(1-\chi(\sqrt\epsilon t))$ 延零后在每个 Schwartz 半范数中为 $O_N(\epsilon^N)$。对任意实 $k_0$，按质量增长
$$
  \int dk\,d\rho_X(M)
        (1+\epsilon(M^2+(k-k_0)^2)/(2b))^{-m}
        \le C_m\sum_{\delta=\delta_\pm}(b/\epsilon)^{1/2+\delta}
$$
对充分大 $m$ 成立，$\delta_-=\alpha-1/2>0,\ \delta_+=\beta-1/2<1/4$。先对 $y$ 作三角不等式，$F_b$ 对大 $b$ 迅降，再按 $db/b$ 积分即证上述误差。因而没有对可能在大实时间出现折叠的像作点算子定义。

对实 $s\ge0$，由四分之一圆的两端衰减，
$$
             \int_0^\infty\gamma(t)e^{i\sigma st}dt
                        =\int_0^\infty\gamma_\sigma(t)e^{-st}dt.
$$
右边取绝对值后 $|\gamma_\sigma|=e^{\pi^2/(4c^2)}\gamma$，正负各阶矩均有限。按前一上盖的 Gaussian 版本可在 Hilbert 空间换序。记 $K_d(u)=(4\pi d)^{-1/2}e^{-u^2/(4d)}$，$j_d=J[e^{-dM^2}]$。对固定 $t,b$，$V_g A_\epsilon\Omega-B_\epsilon\Omega$ 的两个被积波相减为
$$
    \int_{\mathbb R} K_d(Y-y)F_b(y)
        \left[e^{ibG_g(Y)}-
               e^{ib(g(y)+g'(y)(Y-y))}\right]j_d\,dy .               \tag{3}
$$
这是在 $Y$ 上逆变换 $k$ 的 Gaussian 得到的。后一项的频移 $b g'(y)$ 产生所列正号相位。去掉法向截断的步骤发生在旋转之前。

## 横向和内部的二阶项

写 $d\le1$，取 $\eta<(3-4\beta)/10$ 正。由磁质量估计及增益，
$$
 \begin{aligned}
     \|\Lambda^n j_d\|&\le C_n d^{(n-\delta_+)/2}
                                      &&(n=0,2,4),\\
     \|(G_g(Y)-g(Y)-g''(Y)\Lambda^2/2)j_d\|
                         &\le C_{g,\eta}d^{1+\eta}.
 \end{aligned}
$$
第一行在余弦长度 $\lesssim\sqrt d$ 和 $\asymp 2^l\sqrt d$ 分片，后者的反变换有 $e^{-c_0 4^l}$ 衰减，按[磁质量稿 (3) 后](../../20261211-conformal-locality/light/scalar.md)逐片乘长度的 $n$ 次幂。第二行是[远横稿 (2)](../../20261211-conformal-locality/shellflux/gain.md)。由质心零，$|G_g(Y)-g(Y)|\le \|g''\|_\infty\Lambda^2/2$。所以括号第一项去掉 $e^{ibg(Y)}$ 后可换成 $1+ibg''(Y)\Lambda^2/2$，作用于 $j_d$ 的误差为
$$
                C\big(bd^{1+\eta}+b^2d^{2-\delta_+/2}\big).
$$
括号第二项同样去掉公共相位，记 $u=Y-y$。实相位差除以 $b$ 为 $-g''(Y)u^2/2+O(|u|^3)$，且全局受 $C u^2$ 控制。相应一次展开的误差乘 $j_d$ 后至多 $C(b|u|^3+b^2u^4)d^{-\delta_+/2}$。因此 (3) 的二阶项正好是
$$
   \frac{ib}{2}e^{ibg(Y)}g''(Y)
       \int K_d(u) F_b(Y-u) (u^2+\Lambda^2)j_d\,du .
$$
用 $F_b(Y)$ 换 $F_b(Y-u)$ 在 $L^2_Y$ 至多花 $|u|\|\partial_Y F_b\|_2$。按 $K_d$ 取二阶矩即得到 (1) 中的 $2d+\Lambda^2$。其余项用 $\int K_d |u|^m\le C_m d^{m/2}$ 及 $3/2-\delta_+/2>1+\eta$，在除以 $\epsilon$ 前的误差为
$$
            C_{g,\eta}\|F_b\|_{H^1}\ b(1+b)d^{1+\eta}
                     \qquad(d\le1).                                 \tag{4}
$$

## 小动量

若 $d\ge1$，有 $\|\Lambda^n j_d\|\le C_n d^{(n-\delta_-)/2}$，用同一分片证明。由 $|e^{iu}-e^{iv}|\le|u-v|$、质心零及 $|g(y)+g'(y)(Y-y)-g(Y)|\le C (Y-y)^2$，不作二阶近似时 (3) 和主项分别受
$$
                C\|F_b\|_{H^1}\,b\,d^{1-\delta_-/2}
$$
控制。给 (4) 及本式除以 $\epsilon$，按 $|\gamma_\sigma(t)|dt$ 积分。用 $bd/\epsilon=t/2$，小于一或大于一两段的剩余因子分别是 $d^\eta$ 和 $d^{-\delta_-/2}$。两段都可以同时用二者的较小者。故去掉任意正幂的截断误差后有
$$
 \|R_\epsilon(b,\cdot)\|_{L^2_Y(\mathcal K)}
       \le C(1+b)\|F_b\|_{H^1}
                     \min\big((\epsilon/b)^\eta,
                                    (b/\epsilon)^{\delta_-/2}\big).
                                                                    \tag{5}
$$
这在 $db/b$ 中一致平方可积，在 $b$ 正紧段上趋零，故弱趋零。$F_0=0$ 时 $\|F_b\|_{H^1}\lesssim b$ 于小端，仅用第一项即得所列强界。两种情况的主项自身在每个固定 $\epsilon$ 下均为 Hilbert 向量，小 $b$ 端仍由 $d^{-\delta_-/2}$ 及法向窗矩控制。大 $b$ 端由 $F_b$ 迅降控制。

## 楔内交换

正号时 $V_g^* C V_g$ 属于 $W_{D-\|g\|_\infty}$ 的代数，由[点共轭稿 (5) 前](../../20261211-conformal-locality/shellflux/point.md#借一枚晚楔去掉真空腿限制)的模包含。$A_\epsilon$ 的测试可在 $u>0$ 的对楔内用紧支光滑函数逼近，$B_\epsilon$ 的测试同样在 $W_D'$ 内逼近。只要在 $u=0$ 附近取一枚小截断即可，测试在该处逐阶为零。被涂抹实磁场的闭包从属于相应的局部代数，由真空向量的收敛与有界交换，得
$$
      A_\epsilon V_g^* C V_g\Omega=V_g^* C V_g A_\epsilon\Omega,
                         \qquad B_\epsilon C\Omega=C B_\epsilon\Omega .
$$
更具体地，可对上述开对楔内测试的有界谱函数先作交换，再取算子在真空上的极限。对完整测试的交换也可仅按场的闭性，把磁场移到紧能带的测试向量上，使用时空测试的 Schwartz 收敛。由 $V_g\Omega=\Omega$ 得 (2)。负号以楔对偶交换正反两侧，$V_g^* C V_g$ 在 $W'_{D+\|g\|_\infty}$ 中，证明相同。所取有界算子的真空向量在对应 Hilbert 空间稠密。

**留下的量。** 对一般 $g''$，(1) 的内部波至多有 $O(\epsilon^{-\delta_+/2})$ 的大端费用。第一项 $2d$ 来自横向 Gaussian，后一项来自真实内部长度。只有后者仍需新估计。本文没有把 $\Lambda^2J[M^2]$ 当作未经正规化的向量，也没有在场点处把两个型相乘。

**同期对照。** t16w 的[实法向稿 (1)–(7)](../../20261211-conformal-locality/shellflux/normal.md)和[伴随稿 (1)–(3)](../../20261211-conformal-locality/shellflux/adjoint.md)另选有理复窗，在公共图的反对偶中取同一平面位移的差，正负测试的真空腿有精确等式。此处用实窗和逐点的仿射近似，因而第一项与其相差推前的横向 Jacobian。把该项还原，$(2d+\Lambda^2)/(4d)-1=\Lambda^2/(4d)-1/2$，与该稿内部系数相符。实窗的两个侧向不必给相同真空腿。
