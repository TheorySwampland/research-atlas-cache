# 原格上一、二次似然导数的多方向幂次分离

本页独立于单向耦合。用 t13s 的[预置正源 (1)、场下磁化收敛 (4)](../../20261211-tangent-uniqueness/transport/dynamics-source.md)、[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)、[中心化二次量 (1)](../../20261211-tangent-uniqueness/rigidity/square.md)、[任意边界内点下界 (8)](../../20261211-tangent-uniqueness/box/cross.md)及[原格换算](../../20261211-tangent-uniqueness/transport/mesh.md)。这些均为工作稿前提。记 $1/2<a\le b<3/4$ 为其滑动幂上下指数。

取方差规范的两份原格胞密度场 $X_R,Y_{kR}$，$R,k$ 为正整数，$k\ge1$ 任意无界。在本页 $Z$ 表其中任一份，$P=R$ 或 $P=kR$ 为该层格宽分母。$u_P$ 为方差一密度系数。置 $h=R^{-1}$，$B_i=h(i+[0,1)^3)$，$Z_i=h^{-3} Z({\bf1}_{B_i})$。在细层这里必须用整粗胞平均。记 $e=(1,0,0)$。

在两层均用相同的非负有界可积物理源 $H$，即上述预置正源的第 (1) 式，不必截去远尾。对 $\mu_Z^H=e^{Z(H)}\mu_Z/E e^{Z(H)}$ 下的似然比
$$
       \frac{\exp(\sum_j t_j Z_j)}{E^H\exp(\sum_j t_j Z_j)}
$$
取零点一阶导数和相邻两站混合二阶导数。所得中心化读数为
$$
   U_i^Z=Z_i-m_i^Z,\qquad
   V_i^Z=U_i^Z U_{i+e}^Z-E^H[U_i^Z U_{i+e}^Z],
              \qquad m_i^Z=E^H Z_i .
$$
取 $|hi|_\infty\le\log(2+R)$ 的有限位置表。定义该层的 Gram 二次型
$$
   \mathcal A_Z(v,w)=E^H\left[
            h^3\sum_i(v_i U_i^Z+w_i V_i^Z)\right]^2,\qquad
   \|(v,w)\|^2=h^3\sum_i(v_i^2+w_i^2).
$$
平方在期望内部。以下系数表在位置表外补零，证明中选的系数支撑都离外缘至少两胞。

**定理。** 存在 $\epsilon>0$，与 $k$ 和分离阈值无关。对任意 $\delta>0$，若 $R$ 充分大且 $d(\mu_R,\mu_{kR})\ge\delta$，则存在维数至少 $R^{5\epsilon}$ 的线性子空间 $V$，使每个 $\xi\in V$ 同时满足
$$
   \mathcal A_{X_R}(\xi)\le R^{-7\epsilon}\|\xi\|^2,\qquad
   \mathcal A_{Y_{kR}}(\xi)\ge R^{-4\epsilon}\|\xi\|^2 .
 \tag{1}
$$
还可令 $V$ 有一组非负、两两不交支撑的基。交换两层同时有同一结论，允许用另一个子空间。$d$ 取[原格比较](../../20261211-tangent-uniqueness/transport/mesh.md)所用的弱收敛度量。

因此比较任一方向即有下列充分条件。若存在一列 $R\to\infty$，对全部充分大的整数 $k$，$\mathcal A_{Y_{kR}}-R^\epsilon\mathcal A_{X_R}$ 在所示范数下大于 $R^{-4\epsilon}/2$ 的本征值个数均小于 $R^{5\epsilon}$，则 C 成立。$k$ 的起始值可依赖 $R$。也可逐对任选一个方向。该条件尚未证明。

## 中心化相邻乘积的统一上盖

记
$$
    F_Z(w)=h^3\sum_i w_i\left(Z_i Z_{i+e}-E[Z_i Z_{i+e}]\right).
