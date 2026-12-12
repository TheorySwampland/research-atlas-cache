# 实参数的小推进谱交织

采用[自伴族](pencil.md)和[输运](transport.md)的候选输入。对 $g\in C_c^\infty(\mathbb R)$ 实，$s\ge0$ 固定，置
$$
   g_s(y)=e^s g(e^{-s}y),\qquad
   F_t=T_t(s)U_g-U_{g_s}T_t(s) .
$$
本页不假设一阶型具有自伴实现，亦不假设 [pencil (7)](pencil.md)。任取 $L(t)\ge0$ 满足 $|t|(1+L(t))\to0$，则
$$
 \boxed{\quad
   \lim_{t\to0,\ t\ne0}
       \|\mathbf1_{\{\operatorname{sgn}(t)B\le L(t)\}}F_t\xi\|=0
                                  \qquad(\xi\in\mathcal H).\quad}     \tag{1}
$$
因此任一实参数弱算子聚点 $V$ 都满足 $V U_g=U_{g_s}V$，并在二次增长的连续剖面上同样交织。若实参数的完整强交织失败，泄漏必须涉及与 $1/|t|$ 相当或更高的同号推进频率。这里 $B$ 是楔推进生成元。

## 开下半平面

先将 [transport (1)](transport.md) 延至 $z=x-i\eta$，$\eta>0$。在 $b\le L$ 上有
$$
    \|T_z(s)U_g-U_{g_s}T_z(s)\|_{b\le L}
       \le C_s\left(\frac{|z|}{\sqrt\eta}\sqrt L\,\|g'\|_\infty
                                      +|z| L\|g'\|_\infty^2\right).    \tag{2}
$$
以下给出虚参数论证中须改变的步骤。取 $R=e^s$，$p(r)=-i/(2zr)$，$W_z(r,r_0)=e^{p(r)Q}e^{-iz(r-r_0)a}e^{-p(r_0)Q}$。由 [pencil (2)](pencil.md) 的条带收缩，这些是收缩。具体它们等于 $e^{-i\sigma B}T_{zr_0}(\sigma)$，$\sigma=\log(r/r_0)$。取紧 $Q$ 谱输入，
$$
 \begin{aligned}
 X(r)&=e^{-iz(r-1)a}e^{-p(1)Q}\xi,&
 u(r)&=W_z(r,1)\xi=e^{p(r)Q}X(r),\\
 Y(r)&=e^{i\bar z(R-r)a}e^{\overline{p(R)}Q}\zeta,&
 w(r)&=W_z(R,r)^*\zeta=e^{-\overline{p(r)}Q}Y(r).
 \end{aligned}
$$
与纯虚情形相同，$u$ 在 $\sqrt Q$ 域。把 $r,1$ 同减 $0<\delta<1$，仍是已证的收缩，而 $r-1$ 不变，左侧增加正的实指数，右侧紧谱能支付。$X,Y$ 在 $\mathcal V$ 连续，用正谱上的 $e^{-izx}$ 的 Schwartz 延拓再按时间缩放。

为验证
$$
     2\eta\int_1^R a(u)\,dr\le\|\xi\|^2,\qquad
     2\eta\int_1^R a(w)\,dr\le\|\zeta\|^2,                             \tag{3}
$$
先用 [transport (7)](transport.md) 中的凹截断 $\theta_j$。写 $P=\theta_j(Q)$、$N=Q\theta_j'(Q)^2$。按该式的 Fourier 计算，
$$
     a(e^{icP}v)=a(v)+c k_P(v)+2c^2 N(v),\qquad c\in\mathbb R ,
$$
其中 $k_P$ 为连续对称型。确实 $[P,[a,P]]=4N$，三次交换子为零，且 $P$ 在 $\mathcal V$ 有界，故在型域可对指数反复求导。对实 $m$ 的延拓给 $a(e^{mP}v,e^{-mP}v)=a(v)+i m k_P(v)-2m^2N(v)$。

令 $m=\Re p>0$，$d=\Im p=-xm/\eta$，$m'=-2\eta|p|^2$。计算 $v=e^{mP}X$ 的范数，
$$
 \begin{aligned}
  \tfrac12\partial_r\|v\|^2
    &=m'P(v)+\Re[-iz\,a(e^{mP}v,e^{-mP}v)]\\
    &=-\eta\, a(e^{idP}v)-2\eta|p|^2 (P-N)(v).
 \end{aligned}
$$
由 $P-N\ge0$，积分并去截断即得第一式。反向对 $e^{-mP}Y$ 作相同计算，$x-i\eta$ 换为 $x+i\eta$，$m$ 换为 $-m$，$d$ 不变，右端恰为正号的两项。由终端取值和 Fatou 得第二式。

对 $f_r(y)=g(y/r)$，微分 $\langle Y,U_{f_r} X\rangle=\langle w,U_{f_r}u\rangle$。按 [transport (8)](transport.md)，前项的系数由 $\eta$ 换成 $iz$，换回 $w,u$ 时，
$$
  K_f(e^{\bar p Q}v,e^{-p Q}u)
                  =K_f(v,u)+2i p\, H_{y f'}(v,u).
$$
仍可先在紧 $Q$ 谱带延拓再作图极限。因 $iz\cdot 2ip=i/r$，与 $\partial_r f_r=-y f_r'/r$ 抵消。其余项按 (3) 和 [transport (4)](transport.md) 积分即得 (2)。

## 回到实轴

设 $t>0$、$0<\theta\le1$，$Z_\theta=e^{-\theta B}$，$z=t e^{-i\theta}$。先取非负有界光滑 $g$，可为常数加紧支窗。推进条带给
$$
 \begin{aligned}
   Z_\theta T_t(s)\xi &= T_z(s) Z_\theta\xi,\\
   Z_\theta U_g\xi    &= \exp(i e^{i\theta}H_g)Z_\theta\xi
                            \qquad(\xi\in\operatorname{Dom}Z_\theta).
 \end{aligned}                                                       \tag{4}
$$
第一式由 [pencil (2)](pencil.md) 的条带延拓，第二式由 $H_g\ge0$ 和仿射关系直接得到。先在推进紧谱带的矩阵元验证，再对 $\xi$ 及输出用谱截断和闭性。实 $t$ 只在 (4) 使用向内的正侧。

由 (2) 和平凡上盖二，作用于 $U_{\alpha g}$ 时右端可换为
$C_{s,g}|\alpha|\sqrt{t/\sin\theta}\sqrt L$。$T_z(s)$ 使 $b$ 谱按固定比例变换，故在二幂带平方相加，得到对任意 $\psi\in\operatorname{Dom}\sqrt b$ 的向量上盖
$$
                 C_{s,g}|\alpha|\sqrt{t/\sin\theta}\,\|\sqrt b\,\psi\|.
$$
用 Poisson 表示
$$
 e^{i e^{i\theta} H_g}
      =\int_{\mathbb R} U_{\alpha g}\,
           \frac{\sin\theta}{\pi((\alpha-\cos\theta)^2+\sin^2\theta)}
                                                                  \,d\alpha
$$
及 $g_s$ 的同一式。若 $r=\sqrt{t/\sin\theta}\le1/4$，在 $|\alpha|\le r^{-1/2}$ 用上面的向量界，余下用平凡界与 Poisson 尾。由 (4) 得
$$
        \|Z_\theta F_t\xi\|\le C_{s,g} r^{1/2}
                 \big(\|Z_\theta\xi\|+\|\sqrt b Z_\theta\xi\|\big).    \tag{5}
$$
稠密的测试可使括号对 $0<\theta\le1$ 一致有界。取 $b$ 紧谱向量的小推进 Gaussian 卷积，虚移只将卷积核移至固定宽度的复带，而 $\sqrt b$ 权只添 $e^{|v|/2}$，$v$ 为实推进参数。

取 $\theta=(1+L(t))^{-1}$，则 $r\to0$ 且 $e^{\theta L(t)}\le e$。据谱定理将 (5) 左边换成 (1) 所需投影的范数只多付此因子。以 $\|F_t\|\le2$ 和稠密性得到全部向量。对有符号的 $g$，先加常数 $c$ 使其非负，利用 $T_t(s)e^{icb}=e^{i e^s c b}T_t(s)$，即 $F_t(g+c)=F_t(g)e^{icb}$。负 $t$ 用 $J_W T_t(s)J_W=T_{-t}(s)$ 和 $J_W B J_W=-B$，同时将 $g$ 换为 $-g$，即证 (1)。

最后可令 $L(t)\to\infty$，于是 $F_t\rightharpoonup0$。对任何固定弱聚点 $V$，两侧分别乘固定酉的弱连续性给所述交织。对二次增长连续剖面，只需用有统一二次上盖的紧支光滑剖面作逐点逼近，按共同交换表示取强极限。
