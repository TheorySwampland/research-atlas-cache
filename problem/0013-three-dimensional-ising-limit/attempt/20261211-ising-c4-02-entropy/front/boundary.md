# 临界负图和交叉 Mellin 读数

Lacia，`ising-02`。沿用[全尺度系数](coefficient.md)的原模型与候选输入。固定[磁权概率](../weight.md) $\pi$ 及其指数 $d=1/2+\delta$，不要求 $\pi$ 为伸缩不变测度。下文的中心标签必须和质量一起变换。$V_{q,j},W_{q,j},C_{q,j}$ 均按系数稿高阶接口，$A_q$ 可以用 $\mu(\cos(qx))$，$j,k$ 是任意两个固定正整数。写 $h_j(X)=1-c_j(X)$。

## 临界处的中心

令 $m=e^x$，取 $c_\delta=1/(2\pi\Gamma(2\delta))$。存在唯一概率 $\omega$，使对一切非负 Borel 函数 $F$，
$$
 \boxed{\quad
    \int d\pi(X)\int F(X,\log m)\,d\rho_X(m)
       =c_\delta\int_{\mathbb R}e^{2\delta x}dx
                        \int F(\sigma_x Y,x)\,d\omega(Y).
            \quad}                                                  \tag{1}
$$
确实左边的联合测度先乘 $e^{-2\delta x}$。对任意 $t$，按磁质量换元，
$$
             d\rho_{\sigma_t X}(e^t m)
                      =\frac{d\rho_X(m)}{e^t K_X(e^t)} .
$$
把测试换为 $F(\sigma_t X,x+t)$，由磁权 $\int K_X(e^t) g(\sigma_t X)d\pi=e^{-2dt}\int g\,d\pi$，正好抵消 $e^{2\delta t+t}$。故坐标 $Y=\sigma_{-x}X,x$ 下乘权后的测度只沿 $x$ 平移。固定 $Y$ 的任意可测集合，在 $x$ 上是局部有限平移不变测度，必为 Lebesgue 测度的倍数。在长一段读出倍数就给中心测度。总倍数由 $\int d\rho_X\,d\pi=c_\delta m^{2\delta-1}dm$ 确定，见[磁标量 (2)](../scalar.md)。这不说明 $\omega$ 等于 $\pi$。

任一有界可测 $u(X)$ 有等价条件
$$
 \boxed{\ \begin{aligned}
       &\int \|M^{-\delta}(C_{1,j}-u(X)V_{1,j})\|^2\,d\pi(X)<\infty\\
       &\hspace{12mm}\Longleftrightarrow\
       \int_{-\infty}^0\!\!\int
                   |h_j(\sigma_xY)-u(\sigma_xY)|^2d\omega(Y)\,dx<\infty .
  \end{aligned}}                                                     \tag{2}
$$
差波 $C_{1,j}-h_j(X)V_{1,j}$ 依[全尺度系数 (3) 后](coefficient.md#整份输出的负图)甚至有 $M^{-\delta-\epsilon'}$ 图，$\epsilon'>0$ 充分小。只需检验 $(h_j-u)V_{1,j}$。由 (1) 在 $x\le0$ 上所余因子 $(1+e^{2x})^{-2j}$ 有共同正下界，大端本就可积，得 (2)。截到 $-L\le\log M\le0$ 并把两边平方范数除以 $L$ 时，左边与 $c_\delta$ 倍右边的差是 $O(L^{-1/2})$，由 Cauchy 及 $(1+e^{2x})^{-2j}=1+O_j(e^{2x})$。不需轨道时间平均的存在。

## 明确扣除哪一条线

对任意有界可测中心 $f$，令
$$
  \begin{aligned}
    P_{jk,f}(s)&=e^{-\delta s}
        \int f(X)\langle V_{e^s,k},C_{1,j}\rangle\,d\pi(X),\\
    H_{j,f}(u)&=\int (f h_j)(\sigma_u Y)d\omega(Y),\\
      a_k(v)&=e^{2\delta v}(1+e^{2v})^{-k}.
  \end{aligned}
$$
则有
$$
 \boxed{\quad
     P_{jk,f}(s)=c_\delta\, e^{\delta s}
                       \int_{\mathbb R}a_k(v)H_{j,f}(s+v)\,dv
                      +O_{j,k}(\|f\|_\infty e^{(\delta+\epsilon)s})
                              \quad (s\le0) .
       \quad}                                                       \tag{3}
$$
首项就是系数稿 (2) 次行中的 $h_j(X) L_{X,k}(e^s)$ 经过 (1) 且令 $x=s+v$。余项用 $\int n_X(e^s)d\pi=e^{2\delta s}$。当 $s\ge0$，用同稿末行的证明将 $1-A_1$ 移至 $V_{e^s,k}$ 上，Cauchy 给
$$
              |P_{jk,f}(s)|\le C_{j,k}\|f\|_\infty e^{-2s}.
$$
两份差波的相关
$$
    Q_{jk,f}(s)=e^{-\delta s}
        \int f(X)\langle C_{e^s,k},C_{1,j}\rangle d\pi(X)
$$
在全轴受 $C_{j,k}\|f\|_\infty e^{-2|s|}$ 控制。这里保留的是**两张不同尺度的波**，无须对 $\pi$ 作流下的不变性替换。对每个 $X$，$\langle C_{t,k},C_{q,j}\rangle$ 中先将尺度较小的那枚位置差移到较大者上，位置共同谱上取 $\min(2,t^2\kappa/2)$ 或对应的 $q$ 倍即可。

按 $\widehat p(\xi)=\int e^{-i\xi s}p(s)ds$，$\widehat Q_{jk,f}$ 全纯于 $|\Im\xi|<2$。而 $\widehat P_{jk,f}$ 先在 $-\delta<\Im\xi<2$ 定义。设 $p=\delta-i\xi$，则
$$
 \boxed{\qquad
   \widehat P_{jk,f}(\xi)-
     \frac{c_\delta}{2}
      \mathrm B\!\left(\delta-\frac p2,k-\delta+\frac p2\right)
                   \int_{-\infty}^0 e^{pu} H_{j,f}(u)\,du
        \quad\text{可全纯延到 }|\Re p|<\epsilon' .
          \qquad}                                                   \tag{4}
$$
相减先在 $0<\Re p<\epsilon'$，其中 $0<\epsilon'<\min(\epsilon,2\delta,2-2\delta)$。证明时以 (3) 的主项在 $s\le0$ 作 Fourier 积分。令 $u=s+v$，内积分上限为 $v$。将其换为零的误差可在 $|\Re p|<\epsilon'$ 一致绝对积分，因为 $e^{-pv}\int_0^v e^{pu}H_{j,f}(u)du$ 在该带至多为 $C |v|e^{\epsilon'|v|}$。所余系数 $\int a_k(v)e^{-pv}dv$ 是所示 Beta 函数的一半。余项及正轴按上述衰减直接延拓。若 $\pi$ 是单个尺度固定点，则 $H_{j,f}$ 是常数，(4) 扣除单极。一般 $H_{j,f}$ 不必为常数，不能无条件改成一个单极。

对固定 $j$ 和任意两枚测试幂 $k,l$，可以在 (4) 各除以所列 Beta 函数再相减。结果跨过整条 $\Im\xi=-\delta$，不需知道 $h_j$。这个消项没有给应力迹或磁压力定号。磁权下另一个相关的全质量成本见[纵向调制 (5)–(7)](../ray/beat.md)。
