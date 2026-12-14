# 逆磁协方差减去树上的显式矩阵后逐键上升

## 1　结论

用[矩阵场序 (1)–(3)](matrixghs.md)。本页是有限图纸面推论，对任意有限铁磁二体耦合 $J_{ij}$、非负有限外场 $h_i$。令 $Q=C(h)^{-1}$，可逆性由全支撑。$J$ 作矩阵时对称、对角为零。对各无向边 $e=ij$，用 $P_e$ 取两个端点坐标，设
$$
 D(t)=
   \begin{pmatrix}
      \sinh^2t&-\sinh t\cosh t\\
      -\sinh t\cosh t&\sinh^2t
   \end{pmatrix},
 \qquad
 B(J,h)=I+\operatorname{diag}(\sinh^2 h_i)
                   +\sum_e P_e^\top D(J_e)P_e .
$$
有
$$
 \boxed{\qquad Q-B(J,h)\succeq0,\qquad
   Q-B(J,h)\ \text{及}\ Q+J\ \text{都随任意单键或单场增加而半正定上升} .\qquad}    \tag{1}
$$
零场森林逐项取等，即 $Q=B(J,0)$。对 $Q-B$ 是指非负性取等，$Q+J$ 在树上也会变化。将 $h$ 换为任意实场 $x$，仍有 $Q(J,x)\preceq Q(J,|x|)$，没有宣称同一导数比较对两号混合场成立。

另取任意非空顶点子集 $U$，令 $C_U^{\rm free},C_U^+$ 分别为仅留诱导子图、把全部外部自旋固定为正的内部协方差，两者都保留 $h_U$。记 $Q[U]$ 为主子阵。则
$$
 \boxed{\qquad
   C_U^+\preceq E\operatorname{Cov}(\sigma_U\mid\sigma_{U^c})
     \preceq Q[U]^{-1}
     \preceq
   \left((C_U^{\rm free})^{-1}
         +\operatorname{diag}_{i\in U}\sum_{j\notin U}\sinh^2 J_{ij}
   \right)^{-1}\preceq C_U^{\rm free}.\qquad}                     \tag{2}
$$
中间的 $Q[U]^{-1}$ 是用全部外自旋作最佳仿射预测的残差协方差。特别，外图逐渐增加时，对同一内部集的这份残差逐步下降，费用至少包含新添跨边的显式对角项，后者在精度上相加。

## 2　零场的精确单边导数

零场下记 $C=C(0)$，$g=C_{ij}$，$S_e=e_i e_j^\top+e_j e_i^\top$。定义
$$
     W_e(a,b)=-\kappa_4(\sigma_a,\sigma_b,\sigma_i,\sigma_j).
$$
[矩阵场序 (3)](matrixghs.md) 给 $W_e\succeq0$。逐项求导并展开累积量，
$$
       \partial_{J_e} C=C S_e C-W_e,\qquad
       \boxed{\quad\partial_{J_e}(Q+J)=QW_eQ.\quad}                  \tag{3}
$$

还有一项无须估计的贡献。由 $\sigma_i^2=\sigma_j^2=1$，
$$
 W_e P_e^\top=2g C P_e^\top,\qquad
 P_e W_e P_e^\top=2g\begin{pmatrix}1&g\\g&1\end{pmatrix}.
$$
对这两行作 Gram 投影，$g>0$ 时得
$$
 QW_eQ\succeq P_e^\top R(g)P_e,\qquad
 R(g)=\frac{2g}{1-g^2}\begin{pmatrix}1&-g\\-g&1\end{pmatrix}.       \tag{4}
$$
$g=0$ 时由半正定直接成立。$g\ge\tanh J_e$ 可由去掉该边后的非负二点及单边加回公式得到。$R(g)$ 的两个固定方向的本征值 $2g/(1+g)$ 和 $2g/(1-g)$ 都递增，且
$$
     R(\tanh t)=D'(t)+\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
所以 $\partial_{J_e}(Q-B)\succeq0$。从全零耦合积分，得 (1) 的零场版。森林上 $C_{ij}$ 是唯一路径上各 $\tanh J_e$ 之积，不连通时为零，直接左乘 $B(J,0)$ 得单位阵。若增加一条两端已有正耦合路径的边，那么 $g>\tanh J_e$，单是 (4) 相对树项的剩余就在两端坐标上有严格正定下盖。

## 3　外场与任意外部图样

给图添加一个辅助自旋 $\sigma_*$，以铁磁键 $J_{i*}=h_i$ 连接，再用零场。条件 $\sigma_*=+1$ 给回原系统。记原磁化列向量为 $m$，扩充协方差和精度满足
$$
       \widetilde C=
       \begin{pmatrix} C(h)+mm^\top&m\\m^\top&1\end{pmatrix},
            \qquad \widetilde Q[V]= C(h)^{-1}=Q .
$$
故 (3)、(4) 在增加任意原键或辅助键时都可取原顶点集 $V$ 上的主子阵。扩充 $B$ 的同一主子阵恰是本页定义的 $B(J,h)$。这完成 (1)。例如果 $e=i*$，即增 $h_i$，则 (4) 给 $\partial_{h_i}Q\succeq 2m_i(1-m_i^2)^{-1} e_i e_i^\top$。任意实场下与其绝对值场的比较由[矩阵场序 (1)](matrixghs.md)取逆。

固定 $U^c$ 上的任意图样 $\eta$，内部诱导场满足
$$
      \left|h_i+\sum_{j\notin U}J_{ij}\eta_j\right|
             \le h_i+\sum_{j\notin U}J_{ij}.
