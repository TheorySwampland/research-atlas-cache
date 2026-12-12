# 格边报告的单位体积相对熵及其五次扣除

ising-c4-04，Lacia。沿用 [单站稿](entropy.md)、[小盒三次预测](cubic.md)、[局部格边二阶响应 (6)](swap.md) 和 [固定域熵率](../../20261211-tangent-uniqueness/entropy/mismatch.md) 的候选输入。原格仍为单位耦合三维最近邻、精确临界、零场无限自由态。以下保留格边报告密度相对于**纯噪声**的熵。扣除的解析项来自同一原格的二阶和四阶累积量。

## 定理

记 $\mathcal U_s$ 给出每条正向格边上 $Z_i=\sqrt{s}\,X_i+\xi_i$，$X_i$ 是自旋差，$\xi_i$ 是独立标准高斯。令 $A,K$ 为全格 $X$ 的二阶、四阶累积量。$K_i$ 表固定一条边 $i$ 后的三阶张量。原点三条正向边用 $i\sim0$ 表示。定义
$$
 \begin{split}
   U_i&=\|K_i\|_2^2,\qquad
   V_i=\langle K_i,(A\otimes I\otimes I)K_i\rangle,\qquad
   W_i=\sum_j A_{ij}\langle K_i,K_j\rangle,\\
   Q_i(s)&=s(A^2)_{ii}-s^2(A^3)_{ii}
       +s^3\left((A^4)_{ii}+\tfrac16 U_i\right)
       -s^4\left((A^5)_{ii}+\tfrac12 V_i+\tfrac13 W_i\right),\\
   P_5(s)&=\tfrac12\sum_{i\sim0}\int_0^s Q_i(v)\,dv .
 \end{split}                                                        \tag{1}
$$
以上各量有限，因 $A$ 绝对行和一致有界、$K_i$ 平方可和。取首端在 $Q_n$ 的全部格边组 $\Lambda_n$，写 $\gamma$ 为相应标准高斯律，定义
$$
      H(s)=\lim_{n\to\infty}\frac{1}{|Q_n|}
                         D(\mathcal L(Z_{\Lambda_n})\Vert\gamma).
$$
除以的是站数。对场切线 $X$ 写 $D_X(t)$ 为连续场 $W+\sqrt{t}X$ 相对于独立标准白噪声的单位体积相对熵。为区别两种记号，带格边标号的 $X_i$ 始终是原格差。

取 $b_R=A_R/R^3\asymp g_R$、$\ell_R=R^3 b_R^2$ 为 [单站稿](entropy.md) 的单位。沿 $X_R\Rightarrow X$、$s^3\ell_R\to u\in(0,\infty)$ 的任一列，
$$
   \boxed{\qquad
         R^3\{H(s)-P_5(s)\}\longrightarrow D_X(I_3 u) .
       \qquad}                                                       \tag{2}
$$
其中 $I_3$ 为 [格边三阶磁荷 (4)](../edge.md) 的正系数。更精确地，以单个原格自旋定义 $v(s)=2[I(\sigma_0;\mathcal U_s)-c_1s-c_2s^2]$，$c_1,c_2$ 见 [单站稿 (2)](entropy.md)。则
$$
       H'(s)-P_5'(s)=\tfrac32 I_3 s^2 v(s)\,(1+o(1))
                                   \qquad(s\downarrow0).            \tag{3}
$$
由于 $s^3=o(v(s))$ 且 $v(s)=o(s)$，此熵余量在 $s^4$ 与 $s^6$ 之间。没有假设 $v(s)$ 与 $s^2$ 孰大，$P_5$ 不指先求热力学极限后存在五阶导数。

## 局部预测多项式的确定项

固定 $i\sim0$，取 $d=\lfloor\epsilon R\rfloor$，$\epsilon$ 充分小且固定，取触及 $Q_d$ 的全部边报告。在本节用 $A,K$ 表这一有限组上的限制，$A^j$ 为限制后的矩阵幂。写 $Y=sX+\sqrt s\,\xi$，相应 $P_i$ 如 [小盒稿 (1)](cubic.md)。则
$$
           2E X_i P_i-E P_i^2=Q_i(s)+o(s^2 b_R^2),                 \tag{4}
$$
右边已是 (1) 的全格多项式。

核实各项。令 $L=A-sA^2$，$Q=sI+s^2A$，$P_i=(LY)_i+K_i[:Y^3:_Q]/6$。仅用线性部分的费用为
$$
       2s(LA)_{ii}-(LQL)_{ii}
         =\big(s A^2-s^2 A^3+s^3 A^4-s^4 A^5\big)_{ii}.
