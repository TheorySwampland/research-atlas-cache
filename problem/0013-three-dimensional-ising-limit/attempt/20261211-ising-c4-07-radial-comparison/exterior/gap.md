# 给定整份外底面后的方片热浴谱隙

Lacia，ising-07。采用[双缓冲平均 (1)–(8)](buffer.md)、t16w [分块方差 (1)–(7)](../../20261211-conformal-locality/escape/block/prefix.md)、[给定高度层 (3)–(4)](../../20261211-conformal-locality/escape/block/transfer.md)、[局部时间 (1)](../../20261211-conformal-locality/escape/clock/time.md)及[局部生成 (1)](../../20261211-conformal-locality/escape/clock/local.md)、本端[变速 Mosco (1)](../review-heat/speed.md)、t16v [片迹强投影 (2)–(3)](../../20261211-tangent-uniqueness/fk/subplane.md)及各自上游。以下为有条件的数学推导，未全链核验，未作 Lean 形式化。固定本题原格三维最近邻临界、单位耦合、零外场、无限自由态。无需切线预先有尺度律。

## 结论

取原格底面任意边长 $R$ 的方片 $\Lambda$。给定整份 $\Lambda$ 外底面任意图样，$\nu$ 表[底面估计](background.md)所取的条件 Gibbs 核。则对任一只读 $\Lambda$ 的 $F$，
$$
   \boxed{\quad
       \operatorname{Var}_\nu F
            \le C R \sum_{i\in\Lambda}
                 E_\nu\operatorname{Var}_\nu(F\mid \xi_{\Lambda\setminus i}).
         \quad}                                                     \tag{1}
$$
也就是说，速率一单站热浴的非零谱底至少为 $c/R$。常数与 $R$ 和外图样无关。本页最后给出真面后果。本题外的任意内部场、内部删站或非平面方片没有包含于 (1)。

## 选择最大比值

令 $\mathcal Q(R)$ 为 $1\le r\le R$ 的所有边长 $r$ 方片、所有外底面图样、所有非常数 $F$ 上
$$
       \frac{\operatorname{Var}_\nu F}
            {r\sum_{i\in\Lambda_r} E_\nu
                       \operatorname{Var}_\nu(F\mid\xi_{\Lambda_r\setminus i})}
$$
的上确界。固定 $R$ 时有限，由单站有限能在有限表上逐站比较。若 (1) 失败，可取边长 $R\to\infty$ 的方片及外图样，使该条件律上的最大比值至少为 $\mathcal Q(R)/2$ 且 $\mathcal Q(R)\to\infty$。确实先在递增截断的上确界中取半数，再把截断改到选中边长。平移方片到原点，允许半格误差。

可取实递增函数 $F_0$ 达到该条件律上的最大比值，$E_\nu F_0=0$，$E_\nu F_0^2=1$。给定外面时单站热浴保递增，由条件 FKG 的有序单站概率及共同均匀随机数耦合。有限表中递增函数线性张成全部函数，取一枚在第一非常数本征空间投影非零的递增函数，减均值，热演化乘首谱点的增长因子后送时间到无穷，所得非零递增投影即够用。于是
$$
        R \mathcal E^\nu_\Lambda(F_0)\le C/\mathcal Q(R)\to0 ,
                                                                    \tag{2}
$$
其中 $\mathcal E^\nu_\Lambda$ 用全差平方，[缓冲稿](buffer.md)的定义。并且对于任何边长至多 $C_1t$ 的 $\Lambda$ 内方片族 $W_j$，若重叠度至多 $C_2$，则
$$
               \sum_j V_{W_j}(F_0)\le C_{1,2} t/R .                 \tag{3}
$$
给定 $W_j$ 外的全部底面，以 $\mathcal Q(R)$ 控制该小方片的条件方差，再平均并求和，$\mathcal Q(R)$ 由 (2) 正好消去。单站条件方差版本可直接使用，无须换元。对 $F_0$ 作一 Lipschitz 截断后 (2)–(3) 都保留，后者可用同一外记录下两个独立样本的平方差表示。

## 高度层仍可预测

以 $m=\lfloor\epsilon R\rfloor$ 的整张上层记为 $\mathcal H$，$\epsilon>0$ 充分小固定。则
$$
                  E_\nu\operatorname{Var}(F_0\mid\mathcal H)
                                      \le C\epsilon .               \tag{4}
$$
此式只在所选序列上使用。核对给定背景。把 $\Lambda$ 按边长 $m$ 格网切成若干块，边格只用其交。给出 $\mathcal H$ 以及任意额外底面格块后，按[给定高度层 (3)](../../20261211-conformal-locality/escape/block/transfer.md)的原格论证，两格标距 $l\gg1$ 的条件最大相关至多 $C l^{-2p}$，$p>1$。$\Lambda$ 外底面也是共同钉扎，按删站后任意实场比较可保留这个常数。因此可用[分块方差 (3)](../../20261211-conformal-locality/escape/block/prefix.md)，给出逐份 $\mathcal H$ 下的方差上盖。对 $\mathcal H$ 平均，再在右边每个格邻域的条件方差去掉 $\mathcal H$，只会增大。固定倍邻域与 $\Lambda$ 的交可各自装进 $\Lambda$ 内边长 $C m$ 的方片，重叠度仍有固定上盖。应用 (3) 即得 (4)。

