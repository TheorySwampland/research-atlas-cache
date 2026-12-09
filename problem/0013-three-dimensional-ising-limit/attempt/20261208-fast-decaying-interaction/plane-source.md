# 原磁源在分隔面上需要多宽的窗口

设 $g(r)=\langle\sigma_0\sigma_{r e_1}\rangle$ 是原三维最近邻临界自由态的轴两点，$D(r)=g(2r)/g(r)$ 是原轴倍尺比，$r\geq1$ 为整数。$P=\{x_1=0\}$ 是两枚原自旋 $X=\sigma_{r e_1}$ 和 $X'=\sigma_{-r e_1}$ 之间的格点面。以下估计每一层都对同一个原态成立。精确消去其他变量时，只要所用面自旋及原磁源一起传递，相关的联合矩保持原值。

在需要排除的分支 $p_*=\liminf_{r\to\infty}[-\log g(r)]/\log r\geq3/2$，取任意 $\delta>0$。在距离 $r=2^j$ 读取面上半宽 $W=\lceil r^{2+\delta}\rceil$ 的正方形，原磁源的最佳窗口预测可以重建 $g(2r)$，相对损失至多为 $C_\delta r^{-\delta/2}$。其对数损失在全部二幂尺度可和。另一方面，若每一步只能查询 $M_j$ 枚面自旋，在一组正下密度尺度上，保住固定磁性份额所需的期望查询数至少为 $c_\eta 2^{(3/2-\eta)j}$，$\eta>0$ 任意固定。这也适用于按已见自旋自适应选点。两个结果分别给出充分窗口和必要读数，尚有空间缩小其间的差距。

## 分隔面的原源

用 $\mathcal F_A$ 记观察集合 $A\subset P$ 上全部自旋所得的信息，定义 $m_{r,A}=E[X\mid\mathcal F_A]$，$m_r=E[X\mid\mathcal F_P]$。整面传递的原两点与有限窗口的投影损失为

$$
g(2r)=E[m_r^2],\qquad
g(2r)-E[m_{r,A}^2]=E[(m_r-m_{r,A})^2]. \tag{P1}
$$

在对称自由盒中，给定整个分隔面后，两侧独立且为镜像。为核实无限体积的第一式，取关于 $P$ 对称的盒 $\Lambda_L$，含 $X,X'$。在盒中固定取样于原态的面配置 $\eta$，盒外其余取全正或全负，记此时 $X$ 的两个均值为 $F_L^+(\eta),F_L^-(\eta)$。它们也是镜像点 $X'$ 的两端均值。给定真实全平面自旋后再给定真实盒外自旋，有限图两侧独立，且二者的条件均值均落在 $[F_L^-(\eta),F_L^+(\eta)]$ 内。$m_r$ 也落在该区间。两条件均值的积与 $m_r^2$ 之差绝对值至多为两倍区间宽。

