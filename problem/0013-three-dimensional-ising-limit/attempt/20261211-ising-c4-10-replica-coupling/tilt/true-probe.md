# 分离真探针下整层摊开的几何衰减

ising-10 内部 tilt，Lacia。沿用[空球稿](probe-loss.md)、[摊开稿](smear.md)的前提和符号，并用 09 端[真实混合损失 (2)–(3)](../../20261211-ising-c4-09/exchange/response.md)及其上游。探针 $f$ 为固定非负光滑紧支概率窗，与源的固定有界支撑区域有固定正距。所有切线结论均为未独立复核上游的候选。

在摊开稿 (1) 将 $Q(f+\cdot)$ 换成 $F(\cdot)$，其中 $F=m[f]$ 为场下的探针均值或 $F=b[f]=DQ[f]$ 为磁荷的一阶探针导数。则同一结论成立，即
$$
 \boxed{\quad
     \mathbb E\sup_{\mathcal A}\sum_{P\in\mathcal A}
         |F(h\mathbf1_P)-F(v\mathbf1_P)|
                     \le C\left(2^{-\delta J}
                        +\sum_{j\ge0}2^{-\delta|j-J|}E_j\right).
 \quad}                                                            \tag{1}
$$
$\delta>0$ 可减小，常数可依探针、两区几何和场单位。细层的统一弱荷条件仍需要。本页直接估计一阶导数，避免割线步长损失几何权。

## 实背景下两片分离的有号记录