记 $Z=E_\nu[F_0\mid\mathcal H]$。由 $\mathcal H$ 与 $\Lambda$ 的正比例间隙及共同实场赔率，$\|Z\|_\infty\le M_\epsilon$，只需 $E_\nu|F_0|\le1$。令 $F$ 为 $F_0$ 在 $[-M_\epsilon,M_\epsilon]$ 的截断，具有 (2)–(3)，且 $\|F-F_0\|_{L^2(\nu)}\le\|F_0-Z\|_{L^2(\nu)}\le C\sqrt\epsilon$。从 $E_\nu F_0 Z=\|Z\|_2^2$ 得 $\operatorname{Cov}_\nu(F,Z)\ge 3/4$，先选足够小的 $\epsilon$，以下固定。

取同心内方片 $U$，从 $\Lambda$ 每边退入 $\delta R$。令 $N=\Lambda\setminus U$，对 $\delta>0$ 足够小有
$$
             E_\nu\operatorname{Cov}_\nu(F,Z\mid \xi_N)
                                            \ge 1/2 .                \tag{5}
$$
确实 $N$ 可分为 $O(1/\delta)$ 块，各块直径 $O(\delta R)$，离 $\mathcal H$ 至少 $\epsilon R/2$。依次给出各块。每次条件到先前记录后，该块与 $\mathcal H$ 的联合密度对条件边际乘积的对数绝对值至多 $C_\epsilon\delta^\alpha$，按[片迹窄带 (3)](../../20261211-tangent-uniqueness/fk/subplane.md)所用的格上实场赔率比较。故 $E_\nu[Z\mid\text{已有记录}]$ 的每次鞅增量上确界至多 $C_\epsilon M_\epsilon\delta^\alpha$，由平方相加，
$$
                     \operatorname{Var}_\nu E_\nu[Z\mid\xi_N]
                               \le C_\epsilon M_\epsilon^2
                                                \delta^{2\alpha-1}.
$$
$2\alpha>1$，用全协方差及 Cauchy 得 (5)。余下固定 $\delta$，它与 $R$ 无关。

## 回到实际切线

由 (3)，$F$ 满足[双缓冲稿 (1)](buffer.md)。用该稿 (2)–(3) 取得原面上的 $\widehat F$，$|\widehat F|\le M_\epsilon$，且
$$
 \boxed{\begin{aligned}
   &R\mathcal E^\pi_{\mathbb Z^2}(\widehat F)\le C,\qquad
                   R\mathcal E^\pi_U(\widehat F)\to0,\\
   & E_\pi\left[\widehat F
           \big(H_R-E_\pi[H_R\mid\xi_{U^c}]\big)\right]\ge c>0 .
 \end{aligned}}                                                     \tag{6}
$$
第二行用 (5) 和 $\|Z\|_\infty\le M_\epsilon$。此时 $\pi$ 与 $H_R$ 不随选取的外图样改变。

取一枚实际切线使 $R$ 为其实现格宽子列，磁归一沿[同速恢复 (1)–(6)](../shell/ordinary.md)的约定。固定相差正常数的磁单位只改变 (6) 的末行下盖，可取子列。$\widehat F$ 有弱子列极限 $F_*$，按[变速稿](../review-heat/speed.md)对有界连续面柱检验。以 $U_*$ 表缩放后的开方片。对任一非负光滑紧支 $f$ 在 $U_*$ 内、任一固定 $L>0$，取速度 $1+L f$。按[变速 Mosco (1)](../review-heat/speed.md)的弱下界及 (6) 首行，
$$
                       \int(1+L f)|D F_*|^2d\mu\le C .
$$
这里 $C$ 独立于 $L$，因为格上额外项是固定 $L$ 乘趋零量。故 $F_*$ 在 $U_*$ 内的真面梯度为零。由 t16w [外热零能的乘法 (3)](../../20261211-conformal-locality/escape/clock/zero.md)、[局部时间 (1)](../../20261211-conformal-locality/escape/clock/time.md)及[局部生成稿末段](../../20261211-conformal-locality/escape/clock/local.md#菱形)，$F_*$ 只读 $\xi_{U_*^c}$。具体是在 $U_*$ 的每个小圆盘上，$e^{itF_*}$ 的乘法与一小段实时间磁乘法对易，故与内部重抽对易；再按网格退缩和窄缝步骤同时去掉开方片。此处使用的是**去掉有界开片**的版本，只用半面结论不足。

另一方面，$E_\pi[H_R\mid\xi]$ 和 $E_\pi[H_R\mid\xi_{U^c}]$ 均强趋于同一磁体窗在相应真面资料上的条件均值，按[片迹强投影 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)及 Wick 高矩截断。因 $\widehat F$ 只读底面，(6) 末行的左边趋于 $F_*$ 与两条件均值之差的配对。这一配对为零，矛盾。证 (1)。

## 真面方片

令 $\Pi_{U^c}$ 为真面资料中给出开方片 $U$ 外的条件投影，$s$ 为其边长。对任一实际切线和 $F\in\operatorname{Dom}\sqrt A$，
$$
             \boxed{\quad
                    \|F-\Pi_{U^c}F\|^2
                           \le C s \int_{U}|D F|^2 d\mu .
                   \quad}                                          \tag{7}
$$
先取[变速稿的同速恢复列](../review-heat/speed.md#恢复和半群)，即有界连续面柱经固定正时间同速格热浴的有限和。在原律下平均 (1)，右端按该列的带权梯度平方收敛传到真面。方片指标先用连续上盖逼近，边界线对 $\mu$ 为零，由[标记质量的一阶均值 (2)](../../20261211-ising-c4-05/energy/measure.md)。左端的投影强收敛见[片迹强投影 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)，对强收敛列按压缩性推广。最后由型核逼近得 (7)。也可先只用光滑连续的位置上盖及[格点质量 (5)](../review-heat/mass.md)。注意 $s$ 和格上单站时间因子来自方片含约 $sR$ 个格边长。
