# 同一枚虚时点波的两个正生成元高阶矩

本端 ising-03，Lacia。2026-12-12 UTC。采用[实时单点与截锥](point.md)、[单阶长度矩 (1)–(10)](degree.md)、[单热判据](criterion.md)及各自的候选前提。在内菱形增广网取单位轴距二点为一的实际磁切线，$4ab=H+k^2$，$H=M^2$，$Q=b(Y^2+\Lambda^2)$。令 $\Psi_X=X(i e_0)\Omega$，其范数平方为磁二点 $K_X(2)$。这里 $a$ 只表示沿 $u$ 的平移生成元。

## 结论

在同一波上记两套非负矩
$$
          A_n(X)=\frac{2^n}{n!}\langle\Psi_X,a^n\Psi_X\rangle,
              \qquad
          C_n(X)=\frac{2^n}{n!}\langle\Psi_X,Q^n\Psi_X\rangle .
$$
它们都有限，且 $A_n(X)>0$。固定任一实际切线 $X$，令 $q_R=R K_X(R)$，$Y_R=\sigma_{\log R}X$，有
$$
  \boxed{\begin{aligned}
     \lim_{n\to\infty}\sqrt{n/\pi}\,q_{\sqrt n}\,A_n(Y_{\sqrt n})
        &= N_X(1/2)=\int e^{-m^2}d\rho_X(m),\\
     \lim_{n\to\infty}\sqrt{n/\pi}\,q_{\sqrt n}\,C_n(Y_{\sqrt n})
        &= U_X(1/2)=\int e^{-m^2}d\nu_X(m).
 \end{aligned}}                                                     \tag{1}
$$
因此
$$
 \boxed{\qquad
       \limsup_{n\to\infty}\inf_X
             \frac{\langle\Psi_X,Q^n\Psi_X\rangle}
                  {\langle\Psi_X,a^n\Psi_X\rangle}
               \ge1 \quad\Longrightarrow\quad
                               \text{完整 Comparator C}.
       \qquad}                                                      \tag{2}
$$
按单热判据即可。更具体地，若 C 失败，有同一个非固定 $X$ 使 $C_n(Y_{\sqrt n})/A_n(Y_{\sqrt n})$ 收敛到一个严格小于一的数。分母只需普通磁二点，在 $0\le p<1$ 有
$$
                     \sum_{n\ge0}A_n(X)p^n=K_X(2\sqrt{1-p}).
$$
没有假设实际尺度极限内已有特殊共形变换，也未证明 (2) 的下界。

## 横向 Gaussian