先在有限原格使用[空球稿 (5)](probe-loss.md#空球内的一般有号读数)。设 $B_s(o)$ 完整无场，$U$ 读中心半径 $c s$ 的小盒 $I$，$c$ 足够小固定，$y,z$ 在 $B_s(o)$ 外。还给一枚有界读数 $V$，其支撑在另一枚完整无场球的中心小盒内，两完整球互离且均避开 $y,z$。外部允许任意实场。则
$$
          |\kappa_4(U,\sigma_y,\sigma_z,V)|
              \le C\|U\|_\infty\|V\|_\infty\,\Gamma(y,z).          \tag{2}
$$
此式的 $U,V$ 不要求递增。

对内盒 $I$ 条件化。以点号表示测度按 $e^{aV}$ 倾斜后在 $a=0$ 的导数。记 $p(I)$ 为图样概率，$a_y(I)=m_y(I)-m_y$，$c_I=\Gamma(y,z\mid I)$。按三阶全协方差展开，
$$
       \kappa_3(U,\sigma_y,\sigma_z)
             =\sum_I p(I)(U(I)-EU)
                           [c_I+a_y(I)a_z(I)].
$$
括号内第一项非负，均值至多 $\Gamma(y,z)$。第二项在任意图样上绝对值至多 $\operatorname{osc}_I m_y(I)\operatorname{osc}_I m_z(I)\le C\Gamma(y,z)$，理由同空球稿 (5)。关于 $V$ 的导数有
$$
 \begin{aligned}
   |\dot p(I)|&\le2\|V\|_\infty p(I),&
   |\dot c_I|&\le C\|V\|_\infty c_I,\\
   |\dot a_y(I)|&\le C\|V\|_\infty\operatorname{osc}_I m_y(I).
 \end{aligned}                                                     \tag{3}
$$
第二项对 $V$ 球用空球稿 (5)，条件在 $I$ 上不改变该球的完整性。末项中先证
$$
     \operatorname{osc}_I\Gamma(\sigma_y,V\mid I)
                   \le C\|V\|_\infty\operatorname{osc}_I m_y(I).
$$
任意两图样先同极小图样比较，沿图样单调翻站。每步除当前站 $i$ 外固定其余图样，将 $i$ 的实场从 $-\infty$ 增至 $+\infty$。导数为 $\kappa_3(\sigma_y,V,\sigma_i)$，绝对值按同一估计至多 $C\|V\|_\infty\Gamma(y,i)$。后一协方差积分恰为 $m_y$ 的增量，非负且沿路径望远镜。由此得振幅界。再按全协方差，$\Gamma(\sigma_y,V)$ 为条件协方差平均加上 $m_y(I),E[V\mid I]$ 的协方差，即得 (3)。$z$ 同理。将 (3) 代入三阶展开的导数，连同 $|\frac d{da}EU|\le 2\|U\|_\infty\|V\|_\infty$，证明 (2)。倾斜后的非铁磁律无须满足同一估计。

在后面 $V$ 总由固定探针给出。把 $f$ 支撑覆盖成固定多片，每片有完整无场的固定大倍缓冲，且避开所用源、$y,z$ 和 $I$ 的缓冲球。将每个探针小片的场读数按 Markov 性投到其固定物理尺寸的稍大界面，仍有完整无场大倍缓冲。预测的上确界有常数上盖，由正负固定边界单臂界及格胞单位。于是只要其它读数都在这些界面外，联合累积量中单份 $f$ 可按该投影读数之和处理，(2) 只损失常数。若 $s$ 与探针分离距离同阶或更大，可先将 $B_s(o)$ 缩小固定倍。本页所有外环均在固定有界域内，因而一份固定倍数足够。原格先用原单位自旋，$f$ 始终带对应物理磁单位。

## 有号投影的远腿及探针

在[空球稿 (4)](probe-loss.md#空球内的一般有号读数)的情形，$H$ 是零均值、有界、在 $B_r(o)$ 中的读数，$w$ 在 $B_{M r}(o)$ 外。$r$ 充分小，$M$ 充分大固定。以下 $J$ 暂表该稿的外环量，$J=\sum_{s\ge Mr}(r/s)^\gamma g(s)Q(w_s)$，并非层号。令
$$
     T_w H=\Gamma_w(H,f),\qquad
     B_w H=\lim_{z\to\infty}\kappa_{3,w}(H,\sigma_z,f)/G(0,z).
$$
如用切线单位，$B$ 和磁荷泛函 $D$ 都随同一远腿单位调整，$T$ 的 $f$ 则始终带物理单位。对 $A=T,B$ 有
$$
 \begin{aligned}
    |A_w H|&\le C_f\|H\|_\infty/g(r),\\
    D_0H=0\quad&\Longrightarrow\quad
        |A_w H|\le C_f\|H\|_\infty(J+r^\gamma)/g(r).
 \end{aligned}                                                     \tag{4}
$$
这里 $r^\gamma$ 带固定区域的物理长度单位。首行对 $B$ 用空球稿 (5)，把 $H$ 作中心读数，另两标是 $f,z$，随后用 GHS。对 $T$ 用 05 端[条件记录振幅 (5)](../../20261211-ising-c4-05/relay.md)及 GHS，$\Gamma_w(o,f)$ 由分离二点上盖。

第二行先在 $w=0$ 将 $H$ 投到固定物理半径的完整界面，仍留足缓冲并避开 $f,z$。投影上确界因 $D_0 H=0$ 至多 $C\|H\|_\infty r^\gamma/g(r)$，由[有号首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)，再用首行。若以原格单位计，先写为 $C\|H\|_\infty r^\gamma g(R)/g(r)$，其中 $R$ 为固定物理半径，再用首行消去 $g(R)$。

从远至近加回每环 $v=w_s$。先把 $H$ 投到 $c s$ 的固定比例界面，得到 $U$，预测上确界至多
$C\|H\|_\infty (r/s)^{\gamma_1}g(s)/g(r)$。加本环时，此投影在环外其它读数参与的所有累积量中精确适用。对 $T$ 的导数用空球稿 (5)，对应上盖 $C\|U\|_\infty\Gamma(y,f)$；对 $B$ 的导数用 (2)，对应上盖 $C_f\|U\|_\infty \Gamma(y,z)/G(0,z)$。沿该环权 $v(y)$ 及剂量 $\lambda\in[0,1]$ 积分，两种协方差因子由 GHS 各至多 $m_v[f]\le C_f Q(v)$ 与 $Q(v)$，后者按远腿极限。累加各环即得 (4)。若 $M$ 不足以留出这些界面，可预先将它增大。

## 两位置的一阶变化

令 $d_F(w;i)=D_i F(w)$，$F=m[f]$ 或 $b[f]$。对 $i,i'\in B_r(o)$，
$$
          |d_F(w;i)-d_F(w;i')|\le C_f(J^2+r^\gamma).               \tag{5}
$$
$F=m[f]$ 时将空球稿 (2) 中的远腿换成 $f$。基场差 $|\Gamma_0(i,f)-\Gamma_0(i',f)|\le C_f r^\gamma$，由有序外壁和固定分离。该稿碰球费用须略作说明。若钉场 $F_\rho$ 在半径 $\rho=\sqrt{rs}$ 的内盒，碰球部分按该稿 (3) 先由
$$
         m_v[f]+m_{F_\rho}[f]-m_{v+F_\rho}[f]
$$
上盖。此量至多 $C_f(\rho/s)^\epsilon Q(v)$。事实上按[探针混合损失 (3) 的单组近似](../../20261211-ising-c4-09/exchange/response.md#一枚源和一个探针)直接分别作近似会留下 $Q(F_\rho)$ 项，故这里改用 GHS 和近远分离。按 GHS，损失至多 $m_v[f]\le C_f Q(v)$；更精细地，沿 $v$ 积分，整条梯度 $\Gamma_{t v}(y,f)$ 与 $\Gamma_{t v+F_\rho}(y,f)$ 的差可按空盒投影 $F_\rho$ 支撑处的空球稿 (5) 上盖。具体把归一的 $W_{F_\rho}$ 投到 $c s$ 界面，写成 $1+P$，$\|P\|_\infty\le C g(s)Q(F_\rho)\le C(\rho/s)^\alpha$。则
$$
 \Gamma_{t v+F_\rho}(y,f)-\Gamma_{t v}(y,f)
   =\frac{\kappa_{3,t v}(P,\sigma_y,f)}{1+E_{t v}P}
     -\frac{\Gamma_{t v}(P,\sigma_y)\Gamma_{t v}(P,f)}
                  {(1+E_{t v}P)^2}.
$$
三阶项由空球稿 (5) 上盖，后项由同稿证明中的两份振幅乘积上盖，两者总和至多 $C_f\|P\|_\infty\Gamma_{t v}(y,f)$。取 $M$ 使分母一致有下盖，积分即得所需估计。这里 $s$ 若和探针分离距离同阶，用上一节的固定倍缩小。其余未碰球部分与空球稿 (1) 完全同估，两腿的 $\Gamma_H(y,f)$ 积分至多 $C_f Q(v)$。这就得 $F=m[f]$ 的 (5)。

$F=b[f]$ 时对空球稿 (2) 求 $f$ 导数。零场起点为零。$\partial_fY=-2(m_H[f]-m_H^D[f])Y$，两图上 $0\le m_H^D[f]\le m_H[f]\le C_f$，由 GKS 和固定分离空盒。故导到 $Y$ 的部分按原估计原样支付。其余导到两图磁化的部分，在位置差中要估计
$$
   [\Gamma_H(i,f)-\Gamma_H(i',f)]
               -[\Gamma_H^D(i,f)-\Gamma_H^D(i',f)].
$$
两图协方差均由 GHS 和零场 GKS 上盖为 $C_f$，不要求删图在 $f$ 邻域完整。不碰内盒时，以 $f$ 作递增外读数在内盒用有序外壁，两位置差都至多 $C_f(r/\rho)^{\gamma_0}$。碰内盒时只用统一上盖和空球稿 (3) 的远腿费用。故这一环的额外误差至多 $C_f(r/s)^\epsilon Q(v)$。由容量 $Q(v)\le C/g(s)$，固定域内该和至多 $C'_f r^\gamma$，减小 $\gamma$ 即可。证明 (5)。

## 单胞和整层

写 $u,W=w$ 如空球稿 (6)，$q=g(r)Q(u)$，$L_i$ 同该稿。则
$$
 \begin{aligned}
 &|F(w+u)-F(w)-Q(u)d_F(w;o)|\\
 &\qquad\le C_f Q(u)(J^2+qJ+r^\gamma)
                              +C_f J\int L_i\,d\mu_u(i).
 \end{aligned}                                                     \tag{6}
$$
用空球稿中 $P,F_1,M_i,c$ 的投影式，这里 $F_1$ 代替该稿的中心化一腿 $F$。$\|P\|_\infty\le C q$，$\|F_1\|_\infty\le C g(r)$，$\|F_1-M_i\|_\infty\le Cg(r)L_i$，后者差的零场远腿为零。按 (4)，$A_w(F_1-M_i)=O_f(L_i(J+r^\gamma))$，$A=T,B$。$L_i$ 本身有统一常数上盖，$g(r)^{-1}=O(r^\gamma)$。同时 $c=1+E_wP=1+O(qJ)$，$|E_wF_1|\le C g(r)J$。

对 $F=m[f]$，归一梯度 $d_F(w+t u;i)/b_i(tu)$ 是
$$
     T_w F_1/c-(E_wF_1)T_wP/c^2
$$
由条件商法则。对 $F=b[f]$，它是
$$
   B_w F_1/c
     -\big[(D_wF_1)T_wP+(T_wF_1)D_wP+(E_wF_1)B_wP\big]/c^2
                    +2(E_wF_1)(D_wP)T_wP/c^3.
$$
由 (4) 和空球稿 (4)，两式均等于 $d_F(w;i)+O_f(qJ+r^\gamma+J L_i)$。乘 $b_i(tu)u(i)$ 并积分，使用 (5)，得 (6)。

回到[摊开稿 (1)](smear.md)。为免与本页的外环量混淆，把切口层号写成 $n$。同样逐胞比较，邻胞交叉损失按 09 端[外场费用 (2)–(5)](../../20261211-ising-c4-09/exchange/response.md)的证明，只在一枚 $n$ 层胞及其固定多枚邻胞应用，故无需任何增长层宽。对 $b[f]$ 仅多 $C_f Q(U)Q(N)$，和至多 $C_f g_n^{-1}T_n$。对 $m[f]$，零背景混合项换成 $Q$ 的损失再加 $C_f r_n^\gamma T_n$，用该稿 (3) 的固定分离情形。远背景的混合项用同一交叉压强乘 $C_f Q(N)$。各项只取当前不交区域内的邻胞，放大邻胞组后的零背景损失能同时支付。去掉邻胞后应用 (6)，额外项 $C_f r_n^\gamma T_n$ 由该稿原有的最粗端费用支付。依摊开稿末节求和，即得 (1)。

原格证明中的 $B$ 先对固定有限支撑源取远端极限。带有分离探针的确定量传递用 09 端[原格逼近](../../20261211-ising-c4-09/entropy/limit.md#原格逼近)。也可用有限格统一割线误差后送远再传递。单个随机删图及条件记录无须有连续极限。结论只涉及真实探针的值。多层代价同时变动的费用及 $Y$ 端奖励仍待处理。
