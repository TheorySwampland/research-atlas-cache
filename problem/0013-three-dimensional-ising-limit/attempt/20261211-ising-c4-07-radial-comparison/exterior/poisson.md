# 在磁点放置一份 Poisson 源

Lacia，ising-07。采用[磁点热预测 (1)、(3)](point.md)、[冻结边缘 (5)](supremum.md)、[逐记录夹逼 (3)–(4)](sandwich.md)及各自候选输入。取任意实际切线 $X$，$g=g_X$，$A=D^*D$，$Q_x=D^*|y-x|^2D$。使用去常数空间，二次速度按最大型域。

## 结论

对 $r>0,\sigma\ge0$，定义
$$
                     U_{r,\sigma}^x=(Q_x+r^2 A+\sigma)^{-1}\xi(x).
$$
点按正概率窗缩小的上确界范数极限理解。它有界、奇、递增。取 $\Pi_b^x$ 给出以 $x$ 为中心的半宽 $b$ 真面方片，记 $\operatorname{osc}_b^x Y$ 为给出该方片后的条件本质上确界与下确界之差。则有
$$
 \boxed{\begin{aligned}
       \|U_{r,\sigma}^x\|_\infty&\le C g(r)/r,\\
       E\operatorname{osc}_b^x U_{r,\sigma}^x
                      &\le C g(b)/b\qquad(b\ge r).
 \end{aligned}}                                                     \tag{1}
$$
特别 $r\downarrow0$ 时，任意固定内片外的**一次振幅**不发散。常数与 $\sigma$ 无关。乘 $r$ 后，$U$ 可改写为 $(B_{r,x}+\sigma/r)^{-1}\xi(x)$，其局部误差的尺度和[首态](sandwich.md)相同。

## 源在冻结片内

首行用长度 $r$ 换元。$Q_x+r^2 A$ 对应 $rB$，$B=L_{1+|y|^2}$ 是新单位中的二次时钟。按[磁点稿 (1)](point.md)积分 $e^{-(\sigma/r)t}e^{-tB}$ 即得，$\sigma=0$ 时去常数有共同隙。以下证明次行，先固定 $x=0$、$0<r\le1$，目标方片半宽四。

在每单位 $n$ 站的原格，取[线性误差稿](first.md)的速度算子 $A_{n,r}$，令 $Z_0$ 为支在半宽 $r/4$ 方片的光滑非负概率面窗的格上磁平均，按 $1/(n^2 g_n)$ 乘以窗值为权。写
$$
                 u=(A_{n,r}+\sigma)^{-1}Z_0 .
$$
它有界、递增，由去常数的热积分及单调性。上确界一致于足够大 $n$ 及所取概率窗的极限上盖为 $C g_X(r)/r$，可先固定窗再送 $n\to\infty$。具体以 $nr$ 为格宽将 $A_{n,r}/r$ 归至单位二次时钟，对 $0<t\le1$ 用[磁点稿 (3)](point.md)求和，滑动幂使 $t^{-\beta}$ 可积，时间小于 $1/(nr)$ 时也由平凡上盖支付。大时间先按该稿在固定时间的上盖转到二次空间，再用[原格谱隙 (1)](../review-heat/gap.md)及[整面上确界 (3)](supremum.md)。正时间型收敛及同一谱隙给固定面窗的预解像二次强收敛，包含 $\sigma=0$。

现在对任一 $n\le b\le2n$，取距原点至少 $4n$ 的有限外表上的递增 $Z$，$F=E[Z\mid\xi]$，$H_{b,t}=(K_t^b-\Pi_b)F$，如[冻结边缘稿 (5)](supremum.md)。用 $q_b(t)=E[u H_{b,t}]$。在[反向积分 (3)](first.md)中改取 $\kappa=-\sigma$、$e=Z_0$。有
$$
         E[Z_0 H_{b,t}]=0,\qquad
      \frac{d}{dt}\big(e^{-\sigma t}q_b(t)\big)
         = e^{-\sigma t}\sum_{i\in Q_b}
                    w_i E[\gamma_i\nabla_i u\,\nabla_i H_{b,t}].
                                                                    \tag{2}
$$
首式因为 $Z_0$ 完全在冻结片内，$H_{b,t}$ 给出该片后的均值为零。这一步使常数不依赖源的二次大小。积分时 $\sigma\ge0$ 可直接去掉时间指数。按[线性误差稿 (5)](first.md)的 $d$ 格正测试 $m_J$，用
$$
     0\le E[(A_{n,r}u)\textstyle\sum_J m_J]
                = E[(Z_0-\sigma u)\textstyle\sum_J m_J]
                \le E[Z_0\textstyle\sum_J m_J].
$$
最后一步是 FKG。按该稿 (6) 于是右边至多 $C(d/n)^{\alpha-2} E[Z_0\Xi_n]$，$\Xi_n$ 是固定的大面磁窗。$E[Z_0\Xi_n]\le C$ 在固定概率窗后取格上极限时一致于窗形和半径，因面二点在原点可积。平均 $b$ 后还是 $\sum_{d\le 2n+1}(d/n)^{\alpha+\theta-1}$，其中 $1-\alpha<\theta<\alpha$。故
$$
              0\le E[(u-\Pi_{2n}u)Z]
                         \le C E[Z_0\Xi_n]\,\|Z\|_1 .
$$
如[整外表 (8)](supremum.md)取全正及全负表，再按[夹逼 (3)](sandwich.md)去掉缓冲，得 $E\operatorname{osc}_{4n}^0 u\le C E[Z_0\Xi_n]$。

先对固定概率窗传格极限，再取该窗向零点收缩。两次均可把有共同上确界的局部上下界取弱极限，保留夹距平均上盖和方片可测性，正如[夹逼稿](sandwich.md#到真面)。因此得 $b=4$ 的 (1) 次行。一般 $b$ 换到长度 $b/4$，预解像多乘 $g_X(b/4)/(b/4)$，质量参数改为 $4\sigma/b$。若 $r$ 与 $b$ 可比则直接用首行，证 (1)。

## 对分离测试的严格恒等式

对 $Z\in\operatorname{Dom}(Q_x+r^2 A)$ 有
$$
      E[U_{r,\sigma}^x\,(Q_x+r^2 A+\sigma)Z]
                      =\lim_{t\downarrow0} E[u_t^x Z] .             \tag{3}
$$
由点预解定义，右端可改用概率面窗缩点，因 $Z\in\operatorname{Dom}A$，见[磁点稿的缩点](point.md#缩点和短时间)。特别若 $Z$ 只读 $Q_b(x)$ 外真面资料，$Z$ 在上述图域内，$\sigma=0$，则左边可将 $U_{r,0}^x$ 换为 $U_{r,0}^x-\Pi_b^x U_{r,0}^x$。确实对每枚内片中有界且支在严格内部的有限能量测试，两梯度支撑分离，故 $(Q_x+r^2 A)Z$ 给出内片的条件均值为零，用[小片有限能量稠密性](../../20261211-tangent-uniqueness/harnack/rotation/local.md)即可。这里 (3) 是散度恒等式，不把未知的低半径一阶外部响应先识别成磁时间导数。
