# 低于水平频率一正幂的磁质量带

前提同[穿过带边 (1)–(5)](crossing.md)及[单向谱 (1)–(4)](packet.md)。$M=\sqrt{A^2-|\mathbf P|^2}$ 是物理质量，$\Pi_{\rm mag}$ 是整份单磁波的闭线性张成上的正交投影，由谱实现可与 $A,\mathbf P$ 同时使用。$a=\lambda/2$，$0<\alpha-1/2\le\beta-1/2<1/4$ 是磁单位的两端滑动指数减半。

## 让光向阻尼增长

对每枚 $f\in C_c^\infty((0,\infty))$，以[穿过带边 (1)](crossing.md)的共同正数 $\omega,\eta$，有
$$
 \boxed{\begin{aligned}
   R^{-a}\langle \xi(0),e^P f(P/R)e^{-h(A-P)/R}v\rangle
         &=\frac{b(X)}{2^a\Gamma(a)}
                    \int_0^\infty f(x)x^{a-1}\,dx+O_f(R^{-\eta}),\\[-1mm]
         &\hspace{17mm}1\le h\le R^\omega .
 \end{aligned}}                                                     \tag{1}
$$
用[单向谱 (1)](packet.md)的同一 Fourier 反演，在 $|y|\le R^\omega$ 上用[穿过带边 (1)](crossing.md)。其余 $y$ 上直接对 $e^{-(h/R)(A-P)}$ 用收缩，因为 $A\ge |P|$。余下的 $e^{(1-1/R-iy/R)P}v$ 在点波所需的水平图上有固定多项式上盖，故用 Schwartz 尾即可。这步不把 $e^{h x}f(x)$ 直接作测试，其导数会随 $h$ 指数增长。

## 真谱下盖

取 $0<c<C$，令 $B_R=\{cR<P<CR\}$。减小 $\omega$ 至小于一，写 $h=R^\omega$，$L=R/\sqrt h$。则
$$
 \boxed{\quad b(X)\ne0\quad\Longrightarrow\quad
       \|{\bf1}_{M\le L\log R}\,\Pi_{\rm mag}\,
                                 {\bf1}_{B_R} e^P v\|
             \ge c_X\frac{R^{a-1/4}\sqrt L}{g_X(1/L)}
               \qquad(R\text{ 充分大}).\quad}                     \tag{2}
$$
右端的 $c_X>0$ 可在 $|b(X)|$ 一致离零时统一。相对[单向谱 (3)](packet.md)的全质量下盖，增益至少为
$$
           c (R/L)^{\alpha-1/2}= c R^{\omega(\alpha-1/2)/2}.
$$
这里用 $g_X(1/R)/g_X(1/L)\ge c(R/L)^\alpha$。质量上界 $L\log R$ 仍低于 $R$ 一固定正幂，亦可将 $\log R$ 换为充分大常数倍 $\sqrt{\log R}$。

证明。取一枚非负、非零 $f$ 紧支于 $(c,C)$。按 (1) 配对的绝对值至少为 $c_X R^a$。第一槽只读磁投影，仍用[单向谱 (4)](packet.md)的角平均。$p=|\mathbf P|\ge C'R$ 段取 $C'\gg C$，由 $e^P\le e^{CR}$ 及首态水平指数矩，点配对指数小。用足够大的 $(1+p)$ 次幂支付点波负图即可。在 $p\le C'R$ 的部分，若 $m>L\log R$ 则
$$
               \frac hR(E-P)\ge \frac hR(E-p)
                   =\frac{h m^2}{R(E+p)}\ge c'(\log R)^2 ,
$$
因为 $E-p$ 随 $m$ 递增、随 $p$ 递减，而 $L\log R=o(R)$。此段可用[单向谱 (3)](packet.md)的整带上盖及点波在 $p\le C'R$ 上的多项式范数删去。

余下在角积分之前提出 $e^{-h(E-p)/R}$，其余阻尼 $e^{-h(p-P)/R}\le1$。$v$ 的磁投影径向。按[单向谱 (4)](packet.md)，在 $p,m$ 上 Cauchy 后，总费用至多为 (2) 左端范数乘以下一项，
$$
  C_f R^{-1/4}
       \left(\int_{p\le C'R} e^{-2h(E-p)/R}
                   \frac{d^2\mathbf p}{E}\,d\rho_X(m)\right)^{1/2}
                \le C_f R^{1/4} L^{-1/2} g_X(1/L).
$$
确实 $m\le C'R$ 时阻尼至多 $e^{-c(m/L)^2}$，$m>C'R$ 时至多 $e^{-c h m/R}$。先对水平变量积分至多付 $C R$，再分质量带用 $\rho_X([0,l])\le C l^{-1}g_X(1/l)^2$ 及滑动幂，即得上盖。故 (2) 成立。

(2) 只需要模型中的能量锥、磁波空间尾、二次位置首态和特征线。仍未证明 $b(X)$ 非零，也未把 $L$ 减到 $\sqrt R$ 量级。后者是取有限真实推进能量时自然出现的质量尺度。
