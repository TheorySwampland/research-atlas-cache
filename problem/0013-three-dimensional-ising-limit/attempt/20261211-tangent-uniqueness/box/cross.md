# 两张格的观测长度分离时也有错配屏蔽

采用[错配稿](mismatch.md)的原格输入，另用[同号场的有效相互作用比较 (4)](../entropy/mass.md)。两张原格的物理格宽分别为 $1/S,1/R$，第一层 $P$ 产生报告，第二层 $Q$ 按自己的先验解释。记 $\sigma,\tau$ 为两层自旋，$E_i,F_j$ 为相应格胞。$P$ 报告是 $W+\sqrt{t_P}\,\sigma/g_S$，$W$ 为物理单位白噪声。$Q$ 以信号 $\sqrt{t_Q}\,\tau/g_R$ 读取，给第 $j$ 站的真实场为
$$
       h_j=\sqrt{\lambda_Q}Z_j+\sum_i H_{ij}\sigma_i,\qquad
       H_{ij}=\frac{\sqrt{t_Pt_Q}}{g_Sg_R}|E_i\cap F_j|,\qquad
       \lambda_Q=t_Q/\chi_R .                                      \tag{1}
$$
这里 $Z_j$ 是 $Q$ 格胞上的独立标准高斯读数，$\chi_R=R^3 q_R$。所读壳之外的 $Q$ 场可以任意。以下只在壳中间使用完整格胞。

取物理长度 $1/N$，令 $s=S/N$、$r=R/N$，取整时只用相邻尺度比较。记
$$
              a_P=t_P\chi_s/\chi_S,\qquad
              a_Q=t_Q\chi_r/\chi_R .
$$
若 $s,r\ge1$，且对固定 $0<c<C$ 有
$$
                a_Q\le C,\qquad c\le a_P a_Q\le C,                  \tag{2}
$$
则在一枚固定正厚度的立方开壳上，$Q$ 的两端极端对数交叉比满足
$$
                     \mathbb E_{P,W} L(h)\le C_p N^{-p}             \tag{3}
$$
对每个固定 $p$ 成立。几何、端面和振幅乘积的用法与[错配稿](mismatch.md)相同。与该稿不同，$a_P$ 在这里可趋于无穷。只要 $a_Q\asymp1,\ a_P\le C$，原稿已经给出同一结论。

例如 $t_P=t_Q=t$，先取格距趋零，再令 $t\to\infty$。先用 $a_Q\asymp1$ 的尺度，若此时 $a_P$ 太大，就向更小的物理长度移动直到 $a_Pa_Q\asymp1$。以二幂逐步取首个穿越值即可，所需相邻比较和 $a_Q$ 的统一上盖均来自滑动幂界。这样 $N\gtrsim\sqrt t$，不要求两层有相同的二点切线或相同幂指数。交换两层可将两个方向都处理。下面的强度尺度只涉及局部信号的**混合积**。

## 局部指数矩