$$
与 $X_i$ 的三次项配对、再乘二，得 $s^3 U_i/3$。与线性部分的三次交叉配对、再乘二，得 $s^4\sum_j L_{ij}\langle K_i,K_j\rangle/3$。这些等式用 $E[X_i(:Y^3:_Q)_{jkl}]=s^3 K_{ijkl}$ 和报告四阶累积量 $s^4 K$。此处用 $A$ 换 $L$ 代价 $O(s^5)$。

令 $Z=\sqrt{s}\,\xi$ 临时表示未标准化真噪声。三次张量的对称分解为
$$
    :Y^3:_Q=:Z^3:_{sI}+3s:Z^2:_{sI}X
                  +3s^2 Z(XX^*-A)+s^3:X^3:_A .
$$
给定 $X$ 后各阶正交。因此三次预测项本身的平方均值为
$$
            \tfrac16 s^3 U_i+\tfrac12s^4 V_i+
                               O(s^5 E_d^2+s^6 B_d^2),              \tag{5}
$$
其中 $B_d=d^{3/2}g_d^2$、$E_d=o(B_d)$，用 [小盒稿 (3)](cubic.md#张量收缩)。由 $s^3 B_d^2=O(b_R^2)$、$B_d\to\infty$，(5) 的余量及 $O(s^5)$ 都是 $o(s^2 b_R^2)$。

还要回到全格。$A$ 在距离 $l$ 处的绝对值上盖为 $C g_l^2/l^2$。因此每个固定次 $j=2,\ldots,5$ 的闭路径和 $(A^j)_{ii}$ 舍弃经过盒外的项代价至多 $C g_d^4/d$。事实上闭路径必须有两条长至少 $c' d$ 的边，这两条用绝对值尾部行的二次范数，其余用绝对行和，再按卷积。$K_i$ 的舍弃部分二次范数至多 $C B_d/d$，见 [条件累积量 (1)](tree.md)。故 $U_i$ 的误差至多 $C(B_d/d)^2$，$V_i$ 至多 $C B_d/d$。$W_i$ 中首端离原点 $<d/2$ 的行同样处理，较远的行用 $A$ 的绝对尾和，合计误差至多 $C(B_d/d+d g_d^2)$。乘回相应 $s$ 的幂后均为 $o(s^2 b_R^2)$。例如 $s^2(B_d/d+d g_d^2)/b_R^2\lesssim_\epsilon s^2 R\to0$，用 $\chi_R$ 的下幂严格大于 $3/2$。这证明 (4)。

## 全格报告的预测余量

写 $\widehat X_i=E[X_i\mid\mathcal U_s]$，$n_s(x)=m_s(x)-l_s(x)$ 为 [单站稿](entropy.md) 的非线性余项。为使用 Hölder，先记录
$$
   \|n_s(0)\|_4\lesssim b_R,\qquad
   \|n_s(x)-n_s(0)\|_4=o(b_R)
                          \quad(x\text{ 为固定格点}).                \tag{6}
$$
该稿 (13)–(14) 以四次范数同样成立。具体地，该稿 (7)–(8) 的证明用任意预设矩阶的 (4)–(5)，因此 (9)–(10) 可先逐项取四次范数，再对自由指标平方求和。对 (11) 中各鞅逐坐标用 (L12) 即得四次版本。(12) 的线性项用高斯和有号自旋次高斯界，仍用同一二次算子费用乘固定常数。(S4) 原本有四次上盖。故按相同的共同盒证明 (6)。

取 [替换稿 (6)](swap.md#局部格边响应的二阶项) 的有限表二次多项式 $T_{i,J}$，半径 $J$ 是大固定二幂，真报告用 $\zeta=\sqrt s X+\xi$。有
$$
 \limsup_R
   \frac{\|\widehat X_i-P_i-sT_{i,J}(\xi)n_s(0)\|_2}{s b_R}
        \le C\left(\epsilon^{-b}J^{-\eta}
                                  +\epsilon^{3/2-2b}\right).         \tag{7}
$$
确实，记仅给出局部报告的预测为 $M_d$。$M_d(X_i)-P_i$ 用 [小盒稿 (1)](cubic.md)。全体报告增加的预测恰为 $E[H_i\mid\mathcal U_s]$，其中 $H_i$ 对应半径 $d$ 和全格先验。用 (S6) 和条件收缩可把它替换成
$$
                 s T_{i,J}(\zeta)\big(m_s(0)-M_d(\sigma_0)\big)
$$
而代价符合 (7)。由单站稿 (11)–(12) 的四次版本，
$$
     \limsup_R \|M_d(\sigma_0)-l_s(0)\|_4/b_R
                                     \le C\epsilon^{3/2-2b}.
$$
$T_{i,J}(\xi)$ 的四次范数对 $J$ 一致有界，$\zeta$ 换成 $\xi$ 在固定 $J$ 时误差 $O_J(\sqrt s)$。这证明 (7)。

按 (6) 平移取块平均，固定 $J$ 时
$$
   E[T_{i,J}(\xi)^2 n_s(0)^2]
           =E[T_{i,J}(\xi)^2] E n_s(0)^2+o(b_R^2).                 \tag{8}
$$
在边长 $m$ 的格块中平移整个乘积，不改变期望。将所有平移后的 $n_s$ 换到原点，误差由 (6) 在固定 $m$ 时给出。居中 $T^2$ 的块平均二次范数为 $O_J(m^{-3/2})$，用有限依赖。Cauchy 后令 $m\to\infty$ 即得 (8)。并未把原位的两因子当作独立。

由 $\sum_{i\sim0} E T_{i,J}(\xi)^2\to3I_3$，(4)、(7) 和 (8) 给
$$
        \sum_{i\sim0} E\widehat X_i^2
        =\sum_{i\sim0} Q_i(s)+3 I_3 s^2 E n_s(0)^2+o(s^2 b_R^2).
                                                                    \tag{9}
$$
这里先用 $E\widehat X_i^2=2E X_iP_i-E P_i^2+E|\widehat X_i-P_i|^2$，为证明余项，依次取 $R,J\to\infty$ 再令 $\epsilon\downarrow0$。用 (7) 的二次误差控制平方差时，比较项由 (6) 和统一四次上盖控制。由单站稿的 (1)–(2)，$E n_s(0)^2=v(s)+o(b_R^2)$。

## 比熵

对任何有限观测组，报告相对于纯噪声的熵是从零到当前精度对全部报告信号的预测平方均值之和积分再除以二。可用 [错配稿 (9)](../../20261211-tangent-uniqueness/entropy/mismatch.md) 的布朗证明，把另一先验取为零。固定精度和固定内边距 $l$，盒内距壁至少 $l$ 的边的预测平方均值介于本地半径 $l-1$ 与全格的对应值之间，前者按鞅收敛趋于后者。边差有界，先取热力学极限再令 $l\to\infty$，故
$$
                   H(s)=\tfrac12\int_0^s
                                \sum_{i\sim0} E\widehat X_i(v)^2\,dv .
$$
充分小正精度下的连续性由 [原格判据中的局部逼近](profile.md#以精度作参数) 对格边同样成立。任取 $s\downarrow0$，可配 $R$ 使 $s^3\ell_R=1$，此时 $v(s)\asymp b_R^2$。对任一子列再抽场律极限，(9) 给 (3)，故在原来的全部正精度上成立。

同理对连续场的白报告，
$$
         D_X(t)=\tfrac12\int_0^t
              E\, E[X(0)\mid X+v^{-1/2}W]^2\,dv .                   \tag{10}
$$
先在固定大盒上用 [错配稿 (4)–(9)](../../20261211-tangent-uniqueness/entropy/mismatch.md) 向连续场传递，亦可先投影到有限个白坐标，再增加坐标。全报告的点预测按 [单站稿 (1)](entropy.md) 以均方连续版本取。有限盒中相应预测是它对盒报告的再次条件期望，这可在磨光窗上先证。每个点的二次矩由 (10) 积分上端 $t$ 的全报告二次矩上盖，因为提高精度只增加最优预测平方。对近似全空间的大盒按上述距壁夹逼，配合平移不变性及支配收敛即得 (10)。

最后取 (2) 中的一列。对每个固定 $0<z\le1$，单站稿给
$$
              v(sz)/b_R^2\to
                 E\,E[X(0)\mid X+(I_3 u z^3)^{-1/2}W]^2 .
$$
这些比值有与 $z$ 无关的统一上盖。取 $R'$ 满足 $(sz)^3\ell_{R'}=1$，则由滑动幂 $R'\gtrsim_u R$，所以 $v(sz)\lesssim b_{R'}^2\lesssim_u b_R^2$。积分 (3)，以 $R^3s^3b_R^2\to u$ 和换元 $t=I_3 u z^3$ 得 (2)。

## 可从原格读出的比例

在 [单站判据](profile.md) 的 $r(s)$ 上，令 $Z$ 表任一极限场，场单位由 $E\,E[Z(0)\mid Z+I_3^{-1/2} W]^2=1$ 确定。由 (2) 得
$$
          \frac{H(s)-P_5(s)}{s^3 v(s)}\longrightarrow D_Z(I_3)
$$
沿同一列成立。若 C 已成立，则取其比值维数 $\Delta$，对适当单位的该场 $Z$，白报告点预测方差是 $(t/I_3)^{2\Delta/(3-2\Delta)}$，由同时改变长度单位直接得到。因此 (10) 把右边化成 $I_3(3-2\Delta)/6$。现在还缺在原格上证明该比例收敛，也没有把这个比例单独当作充分条件。
