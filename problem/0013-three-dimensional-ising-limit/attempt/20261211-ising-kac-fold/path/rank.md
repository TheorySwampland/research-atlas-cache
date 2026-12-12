# 不用位置窗的距离差和每个尺度的谱限制

沿用[一枚距离波](distance.md)的单条切线、无原子版本与候选前件。此处另取光滑实函数 $0\le b\le1$，紧支于 $(0,\infty)$，在一个开内段为一。用真实长度 $\Lambda=\sqrt{p(x^2)}$。下面的平均距离差只在正长度上使用。

## 一个没有秩参数的量

给每一份位置概率 $p$ 独立取两枚位置。写
$$
    A=\iint |x-z|\,dp(x)dp(z),\quad C=\int |x|\,dp(x),\quad
                    G=A-C,\qquad V=b(\Lambda)G Z.
$$
由 $p(x)=0$（指一次矩）及无零位置原子，异号积分对 $A$ 的贡献恰为 $C$。故 $G\ge0$ 且只读同号严格异点。与前页的局部距离不同，$G$ 在任意两位置概率上为零，两侧都可分裂。采用[质量型与真实长度](../../20261211-ising-c4-02-entropy/review/internal.md)和[径向截断逼近](../../20261211-c4-06-exterior-response/invariant/binary.md#逼近未截断的输入)。有
$$
 \boxed{\begin{gathered}
     \Gamma(A)=4/3,\qquad
     \Gamma(C)=\Gamma(A,C)=4p_-p_+,\qquad
                 \Gamma(G)=4/3-4p_-p_+\ge1/3,\\
     \Gamma(\Lambda,G)=G/\Lambda,\qquad
                   \Gamma(\Lambda)=1,\qquad
                            V\in\operatorname{Dom}M .
 \end{gathered}}                                                     \tag{1}
$$
这里 $p_\pm$ 是两个开半轴各自的概率。事实上 $u=p((-\infty,x])$ 在 $p(dx)$ 下均匀，$d_A(x)=4u-2$，$d_C(x)=\operatorname{sgn}x$，$d_\Lambda(x)=x/\Lambda$。取协方差，前一行由均匀变量的两段线性积分得到，后一行由一阶齐次性。这一步需要 $p$ 无原子，单取平均后的位置边缘无原子不够。

说明图极限。在稍大的正紧长度带内可用 $S_e=-2Z$，选 $e$ 使 $M^2 S_e=0$ 于该处。$\Lambda$ 可先用二次截断核逼近，保证其平方根在带上导数的条件二次范数有共同上盖。对 $A,C$ 可先把位置 $x$ 用绝对值不增、一阶导数一致有界的光滑有界截断代换，再对绝对值作前页的磨光。于固定长度带上，$A,C$ 及它们的一阶变分的位置导数在普通值及条件平方平均下收敛，分别以 $C_0\Lambda,C_0$ 支配。每次先实现 $b(\Lambda)$，随后才放开 $A,C$ 所用的截断。对有界连续可微的一阶近似，用质量型对差作估计，支配收敛和质量图的闭性给出 (1)。同样的逼近可用于紧长度带内的光滑链式法则。

## 绝对距离的谱下盖

仍令 $m_q=\sqrt{K_X(1/q)/q}$。若该切线的线段内段缺陷不恒为零，则有 $c_b>0$，对一切充分大的 $q$，
$$
 \boxed{\quad
 \big\langle M V,\frac{M^2}{q^2+M^2}M V\big\rangle
                         \ \ge\ c_b m_q^{-4} .
       \quad}                                                       \tag{2}
$$
因此排除反证只须沿任一无穷大列把这一正量压到 $o(m_q^{-4})$。与[距离波 (1)](distance.md)的单带条件不同，左侧对高于 $q$ 的质量不作额外衰减。

这里直接取 t16w [二点分布邻域 (1)](../../20261211-conformal-locality/midpoint/tube.md) 的下盖。也可由 t16w [两团 (1)](../../20261211-conformal-locality/marginal/capture.md) 得到。在无原子前提下，对任意非空开盒 $L\Subset(0,\infty),\,U\Subset(0,1)$，有
$$
 \boxed{\quad m_*(h)\ge c\,m_{1/h}^{-4}
                            \quad(0<h<h_0).\quad}                  \tag{3}
$$
确实在[该稿输入乘子](../../20261211-conformal-locality/marginal/capture.md#输入乘子)中直接取 $P_h$，$\#p>2$ 已几乎处处成立。$P_h$、它的一阶变分和外横导数的支撑仍在所用管内，梯度平方上盖 $C/h^2$ 也保留。故无须对相邻尺度取差即可得
$$
        \|P_h\psi\|+h\|D P_h\psi\|\le C\sqrt{m_*(h)} .
$$
按 t16w [临界图上盖 (5)](../../20261211-conformal-locality/marginal/compact.md#按真实磁幂计的临界域)，$\|T P_h\psi\|\le C m_{1/h}\sqrt{m_*(h)}$。这是在低于 $1/h$ 的二幂带用普通范数，高于它的用一阶图，各以磁滑动幂求和。外磁腿范数至多 $C m_{1/h}$，同一固定配对有正下界，得 (3)。

取 $L$ 在 $b=1$ 的内段，$U$ 任取。两团管上 $G\le C h$，因为 $A,C$ 关于 $W_1$ 的 Lipschitz 常数至多二和一，匹配两点的 $G$ 为零。写
$$
       P(h)=\int b(\Lambda)^2\mathbf1_{G<h}\,d\tau .
$$
由 (3) 及固定倍换元有 $P(h)\ge c' m_{1/h}^{-4}$。用 $b(\Lambda)(h-G)_+ Z$ 配对 $V$。由 (1)，[距离波 (3)–(4)](distance.md#截去小距离) 的同一截断给
$$
        P(h)\le C_b\left(h^2+
        \left\|\frac{M}{\sqrt{h^{-2}+M^2}}M V\right\|^2\right).
$$
确实此处 $L_V(1/h)^2$ 与上式范数平方可比。取 $h=1/q$，$q^{-2}m_q^4\to0$，得 (2)。

## 回归角表示

采用[严格差 (1)–(7)](return.md) 的原格回归测度和 02 [正长度表示](../../20261211-ising-c4-02-entropy/infinite/cutoff.md)，允许 $m$ 总质量无穷。此时 $V$ 在真长度坐标为单个张量积
$$
       V(\lambda)=b(\lambda)\, g e,\qquad
          g(\nu)=\iint_{yz>0}|y-z|\,d\nu(y)d\nu(z),\qquad
                            Z(\lambda)=e/\lambda .
$$
其中 $e$ 是有限范数的角向量。由 (1) 及正长度紧带积分，$V$ 在完整直积分的质量一阶图内。若 C 失败，由回归严格差 (1)，非零缺陷的切线在 $m$ 中有正质量。对 (2) 用 $m_q^4\le C q^{4\beta-2}$，逐纤维取下极限再用 Fatou，得对同一枚固定 $b$，
$$
 \boxed{\quad
   \liminf_{q\to\infty} q^{4\beta-2}
      \big\langle M (b\otimes g e),
                    \tfrac{M^2}{q^2+M^2} M (b\otimes g e)\big\rangle>0 .
        \quad}                                                      \tag{4}
$$
这一步无需单条正下界常数关于切线连续，亦无须先给它选可测版本，直接对任一确定列用 Fatou 即可。因 $4\beta-2<1$，在反证测度上即使 $M$ 对 $b\otimes e$ 本身有额外正则，也仍须控制乘上 $g$ 后的波。未证 $b\otimes g e\in\operatorname{Dom}M^{2\beta}$。
