# 由谱序差分到一阶逆能隙

**状态**　下文给出两个条件定理。第一条只用固定局部源扰动下的非对角跃迁，以绝对值和一阶逆能隙加权。对四次源，第二条只用原高斯样本，不需要在加源模型上做估计。所需的加权次指数界仍待证。

关键是逐层比较相邻两半的谱序均值。每层允许有次指数多个异常结点，最后用旋转处理这些结点。需要在所有尺度上累计异常结点的数目，不要求最大曲率有界，也不需要最小能隙估计。

## 二分树

取 $D=2^{N/2-1}$，按正宇称谱的递增次序把 $[D]$ 二等分至单点。内部结点记为 $I$，左右半区为 $I_L,I_R$，各有 $r_I=|I|/2$ 个指标。对实数列或向量列 $x$ 记

$$
 [x]_I=\operatorname{avg}_{I_R}x-\operatorname{avg}_{I_L}x.
$$

取光滑实函数 $h$，满足 $0\le h'\le1$，在 $[-1,1]$ 上 $h'=1$，在 $[-2,2]$ 外 $h'=0$。令
$w_I=[h(\lambda)]_I\ge0$。这是有界的平均能量差。每层的 $w_I$ 总和不超过 $\operatorname{osc}(h)\le4$，因为各结点的能量区间有序不重叠。

固定 $d=2p$ 和坐标单项式 $A=\Gamma_S$，$|S|=d$，令

$$
 x_j(A)=h'(\lambda_j)\langle\psi_j,A\psi_j\rangle,\qquad
 \mathcal E(A)=\sum_I |[x(A)]_I|^2 .
$$

**树判据**　若每个所需固定偶阶各取一个确定坐标单项式都有

$$
 \frac1N\log(1+\mathcal E(A))\xrightarrow{\Pr}0 ,
 \tag{1}
$$

则原题成立。也可按阶单独使用这一结论。

证明时将各阶的全部 $\binom Nd$ 个坐标合成向量 $x_j$。给定样本，把 $M=\sum_I [x]_I [x]_I^{\mathsf T}$ 视为 $\Lambda^d\mathbb R^N$ 上的半正定矩阵。均匀标架的外积 $\xi$ 满足
$\mathbb E_U \xi^{\mathsf T} M \xi=\operatorname{tr}M/\binom Nd$，
且 $\xi^{\mathsf T}M\xi\le\operatorname{tr}M$。仅由这两项只能得到多项式小的下概率，所以还须核对二阶矩。

对任意定向量 $q\in\Lambda^d\mathbb R^N$ 有

$$
 \mathbb E_U|\langle q,\xi\rangle|^4
 \le 3^d\left(\mathbb E_U|\langle q,\xi\rangle|^2\right)^2 .
 \tag{2}
$$

先把标架列换成独立标准高斯列。所得交替多线性式对最后一列条件高斯。用四阶矩公式后，以 Cauchy–Schwarz 控制各分量平方的交叉乘积，再对前 $d-1$ 列归纳，得到因子 $3^d$。独立高斯列的外积等于其 Gram–Schmidt 标架的外积乘体积，体积与标架独立，体积的四阶矩不小于其二阶矩的平方。故可将同一界转回标架。

对 $M$ 的谱分解应用 (2) 和 Cauchy–Schwarz，得到二阶矩至多为均值平方乘 $3^d$。当迹为正时，条件概率至少 $1/(4\cdot3^d)$ 有 $\xi^{\mathsf T}M\xi\ge\operatorname{tr}M/(2\binom Nd)$。由旋转不变性，随机标架下该二次型与 $\mathcal E(A)$ 同分布，所以 (1) 蕴含 $\log(1+\operatorname{tr}M)=o_{\Pr}(N)$。

在每个样本的树上，标记所有 $\|[x]_I\|>N^{-2}$ 的内部结点的两个子结点，再标记根。个数至多 $1+2N^4\operatorname{tr}M$。每片叶子与通向它的最后一个标记结点的均值之距离至多为 $(\log_2 D)/(2N^2)$。这是因为走向子结点时均值变化恰为父结点两半之差的一半。对任何固定结点，其向量均值与 $\xi$ 的内积是权重非负、总和至多一的态期望。条件于前 $d-1$ 列后，它仍是长度至多一的向量与最后一列的内积，故有[球面尾界](source.md)。在标记数不超过 $\exp(\eta N)$ 的事件上，按给定误差先选充分小的 $\eta>0$ 再取并集。所有标记都在独立标架之前确定。由旋转不变性返回固定坐标，就得到所有叶子在原带内的趋零。最后使用局部展开及[空带界](purity.md)。

## 仅含非对角项的条件

取 $\lambda_j(t),\psi_j(t)$ 为 $H+tA$ 的有序本征值与单位本征向量。对这里的固定源，几乎必然整条实轴上谱简单，理由见末节。令

