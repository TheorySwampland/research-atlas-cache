# 平面高斯窗的伸缩能量与平移能量

采用 t13v [逐槽导子 (1)–(4)](../../../20261211-ising-kac-fold/generator/velocity.md)与[单窗判据 (1)–(2)](../../../20261211-ising-kac-fold/generator/commutator.md)的候选输入。另用 10 端[首次退出](../../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)及[单面决定整场](../../fk/single.md)。以下给出一个不含随机修正项的弱化判据。尚未证明真实模型具有所需符号。

固定一枚实际切线，真面磁迹记为 $\xi$。物理单位任意。令 $\phi(x)=e^{-|x|^2/2}/(2\pi)$，推前 $f_s(x)=s^{-2}f(x/s)$。记
$$
 \begin{gathered}
       F(u)=E\xi(\phi_{e^u})^2,\qquad B f=-\operatorname{div}(x f),\\
       U_f=\xi(f),\qquad W_f=\xi(B f),\quad U=U_\phi,\quad W=W_\phi,
          \qquad \alpha=F'(0)/(2 F(0)),\\
       H=\tfrac14 F(0)(\log F)''(0),\qquad
       P_i U=\xi(-\partial_i\phi),\qquad D U=W+V(\phi).
 \end{gathered}
$$
$D$ 为修正后的反对称伸缩导子，$P_i$ 是平移导子。$\alpha$ 按伸缩时标准差的对数斜率取值，在维数 $\Delta$ 的固定点上等于 $-\Delta$。

## 一个等式

对每一条切线，即使它没有尺度律，
$$
   \boxed{\quad
       \|V(\phi)\|_2^2-\tfrac14 F''(0)
          =\|D U\|_2^2-\sum_{i=1}^2\|P_i U\|_2^2
          =\langle V(\phi),D U\rangle .
        \quad}                                                      \tag{1}
$$
所以完整 C 等价于在每条切线上，修正伸缩导子的这一枚向量的平方范数不超过两枚平移向量的平方范数之和。此处等价的充分性使用前引单窗判据的动力学推导。

确实，$B\phi=\Delta\phi$，其中 $\Delta$ 在此等式中是二维 Laplace 算子。故 $W=\sum_i P_i^2 U$。由 $V$ 的平移协变性及其对 Schwartz 窗连续，
$$
           P_i D U=D P_i U-P_i U .
$$
因 $D$ 反对称，得 $\langle W,D U\rangle=\sum_i\|P_i U\|_2^2$。另一方面 $F'(u)=-2E[\xi(\phi_{e^u})V(\phi_{e^u})]$，且 $V$ 与磁场的交叉二点为实对称核，故 $F''(0)=-4E[W V(\phi)]$。代回即得 (1)。也可仅按二点核验
$$
        \sum_i\|P_i U\|_2^2=-F'(0)/2,
              \qquad \|W\|_2^2= F''(0)/4-F'(0)/2.
                                                                    \tag{2}
$$
第二式用 $\widehat\phi(p)=e^{-|p|^2/2}$，对频谱上的 $e^{-e^{2u}|p|^2}$ 求两次导数。

## 去掉随机修正

令 $\mu$ 为任意正的有限点质量表，$f=\phi*\mu$，$A=\mu(\mathbb R^2)$。以下判据用的量只含普通磁迹的线性读数，
$$
        I(f)=
          E\!\left[\Big(E[W_f-\alpha U_f\mid U_f]\Big)^2\right],
                  \qquad
        J(f)=E[(W_f-\alpha U_f)\sin U_f] .
$$
有如下逐级弱化，
$$
 \begin{aligned}
   \|D U\|_2^2\le\sum_i\|P_i U\|_2^2
       &\quad\Longrightarrow\quad I(f)\le A^2 H
                                   \quad\text{对一切 }\mu,\\
       &\quad\Longrightarrow\quad |J(f)|^2\le A^2 H
                                   \quad\text{对一切 }\mu .
 \end{aligned}                                                       \tag{3}
$$
对所有实际切线只要求最后一行，就已足够得到完整 C。反向 C 成立时，(3) 中各项比较均取等。这里也可只用可数个正有理表。

证明首个蕴涵。由 $D$ 在磁指数上的反对称导子式，
$$
           E[W_f+V(f)\mid U_f]=0 .
$$
因为对每个实 $t\ne0$，左侧与 $e^{\mathrm i t U_f}$ 的配对为零，再用连续性与 Fourier 唯一性。于是
$$
   I(f)\le\|V(f)+\alpha\xi(f)\|_2^2
            \le A^2 \|V(\phi)+\alpha U\|_2^2
            = A^2(\|V(\phi)\|_2^2-\alpha^2 F(0)).
