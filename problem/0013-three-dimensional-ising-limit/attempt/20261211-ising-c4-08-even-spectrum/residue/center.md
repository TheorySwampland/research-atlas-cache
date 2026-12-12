# 真长度的中心配对与有限不变片

本页以 02 端[仅平均迹的截锥](../../20261211-ising-c4-02-entropy/balance/cone.md)、[单纤维余项 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/fiber.md)及[二阶矩识别](../../20261211-ising-c4-02-entropy/review/orbit.md)为候选前提，另用本端[真长度的联络型 (1)、(7)](../ward/connection.md)。所有上游候选状态保留。下述归约的无限测度部分只用迹列，不积两份剪切列。

与 07 [长度表示中的中心 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/orbit/center.md) 同期独立得到的重合部分为迹列给出角方程、中心导数及 $Cd=0$ 时存在非固定不变概率。07 还给出对偶解的 Wronskian 与中心压缩。该稿的 $d$ 为此处的 $-2d$。本页另给逐切线的所有半径等式、等价概率的密度、有限不变片及其强对易性。

## 结论

设 $m$ 是非固定切线集 $S$ 上伸缩不变的 Radon 测度，$\int b\,dm=1$。允许 $m(S)=\infty$。对 $\lambda=\sqrt\kappa>0$，取联络稿的 $A,C$，改用迹列定义
$$
                 d=-u_\ell(1)/2,\qquad 4\|d\|^2=q_m>0 .
$$
若 $Cd=0$ 于 $\mathcal V_A^*$，则
$$
 \boxed{\qquad D_X(R)=D_X(1)/R\quad (R>0),\qquad
       d m_0(X)=D_X(1)\,dm(X)/q_m \qquad}                         \tag{1}
$$
对 $m$ 几乎处处的 $X$ 同时成立，且 $m_0$ 是与 $m$ 等价的伸缩不变概率。这里 $D_X(R)$ 是 02 单纤维稿的**余项平方范数**，与剪切质量谱的记号不同。下文 (5) 给出更弱的充分前提。

因此，若 $A,C$ 具有[联合谱稿](../helicity/joint.md)的自伴强对易性，且采用[联合谱排除](../helicity/exclude.md)所列的有限不变概率输入，则上述 $m$ 不存在。该结论适用于 02 的[回归测度](../../20261211-ising-c4-02-entropy/balance/return.md)，甚至不需要 $\int\sqrt b\,dm<\infty$。尚未在实际网证明 $Cd=0$ 或强对易性。

## 迹列和有限长度带

用直积分 $\mathcal K=\int_S^\oplus\mathcal K_X\,dm(X)$，$F\in L^\infty(m)$ 的中心乘法记为 $Q_F$。它同时与质量 $\mathsf M$、长度 $\Lambda$ 及各单纤维物理算子强对易。正长度上选取
$$
 \mathcal K_+=L^2(d\lambda;\mathcal N),\qquad
 U_a v(\lambda)=a^{-1/2}v(\lambda/a),\qquad
 (Q_F v)(e^x)=\Pi_x(F)v(e^x).
$$
这里 $x=\log\lambda$。实 $F$ 的乘子保持楔实结构。只对每个给定 $F$ 使用几乎处处定义的 $\Pi_x(F)$。不在固定长度点对中心断言正规性。由 02 [单纤维换元 (5)](../../20261211-ising-c4-02-entropy/balance/fiber.md)，
$$
         U_a Q_F U_a^{-1}=Q_{F\circ\sigma_{\log a}}.
$$