$$
 C_j^A(t)=\sum_{l\ne j}
 \frac{|\langle\psi_l(t),A\psi_j(t)\rangle|^2}
      {|\lambda_j(t)-\lambda_l(t)|},
 \quad T_I=N^{d+3}w_I,\quad u_N=\exp(-\sqrt N).
$$

只在 $T_I\le u_N$ 的小结点上，定义

$$
 \mathcal B_A=\sum_{I:T_I\le u_N}\frac1{r_I}
 \int_{-T_I}^{T_I}\sum_{j\in I}\mathbf1_{|\lambda_j(t)|\le2}\, C_j^A(t)\,dt .
 \tag{3}
$$

**条件结论**　若 $\log(1+\mathcal B_A)=o_{\Pr}(N)$，则这一固定阶的全带结论成立。还可将 (3) 各结点的非负贡献先截断到一再求和。

**证明**　令 $g(t)=[h(\lambda(t))]_I$。它始终非负，$g(0)=w_I$，$g'(0)=[x(A)]_I$。若 $w_I=0$，则 $g'(0)=0$。否则向导数的反方向走 $T_I$，带积分余项的一阶展开给出

$$
 |g'(0)|\le N^{-d-3}+\int_{-T_I}^{T_I}|g''(t)|\,dt.
$$

简单本征值的两次求导公式为
$\lambda_j'(t)=\langle\psi_j(t),A\psi_j(t)\rangle$ 和
$\lambda_j''(t)=2\sum_{l\ne j}|A_{lj}(t)|^2/(\lambda_j(t)-\lambda_l(t))$。
由此

$$
 |[x(A)]_I|
 \le N^{-d-3}+4\|h''\|_\infty T_I
  +\frac{2}{r_I}\int_{-T_I}^{T_I}
     \sum_{j\in I}\mathbf1_{|\lambda_j(t)|\le2} C_j^A(t)\,dt .
 \tag{4}
$$

这里按超过阈值的结点数收尾，避免把 $N^{-d-3}$ 在指数多个结点上求和。大结点 $T_I>u_N$ 总数至多 $4N^{d+3}(\log_2D)/u_N=\exp(o(N))$。小结点上 $4\|h''\|_\infty T_I\le N^{-d-3}$。故 $|[x(A)]_I|>3N^{-d-3}$ 的小结点数至多为 $2N^{d+3}$ 乘以截断后的 (3)。

对固定样本，每个 $\|[x]_I\|>N^{-2}$ 的结点在均匀标架下都有至少 $1/(4\cdot3^d)$ 的概率超过上述标量阈值。这是因为 (2) 给出该概率下的绝对值下界 $N^{-2}/\sqrt{2\binom Nd}$。设共有 $K$ 个这样的向量结点，则条件期望至少有 $c_d K$ 个通过标量测试。通过者至多为 $K$ 个，因此至少以 $c_d/2$ 的条件概率有 $c_d K/2$ 个通过。这里不假定这些测试独立。移回原系综，若 $\log(1+K)$ 在正概率上有线性规模，就会与刚才的标量计数矛盾。故这些向量结点总数依概率为次指数。沿用树判据中标记与最后一次跳跃的证明即可。

### 权重规模

在 (3) 里 $C_j^A(t)$ 所乘的非负权重，对 $j$ 求和、对 $t$ 积分后的总量至多
$4\sum_I T_I\le16 N^{d+3}\log_2 D$。
所以要求的是这一有限总重下的次指数控制，可允许最坏的少数结点有极大曲率。固定一个极小能隙不会直接破坏条件。此处没有证明加权积分与不加权均值可比。

一个更强而便于辨认的版本如下。若最大相邻截断能隙
$\max_j(h(\lambda_{j+1})-h(\lambda_j))\le a_N/D$
以趋一概率成立，$a_N\ge1$ 且 $\log a_N=o(N)$，则在此事件上 $T_I\le 2r_I N^{d+3}a_N/D$。若另外

$$
 \sup_{|t|\le u_N}\frac1D
   \mathbb E\sum_{|\lambda_j(t)|\le2} C_j^A(t)\le e^{o(N)},
 \tag{5}
$$

则 (3) 的期望限制到此事件后至多为 $4 N^{d+3}a_N\log_2 D$ 乘以 (5) 左侧。只需将每层区间的积分端点换成上述确定上界与 $u_N$ 的较小者即可。这里不需要概率接近一的事件有指数小的失败概率。最大相邻间距及 (5) 的输入均待证。

## 四次源只用原系综

现在 $d=4$。以 $V_\alpha=\Gamma_\alpha/\sqrt{\binom N4}$ 表示原系综高斯方向，定义

$$
 C_j=\sum_{k\ne j}\frac{\sum_\alpha|\langle\psi_k,V_\alpha\psi_j\rangle|^2}
                                {|\lambda_j-\lambda_k|},
 \qquad
 \omega_j=\sum_{I\ni j}\frac{w_I}{r_I}.