任何边长 $O(1/N)$ 的固定倍数物理小盒，分别在所涉两格上取自由零场律。若 $0\le H'_{ij}\le H_{ij}$ 且只用盒内格胞，则对每个固定 $b<\infty$，
$$
               \mathbb E \exp\!\left(b\left|\sum_{ij}
                                    H'_{ij}\sigma_i\tau_j\right|\right)
                                    \le C_b .                       \tag{4}
$$
事实上，先按 GKS 把两层各自补成原无限格，再把交叉键增加到 $H$，完全格胞可用固定倍数扩盒。令物理坐标扩大 $N$ 倍。全强度的混合项成为
$$
               \sqrt{a_Pa_Q}\int_{D_0}
                         \frac{\sigma}{g_s}\frac{\tau}{g_r}\,dx
$$
的形式，$D_0$ 有界。对这个核作幂级数展开，在每阶矩张量上用 Cauchy，再对阶数用 Cauchy，受两份同宽双层配分的几何平均控制。[固定强度双层界](../core/selection.md)给出 (4)。绝对值用两种符号，负号由全层翻号。$Q$ 自身同格胞剂量 $C/\chi_r$ 的竖键也有相同估计。若任一层在稍大完整盒的外端给出任意固定自旋，局部边际相对原零场有统一上盖，故仍可用 (4)，但要求受测小盒与该已知边界相隔固定比例的 $1/N$。

下面记录一个换律细节。任取 $Q$ 局部小盒及稍大固定倍缓冲 $V$，在 $V$ 中使用 (1)，允许其中的 $H$ 替换为任意确定的 $0\le H'\le H$。$V$ 以外的场或边界任意。在中央段之外固定的资料与这些盒之间留正比例的宏观距离。$P$ 层允许在中央段外任意给定原自旋。设 $\mathcal A$ 是先抽这份 $P$ 和白噪声，再独立取固定 $m$ 份 $Q$ 后验样本的联合律。对只读 $P$ 小盒及 $Q$ 小盒样本、不显含高斯数值的非负函数 $G$，有
$$
        \mathbb E_{\mathcal A}G
             \le C_{m,b}\big(\mathbb E_{\rm free} G^b\big)^{1/b}
                           \quad(b>1).                              \tag{5}
$$
右侧保留原 $P$，但 $Q$ 小盒改用 $V$ 的独立自由零场副本。辅助的局部 FK 键可以按相同规则加入。$P$ 还可带任意额外相关样本，只须它们不改变原 $P$ 边际、与所用白噪声独立。

为证 (5)，在每份 $Q$ 样本用[任意背景比较 (3)](posterior.md)先将外部条件换成 $V$ 的自由边界，代价为常数，真实场仍保留。相对零场，单份似然分子和分母为
$$
       W(\tau)=\exp\left(\sqrt{\lambda_Q}\,Z\cdot\tau
                  -\tfrac12\lambda_Q|V|+\sum H'_{ij}\sigma_i\tau_j\right),
                 \qquad L=\mathbb E_{\tau,0}W(\tau).
$$
$\mathbb E L^{-b'}\le C_{b'}$ 对所有固定 $b'>0$ 成立。确实，去掉 $H'$ 的分母 $L_0$ 有这一性质，见[局部高斯估计](mismatch.md)。Jensen 给
$$
 L^{-b'}\le L_0^{-b'-1}
       \mathbb E_{\tau,0}\exp\left(\sqrt{\lambda_Q}\,Z\cdot\tau
                 -\tfrac12\lambda_Q|V|-b'\sum H'_{ij}\sigma_i\tau_j\right).
$$
用 Cauchy 分开前因子，把右端最后一项的平方展开为两副本，积分 $Z$ 只多出同站竖键 $\lambda_Q$。其余有限个混合项用 Hölder 和 (4)。这证分母界。再在原后验律上用 Hölder 将 $G$ 换成 $G^{b_1} L^m$，$1<b_1<b$，另一因子为分母负矩。此时 $m$ 份似然分母全消，积分 $Z$ 后只剩同站及混合竖键，用一次 Hölder 和 (4) 得到 (5)。所有计算都在保留 $P$ 边际后进行，没有要求在给定一份具体 $P$ 图样时仍有 (4)。

## 第一层的局部变动

在[错配稿单壳](mismatch.md)的几何中保留 $Q$ 的两个收缩端点 $A_*,B_*$，先固定中央段外全部 $P$ 自旋和外部噪声。可以将中央段扩或缩固定小比例，确保每个所用的缓冲都离已知资料有正宏观距离。选择两端的补偿场时，只保留已固定的贡献，中央所有未知数暂置零。未固定的场只支在离两端正距的中间域，故恢复后各极端项的概率仍有统一正下界，见[错配稿 (6)](mismatch.md)。以下记
$$
                  F(\sigma,Z)=\mathbb E_{Q,h} A_* .
$$
这是一个有界函数，随各 $\sigma_i$ 增加非减。

在中央段取 $O(N)$ 张相距固定倍 $1/N$ 的分隔面，逐面用 $O(N^2)$ 枚第二层 $J=B_r$ 小盒覆盖，稍大缓冲仍在中央段。对每个 $J$，在同一物理中心取第一层 $U=B_{K s}$，固定 $K$ 充分大，使 $U$ 包含与 $10J$ 相交的全部第一层格胞。$I$ 为 $U$ 的中心半宽 $s$ 小盒。令
$$
 D_J=\mathbb E\,\operatorname{Cov}_{P}\!\left(
            F,\ \frac{1}{v_s}\sum_{i\in I}\sigma_i
                       \,\middle|\, \sigma_{U^c},Z\right)\ge0 .       \tag{6}
$$
所有期望仍可条件于中央段外记录。将这些盒着固定种颜色，使每色的第一层 $U$ 互不邻接。给出该色盒外全部自旋及噪声后，各 $U$ 独立。中心磁化读数各自条件中心化后正交，条件二阶矩由 DSS 和原行和一致有界。对 $F$ 用 Bessel 并取平均，得
$$
                             \sum_J D_J^2\le C .                     \tag{7}
$$
这里先给一色全部盒外条件时的协方差，是只保留该色中当前 $U$ 随机时的协方差再平均，因为当前盒的条件均值不依赖同色其余盒。

这一层还需要局部的条件二点下界。对 $i\in I$ 及任一与 $3J$ 相交的第一层格胞 $l$，
$$
                  \operatorname{Cov}_{P}(\sigma_i,\sigma_l
                                   \mid \sigma_{U^c})\ge c q_s.       \tag{8}
$$
若两标重合用有限能。否则将任意给定的外邻层化为实场，该两站的极端对数交叉比由[同号场比较 (4)](../entropy/mass.md)下盖于外邻层全正时的值。两个单站四项概率均有统一正下界，故该比和协方差相互控制。全正下的未截断二点由 GKS 下盖于完整自由盒的二点，至少为 $c_1 q_s$，见[完整内盒下界](../harnack/local.md)。减去的磁化积至多 $C g_{K s/2}^2$。取 $K$ 充分大得 (8)。

## 第一层单簇翻号支付第二层的命中

取两份给定 $\sigma_{U^c}$ 后的独立第一层样本 $\sigma,\sigma'$，在 $U$ 中读分歧 FK 簇 $C$，令 $m_C=|C\cap I|$。共同的边界场不作用于分歧域，每一簇的符号独立公平。翻动单簇符号时，把第一份在 $C$ 上换成正、负所得图样分别记为 $\sigma^{C,+},\sigma^{C,-}$。由交换两样本和逐簇取符号平均，
$$
       D_J=\mathbb E\sum_C\frac{m_C}{v_s}
                  \left[F(\sigma^{C,+},Z)-F(\sigma^{C,-},Z)\right].
                                                                         \tag{9}
$$
为核对系数，条件协方差首先写成 $\mathbb E[F(\sigma,Z)\sum_{i\in I}(\sigma_i-\sigma'_i)/v_s]$，而括号中每簇给 $2m_C$ 乘其符号。对该符号取两值平均，正好给出 (9) 的系数。

对每个 $C$，将该簇在 $U$ 中的共同值沿 $u\in[-1,1]$ 插值，其余站仍为原 $\sigma$。记所得第一层数组为 $\sigma^{C,u}$。求导时出现
$$
                \sum_{i\in C,j}H_{ij}\operatorname{Cov}_{Q,h^{C,u}}(A_*,\tau_j).
$$
各项非负，保留 $j\in 3J$ 即可。定义参考场 $h^0$ 为从 (1) 删去全部 $i\in U$ 的信号，但保留高斯噪声和其余场，写 $\mathbb E^0$ 表此参考场下两份第二层样本 $\tau,\tau'$ 的条件期望。在给出 $\sigma_{U^c},Z$ 后它们与 $U$ 内两份第一层样本独立。记 $K_*$ 为 $A_*$ 所在第二层分歧 FK 簇，若该点在同号域则取空。对第一层任意数组 $\omega$，写
$$
                 B(\omega,\tau)=\sum_{i\in U,j}H_{ij}\omega_i\tau_j .
$$
第二层的正表示是
$$
 \operatorname{Cov}_{Q,h^{C,u}}(A_*,\tau_j)=
     2\mathbb E^0\!\left[
       {\bf1}_{j\in K_*}
       \frac{\exp(B(\sigma^{C,u},\tau+\tau'))}
            {(\mathbb E^0 e^{B(\sigma^{C,u},\tau)})^2}\right].          \tag{10}
$$
确实，给定分区，第二层分歧符号为零场，$A_*,j$ 同簇率的两倍就是协方差。两份同时由参考场移到真实插值场，似然只读同号域，故 (10) 成立。

为使所有 $C,u$ 的下盖在同一个正期望中成立，令
$$
 \begin{aligned}
 T(\tau)&=|B(\sigma,\tau)|+
               2\max_C\left|\sum_{i\in C,j} H_{ij}\tau_j\right|,\\
 V&=\exp(T(\tau)+T(\tau'))(\mathbb E^0 e^{T(\tau)})^2,\\
 W&=\sum_C\frac{m_C}{v_s}
                 \sum_{i\in C,\ j\in 3J}H_{ij}{\bf1}_{j\in K_*}.
 \end{aligned}
$$
无分歧簇时相应最大值取零。则 (9)–(10) 给
$$
                     D_J\ge c\,\mathbb E[W/V] .                     \tag{11}
$$
外期望包括第一层两份、噪声和第二层参考样本。下面三点保证 (11) 没有微观格点数的损失。

* 对每个固定 $b$，$\mathbb E V^b\le C_b$。用 Jensen 和 Hölder 后只需 $\mathbb E e^{bT(\tau)}\le C_b$。在 (5) 中取覆盖全部 $U$ 所影响第二层站的局部盒及固定倍缓冲，参考场正好是允许的确定掩码。转到第二层自由样本后，给定第一层分区、实键、同号自旋及 $\tau$，对分歧簇的独立公平号平均。若 $x_C=\sum_{i\in C,j}H_{ij}\tau_j$，则
  $$
                  e^{b\max_C|x_C|}\le 2\prod_C\cosh(bx_C).
  $$
  右端是 $2\exp[b B((\sigma-\sigma')/2,\tau)]$ 的符号平均。两份第一层样本各自有真实边际，分别应用 Cauchy 和 (4) 即够，不计候选簇个数。
* 对每个固定 $b$，$\mathbb E W^b\le C_b$。用 Cauchy，
  $$
           W^2\le\left(\sum_C m_C^2/v_s^2\right)
                  \sum_C\left(\sum_{i\in C,\ j\in3J}
                                 H_{ij}{\bf1}_{j\in K_*}\right)^2 .
  $$
  第一项是 $\sum_{i\in I}(\sigma_i-\sigma_i')/(2v_s)$ 的条件二阶矩，用 Jensen 和原零场矩上盖。第二项不超过把 $K_*$ 换成第二层所有分歧簇再对簇求和的结果。保留全图的 $K_*$，先在真实参考律下对两层分歧簇的独立公平符号取平均。给定两层分区和实键后，第一层盒内与第二层的分歧符号仍相互独立，因为参考场已删掉第一层 $U$ 内的全部信号。因此两重簇平方和恰是
  $$
              \left[\sum_{i\in U,\ j\in3J}H_{ij}
                      \frac{\sigma_i-\sigma_i'}2
                      \frac{\tau_j-\tau'_j}2\right]^2
  $$
  的条件平均。以 Jensen 升高矩后，所得读数只用第二层 $3J$ 内的两份自旋，可用 (5)，再对四个双层项分别用 (4)。该论证无须在换律前把全图连接称为局部事件。
* 设 $p_J^0=\Pr^0(K_*\cap J\ne\varnothing)$。由 (8)，给出第二层参考记录、第一层外部和噪声后，对每个与 $3J$ 相交的 $i$，
  $$
                  \mathbb E\sum_C\frac{m_C}{v_s}{\bf1}_{i\in C}
                  =\frac1{2v_s}\sum_{l\in I}
                     \operatorname{Cov}_P(\sigma_l,\sigma_i\mid\sigma_{U^c})
                   \ge c g_s .
  $$
  对 $j\in3J$，$\sum_{i\in U}H_{ij}=\sqrt{t_Pt_Q}/(R^3g_Sg_R)$，故 $g_s v_r\sum_i H_{ij}\asymp\sqrt{a_P a_Q}\asymp1$。这给 $\mathbb E W\ge c\,\mathbb E|K_*\cap 3J|/v_r$。参考场在 $10J$ 中只含白噪声，故[局部薄簇费用 (4)](mismatch.md)给
  $$
             \mathbb E W\ge c\epsilon\big(\mathbb E p_J^0
                                        - C e^{-c\epsilon^{-a}}\big).    \tag{12}
  $$
  该局部费用只用 $\lambda_Q\chi_r\le C$ 的上界。

对任意 $\theta>0$，由 Hölder 和两个矩上界，
$$
                   \mathbb E W\le C_\theta D_J^{1/(1+\theta)}.
$$
另一方面，恢复整份信号后，第二层分歧簇的命中率 $p_J$ 与 $p_J^0$ 满足 $\mathbb E p_J\le C_\theta(\mathbb E p_J^0)^{1-\theta}$，$0<\theta<1$。确实，(10) 中把插值数组换成原 $\sigma$，似然的正幂有统一矩，因为 $(\mathbb E^0 e^B)^{-1}\le\mathbb E^0e^{-B}$，再用 $T$ 的指数矩。于是
$$
           \mathbb E p_J\le C_\theta\left[
               \epsilon^{-1}D_J^{(1-\theta)/(1+\theta)}
                                      +e^{-c_\theta\epsilon^{-a}}\right]. \tag{13}
$$

## 汇总穿越费用

对每张分隔面，用[单调耦合 (7)](posterior.md)。给定第二层两端中 $A_*=\pm$ 取样与 (10) 中未固定端点的样本，只差给定 $A_*$ 处两份符号相反。这一事件有统一正概率。因此单面的 $Q$ 两端对数交叉比至多为 $C(g_R/g_r)\sum_{J\ \mathrm{在该面}}p_J$。平均 $cN$ 道面，令 $\zeta=(1-\theta)/(1+\theta)$。由 (7)、(13)，
$$
     \mathbb E L_1\le C_\theta\frac{g_R}{g_r}
             \big\{\epsilon^{-1} N^{2-3\zeta/2}
                            +N^2e^{-c_\theta\epsilon^{-a}}\big\}.
$$
先取 $\theta$ 足够小使 $3(1-\zeta)/2<\delta/4$，再取 $\epsilon=N^{-\delta/4}$，由 $g_R/g_r\lesssim N^{-1/2-\delta}$ 得 $\mathbb E L_1\le C N^{-\delta/2}$。这个平均对中央段以外固定的 $P$ 图样和外噪声一致。

重复固定 $k$ 道正距的上述试验。给出全部中央段以外的第一层自旋及外噪声，中央段各自的第一层条件律独立，白噪声也独立。取报告坐标和第一层格胞的交叠时只需在中央段之间保留一层额外的固定资料，所需局部盒都在中央段的严格内部。各段的未定信号不会进入别段。用[逐层振幅乘积 (10)](mismatch.md)，得 $C_k N^{-k\delta/2}$ 的上盖。$k$ 任取，证明 (3)。

## 不加白噪声也成立

(2) 的证明对 $Z$ 项只用了 $\lambda_Q\chi_r\le C$。若把混合键 $H_{ij}$ 单独写成 $\lambda|E_i\cap F_j|/(g_Sg_R)$，则条件为
$$
       c\le \lambda g_sg_r/(N^3 g_Sg_R)\le C .
$$
可以让白噪声独立地取任意较小强度，甚至完全去掉。此时 (4)–(5) 只剩两张原格间的混合指数矩，(12) 的局部代价直接用零场薄簇上盖。特别地，第一层保持原边际，用它单向倾斜第二层的条件传递也有 (3)。见[单向配分稿](directed.md)。
