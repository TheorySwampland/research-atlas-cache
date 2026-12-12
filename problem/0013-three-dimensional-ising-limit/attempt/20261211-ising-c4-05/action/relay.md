# 两次收窄之间可以插入一份原子响应

**ising-05，Lacia，候选证明。** 固定源切线 $X$，采用 07 [单轴取样 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)、[单点模型 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)、t16w [一次对数 (1)–(2)](../../20261211-conformal-locality/horizon/threshold.md)及所列前提。用本端[光面波的线性换元 (1)](../evolution/clock.md)、[变角公式](../sector/transport.md)的 $a,b,k,N$ 记号。沿用具有相应前提的奇偶扇区。记 $X_t=\sigma_{\log t}X$，$W_t$ 为源到 $X_t$ 的换元，带 $(a,b,k)$ 到 $(t^2a,b,t k)$。复剖面按线性使用。

## 两次换元

取固定紧能带源 $\psi$。令 $F,g$ 为 Schwartz 横窗，其 Fourier 变换均光滑紧支离零，$\widehat g$ 只取正半轴，$F(0)=1$。取
$$
          L=L(\delta)\gg\log(1/\delta),\qquad
          \sigma=\delta L\to0,\qquad
          z_t(h)=t^{-1/2} H_h W_t\psi .
$$
$\gg$ 表比值趋于无穷。第一次到 $X_\sigma$，第二次由 $X_\sigma$ 到 $X_\delta$。对 $A_0\ge1$，置
$$
           \xi_{\sigma,A_0}=\mathbf1_{a\le A_0} z_\sigma(F),\qquad
           w_{\delta,A_0}=W_{1/L}\xi_{\sigma,A_0},\qquad
           p_{\delta,A_0}=\sqrt L\, H_g w_{\delta,A_0}.
$$
$w_{\delta,A_0}$ 范数一致有界，谱支撑满足
$$
              b\le C,\qquad |k|\le C/L,\qquad a\le A_0/L^2          \tag{1}
$$
对固定 $A_0$。事实上 $H_F$ 与 $b$ 强交换，横动量转移由 $\widehat F$ 控制。$C$ 可与 $A_0$ 无关。在最后网中令 $e=k^2/(2a)$，真空处取零。则
$$
 \boxed{\begin{aligned}
    &\lim_{A_0\to\infty}\limsup_{\delta\downarrow0}
              \|p_{\delta,A_0}-e\, z_\delta(g)\|=0,\\
    &\lim_{\delta\downarrow0}
         \sup_{|t|\le T}\|\sqrt L\,H_{n_t,g} w_{\delta,A_0}
                         -e^{itN}p_{\delta,A_0}\|=0
                    \qquad(A_0,T\text{ 固定}).
 \end{aligned}}                                                     \tag{2}
$$
这里 $e$ 读**最后一份输出**，与原子标记上的光能量同名。$n_t=n+t e_\perp+t^2d/2$，$e_\perp$ 表横向单位矢量，$e^{itN}$ 把第零轴送到此轴。第二行对 $H_{n_t,g}$ 先正规化后取差，不只在未乘 $\sqrt L$ 时成立。

## 第一次的标记在第二次仍被读到

不截 $A_0$ 时，
$$
   \sqrt L\, H_g W_{1/L}z_\sigma(F)
                       =H_{F(\cdot/L)} z_\delta(g) .
$$
右边与 $e\,z_\delta(g)$ 的差在范数趋零。说明对随尺度展开的横窗为何可用模型。先取固定紧支横窗 $G$ 代替外乘的 $F(\cdot/L)$。由 07 单点模型，在序列空间中 $H_G z_\delta(g)$ 的代表为
$$
             l^2\,\psi(b,-x,\omega)\,G(y)g(y),\qquad
                l=b\,\rho_\omega(\{x\}) .
$$
$e\,z_\delta(g)$ 的代表将 $G$ 换成一，因为模型上 $a=k^2/(2l)$，且 $e\le b$。$\widehat g$ 离零、$b$ 有共同上限，故可用连续有界联合谱函数读取 $e$。固定窗论证对任一子列的序列极限有效。

对变动窗，按原位置表在每个 $b,Y,\omega$ 先对一个 $g$ 的位置 $x$ 取 Jensen，
$$
 \begin{aligned}
 &\|(H_{F(\cdot/L)}-H_{G})z_\delta(g)\|^2\\
 &\quad\le C\int d\nu(b,\omega)\!\int\rho_\omega(dx)\rho_\omega(dx')
       \int |g(y)|^2
       \left|F\left(\frac y L+\frac{x'-x}{\sigma}\right)
                 -G\left(y+\frac{x'-x}{\delta}\right)\right|^2dy .
 \end{aligned}                                                       \tag{3}
$$
具体对两项共同的 $x,x'$ 乘积概率应用 Jensen，随后以 $Y=\delta y-x$ 换元，Jacobian 消去 $\delta^{-1}$。$d\nu$ 为内部控制测度乘 $db/(2b)$，再乘源波截面关于 $Y$ 的平方上确界与 $b^4$。该测度有限，由源的横动量带限和 $b$ 有界。对 $x'\ne x$ 两个自变量同趋无穷。对 $x'=x$ 留下 $|1-G(y)|^2$。按支配收敛再使 $G$ 在增大的区间内为一，得所需小量。不可单凭序列空间中每个固定窗的收敛便对变窗取值。

去掉 $a>A_0$ 的中间带误差趋零。由 07 的半阶法向上盖，$\|\mathbf1_{a>A_0}z_\sigma(F)\|\lesssim A_0^{-1/2}$。该向量仍有同一 $b,k$ 带界，故按[单轴窄带界](../../20261211-conformal-locality/horizon/logarithm.md#固定形状的近似)的固定 $b$ 横动量计算，
$$
       \sqrt L\|H_g W_{1/L}\zeta\|\le C\|g\|_2\|\zeta\|
                    \qquad (b,|k|\le C_0\text{ 于 }\zeta).
                                                                    \tag{4}
$$
这里不需要 $\zeta$ 的 $a$ 支撑。由此得 (2) 首行。

## 移动角

$e^{-itN} W_{1/L}=W_{1/L} e^{-itN/L}$，两边的 $N$ 各在本张网。由 t16w 一次对数界及 $N$ 与 $a$ 强对易，
$$
        \sup_{|t|\le T}
              \|(e^{-itN/L}-1)\xi_{\sigma,A_0}\|\to0 .
$$
确实在 $|N|\le K\log(1/\sigma)$ 上差至多为
$T K\log(1/\sigma)/L$，余项由该稿 (1) 处理。移角后的 $k,b$ 分别只多出 $O_T(A_0/L)$ 和 $O_{C,T}(1/L+A_0/L^2)$，故对差向量仍可用 (4)。最后用 $H_{n_t,g}=e^{itN} H_g e^{-itN}$ 即证 (2) 次行。

只在此处使用中间对数频率。若已知在给定 $F,\psi$ 上 $N$ 的频率相对 $L$ 为小量，可用同样证明。中间输入 $\xi_{\sigma,A_0}$ 随目标变动，不能作为另一份**固定**局域源直接套用 t16w 门槛。其整面探测器公式见[二次换元的纵带](repeat.md)。