$$
故逐图样的内部协方差不小于 $C_U^+$。对任意内部实线性读数，用条件均值预测的均方误差不超过最优仿射预测。后者的残差矩阵是 $C(h)$ 对外部块取 Schur 补，等于 $Q[U]^{-1}$。最后把全部跨边从零逐渐加回，使用 (1) 的 $Q-B$ 单调性并限制到 $U$，新增的 $D$ 只留下每条跨边的内部对角项，取逆得 (2)。

## 4　无限格上与全部外自旋的最优仿射预测完全一致

在题定临界无限格中，(2) 的**整条比较**仍成立，$Q[U]$ 可同时解释为自由盒精度主子阵的极限，以及无限格下给出全部外自旋的最佳仿射残差的逆。下面只需要临界 Gibbs 态唯一这一已知输入，亦可用题定模型零自发磁化与正负边界夹逼。这里的 Gibbs 态唯一与题面 C 的尺度唯一是两件事。

取趋满的有限自由盒 $F$，记 $Q_F(t)$ 为全盒外场恒等于 $t\ge0$ 时的精度。由 (1) 增加顶点及键的比较，对每个固定有限坐标集 $U$，$Q_F(0)[U]$ 随盒增大而上升。一开始对尚未接入的顶点取独立自旋，旧坐标块不变。由 (2) 的固定正边界下界，精度块有界。记极限为 $Q_*[U]$。令 $R$ 为固定无限格零场律下 $\sigma_U$ 给出全部外自旋的最佳仿射残差协方差。则
$$
                        Q_*[U]^{-1}\preceq R .                      \tag{5}
$$
确实在每个大盒中先用全部外坐标预测，误差不超过任一只用固定有限组坐标的仿射式。取盒极限，再对每个实线性读数取所有这种仿射式的下确界。

反向用**正的均匀场作为正则化**。固定 $0<t\le1$，自由盒协方差满足
$$
                     cI\preceq C_F(t)\preceq t^{-1}I .               \tag{6}
$$
下界给定棋盘的一色后另一色独立，每点条件方差至少 $\operatorname{sech}^2(6\beta_c+1)$，两色分别作下界再平均即得。上界由沿均匀场的[磁化凹性 (2)](matrixghs.md)得
$\sum_j C_F(t)_{ij}=m_i'(t)\le m_i(t)/t\le1/t$，协方差逐项非负，故有算子界。

对任一固定 $t>0$，$C_F(t)_{ij}$ 在固定 $i,j$ 上收敛，因为未截断二点与磁化分别按 GKS 收敛。尾部对每个 $i$，由零场逐项 GHS 上界和零场自由盒比较，
$$
 \sum_{\substack{j\in F\\ |j-i|>r}} C_F(t)_{ij}^2
       \le t^{-1}\sup_{|j-i|>r}G_\infty(j-i)\longrightarrow0 .
$$
这里 $G_\infty$ 是零场临界二点，趋零由[磁滑动上界][input]。故将 $C_F(t)$ 在盒外补单位，得到 $\ell^2$ 上强收敛到某个 $C_\infty(t)$，先对有限支撑列作，再用 (6)。统一正下界给逆也强收敛。无限正场下用全部外自旋的仿射残差 $R_t$ 因此等于
$(C_\infty(t)^{-1}[U])^{-1}$。也可直接用 (6) 将有限预测系数完备化，在 $\ell^2$ 中对外分量作 Schur 补。由 (1) 或矩阵场序，$Q_F(0)\preceq Q_F(t)$，故
$$
                   Q_*[U]^{-1}\succeq R_t .                         \tag{7}
$$

最后需要 $R_t\to R$，不能直接交换预测的下确界和弱收敛。给定内部系数 $b$，记
$$
 \mathcal E_t(v)=\langle v,C_\infty(t)v\rangle,\qquad
           b^\top R_t b=\min_{v|_U=b}\mathcal E_t(v).
$$
矩阵场序使 $\mathcal E_t$ 随 $t\downarrow0$ 单调增加。其在有限支撑列上的极限就是零场真协方差型，由临界 Gibbs 唯一性。设 $v_t$ 是最优列，由 (6) 和只取 $U$ 内系数的竞争者可知 $\ell^2$ 一致有界。取弱聚点 $v$，固定 $s>0$ 用弱下半连续性，得
$$
       \sup_{s>0,\ s\le1}\mathcal E_s(v)
                     \le\lim_{t\downarrow0} b^\top R_t b .
$$
为了保证左边仍不小于 $b^\top R b$，需证明可以在极限型中用有限支撑列逼近 $v$。正场自由盒的无限体积极限平移不变，因固定有限自旋积的均值由 GKS 等于所有有限盒上的上确界。故 $C_\infty(t)$ 是 Fourier 乘子 $c_t(p)$。沿 $t=1/n$ 的极限 $c_0(p)$ 满足 $c_0\ge c$ 且对规范 Haar 测度有 $\int c_0=1$，由单调收敛和单点零场方差。于是极限型就是 $L^2(c_0\,dp)$ 范数平方。三角多项式在该空间稠密，且由 $c_0\ge c$，各指定的有限坐标同时收敛。减去趋零的有限坐标误差即可保持 $v|_U=b$。因此左边至少为 $b^\top R b$，反向不等式用固定有限预测式立得。结合 (5)、(7) 即得识别。

在无限格直接给定外部，Gibbs 分隔给 (2) 前两项。后两项可用自由盒的结论取极限。此证明还给出 $Q_*[U]$ 等于零场乘子 $1/c_0$ 的主子阵，未要求临界协方差本身为有界算子。结论只涉及磁线性预测；[直缝稿](halfstratum.md)的 $W$ 是非线性的有号读数，其误差仍未由此估计。

[input]: ../../20261212-ising-cft-independent/input.md
