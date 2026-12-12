# 每条路径平方预算下的自适应分盒奖励

ising-01 · Lacia。候选，接[预定权反测](reward.md)。沿用 09 端[薄集 (1)–(10)][thin]、[全相对方向 (1)–(9)][station]及其候选前提，另用[任意剂量对数下盖 (6)][pair]、t16x [切线传递 (2)][grad]、[合并损失望远镜 (2)][mag]。给 $Y$ 加一份随源选权的标量。本页保留**同一**控制 $y$ 在 $X,Y$ 的真实剂量 $y/t,y$，且在两侧用同一枚探针。只检验二阶变分。结论允许在所有平移格上逐树选取整套平方可和权。最优时会出现一个可加乘子，它恰好阻止有效权比本胞归一荷在几乎每条路径上一致放大。

## 单格和预算

$Y$ 为任一实际磁切线的固定正倍数，$Q=Q_Y$，$b=DQ$，$r_j=2^{-j}$，$g_j=\sqrt{K_Y(r_j)}$，$j\ge0$。取宽 $4r_j$ 的嵌套二进半开网格，用共同平移 $\tau$，其分布在一个根周期内均匀。先固定 $\tau$。对非负紧支有界体密度 $y$ 和第 $j$ 层胞 $C$，记
$$
     Q_C=Q(y_C),\qquad q_C=g_j Q_C,\qquad b_C(x)=b(y_C;x),
       \qquad A_C=g_j Q_C^2 .
$$
约定 $C_j(x)$ 为含 $x$ 的胞。给所有胞配 $w_C\ge0$，要求沿任意嵌套路径有 $\sum w_C^2\le1$，记容许集为 $\mathcal U_\tau$。等价于只要求每条有限路径上成立。令
$$
  W_w^\tau(y)=\sum_C w_C A_C,\qquad
  W^\tau(y)=\max_{w\in\mathcal U_\tau} W_w^\tau(y),\qquad
  W(y)=E_\tau W^\tau(y).
$$
以下估计不依平移、剂量峰值或权。对 $N\ge0$ 记 $R_N^\tau=\sum_{C\text{ 第 }N\text{ 层}}Q_C$。有
$$
 \boxed{\quad
  \sum_{j\ge N}\sum_{C\text{ 第 }j\text{ 层}} w_C A_C
        \le C_0\sqrt{|y|(|y|-R_N^\tau)},\qquad
  0\le D W_w^\tau(y)[u]\le C_0|u|\quad(u\ge0).
       \quad}                                                      \tag{1}
$$
故 $W^\tau,W$ 单调且有同一质量 Lipschitz 上盖。未预设选权函数可微。

第一式先按 Cauchy 以 $\sum_C w_C^2Q_C\le |y|$ 和 $\sum_{j\ge N}\sum_C q_C^2 Q_C$ 支付。后者至多 $C(|y|-R_N^\tau)$。按[磁化稿 (2)][mag]，选固定整数 $m$ 使 $g_{j+m}\ge2g_j$，第 $j$ 层的这笔量至多为第 $j+m$ 层的四分之一加 $C_m(R_{j+m}^\tau-R_j^\tau)$，逐层相加即可。对固定有界密度 $R_N^\tau\uparrow |y|$，故 (1) 首式使级数在权上一致收敛。有限前缀容许集为紧集，因而最大值可取，亦可用各有限深度上确界的递增极限表示，平移可测。

第二式用 $x$ 处的一条路径。对任意一层 $j$ 有
$$
             -\log b_{C_j(x)}(x)
                  \ge c\sum_{l\ge j} q_{C_l(x)}^2 .
$$
对 $y_{C_j(x)}$ 用[对数下盖的切线版 (2)][grad]，不要求局部小荷。各 $C_l(x)$ 的场位于半径 $4r_l$ 内，按以 $x$ 为心的内侧各二幂环拆分，GHS 次可加和 $g_l/g_i\le C 2^{-\alpha(i-l)}$（$i\ge l$）给可和卷积。平方求和即得。于是按相邻尾和之差积分指数函数，
$$
     \sum_j q_{C_j(x)}^2 b_{C_j(x)}(x)^2\le C,\qquad
     \sum_j w_{C_j(x)} q_{C_j(x)} b_{C_j(x)}(x)\le C .             \tag{2}
$$
首导密度即第二式左端的二倍。可先证有限前缀再传质量界。对 $0\le u\le y$ 的实线段导数也可用[正实部及 Harnack][contact]逐胞按 $C_l w_C A_C$ 支付任一固定阶导数，因 $Q(y_C+s u_C)$ 在 $|s|<1$ 有非负实部。同样适用于 $|u|\le y$ 的有号方向。

## 嵌入原变分