$F_L^\pm$ 随面自旋增大。由铁磁单调性，原态在盒内的面边缘律夹在盒外全负、全正两律之间，故 $E[F_L^+-F_L^-]\leq\langle X\rangle_{\Lambda_L}^+-\langle X\rangle_{\Lambda_L}^-$。最近邻三维临界态唯一，右端随 $L\to\infty$ 趋零。这证明第一式。第二式由条件期望的正交投影性质给出。[临界唯一性](https://arxiv.org/abs/1311.1937)

## 逐枚揭示的平方误差

记 $G(x,u)=\langle\sigma_x\sigma_u\rangle$，$x=re_1$。任意给定有限枚此前面自旋及其符号后，再揭示另一枚 $\sigma_u$。将 $\sigma_u$ 取正、取负所得 $X$ 条件均值之差属于 $[0,2G(x,u)]$。下端由铁磁单调性得到。上端在有限自由盒由 Ding–Song–Sun 定理 1.1 给出。此前面自旋等于在相应位置施加固定符号的无穷外场。定理把翻转 $u$ 造成的均值差控制在没有此前外场时的均值差，后者由零场翻号对称恰等于 $2G_\Lambda(x,u)$。固定有限钉值事件有正概率，自由盒增至全格可直接取其条件均值的极限。[Ding–Song–Sun，定理 1.1 及式 (3.2) 后的单点应用](https://arxiv.org/pdf/2107.09243#page=2)

对预先固定的有限 $A$，也有一个只用 GHS 的逐配置估计。把均值夹在 $A$ 全正和全负钉值的均值之间。非负外场下，GHS 使本站磁化对其他站加场的响应随背景场递减。依次把各站场从零增至无穷，每次增量至多为单独钉正该站的均值 $G(x,u)$。故 $\|m_{r,A}\|_\infty\leq\sum_{u\in A}G(x,u)$。下面用任意符号硬钉的单点比较，把平方平均的代价改成单点响应平方的和。[GHS 不等式，Lebowitz](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf)

令 $p$ 为下一枚自旋取正的条件概率。一次揭示给条件均值鞅增加的条件方差为 $p(1-p)$ 乘上述均值差的平方，至多为 $G(x,u)^2$。把 $A$ 先揭示，再逐枚揭示 $B\setminus A$，鞅增量正交，得到

$$
0\leq E[m_{r,B}^2]-E[m_{r,A}^2]
\leq \sum_{u\in B\setminus A}G(x,u)^2,\qquad A\subset B\subset P. \tag{P2}
$$

有限集合的结论通过 $L^2$ 鞅收敛推至可数集合。例如先固定有限个 $B\setminus A$ 中的站，再以有限集合逼近 $A$，最后扩大这组新增站。取 $B=P$ 就控制了窗口外**全部**未读自旋对原磁预测的损失。

若算法只根据已经揭示的符号和独立初始随机数选择下一枚自旋，可将选择、已见符号和随机数共同记入查询记录 $\mathcal H$。每次给定记录，既往信息只钉住已读站，下一站已确定。对停时截断后使用相同的鞅，再送截断级数至无穷。若 $M$ 是实际读取的不同站数，得

$$
E[E[X\mid\mathcal H]^2]\leq E\sum_{u\ {\rm 已读}}G(x,u)^2
\leq E[M]\,g(r)^2. \tag{P3}
$$

最后一步用横向坐标的 Messager–Miracle-Solé 单调性 $G(x,u)\leq g(r)$。平方损失对任意基于记录的非线性估计都至少为 $g(2r)-E[E[X\mid\mathcal H]^2]$，因为记录是整面自旋和独立随机数的函数。若选择哪一站时另外看到未读面自旋的信息，(P3) 的鞅前提需要重新核实。[格点两点的坐标单调性](https://www.unige.ch/~duminil/publi/20194dising.pdf#page=21)

## 整面截窗的绝对可和误差

取 $A_W=\{u\in P:\|u\|_\infty\leq W\}$，$\widehat g_W(2r)=E[m_{r,A_W}^2]$。令 $W\geq r$。横轴对称及坐标单调性给 $G(x,u)\leq g(\max(r,\|u\|_\infty))$。在 $p_*\geq3/2$ 分支，对任意 $0<\eta<1/2$ 有 $g(n)\leq C_\eta n^{-3/2+\eta}$。在 $\|u\|_\infty=k$ 的面环上有 $8k$ 枚自旋，故 (P1)–(P2) 给出

$$
0\leq g(2r)-\widehat g_W(2r)
\leq 8\sum_{k>W} k\,g(k)^2
\leq C_\eta W^{-1+2\eta}. \tag{P4}
$$

用原临界态 $g(2r)\geq c r^{-2}$，得到相对误差 $C_\eta r^2 W^{-1+2\eta}$。取 $W=\lceil r^{2+\delta}\rceil$，再取 $0<\eta\leq\delta/[4(2+\delta)]$ 即得开头的估计。窗口内有横向原点，因而 $\widehat g_W(2r)\geq g(r)^2>0$。对相对误差小于 $1/2$ 的大尺度用 $-\log(1-v)\leq2v$，小尺度只有有限项。令 $r_j=2^j,\ W_j=\lceil r_j^{2+\delta}\rceil$，便有

$$
\sum_{j\geq0}\left|\log\frac{\widehat g_{W_j}(2r_j)}{g(2r_j)}\right|<\infty . \tag{P5}
$$

原轴多项式下界见[临界两点界，定理 4.3](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf#page=14)。

若把每个距离上的截窗估计同时用在两个相邻倍尺比上，令 $\widehat g(1)=g(1)$、$\widehat g(2r_j)=\widehat g_{W_j}(2r_j)$，$\widehat D(r_j)=\widehat g(2r_j)/\widehat g(r_j)$。由相邻两项之差的绝对值上界，$\sum_j|\log(\widehat D(r_j)/D(r_j))|$ 至多为 (P5) 左端的两倍。此处 $\widehat g_W$ 需要真实临界联合律在 $\{x\}\cup A_W$ 上的有限边缘分布。解出该分布、以简化的铁磁作用替换它以及对此替换的累计估计，仍是独立的工作。(P5) 只支付沿每次完整消元传下来的原磁源的空间截窗误差。

## 保幅所需的面自旋数

在 $r_j=2^j$ 令 $g_j=g(r_j)$，$D_j=g_{j+1}/g_j$，$M_j$ 为该尺度的查询数，$Q_j=E[E[X\mid\mathcal H_j]^2]/g_{j+1}$ 为查询记录最多可保留的原预测能量份额。由 (P3)，

$$
Q_j\leq \min\big(1,\ E[M_j]\,g_j/D_j\big). \tag{P6}
$$

原临界态满足 $c r^{-2}\leq g(r)\leq C r^{-1}$。$0<D_j\leq1$，且 $\sum_{j<N}-\log_2 D_j=\log_2(g_0/g_N)\leq 2N+O(1)$。给定 $b>2$，好尺度 $D_j\geq2^{-b}$ 的下密度至少为 $1-2/b$。欲在每个好尺度保住同一个固定能量份额 $\rho>0$，需 $E[M_j]\geq \rho 2^{-b}/g_j\geq c_{b,\rho}2^j$。在 $p_*\geq3/2$ 分支，同一界提高为 $c_{b,\rho,\eta}2^{(3/2-\eta)j}$。这些要求对局部窗口内任意联合函数都成立。

若每步以真实短距 $g_j$ 为分母，以查询记录的预测能量为长距分子，该倍尺比为 $Q_jD_j$。所有 $Q_j>0$ 时，对 (P6) 取对数并连加，得

$$
\sum_{j<N}-\log Q_j
\geq -\sum_{j<N}\log E[M_j]-\sum_{j<N}\log g_j+\log(g_N/g_0). \tag{P7}
$$

若某个 $Q_j=0$，该步对数损失已发散。若 $1\leq E[M_j]\leq C 2^{\alpha j}$ 且 $\alpha<1$，右端至少为 $(1-\alpha)(\log 2)N(N-1)/2-O(N)$。在 $p_*\geq3/2$ 分支，对每个 $\alpha<3/2$ 和 $0<\eta<3/2-\alpha$，系数中的 $1-\alpha$ 可换成 $3/2-\eta-\alpha$。这算出了逐步重建长距预测自身的损失。若把相邻尺度已损失的两个预测值相除，它们可以共同漂移，倍尺比的误差须从相应比值单独计算。

## 线性宽尾的有效面积

对确定的实权 $w=(w_u)_{u\in P}$、$0<\|w\|_2\leq\|w\|_1<\infty$，令 $Y=\sum_u w_u\sigma_u$。其一维线性张成对 $m_r$ 的投影能量等于 $\langle XY\rangle^2/\langle Y^2\rangle$。分子至多为 $\|w\|_1^2 g(r)^2$。将原立方格按奇偶分成两色，固定某一色后，另一色的自旋条件独立且条件方差至少 $\operatorname{sech}^2(6\beta_c)$。对两色分别用全方差公式，得 $\langle Y^2\rangle\geq\frac{1}{2}\operatorname{sech}^2(6\beta_c)\|w\|_2^2$，先取有限支撑后取极限即可。于是线性投影的能量份额至多为

$$
2\cosh^2(6\beta_c)\,\frac{\|w\|_1^2}{\|w\|_2^2}\,\frac{g(r)}{D(r)} .
$$

对[横向乘积指数核](decimation.md) $w=P_q$，$\|w\|_1=1$，有效面积 $\|w\|_1^2/\|w\|_2^2=[(1+q)^3/((1-q)(1+q^2))]^2$。它随衰减长度 $\ell=-1/\log q$ 增大而与 $\ell^2$ 同阶。在上述好尺度上，单个归一化宽尾读数线性传递固定份额要求 $\ell^2\gtrsim1/g(r)$。这一结论关乎该线性磁源，任意读取全平面自旋后再对加权和施以非线性函数是另一种信息约束。

## 在自由盒中读取原两点

同一揭示证明适用于任意确定的有限站集。取含 $x,y$ 的有限盒 $\Lambda$，$B$ 是盒外与盒内存在原最近邻边的边界站集合。给定 $B$，盒内为带确定外场的铁磁 Ising 模型。Ding–Song–Sun 推论 1.3 将每一种这样的条件截断两点控制在盒内零场自由两点 $G_{\Lambda}^{\rm f}(x,y)$ 之下。全协方差公式中剩下的一项为 $E[E[\sigma_x\mid\mathcal F_B]E[\sigma_y\mid\mathcal F_B]]$。对两因子用 (P2) 的揭示证明及 Cauchy–Schwarz，结合自由两点的铁磁域单调性得到

$$
0\leq G(x,y)-G_{\Lambda}^{\rm f}(x,y)
\leq
\left(\sum_{u\in B}G(x,u)^2\sum_{u\in B}G(y,u)^2\right)^{1/2}. \tag{P8}
$$

这一步利用的是原最近邻图的几何分隔。跨越 $B$ 的新长键须另行计费。[任意符号外场下的截断两点界，推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)

若 $x,y$ 到边界集合 $B$ 的 $\ell^\infty$ 距离均至少为 $L$，且 $|B|\leq C L^2$，则在 $p_*\geq3/2$ 分支，(P8) 右端至多为 $C_\eta L^{-1+2\eta}$。给定 $r=r_j=2^j$，取 $H_j=2r\lceil r^{1+\delta}\rceil$，用同一原自由盒

$$
\Lambda_j=([-H_j,2r+H_j]\times[-H_j,H_j]^2)\cap\mathbb Z^3
$$

读取分子 $g_{j,\mathrm f}(2r)=G_{\Lambda_j}^{\rm f}(0,2re_1)$ 与分母 $g_{j,\mathrm f}(r)=G_{\Lambda_j}^{\rm f}(0,re_1)$。轴向两端都是 $2r$ 的整数倍，所以可以从同一细盒连续消元直至间隔 $2^j$ 或 $2^{j+1}$ 的保留格。后一种选择须把间距 $r$ 的中间原磁源随权重求和。三枚源离边界至少 $H_j$，边界站数为 $O(H_j^2)$。对 $s=r,2r$ 同用 (P8)、$g(s)\geq c r^{-2}$ 和 (P4) 后同一 $\eta$，有

$$
0\leq 1-\frac{g_{j,\mathrm f}(s)}{g(s)}
\leq C_\delta r^{-\delta/2},\qquad
\sum_{j\geq0}\left|\log\frac{g_{j,\mathrm f}(2r_j)/g_{j,\mathrm f}(r_j)}{D(r_j)}\right|<\infty .
$$

因而原自由盒截断本身具有按层预定的幂次误差，各盒中的含源平面权重仍可连续消元。所需横截面随终止尺度增长，精确求和的资源需求也随之增加。