02 截锥稿给出 $J_\ell^*J_\ell=(\pi/6)I$。以 $J_\ell\mathcal H$ 代替[径向表示 (1)](../radial.md)的 $J_t\mathcal H$，三半阶支撑和伸缩交织均成立，故有 $\Re s>1/2$ 上的全纯传递 $u_\ell(s)$。此处允许输出有零长度部分，只把正长度部分用于传递。由[余项稿 (5)](../tail.md)，长度输入支在 $[0,R]$ 的 $J_\ell\mathcal C$ 波在 $\lambda>R$ 的尾是 $\lambda^{-1} u_\ell(1)$ 乘输入积分。因此
$$
 \begin{split}
      \int D_X(R)\,dm(X)&=4\|d\|^2/R,\\
      \int F(X)D_X(R)\,dm(X)
          &=4\int_R^\infty \lambda^{-2}h_F(\log\lambda)\,d\lambda,
          \qquad h_F(x)=\langle d,\Pi_x(F)d\rangle .                 \tag{2}
 \end{split}
$$
只需将同一枚光滑积分一输入的尾夹以中心乘子即可。左边使用的是逐纤维范数，第二式先取有限带再用正测度或绝对支配去带。因而 $\lambda\mapsto h_F(\log\lambda)$ 几乎处处常值，对所有 $F$ 成立，正好给 (1) 的第一式。具体先固定有理 $R>0$，以所有有界 $F$ 测试 $D_X(R)-D_X(1)/R$，再用 $D_X$ 的右连续性。

