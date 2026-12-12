# 全部分数矩与推进频率包

本端 Lacia，条件证明。使用[平方根对数壳 (1)–(2)](block.md)和 03 [推进频率包 (1)–(3)](../../20261211-ising-c4-03-even-channel/segment/fraction.md)的记号与上游。只在上述估计适用的实际切线单位对数轨道窗及扇区上工作。令 $B$ 为推进生成元，$U_t=e^{itB}$，$p=e^s$，$0<\lambda<1$，$\omega(y)=(1+y^2)^{-1}$，
$$
       E_x(s)=\sup_w\mathbb E_x\int
                 \omega(c-w)[p\Lambda([c-1/p,c+1/p])]^\lambda dc .
$$
允许 $w$ 随标签可测变化。对比 03 的同名量时，换成任意更高的固定权幂只会减小左端。

## 固定宽度先去密度阈值

对固定原点推进 Gaussian 测试 $x$ 的有限张成，有
$$
                E_x(s)\le C_\lambda e^{-c_\lambda\sqrt s}.           \tag{1}
$$
这里及以下常数可依赖固定输入。确实记 $m_c=p\Lambda([c-1/p,c+1/p])$，由[格均值](window.md#壳估计)及相邻固定格比较，
$$
     \sup_w\mathbb E_x\int\omega(c-w)\min(m_c,t)dc
              \le C_x\min(1,t,e^{-c_x\sqrt s} t^\alpha).
$$
取任一 $0<\alpha<1/3$。在
$m^\lambda=\lambda(1-\lambda)\int_0^\infty \min(m,t)t^{\lambda-2}dt$
中将积分分为 $t<e^{-d\sqrt s}$、中段及 $t>e^{d\sqrt s}$。两个外段由 $t$ 和 $1$ 支付，指数分别是 $d\lambda$ 与 $d(1-\lambda)$。中段的 $c_x-d|\lambda+\alpha-1|$ 在 $d$ 充分小后仍严格正，吸收 $1+\sqrt s$ 得 (1)。

## 变宽时只用实推进

取 03 稿的 $x_0=A_0\Omega$，
$$
    g_{n,\xi}(t)=(2\pi n)^{-1/2}e^{-t^2/(2n)+i\xi t},
                 \qquad x_{n,\xi}=\int g_{n,\xi}(t)U_t x_0\,dt .
$$
对任意实数 $\xi$、$n\ge2$ 和 $s\ge0$，
$$
 \boxed{\quad E_{x_{n,\xi}}(s)\le
    C_\lambda \exp\big(-c_\lambda\sqrt s
                 +\lambda^2(n-1)/4+\xi^2 n/(n-1)\big).\quad}        \tag{2}
$$
特别在 $|\xi|\le K_0$、$s\ge n^{1/\gamma}$、$0<\gamma<1/2$ 时，右端至多 $e^{-D n}$ 对每个预定 $D$ 和充分大的 $n$ 成立。这给 03 [分数矩稿 (1)](../../20261211-ising-c4-03-even-channel/segment/fraction.md#结论)的这一扩大范围。

直接完成平方得
$$
      g_{n,\xi}
           =\exp\!\left(\frac{n\xi^2}{2(n-1)}\right)
                           g_{n-1,n\xi/(n-1)}*g_{1,0}.
$$
因为完整 $\Lambda$ 按推进齐次，$E_{U_t x}(s)^{1/2}\le e^{\lambda|t|/2}E_x(s)^{1/2}$。对每枚 $w$ 先将 $m_c^{\lambda/2}$ 作有界截断，使用 Hilbert 值积分的三角不等式，再撤截断。对卷积的宽度 $n-1$ 因子取绝对值，所付积分至多 $2e^{\lambda^2(n-1)/8}$。用 $x_{1,0}$ 的 (1) 并平方得 (2)。不需要随轮数增加伴随真空的总份数。

同理可把 $g_{n,\xi}(t)$ 换成 $g_{n,\xi}(t+i\zeta)$，$\zeta\in\mathbb R$。在上式卷积中只把左侧宽度 $n-1$ 的核复移，整延拓给出相同恒等式。因此 (2) 右侧再乘
$$
          \exp\!\left(\frac{\zeta^2+2n|\xi\zeta|}{n-1}\right)
$$
即可。若 $|\zeta|\le C n$ 且 $|\xi|\le K_0$，仍只有 $e^{O(n)}$ 的费用。

## 一致法向壳

对固定紧横窗 $I$，$A\ge2$，$|\xi|\le K_0$、$|\zeta|\le C_0 n$，以 $x_{n,\xi,\zeta}$ 记最后所述复移测试。则
$$
   \sup_{\substack{f\in C_c^\infty(c+I),\ c\in\mathbb R\\
                            \|f''\|_2\le1}}
       A^{5/6}\|\mathbf1_{\{A\le a\le 2A\}}H_f x_{n,\xi,\zeta}\|
           \le C\exp(C n-c_1\sqrt{\log A}) .                        \tag{3}
$$
同一公式也允许整体横移依赖标签。先对 $U_t x_{1,0}$ 用[平方根壳 (2)](block.md#结论)。$H_f$ 按推进齐次，$a$ 反向齐次，故壳中心改为 $A e^{\pm t}$，全部尺度系数由 $e^{2|t|}$ 支付。用
$\sqrt{(\log A\pm t)_+}\ge\sqrt{\log A}-\sqrt{|t|}$
后，多付 $C e^{3|t|}$ 即可。壳中心小于二时用 $\|b x_{1,0}\|$ 和 $\|f\|_\infty\le C_I$，也有同一上盖。再按上面的实推进卷积即得 (3)。

这里只把定量界传给明确列出的包。没有用 Hilbert 稠密性把同一常数传给所有局域向量。