$$
若 $w$ 支在固定紧域 $K$，则存在统一的 $\kappa\in(0,1)$ 使
$$
        \|F_Z(w)\|_{2,0}\lesssim_K h^{\kappa/2}\|w\|,\qquad
        \|F_Z(w)\|_{2,H}\lesssim_K h^{\kappa/8}\|w\|.
 \tag{2}
$$
第一项在零场下计算。两个乘积的中心距 $d\le C h$ 时，以 Wick 和二点行和得协方差绝对值至多 $C h^{-4b}$。若 $d>C h$，各自取半径 $d/4$ 的不交缓冲，给定两缓冲外的真实站，两端独立。由[偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)，每一端条件均值减去原来的均值，绝对值上盖为
$$
     C (h/d)^\eta \,\frac{g_{Pd}^{\,2}}{g_{Ph}^{\,2}}\,
                  E|Z_i Z_{i+e}|
            \lesssim C_K(h/d)^\eta d^{-2b} .
$$
此处 $g_l^2$ 是原格轴距 $l$ 的二点，$E|Z_i Z_{i+e}|\lesssim u_P^2 g_{Ph}^{\,2}$。若 $d>1$，可让常数依赖 $K$。乘两端后对粗胞求带体积行和，得 $O_K(h^\kappa)$，任取 $0<\kappa<\min(1,2\eta,3-4b)$。Schur 估计给第一项。

由[中心化二次量 (1)](../../20261211-tangent-uniqueness/rigidity/square.md)，另有 $\|F_Z(w)\|_{6,0}\lesssim_K \|w\|$。其中 Hilbert–Schmidt 范数平方以
$$
  C_K h^6\sum_{i,j}|w_i w_j|\,(h+|hi-hj|)^{-4b}
$$
上盖，因矩阵条目取绝对值后两枚协方差均是粗胞平均。$4b<3$ 给有界行和。插值给四次范数上盖 $C_K h^{\kappa/8}\|w\|$。$H$ 有界可积，Wick 与二点上盖给倾斜密度一致二次界，故得 (2) 的第二项。改为 $H$ 下中心化只会减小二次范数。

## 预置源的磁化差

记 $m_Z(x)$ 为未作粗胞平均的 $H$ 下磁化密度。两条不同切线在此源下的连续磁化函数必不相同。事实上按[预置源稿 (1)](../../20261211-tangent-uniqueness/transport/dynamics-source.md)，小窗 $t_j f_j$ 放在 $z_j=e^{(j+1)^2}e_1$，$t_j=2^{-j}$，任一稠密表的非负窗重复无穷次。对固定的重复窗 $f$，将相应区域的磁化按 $f$ 积分，去掉其余小窗的误差由该稿 (4) 至多 $C_f |z_j|^{-2a}$，是 $o(t_j^N)$ 对任意固定 $N$ 成立。若两条切线的磁化函数相同，则 $\partial_t\log E e^{t Z(f)}$ 在零处全部系数相同，故由稠密、极化及矩确定性两条律相同。

沿任意反例列 $R\to\infty$，抽取两条相距至少 $\delta$ 的实际切线。由同稿的局部一致收敛，有固定开方块 $D$、常数 $c_D>0$，在所有充分晚的格上，$m_i^{X_R}-m_i^{Y_{kR}}$ 在 $D$ 内保持同号且绝对值至少 $c_D$。这一步以及下一节中的常数可依赖该子列。最后的指数留有严格余量，因此不影响对全部 $k$ 的断言。

## 一批局部线性读数的下盖

在 $D$ 中放置彼此充分分开的边长 $l$ 小方块，每块外围有固定大倍数的互离缓冲，$h\ll l\ll1$。取 $w$ 为各方块内按整胞截取的指示函数的任意实线性组合。设
$$
     (M_Z w)_i=m_{i+e}^Z w_i+m_{i-e}^Z w_{i-e},\qquad
                 v=M_{X_R}w,\qquad d=(M_{X_R}-M_{Y_{kR}})w .
