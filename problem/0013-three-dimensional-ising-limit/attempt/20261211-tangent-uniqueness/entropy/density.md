# 协方差白化以后，任意固定信噪比的完整观测密度强收敛

设 $G$ 为三维最近邻临界 Ising 无限自由态的二点函数。取题面的高斯参考窗 $\psi$，以 $b_R>0$ 使 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$ 满足 $E X_R(\psi)^2=1$。以下使用[非高斯子列稿的全尺度二点比较][scale]。在任一固定有界立方 $D$ 内取
$$
 S_R(z)=R^3 b_R\sigma_{\lfloor Rz\rfloor},\qquad
 A_R(z,z')=E S_R(z)S_R(z').
$$
令 $W$ 为实 $L^2(D)$ 上的独立单位白噪声，$\gamma$ 为其律，$\lambda>0$ 为任意固定数。观察全部坐标
$$
 Y_R=W+\sqrt\lambda S_R,\qquad
 U_R=(I+\lambda A_R)^{-1/2}Y_R .
$$
算子直接在测试函数上作用。有限 $R$ 时只有有限维坐标改变。记 $L_R=d\mathcal L(U_R)/d\gamma$。

**定理。** 若原场沿一列实际半径在场律和混合矩上趋于 $X$，则在整个同一列上有
$$
 \|L_R-L_X\|_{1+\epsilon}+
 \|L_R^{-1}-L_X^{-1}\|_{\epsilon}\ \longrightarrow0 ,                 \tag{1}
$$
其中 $\epsilon>0$ 可依 $D,\lambda$ 而与所取半径列无关。小于一次的幂按绝对值幂积分趋零理解。$L_X$ 是以 $X$ 和其实际协方差 $A$ 替换 $S_R,A_R$ 后同一白化观测的密度，$\gamma$ 几乎处处严格正。两方向相对熵同时收敛，$\log L_R\to\log L_X$ 在每个有限 $L^q(\gamma)$ 中成立。定理允许 $\operatorname{tr} A_R^2\to\infty$。尤其把二点引起的全部仪器校正做完后，高阶关联没有在越来越高的测量分辨率留下额外的相对熵。

此前的[带噪场局部等价性][equiv]处理有限分辨率极限后场与匹配高斯律的比较，[共同观测核][prior]在 $\sum_{|x|_\infty\le R}G(x)^2\lesssim\chi_R^2/R^3$ 的两条序列上采用足够弱的信号。[层状配对界][cut]已证明原模型所有固定偶数阶 $n\ge4$ 连通核的局部强 $L^2$ 收敛。下文独立推导所需的强收敛，并证明同一高斯空间内全部非线性观测的 (1)。[选择判据](selector.md)另用较弱信号并调整附加噪声，使协方差不同的候选律也能放在一起检验。

## 有限维估计

取任意有限个原格点。设 $S_i=c_i\sigma_i$，$c_i\ge0$，$K=E SS^\top$，$H=I+K$，$M=\|K\|_{\rm op}$，$T=\operatorname{tr}K^3$。记 $P$ 为 $Y=Z+S$ 的律，$Z$ 为独立标准高斯向量，$\Gamma=N(0,H)$，$F=\log(dP/d\Gamma)$。以下常数只用 $M,T$ 的上界。$S$ 在观测 $\sqrt t S+Z$ 后的条件协方差记为 $C_t$，$C_1=C(Y)$。由于每个 $S_i^2$ 确定，后验恰是原 Ising 系统施加确定实外场的结果。[Ding–Song–Sun 的比较][DSS]和 FKG 给逐项 $0\le C_t\le K$，在无限体积也可先耗尽有限盒传递。

有精确公式和逐项上界
$$
 \frac d{dt} E C_t=-E C_t^2,\qquad
 0\le K-E C_1\le K^2,\qquad
 \nabla^2 F=C(Y)-KH^{-1}.                                              \tag{2}
$$
第一式可在时间 $t$ 以后再观察 $\sqrt{\delta}S+Z'$，信噪比相加。对固定先验，新增观测使后验均值相对原均值的首项为 $\sqrt{\delta}\,C_t Z'$，在均方中的余量为 $O(\delta)$。这是有限取值下对高斯平移密度直接作 Taylor 展开，后验均值对自然参数的一、二阶导数为协方差及三点累积量，按固定坐标界一致有界。用全协方差公式即给第一式，右端随 $t$ 连续。第二式逐项积分，第三式对高斯混合密度直接求导。若只有坐标 $j$ 增加信噪比，第一式的右侧改为 $-E[C_t(\cdot,j)C_t(j,\cdot)]$。

