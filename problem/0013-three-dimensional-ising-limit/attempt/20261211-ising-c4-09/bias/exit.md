# 条件协方差的累计损失与布朗退出时间

本端 ising-c4-09，Lacia。有限表推导以[三阶不等式 (6)](../third.md)为输入，噪声约定同 t13s [揭示 (7)](../../20261211-tangent-uniqueness/fk/reveal.md)。下文的累计量在未加权的真实观测概率下计算。

## 陈述

取任意有限铁磁 Ising 图，初始实外场 $h$ 可有任意符号。$F,B$ 是两枚非负系数线性磁窗，不要求分离。设

$$
 G=\operatorname{Cov}_0(F,B)>0,\qquad
 C_t=\operatorname{Cov}(F,B\mid\mathcal F_t),\qquad
 L_t=G-C_t .
$$

取 $X_j=\alpha_j\sigma_{i(j)}$，$\alpha_j>0$，允许重复。在独立于自旋的独立标准布朗噪声中读

$$
 dZ_j=\sqrt{q_j}\,X_j\,dt+dW_j .
$$

$\mathcal F_t$ 为观测过滤，非负速率 $q_j$ 可取有界、由观测历史可预测的过程，以下要求后验 $C_\infty=0$ 几乎必然。例如每个 $F$ 支撑站以恒定正速率读到无穷就足够。写 $C_t(U,V)=\operatorname{Cov}(U,V\mid\mathcal F_t)$，定义

$$
 A_t=\int_0^t \sum_j q_j C_s(F,X_j)C_s(B,X_j)\,ds.
$$

令 $\tau_l$ 为一维标准布朗运动从 $\sqrt l$ 出发，首次到达 $\pm\sqrt G$ 的时间，$0\le l\le G$。有

$$
 \boxed{\quad E A_\infty=C_0,\qquad
           A_\infty\ \le_{\rm cx}\ \tau_{L_0}.\quad}                 \tag{1}
$$

凸序指每个实阈值 $s$ 有 $E(A_\infty-s)_+\le E(\tau_{L_0}-s)_+$ 且均值相等，等价于对所有可积凸函数的期望比较。给定任一有限停时 $u$ 时的历史，$A_\infty-A_u$ 也满足 (1)，把右侧初值换成 $C_u,L_u$。在 $F=B$ 为单站自旋时 (1) 为同律。

若只作部分观测，不要求 $C_\infty=0$，可把 (1) 左侧两处的 $A_\infty$ 换成 $A_u+C_u$，$u$ 为任意停止时刻，允许无穷。此项是补作完整揭示后的条件均值。

## 波动与漂移

给定观测，初始概率乘以

$$
 \exp\left(\sum_j X_j\int_0^t\sqrt{q_j}\,dZ_j
              -\tfrac12\sum_j X_j^2\int_0^t q_j\,ds\right).
$$

平方项与配置无关。即使速率可预测，也可先在任一有限时间区间相对纯布朗参考律作有界漂移换测度，故后验只增加实外场。由 FKG 及零场协方差上盖得 $0\le C_t\le G$。固定函数 $U$ 的条件均值微分为 $\sum_j\sqrt{q_j}C_t(U,X_j)dI_j$，$dI_j=dZ_j-\sqrt{q_j}E_t X_j\,dt$ 为独立创新布朗增量。因此

$$
 \begin{aligned}
       dL_t&=dA_t+dN_t,\qquad
       dN_t=-\sum_j\sqrt{q_j}\,\kappa_t(F,B,X_j)\,dI_j,\\
       d[N]_t&\le4 L_t\,dA_t .                                    \tag{2}
 \end{aligned}
$$

末行直接使用三阶界，重点是同一个 $C_t(F,X_j)C_t(B,X_j)$。$E A_t=C_0-E C_t\le C_0$。故 $A_\infty$ 可积，$N$ 是二次有界鞅，$A_\infty=C_0-N_\infty$ 给出均值式及 $E[A_\infty\mid\mathcal F_u]=A_u+C_u$。若只需停时版本，在停止后增加各站恒定正速率读到无穷即可，对无穷停时用有限截断和一致可积性。

## 凸序证明

固定阈值 $s\ge0$。令 $R=\sqrt G$、$P(v,x)$ 为从 $x\in(-R,R)$ 开始的布朗运动在时刻 $v$ 尚未出区间的概率。它为偶函数，在 $[0,R)$ 上非增。后者可耦合从 $0\le x<y<R$ 出发的两条路径，相遇前以相反的布朗增量驱动，相遇后共同演化。相遇前两坐标和为 $x+y>0$，左路径不能先出界。因此从 $x$ 出发的退出时间随机支配从 $y$ 出发的时间。

对 $a\ge0$、$l\in[0,G]$ 置

$$
 U(a,l)=E(a+\tau_l-s)_+
     =
 \begin{cases}
  \displaystyle \int_{s-a}^\infty P(v,\sqrt l)\,dv,&a<s,\\
  a-s+G-l,&a\ge s .
 \end{cases}
$$

