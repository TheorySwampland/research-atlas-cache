# 不预选切线的原格二阶检验

采用[同形试验](coin.md)、[二阶得分 (1)](coin-score.md)及两页所引候选前提。以下只用给定物理坐标窗的原格积分，试验中不插入时钟，不求某个站值关于格距的导数。

## 两个长度

令
$$
       U_L(x)=\sigma_{\lfloor Lx\rfloor}/
             \left\|\int \sigma_{\lfloor Ly\rfloor}\psi(y)\,dy\right\|_2
$$
为原格场，$L\to\infty$ 为正整数。$\psi$ 为固定正高斯体窗。用它的三个独立副本在[试验 (1)](coin.md)中代替 $U$ 的三份样本，前两份伸缩后各自以 $\psi$ 恢复单位。测试 $f,\varphi,w,\kappa,\epsilon$ 沿用该稿，所有位置按共同参数坐标平移。此时位置无须是整格平移，始终对格胞密度作真实积分。

另取独立的大整数 $R$，在 $U_L$ 的物理单位中按 $w(u)$ 采样 $Ru$。为避免预知滑动幂，可以固定
$$
                   m_R=\left\lfloor R^3 e^{-\sqrt{\log R}}\right\rfloor.
$$
仍有 $m_R b(R)^4\to\infty$，且 $m_R/R^3$ 乘任意固定对数幂趋零。因此[局部矩 (3)](coin-moment.md)及[得分稿](coin-score.md)的每项误差保持，(1) 公式不变。记 $Q_s$ 为这一原格试验的二值串律，置
$$
             \mathcal I_{L,R}(f)=
              \sum_{v\in\{\pm1\}^{m_R}}
                  \frac{\big(\partial_s^2 Q_s(v)|_{s=0}\big)^2}{Q_0(v)} .
$$
$\kappa,\varphi,w$ 可先固定，$\epsilon>0$ 固定充分小，使任一切线均有 $l>0$。

## 量词

在[固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及其上游前提下，
$$
 \boxed{\quad
  \mathrm{C}\quad\Longleftrightarrow\quad
  \text{对每个固定实光滑紧支体窗 } f,\quad
       \liminf_{R\to\infty}
       \frac{\log(1+\limsup_{L\to\infty}\mathcal I_{L,R}(f))}
            {\log m_R}\ \le 1 .
       \quad}                                                       \tag{1}
$$
若 C 失败，某个固定 $f$ 的左侧比值下极限至少为 $2-4\beta/3>1$。不要求对所有窗或所有尺度同时作数值估计。

事实上固定 $R$ 后，先取任一实际聚点列 $U_L\Rightarrow U$。$s$ 的变化可全移到光滑测试窗上，包括每枚读数的平移中心。对单位分母及每个局部读数的一、二阶导数只需固定有限个线性窗的联合矩和有界连续函数。平移中心留在依赖 $R$ 的紧集，所需绝对矩由二点与 Wick 一致上盖。故对每一项可用支配收敛传位置积分及各阶导数，归一化分母在零点固定为一。$Q_0(v)\ge4^{-m_R}$，固定 $R$ 足够。在这一内层极限中 $\mathcal I_{L,R}(f)$ 因而趋于切线试验的同一量。固定 $L$ 的微分亦由光滑换元给出，高斯窗伸缩用其 Schwartz 尾。

若有 C，唯一切线的全部标准差归一伸缩同律，内层上极限恒为零。若无 C，由选择前提有一条无尺度律的实际切线 $U$。按[特征泛函检验](coin.md#与完整-c-的关系)，有 $f$ 使该切线上 $M'(0)\ne0$。沿这条切线的原格列，得分稿 (1) 给内层上极限至少为 $c\,m_R^2 b(R)^4$，对所有充分大 $R$ 成立。代入 $b(R)\gtrsim R^{-\beta}$ 即得所列指数间隙。

本页只为固定原格上的观测、尺度次序与全称量词。尚缺 (1) 右边的证明。单有各个固定 $R$ 的有限性没有给出对应的上盖。
