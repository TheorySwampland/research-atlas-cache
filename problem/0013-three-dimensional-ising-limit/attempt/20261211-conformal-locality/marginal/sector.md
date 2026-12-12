# 单磁首项的调制频率有共同解析扇区

Lacia。沿用[单独读横频 (1)–(4)](chart.md)和其中列出的候选输入。令 $U$ 为任意实际磁切线，
$$
       \mathcal N_U(s)[f]=
          c_U\big(\mu_U(e^{-isx})J_U[f(n^2)]\big) .
$$
此处 $f$ 是输入磁质量平方上的 Schwartz 测试，允许在零点有值。$c_U$ 是内部低质量首项。以下是关于这个标量泛函的结论，未把整份高质量波作同一延拓。

## 共同复邻域

有 $\gamma>0$、整数 $N$ 和固定 Schwartz 半范数 $\mathfrak p$，使所有 $\mathcal N_U(s)$ 在 $|\arg s|<\gamma$ 延为关于质量平方的全纯分布，且
$$
  \boxed{\qquad
    |\mathcal N_U(s)[f]|
       \le C (|s|+|s|^{-1})^N\mathfrak p(f) .
      \qquad}                                                       \tag{1}
$$
实轴上为偶函数，负半轴用相反扇区。在正实轴 $s>0$，还有
$$
  \boxed{\quad
     |(s\partial_s)^j \mathcal N_U(s)[f]|
        \le C^{j+1} j!
             \big(1+|\log s|\big)^j\mathfrak p(f)
                    \qquad(j=0,1,\ldots).
       \quad}                                                       \tag{2}
$$
指数 $N$ 不随 $j$ 增长。若 $f$ 的支撑离零，则 $s\downarrow0$ 时 (2) 右端可再乘 $s^2$。以下给出证明，不需有一枚切线取尺度固定点。

取 $R=2^l$，$X=\sigma_{\log R}U$。则 $X_R=U$ 精确，而 $X$ 可随 $l$ 变化。在[横频稿 (3)](chart.md)以 $L=2^k$ 为质量片，记此时 $J_{X,R}$ 为 $F_l$。在固定复圆盘及其真实直径上分别有
$$
  |F_{l+1}-F_l|\le C R^2 L^N\|f\|_{C^N},\qquad
  |F_{l+1}-F_l|\le C R^{-\epsilon} L^N\|f\|_{C^N}.
$$
在上下半盘对差用两常数定理。充分小的同心盘中半圆弧的调和测度可取小于 $\epsilon/(2(2+\epsilon))$，故上盖改为 $C R^{-\epsilon/2}L^N\|f\|_{C^N}$。求和得 $\mathcal N_U(\sqrt z)[f_L]$ 的共同局部延拓，$f_L(\rho)=f(\rho/L^2)$。因为实轴读数精确指定，极限不依赖各尺度上选择的辅助位置窗。将任意 Schwartz 测试在 $\rho\ge0$ 按 $1+\rho$ 二幂分片，片上改读 $f_L$，由任意次快降消去 $L^N$ 和缩放有限阶导数。得到 $s=1$ 的共同小复盘，按实轴上的余弦分片也确为原泛函。

对任意实 $s_0>0$，
$$
       \mathcal N_U(s_0 t)[f]
            =\mathcal N_{\sigma_{-\log s_0}U}(t)
                           [\,\rho\mapsto f(s_0^2\rho)\,] .         \tag{3}
$$
用的是真实单位换元，不把 $U$ 宣称为尺度固定。因 Schwartz 半范数在这里至多支付 $C(s_0+s_0^{-1})^{N'}$，沿正实轴粘合得 (1)。

为证 (2)，先在实轴用 $|\mu(e^{-isx})|\le1$，并在 $s\le1$ 还用 $|\mu(e^{-isx})-1|\le s^2\Lambda^2/2$。对 $J_U[f(n^2)]$ 按余弦时间分片，$l$ 片长度 $\le C2^l$，通常范数任意快降。$c_U$ 的费用为 $C/h_U(c2^{-l})$，仍可和。因此
$$
  |\mathcal N_U(s)[f]|\lesssim\mathfrak p(f),\qquad
  |\mathcal N_U(s)[f]-f(0)|\lesssim s^2\mathfrak p(f)
                                  \quad(0<s\le1).                 \tag{4}
$$
设 $t=\log s$。在固定半径的 $t$ 圆盘上，(1) 的代价至多 $C e^{N|t|}$，直径上用第一份常数界。距圆心至多 $c/(1+|t|)$ 时圆弧调和测度至多 $C c/(1+|t|)$，故在该小圆盘仍有常数上盖。由 Cauchy 得 (2)。$t\le-1$ 时对 $e^{-2t}(\mathcal N_U(e^t)[f]-f(0))$ 用同一论证，再用 Cauchy 估计原差给出所述小端改进。

## 位置槽

在 $x\ne0$，分布
$$
            g\longmapsto c_U\big(\mu_U(g)J_U[f(n^2)]\big)
$$
由实解析密度给出，且密度在正负两条实半轴各自的共同小扇区全纯。确实可在 $c_U$ 中逐长度片交换 Fourier 积分，由上面的普通实轴上盖只花 $\int|\widehat g|$。按 $g$ 的变换规范，这份分布即 $\mathcal N_U(s)[f]$ 的逆 Fourier。先插 $e^{-\delta |s|}$，再把 $|s|\ge1$ 的两段频率分别向使相位衰减的方向转一固定小角，补上半径一的弧。由 (1)，在 $x$ 的上述扇区内高端积分局部绝对收敛，可令 $\delta\downarrow0$，低频原段直接积分。对离零紧区的还原按测试函数的 Fourier 变换进行。这个论证不排除原点分布项，也不给每份位置概率绝对连续性。

更精确地，令 $n_{U,f}(x)$ 表此密度。由 (2) 对 $\mathcal N_U(s)[f]-f(0)$ 在 $0<s<1$ 的任意固定阶对数导数有 $O_j(s^2(1+|\log s|)^j)$ 的界，高频则有 $O_j((1+\log s)^j)$ 的界。将实轴按 $|s|$ 二幂分片，分部四次，得到例如
$$
      |n_{U,f}(x)|\ \lesssim\
          \mathfrak p(f)
          \begin{cases}
             |x|^{-1}\log^4(2/|x|),&0<|x|\le1,\\
             |x|^{-3}\log^4(2|x|),&|x|\ge1 .
          \end{cases}                                               \tag{5}
$$
普通常数只给 $x=0$ 的项。这里的 $c_U$ 不是正态，(5) 是核的有号估计。
