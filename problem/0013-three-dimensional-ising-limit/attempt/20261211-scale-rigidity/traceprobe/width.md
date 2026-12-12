# 任意有限谱宽迫使二点为幂

沿用[条件质量矩](multiplier.md)和[缩盘时间轴](tiny.md)的实际切线及候选前提。令 $\lambda>0$，$R_\lambda$ 为真实缩盘图第一块在该门槛的任意一枚弱极限。$\Pi_t$ 投到时间轴磁空间 $\mathcal L_S$，$E_\nu^S$ 为其中的零阶 Hankel 带投影。

**结论。** 只需存在一对有限正数 $\lambda,\nu$ 使
$$
             (1-E_\nu^S)\Pi_t R_\lambda=0                          \tag{1}
$$
就有 $K(r)=r^{-2d}$。这里 $\nu/\lambda$ 可任意大。等价地，可只要求 $\Pi_t R_\lambda\Pi_t$ 的像落在该带，由 $R_\lambda\ge0$。也可把 $R_\lambda$ 换成[全方向共同谱投影](band.md)，但后者是更强的要求。没有证明真实的 (1)。

## 对所有阶使用同一谱宽

记
$$
      \theta_k(E)=
       \frac{\int_{(0,E]}m^{2k}\,d\rho(m)}{\int_{(0,E]}d\rho(m)},
                    \qquad k=1,2,\ldots .
$$
有
$$
     R_\lambda[m^{2k}\mathcal A f(E)]=m^{2k}\mathcal A f(E),
            \qquad f\in C_c^\infty((-\infty,\lambda)).            \tag{2}
$$
这是[条件质量矩 (3)](multiplier.md)同一恢复证明，把局域测试换成 $(-\square)^k X$，两槽各用 $(1+E)^{4k+1}$ 的平方范数权。每次 $k$ 固定，无需高阶常数一致。

在 (2) 左乘 $\Pi_t$，若 (1) 成立，得到 $\theta_k\mathcal A f\in\mathcal C_\nu^S$。以辅助实平面 $E=|x|^2$ 表示，$\mathcal A f$ 可取任意径向 Schwartz 函数，其 Fourier 变换光滑紧支于开盘 $|p|<2\sqrt\lambda$。固定这样一枚 $\phi$ 满足 $\phi(0)=1$，用 $\phi(\epsilon x)$ 再令 $\epsilon\downarrow0$。由 $0\le\theta_k(E)\le E^{2k}$，在温和分布中得到 $\theta_k(|x|^2)$ 的 Fourier 支撑在 $|p|\le 2\sqrt\nu$。它因此有光滑代表，右连续性使其在 $|x|>0$ 上逐点相同。沿任意坐标轴限制，相当于把紧支 Fourier 分布向该轴投影，故
$$
       \operatorname{supp}\mathcal F_{r\to p}[\theta_k(r^2)]
                        \subset[-L,L]\qquad(k\ge1),\quad L=2\sqrt\nu .
                                                                    \tag{3}
$$
采用核 $e^{-ipr}$。以下只用 (3) 对某个共同的有限 $L$ 成立。

## 从有限带到零频

置 $w_k(r)=\theta_k(r^2)/r^{4k}$，实轴上 $0\le w_k\le1$。同一带支撑也适用于 $w_k$。事实上带外 $\widehat w_k$ 的 $4k$ 阶导数为零，两端各为多项式。对任一紧支光滑测试，把它平移到任一无穷端与 $\widehat w_k$ 配对，结果由 Riemann–Lebesgue 引理趋零，故两端多项式为零。取光滑紧支 Fourier 截断在该带邻域上为一，$w_k$ 等于其逆变换与 $w_k$ 的卷积，特别
$$
                      \sup_{k,r}|w'_k(r)|<\infty .                 \tag{4}
$$
沿用光滑偶代表。由谱权的加倍性，$w_1\le1-c$，因为给定 $m\le E$ 后 $m\le E/2$ 部分占比有统一正下盖。

令 $B(r)=S(r^2)$，$r>0$。分布微分给
$$
       B(r)\,d(r^{4k} w_k(r))=r^{4k}(1-w_k(r))\,dB(r).
$$
由 $k=1$ 知 $B$ 在正轴光滑，特别质量测度无正原子。定义
$$
  h(r)=\frac{r w'_1(r)+4 w_1(r)}{1-w_1(r)},\qquad
         r w'_k+4k w_k=h(1-w_k).                                    \tag{5}
$$
首式是全实轴上的光滑偶函数，正轴等于 $rB'/B$。由 (4) 与 (5) 得 $|h(r)|+k|w_k(r)|\le C(1+|r|)$。同时对 $r\ne0$，$w_k(r)\to0$，由无原子和支配收敛。故 $w_k\to0$ 在温和分布中成立，(5) 给
$$
                4k w_k\longrightarrow h\quad\text{在温和分布中}.
$$
于是 $\widehat h$ 仍支在 $[-L,L]$。

最后对 (5) 的 $k=1$ 式用一维 Titchmarsh 卷积定理，即两个非零紧支分布的卷积支撑右端点为各自右端点之和。令 $b$ 为 $\mathcal F(1-w_1)$ 的支撑右端点。该分布偶且非零，故 $b\ge0$。左边 Fourier 支撑右端点至多为 $b$，右边为 $b+\sup\operatorname{supp}\widehat h$。$h$ 不恒零由 $S$ 非常数。故 $\widehat h$ 只支在零，$h$ 是多项式。由偶性和实轴增长界，它是常数。积分 $r B'/B=h$，时间 Laplace 变换和 $K(1)=1$ 给出所称幂律，维数范围沿用[原二点界](multiplier.md)。