联络稿在这个直积分上的用法如下。局部质量型恒等式及长度窗图界由 02 的[内部型](../../20261211-ising-c4-02-entropy/review/internal.md)逐纤维积分，得到同一 $\mathsf M,\kappa$ 的双对易子。核条件可先在每枚切线使用[联络稿](../ward/connection.md#对数长度上的闭型)中的外部波包论证，再取直积分。具体把 $\operatorname{Dom}\mathsf M_X\cap\operatorname{Dom}\Lambda_X$ 取两图范数之和，它是可测闭子空间的图，用两图的交和可数基本截面即可构造。取有限中心支撑和两图范数截断后，若一个 $\mathsf M$ 图向量与这些截面全正交，便逐纤维与交域正交，故为零。随后的紧带闭型和 Fourier 分解只用酉伸缩。最后以 $J_\ell\mathcal H$ 代入联络稿的 (7)，该处的质量平方交织、截断及图估计只需 $J_\ell$ 有界，$j=2$。得到
$$
           d\in\mathcal V_A,\qquad
           (A-9/4)d=-3iCd\quad\text{于 }\mathcal V_A^*.              \tag{3}
$$
若 $A,C$ 自伴强对易，在有界联合谱窗测试 (3)，左、右的实谱乘子和纯虚谱乘子只可能同时为零。穷尽即得 $Cd=0$，无须整份 $J_t$。

## 中心配对的导数

令 $F$ 有界实，内积对第二槽线性。对任意实 $\zeta\in C_c^\infty(\mathbb R)$，记
$$
       w_{F,\zeta}=\int \zeta(x)\Pi_x(F)d\,dx,\qquad
       c_F(\zeta)=C(d,w_{F,\zeta}).
$$
则 $w_{F,\zeta}\in\mathcal V_A$，且有分布等式
$$
                      \boxed{\quad h_F'=-2i c_F .\quad}             \tag{4}
$$
没有假设 $\Pi_x(F)d$ 逐点在角型域，也没有将 $C$ 当成算子。

确实，写 $\mathcal T v(\lambda)=\lambda^{1/2}v(\log\lambda)$，$\mathfrak q$ 为联络稿的闭型。对实光滑紧支 $\psi$，$u(x)=\psi(x)\Pi_x(F)d$ 在 $\mathfrak q$ 图中，因为 $\mathcal T u=Q_F\mathcal T(\psi d)$。由 $\sqrt{A(v)}\le\sqrt{P(\xi)(v)}+|\xi|\|v\|$ 得
$$
          \int\frac{\|\widehat u(\xi)\|_{\mathcal V_A}^2}{1+\xi^2}\,d\xi<\infty .
$$
所以 $u$ 可作 $\mathcal V_A$ 值分布，乘测试函数积分合法，取 $\psi=1$ 于 $\operatorname{supp}\zeta$ 即得所述图域。这里左侧积分的平方根还受 $\|\psi\|_{H^1}\|F\|_\infty$ 乘固定常数控制。

对实紧支光滑 $\phi,\psi$，在 Fourier 型 $P(\xi)=\xi^2+2\xi C+A$ 中将导数全移到光滑第一槽，得到
$$
  \mathfrak q(\phi d,\Pi(F)\psi d)
       =-\int\phi''\psi h_F\,dx
          +2i c_F(\phi'\psi)+ A(d,w_{F,\phi\psi}).
$$
上面的加权图估计保证各项可单独配对。实结构使 $h_F$ 和末项为实，$c_F$ 纯虚。因 $Q_F$ 中心自伴且与质量对易，左侧在交换 $\phi,\psi$ 后相同。两式相减即
$$
       -\int h_F W'\,dx+2i c_F(W)=0,\qquad
                         W=\phi'\psi-\psi'\phi.
$$
任意紧支光滑实 $W$ 都可取到。令 $\psi$ 在其支撑附近为一，$\phi=\psi\int_{-\infty}^x W(t)dt$ 即可。由此证得 (4)。

因此 (1) 的第一式实际上等价于
$$
       \boxed{\quad
       C(d,w_{F,\zeta})=0
       \quad (F\in L^\infty(m)_{\mathbb R},\
                   \zeta\in C_c^\infty(\mathbb R)_{\mathbb R}) .\quad}      \tag{5}
$$
在 $Cd=0$ 时还有直接验证。此时 (3) 给 $Ad=9d/4$，对 $\phi d$ 的质量平方就是[二阶域 (4)](../ward/trace.md)的三半阶微分式。把 $Q_F$ 放在两个紧支长度波中间，用质量平方对称性所得正是 $h_F'=0$。这里不必判定零长度端的自伴边界条件。

## 有限不变片

由 (1) 第一式和 $D_{\sigma_{\log a}X}(1)=aD_X(a)$，对每个 $a>0$ 有 $D_{\sigma_{\log a}X}(1)=D_X(1)$ 几乎处处。由 02 单纤维稿 (2)，在 $S$ 上所有半径的尾不能同时为零，故 $D_X(1)>0$ 几乎处处。再由 (2) 的总积分得 (1) 的等价概率。更具体，每个
$$
                     E_n=\{X:D_X(1)>1/n\}
$$
在每次伸缩下模零不变，$m(E_n)\le n q_m$，且它们穷尽 $S$ 到零集。选一个非零片 $E_n$ 即可。

还要核对强对易性在该片上保持。中心正交投影 $Q=Q_{\mathbf1_{E_n}}$ 与 $\mathsf M,\Lambda,U_a$ 对易。故在正长度表示中它是与 $\lambda$ 无关的投影 $Q_0$，先用可数有理对数平移和矩阵元即可。它保持 $\mathfrak q$ 图且约化该型，因而约化几乎处处的 $P(\xi)$。取三个不同的实参数于共同满测集中，所有域同为 $\mathcal V_A$。插值得 $Q_0$ 保持该域并约化 $A,C$ 两型。若原来 $A,C$ 自伴强对易，$C^2\le A$，$\mathcal V_A$ 为 $C$ 的算子核，由 $A$ 谱带截断即可。于是 $Q_0$ 同时约化两个自伴算子，其限制仍强对易。

对 $m|_{E_n}/m(E_n)$ 使用[联合谱排除](../helicity/exclude.md)。这时两剪切列确有有限强度，真实质量和全输出取 02 [逐纤维等式](../../20261211-ising-c4-02-entropy/balance/vector.md)的直积分，零长度剪切部分由该稿 (1) 消失。该有限片的迹余项为
$$
          \frac1{m(E_n)}\int_{E_n}D_X(1)\,dm(X)>0,
$$
与联合谱排除的零值矛盾。整个过程对无限 $m$ 都没有用不可积的纯剪切范数。若只取得 (5)，则可归约到有限不变概率，有限片上一般联络的排除仍须另证。