令 $\kappa=\Lambda^2$，$G_t=J[e^{-t m^2}]$。由[单点稿 (4)](point.md#从点波到模中点)或直接在 $k$ 上 Fourier 变换，
$$
   \sum_{n\ge0}C_n(X)p^n
       =\|e^{pQ}\Psi_X\|^2
       =\frac{\sqrt{2\pi}}{\sqrt{1-p}}\int_0^\infty
                  b^{-1/2}e^{-2b}\,
                    \|e^{pb\kappa}G_{1/(4b)}\|^2db .
                                                                    \tag{3}
$$
对 $A_n$ 将内部平方换为 $\|e^{pH/(4b)}G_{1/(4b)}\|^2$，因 $a=(H+k^2)/(4b)$，横动量 Gaussian 积分给同一前因子。平移后虚时两光向分量为 $1-p,1$，也给上述普通二点。两积分对 $0\le p<1$ 有限，由[实热波 (5)](thermal.md#长度指数域)及磁质量增长。非负谱级数可逐项取系数。

写 $d_k=4^{-k}\binom{2k}k$，即 $(1-p)^{-1/2}$ 的系数，$d_k\le C/\sqrt{1+k}$，$\sqrt k\,d_k\to1/\sqrt\pi$。在以下计算中同时处理 $Q$ 和 $a$。以 $D_n$ 分别记 $C_n,A_n$，以 $c_j$ 分别记内部长度矩和质量矩的归一系数 $b_j,h_j$，以 $\lambda$ 分别记 $\nu_X,\rho_X$。对 $j\ge1$ 令
$$
        F_j(y)=j q_{\sqrt r} c_j(Y_{\sqrt r}),
                           \qquad r=j/(2y).
$$
由单阶长度矩稿 (2)，$F_j(y)dy/y$ 在正轴局部弱趋于 $m\mapsto m^2$ 推前的 $\lambda$。用 (3) 及[实热窗 (4)](window.md#把任意一个窗磨宽)的换元，$Y_{\sqrt n}$ 的内部热时 $1/(4b)$ 回到 $X$ 时是 $n/(4b)$。故
$$
 \begin{aligned}
    q_{\sqrt n}D_n(Y_{\sqrt n})
       &=\sqrt{2\pi}\left[d_n I_{0,n}
             +\sum_{j=1}^n\frac{d_{n-j}}{j}
                             \int w_{j/n}(y) F_j(y)\,\frac{dy}{y}\right],\\
    w_t(y)&=\sqrt{\frac{y}{2t}}\,e^{-y/t},\qquad
    I_{0,n}=\int_0^\infty b^{-1/2}e^{-2b}N_X(n/(4b))db .
 \end{aligned}                                                       \tag{4}
$$
这里每个 $j\ge1$ 取 $y=2bj/n$，则 $b^{1/2}e^{-2b}=w_{j/n}(y)$。第零项有 $I_{0,n}=O(n^{-\delta_-})$。

## 控制两端

需要一个对 $j$ 及切线一致的积分界，
$$
       \int_h^{2h} F_j(y)\,\frac{dy}{y}
                     \le C(h^{\delta_-}+h^{\delta_+})
                                     \qquad(h>0,\ j\ge1).
                                                                    \tag{5}
$$
先取 $1\le y\le2$。质量侧由[单阶长度矩稿 (7)](degree.md#在热时上先取原函数)及 Gamma 变量证明直接得到，因质量的多项式上盖一致。长度侧 $j\ge2$ 时，用该稿 (8)–(9) 于包含 $[1,2]$ 的固定光滑窗，参数取一。只需误差一致有界。该稿 (3) 中所有 $r\ge r_0$ 的 $\|v_r\|^2$ 由 $r=r_0$ 处控制，$r_0$ 可固定为充分小的正常数，因每份原函数从 $j/(2\beta)$ 开始且 $j\ge2$。这份固定上盖对所有切线一致，由实热波稿 (5) 在固定参数处的 Fourier 分片证明。总耗散同样受控。$j=1$ 时 $r$ 在固定正紧段，用长度指数上盖直接得到。一般 $h$ 用
$$
             F_j^X(h y)=q_{1/\sqrt h}(X)\,
                            F_j^{\sigma_{-\log\sqrt h}X}(y),
$$
再用严格滑动幂，得 (5)。

对 $y/t$ 分二幂段，$w_t$ 在低端有半次幂、高端指数快降，故
$$
         \int w_t(y)F_j(y)\frac{dy}y\le C t^{\delta_-}
                                         \qquad(0<t\le1) .
$$
对 $t$ 在任一正紧子段上，还可一致取极限，结果为 $\int w_t(m^2)d\lambda(m)$。这是因为 (5) 可统一截去两尾，在内紧段上用连续窗紧性即可。

将 (4) 乘 $\sqrt{n/\pi}$。对 $j\le\epsilon n$ 的正项有上盖 $C\epsilon^{\delta_-}$，用 $\sqrt n d_{n-j}\le C$ 及 $\sum_{j\le\epsilon n}j^{\delta_--1}\le C(\epsilon n)^{\delta_-}$。对 $j\ge(1-\epsilon)n$ 有上盖 $C(\sqrt\epsilon+1/\sqrt n)$，用 $\sum_{k\le\epsilon n}d_k\le C\sqrt{1+\epsilon n}$。中间段为 Riemann 和。先送 $n\to\infty$，再送 $\epsilon\downarrow0$，得到极限
$$
     \frac1{\sqrt\pi}\int_0^\infty\int_0^1
                \frac{m e^{-m^2/t}}{t^{3/2}\sqrt{1-t}}\,dt\,d\lambda(m).
$$
对 $m>0$ 置 $u=(1-t)/t$，内积分为 $\sqrt\pi e^{-m^2}$。两份测度都没有零质量原子，证明 (1)。这些首项只在所取的移动切线列上使用，未将固定切线的参数极限直接移到变化的切线中。

**版本。** 2026-12-12 09:01 UTC 单点稿 SHA256 前缀 33d1f0015da2。单阶长度矩、实热窗、实热波及单热判据的 Git blob 依次为 5bcf3e207a2a、4e9aeae37783、52391cfc96b9、5e6d5940d7c0。