将后验均值与线性预测 $KH^{-1}Y$ 作差得到 $\nabla F$。以 $S$ 为目标的最小均方误差分解和 (2) 给
$$
 I_F:=E_P|\nabla F|^2=\operatorname{tr}(KH^{-1}-E C_1)
       \le\operatorname{tr}(K^3H^{-1})\le T,\qquad
 \|\nabla^2 F\|_{\rm op}\le 2M .                                      \tag{3}
$$
这里第二式用了逐项绝对值比较。第一式的迹只需 (2) 的对角条目。高斯对数 Sobolev 不等式也给 $E_P F\le(1+M)T/2$。或者直接把观测信噪从 0 积到 1，实际信息与高斯信息的差为
$$
 E_P F=\frac12\int_0^1
 \operatorname{tr}\{K(I+tK)^{-1}-E C_t\}\,dt\le T/6 .                \tag{4}
$$
此处[高斯信道 I–MMSE 公式][mmse]也可由新增观测计算，固定有界信号在剂量 $\delta$ 时与报告的互信息为 $\delta\operatorname{tr}\operatorname{Cov}(S)/2+O(\delta^2)$。对中心信号，相对纯噪声的熵余量至多 $\chi^2=E e^{\delta S\cdot S'}-1=O(\delta^2)$，$S'$ 为独立副本，这也给出该计算。

### 与实际维数无关的密度幂界

$P$ 满足常数 $e^{2M}$ 的 Poincaré 不等式和相应的高斯 Lipschitz 集中。为见这一点，取 $0\le t\le1$，令 $b(y)=E[S e^{y\cdot S}]/E[e^{y\cdot S}]$。观测过程 $V_t=tS+B_t$ 在自身过滤下有漂移 $b(V_t)$。确实条件于 $S$ 的整段路径相对布朗运动密度为 $e^{V_t\cdot S-t|S|^2/2}$，$|S|^2$ 确定。减去漂移积分后是连续鞅，其二次变差为 $tI$，故为标准布朗运动。导数 $Db$ 是任意实场下的条件协方差，算子范数至多 $M$。因此 $V_1$ 是以 $e^M$ 为 Lipschitz 常数的标准高斯输入映射的分布极限。具体地，Euler 递推的每步输入为新的标准向量乘 $\sqrt{\delta}$，旧差最多放大 $1+M\delta$，Cauchy–Schwarz 给所称常数。逐固定维数令步长趋零，由全局 Lipschitz 性收敛，也可直接在积分方程中用布朗路径一致连续性和 Grönwall。标准高斯 Poincaré 与 Lipschitz 集中先传给光滑有界测试及到闭集的距离，再截断延拓。对概率至少 $1/2$ 的闭集 $E$，距离均值由 Poincaré 和零点概率给出上界 $\sqrt2 e^M$，故有高斯尾。

由 $E_P F^-\le1/e$ 及 (3)–(4)，可取只依 $M,T$ 上界的 $B$ 使
$$
 E=\{y: |F(y)|+|\nabla F(y)|\le B\},\quad
 P(E)\ge1/2,\quad\Gamma(E)\ge e^{-B}/2 .
$$
由 (3)，$|F(y)|\le B+B d(y,E)+M d(y,E)^2$。在 $P$ 和 $\Gamma$ 下分别应用距离集中，得到某个 $\epsilon_0>0$ 的一致界
$$
 E_\Gamma e^{(1+\epsilon_0)F}+E_\Gamma e^{-\epsilon_0 F}\le C.        \tag{5}
$$
第一项用 $E_P e^{\epsilon_0 F}$。当 $M$ 足够小时可使 $\epsilon_0\ge1$，因为距离集中指数中的二次系数在 $M\downarrow0$ 时有正下界，而 $F$ 的二次系数至多 $M$。$T$ 影响常数，不影响是否能取此幂。

## 所有阶 Wick 核在近对角处的一致控制

按与 $D$ 相交的每个格胞的 $L^2$ 单位指示取坐标。为接回题面，取 $c_i=\sqrt\lambda R^3 b_R |D_i|^{1/2}$，$D_i=D\cap R^{-1}(i+[0,1)^3)$；体积为零的格胞去掉。此时 $K$ 正是 $\lambda A_R$ 的矩阵。由 $b_R^2\asymp (R^3\chi_R)^{-1}$ 和[全宽尺度估计][scale]，对某个 $1<p<2$，
$$
 0\le A_R(z,z')\le C_D |z-z'|^{-p}
 \quad(z\ne z'),\qquad
 \sup_R(\|K\|_{\rm op}+\operatorname{tr}K^3)<\infty.                 \tag{6}
$$
第二项可直接积分三角形。三边长度按最短边 $r$、最长边 $s$ 分二幂组，另边与 $s$ 可比，固定首点后每组积分至多 $C r^{3-p}s^{3-2p}$，对 $r\lesssim s\lesssim1$ 可和，固定较大壳并入常数。这也说明限制一条边长至 $O(\delta)$ 时积分一致趋零。两点格胞核沿场收敛列在离开对角的满测度集点态收敛，见下文；小距部分行和由 (6) 按 $\delta^{3-p}$ 控制，故 $A_R\to A$ 依算子范数成立。

下列近对角证明可由[全阶强收敛][cut]直接替换。保留这一证明是为了给出只用二点后验、物理盒和任意实场比较的不等式。先把 $\lambda$ 固定得充分小，使 (5) 给 $E_\Gamma e^{2F}\le C$。以 $I$ 表直径 $O(\delta)$ 的物理小盒内的格胞指标，$v_I=\sum_{i\in I}|D_i|$，$P_I$ 是对应的坐标投影。格胞可按中心归属分组，下面对 $R\delta\ge1$ 使用常数倍扩盒。记 $D_F=\nabla^2 F$，$g=\nabla F$。由 (2) 逐项
$$
 E_P(K-C)_{ij}^2\le K_{ij}(K^2)_{ij},\qquad
 D_F=-(K-C)+K^2H^{-1}.
$$
又 $\sum_j[(K^2H^{-1})_{ij}]^2\le M(K^3)_{ii}$，且 $\sum_{i\in I}(K^3)_{ii}\le C v_I$。由此以及 $E_Pg=0$、Poincaré 不等式，
$$
 E_P\|P_I D_F\|_{\rm HS}^2+E_P|P_I g|^2\le C v_I,\qquad
 \|P_I D_F\|_{\rm op}^2\le C\|P_I K\|_{\rm op}^2\le C\delta^{3-p}.     \tag{7}
$$
最后一项先以逐项 $C\le K$ 和 $KH^{-1}=K\cdot H^{-1}$ 控制，再用 $\|P_I K\|^2\le M\|P_I K P_I\|$。对 $|P_I g|^2$ 再用 Poincaré 得
$$
 E_P |P_I g|^4\le C(v_I^2+\delta^{3-p}v_I).
$$
全盒同样给 $E_P|g|^4\le C$。用有限重叠的 $O(\delta)$ 盒覆盖所有间距 $\le\delta$ 的指标对，使 $\sum_I v_I\le C_D$。配合三角形限制估计，对 Hessian 中的确定项作以下分解，避免要求平方迹有界
$$
 \|P_I K^2H^{-1}P_I\|_{\rm HS}^2
 \le \|P_I K^{1/2}\|_{\rm op}^2\,
                    \|K^{3/2} H^{-1}P_I\|_{\rm HS}^2
 \le C\delta^{3-p}v_I .
$$
因此 $T_F=D_F+gg^\top$ 满足
$$
 \lim_{\delta\downarrow0}\limsup_R
       \sum_I E_P\|P_I T_F P_I\|_{\rm HS}^2=0 .
$$
此式对 $H T_F H$ 亦成立。展开 $H=I+K$，一头有 $K$ 立即多出 $\|P_I K\|_{\rm op}^2$，另一头 $\sum_I E_P\|T_F P_I\|_{\rm HS}^2$ 或 $\sum_I E_P\|T_F K P_I\|_{\rm HS}^2$ 均由重叠次数和全盒 $E_P\|T_F\|_{\rm HS}^2$ 控制。

令 $:Y^{\otimes n}:_H$ 由 $e^{t\cdot Y-t^\top Ht/2}$ 在零点求导定义，$W_n=E_P :Y^{\otimes n}:_H$。前两槽作高斯分部积分得
$$
 (W_n)_{ij\mathbf k}
   = E_P\!\left[(H T_F H)_{ij}:Y_{\mathbf k}:_H\right].              \tag{8}
$$
这可由两次对 $e^F$ 求导验证。对余下 $n-2$ 槽，与任一 Hilbert 范数一的张量收缩。所得 Wick 多项式的 $\Gamma$ 下四次范数至多 $C_{n,M}$，由高斯 Wick 配对和 Cauchy–Schwarz，或定阶高斯超收缩。由 (5) 这个多项式在 $P$ 下二次范数也一致有界。对 (8) 用 Cauchy–Schwarz 可得
$$
 \sum_{\mathbf k}|(W_n)_{ij\mathbf k}|^2\le C_{n,M,T} E_P |(H T_F H)_{ij}|^2.
$$
因而对任意一对指定槽，格胞张量在两点距 $\le\delta$ 区域的平方积分一致趋零。该结论可移除近对角处的任意多个碰撞。这里 $W_n$ 的生成函数也等于 $E e^{t\cdot S-t^\top Kt/2}$，故对任意固定 $\lambda$，它只是上述小强度张量乘 $\lambda^{n/2}$ 相应倍数。

给出离开碰撞集的核识别。各轴投影均两两分离的构形占满测度。在其足够小的邻域，依某轴排序后可将任一非空真后缀同前组分开反射。把前组和后组从两个相距至少 $c R$、与插入点也相距至少 $c R$ 的平面作转移，矩等于 $\langle A,T^l B\rangle$，$T$ 是正自伴收缩，$l\ge cR$。归一后 $\|A\|,\|B\|$ 均有界，因为反射平方是两两分离的自旋矩，可用 Wick 上界及 (6)。后缀平移一格只改幂次，$\|T^{l-1}(I-T)\|\le C/l$。相邻两个后缀取反向移动即可单移任一插入，全体平移不改变矩。正转移表示也可由有限横截面圆柱上的对称铁磁转移先作恒等式，再以零场唯一性耗尽。这样在每一轴得到局部渐近等度连续性。[原格传递证明][transfer]说明了该操作的有序构形域。用格胞平均替代固定光滑窗时误差为 $O_f(R^{-1})$，由普通 Wick 界及绝对权二矩控制。分布矩收敛因而唯一确定该域上的极限。

$W_n$ 的格胞核是原格矩与有限多项二点配对的组合；在所有点距至少 $\delta$ 时，这些项一致有界，几乎处处收敛。与 (8) 的近对角估计合并，得到每个固定 $W_n$ 在 $L^2(D^n)$ 上强收敛。其对数生成函数从四次开始，逐次取对数只用张量积和有限求和，故每个固定 $n\ge4$ 的原连通矩核同样强收敛。

## 撤去全阶截断

将 $K$ 视为 $L^2(D)$ 中延拓为零的格胞矩阵，$H=I+K$。相对标准白噪声的第 $n$ 阶 Hermite 系数张量（按 Wick 测试期望归一）是
$$
                         (H^{-1/2})^{\otimes n} W_n .
$$
由 (6) 和上一节，它沿所给子列逐阶强收敛。现说明即使 $M$ 很大，仍能恢复整个密度。

取 $1<p_0<2$ 使 (5) 给一致 $L^{p_0}(\gamma)$ 界。记 $Q_n$ 为第 $n$ 阶高斯混沌投影，$P_z$ 为在该阶乘 $e^{-nz}$ 的算子。对充分大的正实 $s$，$P_s$ 将 $L^{p_0}$ 连续地送入 $L^2$，且混沌平方尾一致趋零。为具体起见，选偶数 $2k\ge p_0/(p_0-1)$。对任一第 $n$ 阶多项式 $A$，
$\|A\|_{2k}\le C_k^n\|A\|_2$：用 Wick 展开 $2k$ 份同一对称张量的乘积，任何配对都不在单张量内连边，逐个合并张量并在公共指标上作 Cauchy–Schwarz，一项至多为单张量范数的 $2k$ 次方。项数至多 $(2kn-1)!!$，而单张量范数等于 $\|A\|_2/\sqrt{n!}$，故有上述指数上界。对偶给 $\|Q_n L_R\|_2\le C_k^n\|L_R\|_{p_0}$。逐阶收敛和几何尾因而给出所有充分大 $s$ 时 $P_s L_R$ 在 $L^2$ 中收敛。

为把它推至任意 $s>0$，这里补上所用的有界全纯性。在有限坐标多项式上写 $N=\sum_j(-\partial_j^2+y_j\partial_j)$。对 $u=P_{r e^{i\theta}} f$ 微分 $\int (|u|^2+d)^{p_0/2}d\gamma$，$d>0$。由 $\partial_r u=-e^{i\theta}Nu$ 和高斯分部积分，所得为 $-p_0$ 乘以下列量的积分
$$
 \operatorname{Re}\sum_j e^{i\theta}(\partial_j u)
     \partial_j\{(|u|^2+d)^{p_0/2-1}\bar u\}.
$$
在每一点把 $u$ 旋成正实数，令同相位旋转的导数为 $a+ib$。去掉正因子后，括号的实部是 $\alpha a^2+b^2$，虚部绝对值至多 $(1-\alpha)|ab|$，其中 $\alpha=1+(p_0-2)|u|^2/(|u|^2+d)\in[p_0-1,1]$。故当 $|\theta|$ 充分小时积分非负。令 $d\downarrow0$ 得 $\|P_z\|_{p_0\to p_0}\le1$ 于一个开扇区，有限坐标多项式稠密把全纯收缩延拓给整个空间，且在正实轴为通常的 Mehler 算子。

若某个 $s_0>0$ 时 $P_{s_0}L_R$ 在 $L^{p_0}$ 不构成 Cauchy 列，选两条子列及对偶单位向量 $\ell_j$ 使差被检出。标量函数
$\ell_j(P_z(L_{R_j}-L_{S_j}))$ 在同一扇区一致有界全纯，在每个充分大的 $s$ 趋零。取正规族子列及用解析唯一性即与在 $s_0$ 的检出矛盾。故任意正时刻均收敛。

最后由 (3)
$$
 \int|\nabla\sqrt{L_R}|^2d\gamma\le (1+M)T/4 .
$$
若 $Z,Z'$ 具有同一标准高斯律且相关算子为 $e^{-s}I$，则
$$
 \|P_s L_R-L_R\|_1
 \le E|L_R(Z)-L_R(Z')|
 \le 2\left(2s\int|\nabla\sqrt{L_R}|^2d\gamma\right)^{1/2}.
$$
末式把平方根差用 Hermite 展开，使用 $1-e^{-sn}\le sn$。因此原密度本身在 $L^1$ 强收敛。固定测试向量压缩后，白化矩阵的算子收敛和场二矩统一上界识别出极限恰为 $L_X$；$L^2(D)$ 测试可由光滑窗逼近。由 (5)、Fatou 和一致可积性，减小 $\epsilon$ 即得 (1)，连同两种相对熵和对数的结论。

## 互信息中没有额外的短距项

设 $D_1,D_2$ 为相邻或分离的两个开立方体，格胞在两边按不交集合分配，令 $A_{ij}$ 表 $A_R$ 的对应块，$H_i=I+\lambda A_{ii}$。不白化的 $Y_R$ 在两边的互信息等于
$$
 -\frac12\log\det(I-B_R^*B_R)
 + E_\gamma L_R\log L_R
 -\sum_{i=1}^2 E_\gamma L_{i,R}\log L_{i,R},
 \qquad B_R=\lambda H_1^{-1/2} A_{12}H_2^{-1/2}.                  \tag{9}
$$
$L_R$ 用两盒联合，$L_{i,R}$ 用各自盒。公式是熵相对同协方差高斯的分解，未白化看到的真实相关仍在行列式中。交叉块依 Hilbert–Schmidt 范数收敛：由 (6) 和界面几何，跨盒距离 $\le\delta$ 的平方积分为 $O(\delta^{4-2p})$，极限次序下格胞边缘不影响估计。由 $I+\lambda A_R\ge I$ 及统一算子上界，$\|B_R\|$ 与 1 严格隔开，故行列式收敛。另三项由 (1) 收敛；有限个彼此不交盒的并同理。

连续极限的互信息也有同一公式。分别在每个盒取前 $n$ 个固定正交基坐标，有限压缩的非高斯熵增至完整记录的对应熵，因这是相对于同一对概率律的逐步观测。对应交叉块仍依 Hilbert–Schmidt 收敛，因各对角块有限压缩后在整个空间上有界强收敛，逆平方根也如此。互信息本身由递增坐标取极限。由此 (9) 证明两块之间的完整互信息沿每条场收敛列都收敛到实际连续场的相同信息量，没有残留在测量分辨率随格距增长才看见的项。单盒对纯白噪声的相对熵不会自动有此性质。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[DSS]: https://arxiv.org/abs/2107.09243
[mmse]: https://arxiv.org/abs/cs/0412108
[cut]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/connected-matching-cut.md
[transfer]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/sparse-noisy-field.md
[equiv]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/gaussian-sparse-pair-limit.md
[prior]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/overlap-contact.md