均值 $E\tau_l=G-l$ 由布朗运动平方减时间的停时公式给出。存活概率在内部解 $P_v=P_{xx}/2$，初值一、边值零。例如展开常数函数的 Dirichlet 余弦级数，

$$
 P(v,x)=\frac4\pi\sum_{n\ge0}\frac{(-1)^n}{2n+1}
      \cos\frac{(2n+1)\pi x}{2R}
                 \exp\left(-\frac{(2n+1)^2\pi^2 v}{8R^2}\right).
$$

在 $a<s$ 时积分后可在内点逐项微分。$l=0$ 用偶展开。故 $U_a+U_l+2l U_{ll}=0$。且 $U_{ll}\ge0$，事实上令 $x=\sqrt l>0$，先对 $x$ 积分 $\partial_{xx}U(a,x^2)=-2U_a(a,x^2)$，得到

$$
 -U_l(a,x^2)=\frac1x\int_0^x U_a(a,y^2)\,dy
                           \ge U_a(a,x^2).
$$

这里 $U_a=P(s-a,\sqrt l)$ 非增，$a\ge s$ 时 $U_a=1$，直接得同样结论。对 $a=s$ 可在 $a\ge s-\epsilon$ 前停下，再用连续性衔接到仿射式。

将 $U$ 用在 $(A_t,L_t)$。由 (2)，有限变差项为

$$
   -\tfrac12 U_{ll}(A_t,L_t)\left(4L_t\,dA_t-d[N]_t\right)\le0 .
$$

在 $l<G$ 的任一紧区间可用 Itô 公式，$l=0$ 用光滑延拓。先停在 $L\ge G-\epsilon$ 或 $A\ge s-\epsilon$，送 $\epsilon\downarrow0$。$L=G$ 对应非负超鞅 $C$ 达零，之后 $A$ 不增。$A=s$ 后 $U=A-s+C$ 是鞅。若此前从未到达，取无穷时极限。以上停时可先截在有界时间，$U\le A_\infty+G$ 可积。于是

$$
        E(A_\infty-s)_+\le U(0,L_0)=E(\tau_{L_0}-s)_+ .
$$

阈值为负用均值相等。相同证明给条件版本。单站重合时 $L_t=m_t^2$，$d[N]=4L\,dA$，上式无损失，证毕。

## 定量形式

写 $V=\operatorname{Var}(A_\infty)$。由 (2) 和 $L^2$ 的 Itô 公式，

$$
 \begin{aligned}
  2(G^2-L_0^2)-3V
    &=E\int_0^\infty (4L_t\,dA_t-d[N]_t)\ge0 ,\\
  E e^{\lambda A_\infty}
    &\le\frac{\cos\sqrt{2\lambda L_0}}{\cos\sqrt{2\lambda G}}
                      \qquad(-\infty<\lambda<\pi^2/(8G)).
 \end{aligned}                                                       \tag{3}
$$

第二行在负数使用双曲余弦。它由 (1) 及退出时间的矩母函数给出，后者可把 $e^{\lambda t}\cos(\sqrt{2\lambda}\,B_t)$ 停在出口计算，正 $\lambda$ 下的尾项由上面的存活级数控制。零背景下对 $Z=A_\infty/G$ 有

$$
       E Z=1,\quad \operatorname{Var}Z\le2/3,\quad
       \Pr(Z\le u)\le2 e^{-1/(2u)}\qquad(u>0).                       \tag{4}
$$

末式取 $\lambda=-1/(2Gu^2)$。因此 $Z$ 与 $1/Z$ 都具有与图及速率无关的各固定正阶矩。

## 两张格的累计量

两个试验可用任意不同的零场铁磁图和任意耦合。每边用自己的 $G$ 定标，得 $Z_1,Z_2$。由均值及三角不等式，对任意 $a>0$ 有

$$
 \begin{aligned}
 E\min(Z_1,Z_2)
   &\ge 1-\tfrac12\sum_{i=1}^2 E|Z_i-a|\\
   &\ge 2-a-2E(\tau_0^{[1]}-a)_+
    \ge 2-a-\frac{64}{\pi^3}e^{-\pi^2a/8}.
 \end{aligned}                                                       \tag{5}
$$

$\tau_0^{[1]}$ 是从零到 $\pm1$ 的退出时间，末步积分其交错存活级数并只保留首项。取 $a=3/4$，右端大于 $0.43$。若要求两个 $Z$ 可在不同时间分别停下，只需各换成 $(A_u+C_u)/G$。

同一结论适用于原格真实自由态的任意有限支撑试验。只需其有限表上的三阶界和后验公式，二者由自由耗尽成立。还可对每一格固定一枚非负、质量一的磁窗，另一腿取远站，按该腿的二点响应定标再送远。极限的精确读数见[磁荷](charge.md)。

(5) 的积分先按各自的时间和位置相加，再取小者。它没有下盖先在每个位置和时间取小者的积分，也没有给出 [t13v 正鞅 (1)–(2)](../../20261211-ising-kac-fold/martingale.md)在末次报告上的正位移。用它推出 C 还需识别能作用于整张差报告的共同量。