$$
则在 $Y=Y_{kR}$ 的倾斜律下，
$$
            \left\|h^3\sum_i d_i U_i^Y\right\|_{2,H}^2
                          \gtrsim_D l^{3-2a}\|w\|^2 .
 \tag{3}
$$
给定所有缓冲外的自旋，缓冲内相互独立。先看一个缓冲，把 $w$ 在该块上的常数记作 $w_0$，去掉缓冲内的源但仍固定实际边界。在块及向 $e$ 扩一胞的范围内 $d_i$ 同号，内区绝对值至少 $c_D |w_0|$，全体至多 $C_H|w_0|$。由[任意边界内点下盖 (8)](../../20261211-tangent-uniqueness/box/cross.md)及实际场二点上盖，这一线性读数的条件方差与
$$
                  w_0^2 l^6 u_P^2 g_{Pl}^{\,2}
$$
可比。格站到粗胞的换算在这里保留整胞体积。

恢复缓冲内的源不损失统一常数。具体地，记去源后的条件均值为 $E_0$，线性读数为 $A$，内部源读数为 $T$，$A^\circ=A-E_0 A$，$T^\circ=T-E_0 T$。对任意实场，磁协方差逐项由全图零场上盖，见[后验比较 (3)](../../20261211-tangent-uniqueness/box/posterior.md)所用的实场差估计。因此 $E_0 e^{\pm2T^\circ}\lesssim_H1$，且 $E_0(A^\circ)^4\lesssim (E_0(A^\circ)^2)^2$，可沿相应源方向两次积分对数配分的二阶导数。用 $E_0[A^\circ(A-E_T A)]=E_0(A^\circ)^2$ 及 Cauchy，有
$$
   \operatorname{Var}_T A
       \ge \frac{(E_0(A^\circ)^2)^2}
                  {E_0 e^{T^\circ} \ E_0[(A^\circ)^2 e^{-T^\circ}]}
       \gtrsim \operatorname{Var}_0 A .
$$
对各块求和，再用 $u_P g_{Pl}\gtrsim l^{-a}$，即得 (3)。

## 两层同时比较

按定义恒有
$$
   h^3\sum_i(v_i U_i^Z+w_i V_i^Z)
      =F_Z(w)-E^H F_Z(w)+h^3\sum_i(v-M_Zw)_i U_i^Z .
 \tag{4}
$$
在第一层最后一项恰消失，第二层则有 (3)。$m_i^Z$ 一致有界，所以 $\|(v,w)\|\asymp\|w\|$。取 $\epsilon=\kappa/32$、$l=R^{-2\epsilon}$，允许按胞宽取整。可放 $\gtrsim_D R^{6\epsilon}$ 个方块。(2) 的二次范数上盖为 $C_D R^{-4\epsilon}\|w\|$，(3) 的二次范数下盖为 $c_D R^{-(3-2a)\epsilon}\|w\|$，后者的指数严格小于 $2\epsilon$。由三角不等式及平方后吸收常数，得 (1)。每个基向量取一枚非负指示及其 $M_{X_R}$ 像，因 $H\ge0$，两份系数逐项非负。扩大一胞后仍有互离支撑。

若 (1) 缺少对 $k$ 的统一性，可取违反列再抽取上述两枚相距至少 $\delta$ 的切线。沿这条列两种方向均有严格幂余量，故无法违反。由极小极大原理，判据所写的本征值个数条件排除任何这样的分离。最后对一枚给定大 $R$，任一切线可用半径 $kR$、整数 $k\to\infty$ 实现，因正实半径可作相对误差趋零的取整。故一列成功 $R$ 就足够；[原格换算](../../20261211-tangent-uniqueness/transport/mesh.md)给全部实格距、全部混合矩及任一正单位下的非零切线比较。

**限制。** 这里是从律的分离推出大量方向上的幂差，不是已证的跨格距算子上盖。只比较单个格点的导数方差或只使用二点核的常数倍比较，都不能消去 (4) 中第一层恰好抵消的磁化项。