$$

这些量都在 $t=0$ 计算，并有 $\sum_j\omega_j=2\sum_I w_I\le8\log_2 D$。足够的条件是

$$
 \boxed{\quad
 \mathbb E\sum_{j:\,|\lambda_j|\le2}\omega_j C_j\le e^{o(N)} .
 \quad} \tag{6}
$$

**证明**　看 $w_I$ 对原高斯坐标的梯度。四元组置换对称性给
$\mathbb E\|\nabla w_I\|^2=\mathbb E|[x(A)]_I|^2$，因为梯度各分量恰是对应差分除以 $\sqrt{\binom N4}$。在每条高斯坐标线上分部积分，

$$
 \mathbb E\|\nabla w_I\|^2
  =\mathbb E\, w_I(J\cdot\nabla w_I-\Delta_J w_I).
 \tag{7}
$$

几乎每条坐标线均无简并，证明见下。二阶导的可积性可直接核对。沿 $J_\alpha$，前 $j$ 个本征值之和是凹函数，因为它是所有秩 $j$ 正交投影给出的迹的下确界。其导数绝对值至多为 $j\|V_\alpha\|$，故整条线上的二阶导绝对积分至多 $2j\|V_\alpha\|$。以相邻两个前缀之差处理单个本征值，乘以有界的高斯密度再积分即可。合成 $h$ 只多出由一阶导平方控制的项。

由齐次性，$J\cdot\nabla w_I=[\lambda h'(\lambda)]_I$ 有界。又因 $\sum_\alpha V_\alpha^2=I$，有 $\|\nabla\lambda_j\|^2\le1$，故

$$
 |\Delta_J w_I|
  \le 2\|h''\|_\infty+
    \frac2{r_I}\sum_{j\in I}\mathbf1_{|\lambda_j|\le2} C_j .
$$

在 (7) 上求和，结合权重总量得

$$
 \mathbb E\mathcal E(A)
 \le C_h\log_2D +2\mathbb E\sum_{|\lambda_j|\le2}\omega_j C_j.
 \tag{8}
$$

于是 (6) 推出 (1)。特别地，对四次阶无须控制带源样本，也没有把逆平方能隙的可积性作为输入。其他偶阶没有相应的原高斯坐标方向，不能直接套用 (7)。

## 固定源的简单谱

这里复用了旧单元的[局部展开](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/virtual-quartic-unfolding.md)和[全局判别式论证](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/global-degeneracy-curvature.md)。本端核对如下。

对角四次族 $\sum K_{ab} Z_aZ_b$ 在正宇称上由符号 $z_a=\pm1,\ \prod z_a=1$ 标记。每一对不同标记的能差是完全图中非空割上的带符号线性式。不同无序对给出不成比例的线性式。因为割确定两侧，恰有一侧大小为偶数，故确定翻转集 $S$。割上符号再确定初态，至多可整体反号或交换初末态。整体反号由奇数个模式的正宇称排除。因此对角子空间上的判别式是互不成比例的线性式各自平方的积。

在任一这样的能差超平面的一般点，只有对应一对简并。令 $S$ 分成大小为四的块及至多一个大小为二的块。在四块中各取每个模式的一根 Majorana 相乘，在二块中再乘未翻转的一模式的 $Z$ 并调整相位，得到彼此对易的四次翻转。两态的 Schur 补中，翻转参数的乘积在非对角元有非零系数。确实，每个翻转顺序给出同一非零相位乘历经的中间态能隙倒数的乘积。在割的两侧各取铁磁完全图、两侧之间不耦合，可先通过偶数根 Majorana 共轭使初态全正，此时恰该对为正宇称基态，所有中间态分母同号。所以这个有理系数在该超平面上不恒为零。以候选能量和一条割边的对角参数解掉 Schur 补的迹及对角差方程，Jacobian 可逆，且上述非对角最低次项保留，因为连通两态必须翻转每个块。其一个实分量给出额外的非恒零实解析方程。因此一般对角交叉处的简并集局部余维至少二。

将固定源作为另一个实参数加入。若这一线性族的非负齐次判别式有实零集余维一的不可约因子，该因子一定以偶数重数出现。在其余因子不消失的正则实点附近，它改变符号，奇重数与非负性矛盾。存在这样的正则点是因为平方自由因子的奇点集和不同因子的交集均至多为环境维数减二。限制回对角子空间，每个正次齐次因子仍非零且非常数。对角线性因子重数恰为二，故该不可约因子在某一对角交叉超平面上为单重。它便在该超平面一般点有非零的对角方向导数，限制到原四次参数空间仍给出实超曲面，与局部结论矛盾。于是增广简并集的实维数至多为 $\binom N4-1$，投影到原高斯参数空间仍为零测集。对无源空间同理，投影到删去任一坐标后的空间仍为零测集。
