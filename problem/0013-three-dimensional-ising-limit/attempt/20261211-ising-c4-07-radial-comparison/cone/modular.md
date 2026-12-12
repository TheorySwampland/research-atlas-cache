# 由模轨道的滞留时间控制模生成元差

比较 [Hollands 定理 1 和命题 1](https://arxiv.org/pdf/1805.10006#page=6)。本页使用随滞留时间变化的带限函数。每次仅在有限谱窗上要求指数型误差，窗外用既有谱矩和 Tomita 图范数处理。以下为独立候选引理，尚未用于一般截锥的模轨道。

## 结论

取同一 Hilbert 空间上真空向量为 $\Omega$ 的标准包含 $N\subset M$，记 $S_L,\Delta_L$ 为各自的 Tomita 算子和模算子，$K_L=-(2\pi)^{-1}\log\Delta_L$。于是 $S_N\subset S_M$。设向量 $\xi$ 满足
$$
             \Delta_M^{it}\xi\in\operatorname{Dom}S_N
                               \qquad(|t|\le\tau).
 \tag{1}
$$
对任意 $0<\epsilon<2\pi$，存在有限 $n=n_\epsilon>1$ 和 $C_\epsilon$ 使
$$
\boxed{\displaystyle
 0\le 2\pi\langle\xi,(K_M-K_N)\xi\rangle
     \le C_\epsilon e^{-(2\pi-\epsilon)\tau}
       \left(\|\xi\|^2+\|S_M\xi\|^2
                 +\langle\xi,(\log\Delta_M)_-^n\xi\rangle\right).}
 \tag{2}
$$
假设右端有限，按二次型读等式。这里 $x_-=\max(0,-x)$。常数不依赖包含、向量或时间。若 $\xi=U\Omega$，$U$ 为 $N$ 中酉，则左侧为 $\omega_U$ 相对真空在 $M$ 与 $N$ 上的两份相对熵之差。这个约定的 $\omega_U$ 由 $U\Omega$ 实现。对下文几何，若模参数 $t$ 给实际推进量 $2\pi t$，则 (2) 在实际推进量单位可取任意严格小于一的指数。

## 预解变分

令 $\Delta=\Delta_M$，$x=\log\Delta$，$\mu$ 是 $x$ 在 $\xi$ 的谱测度。$S_M^* S_M=\Delta$，其形式限制到 $\operatorname{Dom}S_N$ 后给 $\Delta_N$。对 $\lambda>0$ 令
$$
 d_\lambda=\langle\xi,((\lambda+\Delta)^{-1}
                              -(\lambda+\Delta_N)^{-1})\xi\rangle.
$$
在大域上对最小化二次式配方，再限制到小域，得
$$
 d_\lambda=\inf_{\eta\in\operatorname{Dom} S_N}
    \big\|(\lambda+\Delta)^{1/2}
           \big((\lambda+\Delta)^{-1}\xi-\eta\big)\big\|^2 .
 \tag{3}
$$
特别 $d_\lambda\ge0$。两份对数期望之差为 $\int_0^\infty d_\lambda\,d\lambda$。这里两份对数均可积。正部由两份模算子在 $\xi$ 上相同的有限一阶矩控制。负部对 $M$ 已假定，对 $N$ 用 $\int_0^1\langle\xi,(\lambda+\Delta_N)^{-1}\xi\rangle d\lambda \le\int\log(1+e^{-x})d\mu(x)$ 即知。

当 $T\ge4$ 时，小参数端直接用
$$
  \int_0^{e^{-T/2}}d_\lambda\,d\lambda
   \le\int\log(1+e^{-T/2-x})\,d\mu(x)
   \le e^{-T/4}\|\xi\|^2+C_n T^{1-n}\int x_-^n\,d\mu(x).
 \tag{4}
$$
最后一步将 $x\ge -T/4$ 与其余部分分开。这是用到负对数谱矩的唯一位置。

## 变动带限核

令 $g(y)=(1+e^y)^{-1}$。使用 Fourier 变换 $\widehat g(t)=\int e^{-ity}g(y)\,dy$。有
$$
      \widehat g(t)=\pi\delta_0(t)+\operatorname{pv}
                                  \frac{i\pi}{\sinh(\pi t)} .
 \tag{5}
$$
例如 $\widehat {g'}(t)=-\Gamma(1-it)\Gamma(1+it)=-\pi t/\sinh(\pi t)$，再由 $g(y)+g(-y)=1$ 识别常数部分。

取 $J=\lceil4T\rceil$，记 $Z$ 为 $J$ 个相互独立均匀变量的和，第 $j$ 个在 $[-8/j,8/j]$。令 $W=8\sum_{j=1}^J j^{-1}$，暂取 $\tau\ge2W+1$。设
$$
   \chi(t)=\Pr\{|t-Z|\le\tau-W\},\qquad
   \widehat {g_\tau}(t)=\chi(t)\widehat g(t),\qquad
   b(y)=g(y)-g_\tau(y).
$$
$\chi$ 在 $[-\tau+2W,\tau-2W]$ 恒一，在 $[-\tau,\tau]$ 外为零，(5) 的乘法没有原点歧义。由 (1)，
$$
             \eta_\lambda=
                \lambda^{-1}g_\tau(x-\log\lambda)\xi
                         \in\operatorname{Dom}S_N .               \tag{6}
$$
确实除去原点小区间后，Fourier 积分是小图内的图范数积分，乘复系数时第二图分量取共轭系数。$t\mapsto\Delta^{it}\xi$ 在大图范数连续，且小图为其闭子空间。原点处的主值截断乘子一致有界，因为 $\int_{\alpha}^{\beta}\sin(ty)\,dt/t$ 对任意实 $y$、$0<\alpha<\beta$ 一致有界。因而可在 $(1+e^x)d\mu(x)$ 下支配收敛，常数项由 $\xi$ 给出。

关键是以下误差上界，$c=4\log2$，
$$
    |b(y)|\le
       \frac{C e^{-\pi(\tau-2W)}}{1+|y|}
                           e^{-c\min(|y|,T)}.
 \tag{7}
$$
只看 $t>0$ 的误差积分，此时 $1-\chi(t)=\Pr\{t>\tau-W+Z\}$。把 $1/\sinh(\pi t)$ 展开为 $2\sum_{k\ge0}e^{-a_kt}$，$a_k=(2k+1)\pi$。按随机下限积分，第 $k$ 项除去固定常数为
$$
 \frac{\exp((iy-a_k)(\tau-W))}{a_k-iy}
                     E\exp((iy-a_k)Z).
$$
对每个均匀变量先用支撑，再用显式双曲正弦变换及 $|\sinh(u+iv)|\le\cosh u$，得到
$$
 \big|E\exp((iy-a_k)Z)\big|
 \ \le\ e^{a_k W}\prod_{j=1}^J
                          \min\left(1,\frac{j}{8|y|}\right).
$$
前 $\min(J,\lfloor4|y|\rfloor)$ 个因子各不超过 $1/2$。对 $k$ 求几何级数，负半轴贡献相同，得 (7)。没有在整条实轴上要求非零带限函数按指数衰减。右端的最后一项在 $|y|>T$ 后保持不变。

## 整体估计

在 (3) 使用 (6)。$\lambda\ge e^{-T/2}$ 时由 $y=x-\log\lambda$ 换元，
$$
 \begin{aligned}
 \int_{e^{-T/2}}^\infty d_\lambda\,d\lambda
   &\le\int d\mu(x)\int_{-\infty}^{x+T/2}
                         (1+e^y)|b(y)|^2\,dy\\
   &\le C e^{-2\pi(\tau-2W)}
                \int (1+e^x e^{T/2-2cT})\,d\mu(x)\\
   &\le C e^{-2\pi(\tau-2W)}
                    (\|\xi\|^2+\|S_M\xi\|^2).
 \end{aligned}                                                       \tag{8}
$$
其中 $y\le T$ 一段用 $2c>1$，$y>T$ 一段把 $e^y$ 积到 $x+T/2$，多出的 $e^x$ 恰由图范数支付。这里需要的是**平方距离** (3)，并且先在 (4) 把小参数端截去。

取 $T=e^{\gamma\tau}$，其中 $0<\gamma<\epsilon/(64\pi)$ 固定。$W\le8\gamma\tau+C$，所以充分大的 $\tau$ 满足带限核要求且 $4\pi W\le\epsilon\tau+C'$。再取 $n$ 使 $\gamma(n-1)>2\pi$。合并 (4)、(8) 得 (2)。有界 $\tau$ 用两份对数期望的上述可积上界，增大常数即可。

## 实际能使用的几何

例如取右楔 $W=\{u<0<v\}$，令 $D_{\ell,L}$ 的两尖点为 $(u,v,y)=(-\ell,0,0),(0,L,0)$。设 $U$ 为固定小菱形内的酉，该菱形严格紧含 $W$，$\xi=U\Omega$ 且右端所需矩有限。推进将菱形送到 $D_{\ell,L}$ 内，只要 $2\pi|t|\le\min(\log\ell,\log L)-C_U$。这是将推进逆移到两尖点后由紧含性得到。楔的模群是推进，故
$$
    \langle\xi,(K_W-K_{D_{\ell,L}})\xi\rangle
       \le C_{\xi,\eta}\min(\ell,L)^{-1+\eta}
                   \qquad(\eta>0).
$$
这个例子没有消去较短的一端。若 $\ell$ 固定而 $L\to\infty$，它不能代替 $K_{C_\ell}-K_{D_{\ell,L}}$ 的速率，其中 $C_\ell=I^+(-\ell,0,0)\cap\{u<0\}$。此外，分裂酉本身的高阶模谱矩仍须另证。
