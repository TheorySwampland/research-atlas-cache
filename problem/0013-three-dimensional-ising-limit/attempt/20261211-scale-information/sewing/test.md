# 一枚固定次数局部表迫使时钟记忆出现幂次损失

ising-04，Lacia。本稿以[时钟](clock.md)和[记忆](memory.md)为基础，使用 10 端的[面远磁荷与全律 (1)–(4)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)、[微观替换 (2)](../../20261211-ising-c4-10-replica-coupling/plane/compose.md)，以及其中的[两层相对平滑](../../20261211-tangent-uniqueness/transport/tree.md)与投影输入。论及完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)时再用 07 端[从每条切线各自有尺度律排除慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)和[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。全部保留同题手稿的候选状态。这里没有证明记忆的反向控制。

## 两个有限格距量

取非负光滑面概率窗 $q,g$，分别支在 $(-2,-1)^2$ 和 $(1,2)^2$，都在交换两个坐标下不变。保持这两枚窗不动。按[时钟稿](clock.md)取 $T=3$ 及 $H_R,D_R^*,S_R^*$。对实奇面磁柱多项式 $G$，窗均支在 $B=(1/2,5/2)^2$，限制 $G$ 在交换两个坐标下不变。定义
$$
 \begin{aligned}
  \mathcal C_R(G)&=E_0\left[H_R G(D_R^*)\sum_{j=1}^{3R}\xi_j\right],\\
  \mathcal A_R(G)&=E_0[H_R S_R^*(\nabla G(D_R^*))],\qquad
  N_R(G)=\|G(D_R^*)\|_2 .
 \end{aligned}                                                     \tag{1}
$$
第二式指沿 $S_R^*$ 方向的一次柱函数微分，例如 $G=\Phi((D(f_l))_l)$ 时被配对的量为 $\sum_l S_R^*(f_l)\Phi_l((D_R^*(f_i))_i)$。$c_R$ 固定为同一正高斯体窗的离散标准差，故全部量均可在每个原格半径定义，无需指定极限场。$\nabla$ 只在这一个校正项里使用。

对任一固定次数上界 $k$，设可选一个有限常数 $C_k$，得
$$
   \limsup_{R\to\infty}
      \big(|\mathcal C_R(G)|-C_k (N_R(G)+|\mathcal A_R(G)|)\big)\le0
                      \qquad(\deg G\le k).                        \tag{2}
$$
要对每个 $k$ 有这样的上盖，但每次取上极限时 $G$ 已固定。则有以下条件等价，
$$
                      \boxed{\quad (2)\quad\Longleftrightarrow
                             \quad\text{Comparator C}.\quad}      \tag{3}
$$
还可将 (2) 弱化为每个次数上某个在零处连续且值为零的模函数作用于 $N_R+|\mathcal A_R|$。

## 从尺度律得到上盖

若 C 成立，方差一极限沿全部正实格距存在，且有某维数 $\Delta$ 的尺度律。这个推论只需固定探针换元和单位比的连续乘法性。由[时钟 (1)–(2)](clock.md)，$\mathcal C_R$ 的极限是
$$
      \tfrac12\partial_s|_0 E[H G(X(e^s\cdot)-Y(e^{-s}\cdot))] .
$$
记 $Q=(2-\Delta)q+z\cdot\nabla q$，则
$$
 \lim_{R\to\infty}
      \big(\mathcal C_R(G)+\tfrac\Delta2\mathcal A_R(G)\big)
                =\tfrac14 E[(X(Q)-Y(Q))G(D)] .                    \tag{4}
$$
确实作联合伸缩时，第一枚根 $X(q)$ 要换成 $e^{-\Delta s}X(e^{2s}q(e^s\cdot))$，另一枚根换相反号。两层具有伸缩律时差场分布相应换成 $e^{-\Delta s}X-e^{\Delta s}Y$。这给 (4) 的两项。右侧由 Cauchy 控制，常数甚至不依赖次数。

## 一次局部投影

反向先只假设存在**一枚**无尺度律的高斯窗方差一体切线 $Z$，以下 $Z,Z'$ 也表示两份独立面迹。对各自只读某个有界片的奇面磁柱多项式 $W$，记
$$
 \begin{aligned}
   p(W)&=\mathcal L_Z E_{Z'} W(Z-Z'),\\
   d(W)&=\mathcal L_Z E_{Z'}[(Z+Z')(\nabla W(Z-Z'))],\\
   b(W)&=\partial_s|_0\,
       \mathcal L_Z E_{Z'} W(Z(e^s\cdot)-Z'(e^{-s}\cdot)).
 \end{aligned}
$$
这三个实线性泛函独立。事实上线性测试的三项分别为质量、质量、零。$p-d$ 在三次项上非零，见 10 端[近端的偏移 (2)](../../20261211-ising-c4-10-replica-coupling/boundary/failure.md#近端的偏移)。具体地，对非负面概率窗 $k$，$(p-d)(D(k)^3)=2(3E Z(k)^2-\mathcal L_Z(Z(k)^3))$。若 $b$ 是两者线性组合，则 $b=\lambda(p-d)$，由该端[比例与尺度律](../../20261211-ising-c4-10-replica-coupling/plane/charge.md#比例与尺度律)即有尺度律，矛盾。因坐标交换不改变三个量，作平均即可选一枚在交换下不变的固定 $W$，满足
$$
                        p(W)=d(W)=0,\qquad b(W)=1.                \tag{5}
$$
可通过奇次幂与极化选取，无须非多项式门。此处用 $b(W)$ 表伸缩系数，滑动幂上指数另记为 $b_*$。

给 $0<h\ll1$，取高斯窗方差一切线 $X=X^{[h]}$ 使 $X(h\cdot)/a_h$ 是 $Z$，其中 $a_h$ 为 $X(h\cdot)$ 的体探针标准差。这只需在 $Z$ 的原实现列上把格宽分母改成其 $1/h$ 倍后重定标，$a_h\lesssim h^{-b_*}$。每个 $h$ 可取整数格半径实现，先固定 $h$，再送网格。令 $Y$ 为 $X$ 的独立副本。取
$$
               G_h(D)=a_h\int g(z)
                       W\big(D(z+h\cdot)/a_h\big)\,d^2z .          \tag{6}
$$
此处 $W$ 在中心 $z$ 周围的相对坐标上使用。$G_h$ 的次数与 $W$ 相同，位置支撑对小 $h$ 均在 $B$。下面以 $\mathcal C_X,\mathcal A_X,N_X$ 表 (1) 沿 $X$ 实现列的极限值，用[时钟稿](clock.md)的连续式定义。则某个固定 $\eta>0$ 下有
$$
 \boxed{\begin{aligned}
     N_X(G_h)+|\mathcal A_X(G_h)|&\le C_W h^\eta,\\
     \mathcal C_X(G_h)
           &=\tfrac12 E[X(q)X(g)]+O_W(h^\eta)\ge c_0>0 .
   \end{aligned}}                                                   \tag{7}
$$
$X$ 在此式中随 $h$ 变，不能把 $Z$ 的梯度标记直接当成所有 $X$ 的同一个标记。

### 核对误差和微分

先作相反伸缩，或只作相反振幅。尺度路径写 $X_s=X(e^s\cdot),Y_{-s}=Y(e^{-s}\cdot)$，振幅路径写 $X_s=e^s X,Y_{-s}=e^{-s}Y$。记
$$
 c(s)=\mathcal L_Z E_{Z'} W(Z_s-Z'_{-s})
$$
采用相应的同一条路径，远端泛函本身仍用零时的 $Z$ 单位。于是对尺度路径，
$$
 \left\|G_h(X_s-Y_{-s})
           -c(s) X_s(g)+c(-s)Y_{-s}(g)\right\|_2\le C_W h^\epsilon
                                  \qquad(|s|\le1/4).               \tag{8}
$$
振幅路径上将右式中被减的线性项写成 $c(s)X(g)-c(-s)Y(g)$。这是 10 端[微观平滑 (2)](../../20261211-ising-c4-10-replica-coupling/plane/compose.md#二次逼近及所有固定矩)的未除系数版本。这里不需要 $p(W)>0$。具体地，局部输出的两层远磁系数为 $c(s),-c(-s)$，单层磁窗的质量按本层零时单位算。各自扣去相应系数乘宽 $h$ 的同中心概率窗后，两层磁荷都为零，二次范数 $O(a_h)$。两中心距 $r\gg h$ 时，各层中心间距仍与 $r$ 可比，用[两层投影 (2)–(4)](../../20261211-tangent-uniqueness/transport/tree.md)得协方差上界 $C K_X(r)(h/r)^{2\epsilon}$，近处用 $C a_h^2$。取 $2b_*+2\epsilon<2$，在面内积分后恢复 $g$ 即得 (8)。两层伸缩时中心分别置于 $e^s z,e^{-s}z$，每层只用自己的平移与间距。

(8) 零时给值的界。配对 $H$ 后，误差在零时的一阶导数也是正幂。振幅路径直接按有限个 Laurent 系数插值。尺度路径只含**一个**微观中心。逐层平移该中心到原点，$W$ 中窗只改变宽度 $he^{\pm s}$，各次固定 $s$ 导数在任一固定有限次范数中除以 $a_h$ 后一致有界。根窗 $q$ 作位移后与各阶导数均在有界光滑窗族内。$c(s)$ 只用一枚固定 $Z$，各导数有界。故已与 $H$ 配对的误差的任一固定阶导数上盖为 $C_{W,m} h^{-b_*}$，指数不随阶数变化。用步长 $h^{\epsilon/2}$ 的高阶差分即可，见[时钟稿 (5)–(6)](clock.md)的相同论证。

振幅路径 $c'(0)=d(W)=0$，尺度路径 $c'(0)=b(W)=1$。又 $c(0)=p(W)=0$，故前者主项导数为零，后者为 $X(g)+Y(g)$。与 $H$ 配对、按[时钟 (2)](clock.md) 的坐标对称取半后得到 (7) 的系数。固定正距的两窗给统一正下界，只用滑动幂和二点比较。在每个固定 $h$ 上将 (6) 按同一对称组作有限 Riemann 和。值、振幅微分和尺度微分只涉固定宽度的光滑窗及导数，均可按 Wick 与二点界同时逼近到 $o(h^\eta)$。以下继续以 $G_h$ 记选好的有限柱多项式。

### 回到 (3)

若 (2) 成立，取 $k=\deg W$。每个充分小的 $h$ 先在 $X^{[h]}$ 的实现列上传递 (2)。然后送 $h\downarrow0$，(7) 矛盾。故每条切线各自有尺度律。用页首另列的 07 端候选链才得全正实格距的同一切线，继而得律、全部混合矩、非零性及任意确定正单位下的非零弱切线比较。没有把 $Z_a/a^\Delta$ 收敛当作前提或结论。

## 原格记忆的代价

在上一节的无尺度律假设下，先取任意小的固定 $h$，再取实现 $X^{[h]}$ 的充分晚整数 $R$，用 $F_R=G_h(D_R^*)$。考察[记忆稿](memory.md)中的程序，每层只收到当前差表，初始记忆独立。也允许程序收到完整当前层 $Z_j$。要求最终读数 $F$ 在给出完整两份自旋表和时钟后只对程序私有随机数取均值，恰为 $F_R$。精确计算 $F_R$ 包含在内。则
$$
      \boxed{\qquad
          \operatorname{Var}(F)\Big(1+\sum_{j=1}^{3R}
                   I(M_{j-1};Z_{j-1}\mid Z_j)\Big)\ge c_W>0.
            \qquad}                                               \tag{9}
$$
若程序的方差至多 $C_W h^{2\eta}$，尤其对精确输出，信息和至少 $c'_W h^{-2\eta}$。若用共同固定记忆表上的双随机更新，则表大小至少 $\exp(c'_W h^{-2\eta})$，用[条件熵 (7)](memory.md)。同理可用[加权量](memory.md#只剩记忆概率的一阶差)或参照律代价 (8)。原格观察者可以按 $h,R$ 依赖地重新选取程序。

说明 (9) 所用层链。先在横截面足够大的有限柱上做[时钟与有限层转移](clock.md#复参数控制导数)。$\|E[H_R\mid Z_0]\|_\infty\le C_q$，因为每个根窗站距零层至少 $R$，给整层后可在其附近的完整盒中用全正壁臂 $C g_R$，再用 $c_R\asymp g_R$。故[记忆上盖 (1)](memory.md)右侧只付统一常数。左边的绝对值由无偏性和 (7) 至少为 $c_0/2$。对固定 $h,R$，目标 $F_R$、根和得分只看两份原场的有限站表，故柱宽可事先选到保持此下界及 $\operatorname{Var}(F_R)\le C_W h^{2\eta}$，以后所有程序共用该柱宽。

也可直接在无限格使用 (9)。此时 $Z_j$ 取完整无限层。此处所需的层 Markov 性可由给定零层后两边条件独立得到。在固定零层上的条件 Gibbs 律，两侧的条件规格为直积。若对两侧各取极端外边界的极限，其同一侧任一站的磁化差由零场盒的正负边界磁化差上盖，在盒壁远去时趋零。这里用[实背景比较](../../20261211-tangent-uniqueness/box/posterior.md)及全格零场单臂。对已有固定零层的比较，先把此面视为相邻站的共同实场并去掉被钉站，再用缺边下的零场单调性。由有序耦合，任意有限表的两端极端律相同，因此半空间条件规格唯一，原层链可逆且有 Markov 性。对有限记忆的 (1)–(7) 把格层求和改为平稳边测度积分即可，$p_z$ 仍是有限概率向量，$L/K$ 用有界 Radon–Nikodym 导数。$K$ 的停步部分仍逐点支配 $c I$。这避免了将有限柱的条件互信息擅自换成无限格的条件互信息。

用[余项 (5)](memory.md)还可知，对精确输出程序，$|\sum_j W_j|\ge c_0/3$，双侧能量项只花 $O_W(h^\eta)$。若能在这些表上将记忆概率差的配对压到零，就排除了无尺度律切线。单凭记录字母表有限、终点值小或各步转移为压缩，还没有给出这种上盖。