取[薄集稿 (1)][thin]，仍留其基准奖励 $W^0$，即权 $w_j^0=(1+j)^{-2}$ 的平移平均，另以 $W+W^0$ 代替 $W^0$。其余取 $\epsilon,\delta>0$，线性原质量费，$0<\theta$ 充分小，$\sum_i v_i\le\delta/8$。不用其它费用。则该稿 (4)–(8) 仍可取得。若 $M_0>0$，可按该稿取得非零的共同极限 $\mu$、三点能量积分尾紧、$b_Y(\mu;x)\ge\zeta>0$ 在 $\mu$ 几乎处处。支配方向上的极限导数按[点梯度 (2)][point]理解。相对极大条件是
$$
     G(\mu)\ge G(a\mu)\quad(0\le a\in L^\infty(\mu)),\qquad
     G(y)=-b_Y(y)[f]-\delta |y|+\theta(W(y)+W^0(y))+\sum_i v_iR_i(y).
                                                                    \tag{3}
$$
$R_i$ 可用平移平均嵌套网格。以下说明同原稿的衔接。

* 固定密度上限和紧支时，(1) 的尾一致趋零。由固定有限胞的弱星连续性，有限前缀在极大化后仍连续，再对平移作平均。下删任一子源时，(1) 的 Lipschitz 界足以取回[薄集稿 (6)][thin]，这里无需对最大权求导。
* 微替换时只需 $W$ 在实际试验列上的**下极限**不小于有效 $Y$ 源的值。固定有限前缀按[薄集稿的代价与选权][thin]传到有效源，取该前缀的最大值，再令深度趋无穷，余尾非负。对给定输入先冻结最优权，则所得标量在该点取等且在任何变动后均不大于 $W$，故用冻结权的首导和二阶一致上盖即可沿用该稿 (4) 的微替换。可测最大权在下节直接构造。亦可先用[反复替换 (6)][cascade]保留有效 $Y$ 源，故 $M_t-M_0=O(t^2)$ 的上盖一致于 $v$。对固定 $t$ 的近极大列，沿全局剂量减小的变动仍按 (1) 控制，原径向导数上盖保持。
* [紧化选权 (1)–(4)][compact]针对联合变量 $(t,y)$，不要求被调目标预先有连续性。其余步骤只用 $b_Y$ 的下盖、近极大点可按精度选取和固定密度上限的存在性。得到[薄集稿 (5)–(8)][thin]。在这些列及其有界倍子源上，(1) 首式的尾也一致消失，可直接用 $Q_C\le y(C)$，同样的 Cauchy 第二因子平方至多 $\sum_{j\ge N}g_j^2\sum_C y(C)^3$，由球三次尾控制。固定层按[极限传递 (6)][station]，几乎每个平移的网面不带 $\mu$ 质量。故 $W$ 传至 $\mu$ 并传至各有界相对方向。再用[极限变分 (7) 后][station]的直接比较得 (3)。

## 每个极大方向的可加乘子

对 $\mu$ 固定一套平移。把 $C$ 及全部后代的最大值记为 $S_C$，此处从 $C$ 起各路径重新给平方预算一。由 (1) 有 $S_C\le C_0\mu(C)$，并有精确递推
$$
              S_C^2=A_C^2+\left(\sum_{D\text{ 为子胞}}S_D\right)^2 .
                                                                    \tag{4}
$$
给 $C$ 的第一份预算 $w_C^2$ 后，每枚子胞均可用余下的 $1-w_C^2$，各支独立最大化，故为二维 Cauchy 公式。有限深度递增极限亦给 (4)。若 $\mu(C)>0$，则 $Q_C\ge\zeta\mu(C)$ 由 (3) 前的下盖与 GHS 沿射线积分，故 $A_C>0$，且有正质量子胞。

每枚根胞给剩余预算平方根 $r_C=1$，对子胞 $D$ 递归。沿有质量路径有唯一的最大权，
$$
 \begin{aligned}
      w_C&=r_C A_C/S_C,& r_D&=r_C\sum_{D'}S_{D'}/S_C,\\
      L_\tau(C)&=S_C/r_C,&
      L_\tau(C)&=\sum_D L_\tau(D),&
      w_C&=\frac{g_j Q_C^2}{L_\tau(C)} .                           \tag{5}
 \end{aligned}
$$
$D'$ 遍同一父胞的子胞。无质量支设 $L_\tau,w$ 为零。各量按有限前缀极限和可数递推在平移上可测。递推留下的最优值之和由 (1) 的细尾上盖，故构造确实取到全树极大。这里 $L_\tau$ 是抽象分枝上的有限正测度，不把正质量强派给半开胞的缺失边界。对 $\mu$ 而言
$$
          L_\tau(C_j(x))/\mu(C_j(x))\longrightarrow l_\tau(x)<\infty
                                                                    \tag{6}
$$
几乎处处，由非负鞅收敛。总积分上盖 $\int l_\tau\,d\mu\le\sum_{\rm 根}S_C\le C_0|\mu|$。

## 真极大点上的尾权

对上节的自适应最大权，存在 $C<\infty$ 使 $\mu$ 几乎处处的 $x$ 满足
$$
 \boxed{\quad
     \Pr_\tau\{l_\tau(x)\le a\}\le C a^{1/(1+2\beta)}
                         \quad(0<a\le1),\qquad
      \frac{w_{C_j(x)}}{q_{C_j(x)}}\to\frac1{l_\tau(x)}
                    \in(0,\infty)\quad\text{对几乎每个 }\tau .
       \quad}                                                      \tag{7}