$$
第二步只用平移协变及三角不等式。由 (1) 即得 (3)。末行蕴涵只用 Cauchy。尤其 $\mu=\delta_0$ 时，$I(\phi)\le H$ 恰好写成
$$
        \boxed{\quad
           E[\operatorname{Var}(W\mid U)]
                            \ge\sum_i E[(P_i U)^2].
             \quad}                                                  \tag{4}
$$
这是 $E[UW]=\alpha F(0)$ 及 (2) 的直接推论。没有断言只用 (4) 便能恢复高阶联合律。

## 只需零曲率处的检验

为证 (3) 末行足够，只用以下两点。

1. 每条实际切线有 $H\ge0$。
2. 在 $H=0$ 的每条切线上，对每个有限正点表有 $J(\phi*\mu)=0$。

这些条件无需逐槽导子。固定一条切线的伸缩轨道，令 $d(u)=(\log F)'(u)/2$，是连续的切线读数，沿轨道非减。若 $d$ 在某条完整轨道上恒定，则该轨道每点都满足第二项。在这条轨道上取 $c(u)=\sqrt{F(0)/F(u)}$，对每张固定表有
$$
       \frac{d}{du}E\cos\big(c(u)\xi(f_{e^u})\big)=0 .
$$
这是第二项用在对应的伸缩切线上，并将表的全部权再乘相应单位系数。光滑窗的导数和二次矩足以交换。对任意有限组平移高斯窗，正系数锥的余弦期望相同。按翻号对称及固定窗指数矩的解析性，得全部联合律相同。平移高斯窗的线性张成在 Schwartz 空间稠密，因为任意 Fourier 紧支光滑窗可除以 $\widehat\phi$ 再以其逆变换对平移积分。故得到面律恒定至单位，单面决定整场，因而轨道是固定点。

对任一非固定轨道，$d$ 有两端极限，且必严格有序，否则整条轨道恒定。两端的每条极限轨道上 $d$ 恒定，故均为固定点。由 10 端[首次退出](../../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)的判据，同一连续量由负端到正端严格增加已足够。此处 $d$ 在固定点上是维数的负值，故严格增加对应负端维数较大。故取该判据的 $d_0=-\Delta$ 即可，与 t13v [单窗判据的严格性](../../../20261211-ising-kac-fold/generator/commutator.md#严格性)同向。于是得 C。

## 随窗单位任意缩小的一枚扰动

还可将 (3) 末行的整族检验缩成每条切线上任意趋零的一列。先在 $g(1)=1$ 下工作，取 $q_j$ 为 $\mathbb Q^2$ 的枚举，$q_1=0$。令 $p_j$ 为第 $j$ 个素数，$\lambda_j=\sqrt{p_j}$。固定 $c_j=2^{-j}e^{-j^2-|q_j|^2}$。对 $0<t<1$ 取
$$
            \mu_t=\delta_0+\sum_{j\ge1} c_j t^{\lambda_j}\delta_{q_j},
                  \qquad f_t^*=\phi*\mu_t .
$$
该窗在 Schwartz 空间中绝对收敛。若对每条切线，存在一列 $t\downarrow0$ 使得
$$
              |J(f_t^*)|^2\le \mu_t(\mathbb R^2)^2 H,                \tag{5}
$$
则 C 成立。确实先得 $H\ge0$。在 $H=0$ 时，展开 $J$ 在 $\phi$ 周围的多变量 Taylor 级数，得到按 $\sum m_j\lambda_j$ 展开的绝对收敛实幂级数。为核对绝对收敛，可用平移不变和 Wick 得
$$
       \|\xi(\phi(\cdot-q))\|_k+
          \|\xi(B(\phi(\cdot-q)))\|_k\le C(1+|q|)\sqrt k
                                         \qquad(k\ge2).
$$
各项按 $c_j$ 求和再用指数级数的阶乘即可。有限阶以下的幂次只有有限个，不同多重指标给不同幂。这用不同素数平方根的有理线性无关性，可在有限生成的多重二次域中分别翻转一枚平方根再相减得到。故沿趋零列为零已迫使每个系数为零。保留任意固定有限组坐标，按解析性恢复 $J$ 恒为零，再用 $q_1=0$ 消去基窗，连续平移扩到全部正点表。上节遂给 C。

这一弱化允许把 (5) 右端乘任意有限正常数，甚至让常数随切线和 $t$ 改变。只有 $H$ 的符号及其零处的等号性被使用。误差还可取小于任一固定正幂的量，例如要求 $|J(f_t^*)|^2\le \mu_t(\mathbb R^2)^2 H+e^{-1/t}$，最小非零幂同样给矛盾。