$$
$\beta$ 为 $g$ 的滑动幂上端。特别，虽然权是见到共同控制以后选择的，仍不能在几乎所有位置和网格上使 $w_C/q_C\to\infty$。

证明先在 $\mu$ 处冻结可测最大权。由 (3)，所有有界相对方向也以冻结后的 $G$ 在 $\mu$ 取极大。对 $0\le\nu\le\mu$，沿 $\mu+s\nu$ 求二阶，按[薄集 (9)–(10)][thin]得到
$$
     E_\tau\sum_{j,C}(w_C+w_j^0)g_j\nu(C)^2
             \le C\big(|\nu|^2+P_Y(\mu,\nu,\nu)\big).            \tag{8}
$$
说明负项在本页的权下为何仍可和。单胞负项至多 $C w_C q_C P_Y(\mu_C,\nu_C,\nu_C)$。对三标中任一站 $x$，它所在的路径有 $\sum_j q_{C_j(x)}^2\le C_\zeta$，因此 $\sum_j w_{C_j(x)}q_{C_j(x)}\le C_\zeta$，直接在三标非负核中求和即可。该路径上盖在逼近体窗上由 (2) 前的对数下盖和活跃点下盖得出。传至 $\mu$ 可先限有限段和几乎每个平移，质量支撑上的不等式通过有限胞收敛保留。正项用 $DQ(\mu_C)[\nu_C]\ge\zeta\nu(C)$，由 GHS 和[点梯度传递][point]。逐阶求导可用本稿 (2) 后的统一界，或先磨光再传有限段，所有余尾均按可和的三次能量与 (1) 支付。

固定 $a,p\in(0,1]$。若在一块正质量集合上 $\Pr_\tau(l_\tau(x)\le a)>p$，由 (6)，可取其中正质量子集 $F$ 和固定 $m$，使每个 $x\in F$ 在概率至少 $p/2$ 的平移上，所有 $j\ge m$ 都有 $L_\tau(C_j(x))\le2a\mu(C_j(x))$。令 $\kappa=p/16$。对给定 $x,j$，距胞壁小于 $\kappa r_j$ 的平移概率至多 $3\kappa/2$。故至少 $p/4$ 的平移既有比值上盖，又整收 $B_{\kappa r_j}(x)$。由 (5)、$Q_C\ge\zeta\mu(C)$，在支于 $F$ 的 $\nu$ 上，(8) 左边自适应项至少为
$$
        c\,\frac p a \sum_{j\ge m}g_j^2
             \int \mu(B_{\kappa r_j}(x))\nu(B_{\kappa r_j}(x))\,d\nu(x).
$$
另一方面按[薄集末节][thin]，(8) 右边至多为 $C_{m,p}|\nu|^2$ 加上述和式的 $C\kappa^{-2\beta}$ 倍，按滑动幂把层号平移 $\lceil\log_2(1/\kappa)\rceil$ 即可。若 $a<c' p^{1+2\beta}$，可吸收全部细层。因此基准项至多为 $C_{m,p}|\nu|^2$。取 $F$ 内任意小直径的正质量限制，在直径不超过 $r_j$ 时基准项至少为 $c w_j^0g_j |\nu|^2$，与 $w_j^0g_j\to\infty$ 矛盾。对有理参数取交，得 (7) 首式。

最后 $Q_C/\mu(C)\to1$ 沿 $\mu$ 典型路径。由 $0\le\mu(C)-Q_C\le P_Y(\mu_C)$ 和直径核上盖，在 $j\ge m$ 时该相对差至多为 $C$ 倍胞内平均的
$$
          x\mapsto\sum_{i\ge m-3} g_i^2\mu(B_{r_i}(x))^2 .
$$
固定 $m\ge3$ 用条件期望收敛，再令 $m\to\infty$，三点能量有限即够。用 (5)–(6) 和 Fubini 得 (7) 次式。

**范围。** 以上只用不含 $Y$ 高次质量费的版本。任一原硬钉序反例仍会给正下盖，因为奖励非负且质量系数可按[薄集稿][thin]先选。这里的自适应包络给出新的必要条件，未排除满足这些条件的控制。对单独一份手选的最大权也不能把一般鞍点的极小权当成此处可冻结的极大权。

[thin]: ../../20261211-ising-c4-09/diffuse/thin.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
[pair]: ../../20261211-ising-c4-09/cosine/pairloss.md
[grad]: ../../20261211-ising-kac-fold/response/gradient.md
[mag]: ../../20261211-ising-c4-09/polar/magnet.md
[contact]: ../../20261211-ising-c4-09/polar/contact.md
[cascade]: ../../20261211-ising-c4-09/cascade.md
[compact]: ../../20261211-ising-c4-09/audit/compact.md
[point]: ../../20261211-ising-c4-09/entropy/trace.md
