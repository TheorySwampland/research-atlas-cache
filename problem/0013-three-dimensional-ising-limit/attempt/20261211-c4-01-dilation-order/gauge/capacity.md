# 只有局部实际磁荷弱时的相对三次变分公式

ising-01 · Lacia。候选，未独立复核。使用 09 端[外部损失 (1)–(3)][ext]、[停止半径 (1)–(4)][stop]、[同胞搬移 (3)–(4)][dilute]及其候选输入。以该端[三次变分稿 (1)–(5)][value]为起点。本页按**实际总磁荷**控制误差，允许其与源总质量之比趋零。小量只要求每球的单独磁荷弱。无需[有间隙的树](tree.md)，也不预设共同回返、二点函数相同或伸缩律。

## 原格

三维最近邻临界零场无限体积自由态。取非零有限支撑的非负实场 $h$，允许正硬钉。记 $H$ 为支撑，$p_i=\tanh h_i$，$Q(h)$ 为[实际远端磁荷][packet]，$Q_A=Q(h\mathbf1_A)$，$g(r)^2=G(0,\lfloor r\rfloor e_1)$。$\rho(i,j,k)$ 为负四点累积量除以第四腿的远端二点后的极限，$\rho(i,i,k)=2G(i,k)$。定义
$$
 \begin{aligned}
 P^\circ(w)&=\frac16\sum_{i,j,k\ \mathrm{不全相同}}
                     \rho(i,j,k)w_i w_j w_k,\\
 F_p(w)&=\sum_{i\in H}\frac{w_i^3}{p_i^2}+2P^\circ(w),\\
 V(p)&=\max_{w\ge0}\left\{\frac32|w|-\frac12 F_p(w)\right\},
       \qquad |w|=\sum_i w_i,\quad \operatorname{supp}w\subset H.
 \end{aligned}
$$
三次和按有序三元组读，恰有两枚相同的项保留。$V(p)^{-2}$ 等于 $F_p$ 在概率测度上的最小值，由先沿射线取极值得到。$p$ 是双曲正切参数，因此全同标没有再次计入 $P^\circ$。

设不同站距至少 $L\to\infty$，距离和球按最大范数。令
$$
                  e=\sup_{x,\ r\ge L}g(r) Q_{B_r(x)}\to0 .
$$
则对全部这样的表，一致有
$$
  \boxed{\qquad
           Q(h)=(1+o(1))V(p),\qquad
   \sum_{i\in H}p_i\left|\partial_{p_i}Q -
                         (w_i/p_i)^3\right|=o(Q).
       \qquad}                                                     \tag{1}
$$
$w$ 可取任意一份极大权。$\partial_{p_i}$ 在硬端为左导数。剂量和站表可以一起变。第二项在最右端 $p_i=1$ 时用左差商和复解析余项，下文另给处理。这里没有宣称每个单站都有相对精度。

## 容量和极值子表

有限维有极大权。三次齐次性与极大点的一阶条件给
$$
       |w|=V(p)=F_p(w),\qquad 0\le w_i\le p_i,\qquad
                 F_p(w\mathbf1_A)\le w(A)\quad(A\subset H).       \tag{2}
$$
第三项取沿 $w\mathbf1_A$ 的导数，以各单项式非负舍去跨组项即可。由[三标两侧 (1)][three]对直径非零的比较，以及 $\sum_i w_i^3\le \sum_i w_i^3/p_i^2$，有
$$
             V(p)\asymp Q(h),\qquad
             w(A)\le V(p\mathbf1_A)\le C Q_A .                      \tag{3}
$$
第一项的上盖用 (2) 和[真实容量 (1)][cap]。下盖取 $0\le v\le p$ 且三点直径能量至多 $|v|$，则 $F_p(v)\le C|v|$，用 $v$ 的小倍数即可。第二项的第一步直接在子表变分中试用 $w\mathbf1_A$。

反设 (1) 的第一项失败。对每张反例在非空子表中极大化或极小化
$$
                         a=Q/V .
$$
沿子列，分别有 $a\ge1+c_0$ 或 $a\le1-c_0$。仍记所得表为 $H$，两端的 $a$ 都由 (3) 有共同正上下界，且 $e$ 只会减小。可以在全表上先用有限剂量逼近硬钉，保留固定的违例余量，再选极值子表。

令
$$
       T_i(r)=\sum_{j\ge0}g(2^j r)^2 Q_{B_{2^j r}(i)}^2 .
$$
两种极值子表的每枚站都有 $T_i(L)\ge c_1>0$。为证，写 $\Delta_i$ 表与删去该站的差。首先 $\Delta_i Q,\Delta_i V\le p_i$，由 GHS 单站式及变分中单站线性项减局部立方项最多为 $p_i$。另一方面
$$
 \Delta_i Q\ge p_i\,\frac{\exp[-C(T_i(L)+e^2)]}{1+C e g(L)},
                 \qquad
 \Delta_i V\ge p_i(1-C T_i(L)).
                                                                    \tag{4}
$$
前式用[弥散膨胀稿的极大表][dilute]原单站式及[外部损失 (1)][ext]。后式在余表的任一极大权上给本站另放 $p_i$。其余新项均含本站及至少一枚别站。以本站为中心按三标直径分二幂层，由 (3) 控制余表各球质量，$p_i\le Q_{B_r(i)}$，故新交叉费用至多 $C p_i T_i(L)$。极大时 $\Delta_i Q\ge a\Delta_i V$，极小时 $\Delta_i Q\le a\Delta_i V$。若 $T_i(L)$ 小，两式分别与 (4) 矛盾。

## 停胞与内缩

固定 $0<\tau<c_1/2$ 充分小。以下 $o(\tau)$ 指除以 $\tau$ 以后先送 $L\to\infty,\ e\to0$，再送 $\tau\downarrow0$。取[停止半径稿][stop]的 $r_i\ge L$ 及随机末胞 $C$。记 $C(i)$ 为含 $i$ 的胞，$d_i=\operatorname{dist}(i,H\setminus C(i))$。有
$$
  T_i(r_i)\asymp\tau,\quad r_i/22<\operatorname{side}(C(i))\le r_i/10,
                         \qquad \Pr(d_i\le v r_i)\le C v .
$$
记 $\mu(i)=h_i\int_0^1 b_i(s h)\,ds$，$b_i=\partial_{h_i}Q$。有 $\mu(H)=Q$、$\mu(A)\le Q_A$。对 $D=\operatorname{diam}(i,j,k)$，
$$
 \chi(i,j,k)=\mathbf1_{\{2D\ge\max(r_i,r_j,r_k)\}},\qquad
     P_\chi(\nu)=\tfrac16\sum\chi(i,j,k)\rho(i,j,k)\nu_i\nu_j\nu_k .
$$
按[停胞 (3)–(4)][stop]，
$$
  P_0=P_\chi(\mu)\asymp\tau Q,\qquad
        E_{\rm grid}\Big|\sum_C Q_C-Q-P_0\Big|=o(\tau) Q .          \tag{5}
$$

在极大情形还需内缩，以免逐胞取的变分极大权在网格边界相撞。设 $\eta=\tau^4$，$C^-=\{i\in C:d_i\ge\eta r_i\}$，$Q_C^-=Q_{C^-}$，空胞不计。对每站按[外部损失 (2)][ext]有
$$
     \mu_{h_C}(i)\le
         \exp[C(\tau+e^2)]\max(1,r_i/d_i)^{C e^2}\mu(i).
$$
这里取中心 $i$ 本身、半径 $r_i$，原表的 $T_i(r_i)$ 是所需上盖。由切口概率，先取 $e$ 充分小，$E_{\rm grid}\sum_C(Q_C-Q_C^-)\le C\sqrt\eta\,Q$，因为删站损失由 $\mu_{h_C}$ 在所删站上的总质量支付。由 (5) 可取一张网格，同时满足
$$
        S=\sum_C Q_C=Q+P_0+o(\tau)Q,\qquad
        S^-=\sum_C Q_C^-=Q+P_0+o(\tau)Q .                           \tag{6}
$$
只在总和上使用 (6)。不能把 $d_i$ 直接当成到 $C^-$ 外的距离，再断言 $Q_C^-\le C\mu(C)$。下面改用扩大邻域的局部版。

## 合并极大权时的球上盖

在极大情形，对每个 $C^-$ 取一份变分极大权并调至总质量 $Q_C^-$，令 $\nu$ 为其和。对任意 $x$ 和 $s\ge L$，
$$
               \nu(B_s(x))\le C Q_{B_{A s}(x)}                    \tag{7}
$$
其中 $A$ 是固定几何常数，上盖对固定 $\tau$ 后充分小的 $e$ 成立，最终常数不依赖 $\tau$。先看边长大于 $s$ 且碰球的末胞。这些互不交的二幂胞至多固定个，逐个用 (3)，缩放比由 (3) 有界。再看边长不超过 $s$ 的末胞，交球者整个落在 $B_{3s}(x)$。对其中任意 $i\in C^-$，距该末胞外的原表站至少 $\eta r_i$。令 $A_*$ 为全部此类 $C^-$ 的并。在 $A_*$ 上用原表限制场，保留每个 $C^-$ 中自身的分配。对 $i\in C^-$，其余 $A_*$ 内的胞距 $i$ 至少 $\eta r_i$，用[外部损失 (1)][ext]及 $T_i(\eta r_i\vee L)\le C(\tau+e^2(1+|\log\eta|))$，给
$$
                   \mu_{h_{C^-}}(i)\le 2\mu_{h_{A_*}}(i).
$$
这里沿每个 $s'h$ 施用再积分，子表只减小外势。故所求小胞的 $Q_C^-$ 之和至多 $2Q_{A_*}\le2Q_{B_{3s}(x)}$。这证明 (7)。同理取 $A_*=\bigcup_C C^-$ 也给总和的上盖，但不需每个末胞受原 $\mu(C)$ 控制。

在极小情形，取 $\nu$ 为整表极大权调至总质量 $Q$，由 (3) 直接有 (7)。

## 搬移

若以上任一 $\nu$ 满足
$$
               \sum_C|\nu(C)-\mu(C)|\le C\sqrt\tau\,Q ,
$$
则 $P_\chi(\nu)=P_0+o(\tau)Q$。这是[同胞搬移 (4)][dilute]同一论证。具体地，(7) 给每一固定标记下另外两枚标记对 $\mu+\nu$ 的截断核积分至多 $C\tau$，只须把球半径放大常数倍后使用 $T_i(r_i)$。逐胞删至共同质量，代价 $O(\tau^{3/2}Q)$。其余质量逐胞耦合。直径不超过 $N\max r_i$ 的截断非零项，按最大半径的标记选中心后由 (7) 只付 $C_N e^2 Q$。换位后同理，因为同一胞内的停止半径可比。更大直径的三标在两种位置都被保留，按[三标碰撞连续性][stretch]其核的相对变化随 $N\to\infty$ 趋零。固定 $N$ 先取格列的上极限，便得所称误差。

以 $P_{\rm cross}(\nu)$ 表换成“三标不全在同一末胞”的三次和。由胞径上盖，$P_{\rm cross}\ge P_\chi$。当 $\nu$ 支在各 $C^-$ 的并上，跨胞项必有 $D\ge\eta\max r_i$。因此
$$
                   P_{\rm cross}(\nu)=P_\chi(\nu)+o(\tau)Q        \tag{8}
$$
因为按最大半径标记分层用 (7) 最多付 $C(1+|\log\eta|)e^2 Q$。这一步先固定 $\tau$。

## 两端的矛盾

若 $a\ge1+c_0$ 为最大比，取上文各内缩胞的 $\nu$。由 $\mu(C)\le Q_C$ 及 (6)，有 $\sum_C|\nu(C)-\mu(C)|=O(\tau Q)$。故 (8) 给 $P_{\rm cross}(\nu)=P_0+o(\tau)Q$。利用 $F_p$ 在固定质量上的最小值公式、子表的极大性，
$$
   a^2 (S^-)^3/Q^2
         \le F_p(\nu)
         \le a^2 S^-+2P_0+o(\tau)Q .
$$
因 $(S^-)^3/Q^2-S^-=2P_0+o(\tau)Q$，故 $a^2\le1+o(1)$，矛盾。

若 $a\le1-c_0$ 为最小比，取上文总质量 $Q$ 的全表极大权 $\nu$。有
$$
        a^2 Q=F_p(\nu)
          \ge a^2\sum_C \frac{\nu(C)^3}{Q_C^2}+2P_{\rm cross}(\nu).
$$
把 $v_C=\nu(C)/Q$、$w_C=Q_C/S$ 代入，得 $\sum_C v_C^3/w_C^2\le(S/Q)^2=1+O(\tau)$。因 $x^3-3x+2\ge 2(x-1)^2$ 于 $x\ge0$，可得 $\sum_C|v_C-w_C|\le C\sqrt\tau$，所以 $\sum_C|\nu(C)-\mu(C)|\le C\sqrt\tau Q$。用搬移及 $P_{\rm cross}\ge P_\chi$ 得
$$
        a^2 Q\ge a^2 Q^3/S^2+2P_0-o(\tau)Q .
$$
由于 $Q-Q^3/S^2=2P_0+o(\tau)Q$，得到 $a^2\ge1-o(1)$，矛盾。这就证明 (1) 的首式。

## 导数及硬端

对任一 $0\le v_i\le p_i$，取 $p-sv$，$0<s\le1/2$。全同标已从 $P^\circ$ 扣去，所以
$$
        F_p(w)=2P(w)+\sum_i (p_i^{-2}-2/3) w_i^3 ,
$$
其中 $P$ 为包括全同标的三次和。$P$ 在正锥凸。事实上其 Hessian 的每个正插入是负零场四阶核在该插入与远站下的矩阵再除以远端二点。对固定两端，该矩阵半正定由真实协方差在任意实方向的零场最大性求两阶导得到，见[非均匀场的矩阵正性][matrix]。对极大权 $w$ 与任意 $w'\ge0$，凸性、单侧一阶条件及 $p_i^{-2}-2/3\ge p_i^{-2}/3$ 给
$$
  \frac32|w'|-\frac12F_p(w')
       \le V(p)-c\sum_i\frac{(w_i'-w_i)^2(w_i'+w_i)}{p_i^2}.
$$
故极大权唯一。把 $p$ 换成 $p-sv$ 后，新增费用至少 $s\sum v_i(w_i'/p_i)^3$。以 $w_i^3-w_i'^3\le3w_i^2(w_i-w_i')_+$ 及 Young 吸收到上述平方亏量，余项至多 $Cs^2\sum w_i^3/p_i^2$。反向直接试用 $w$。故
$$
      V(p-sv)=V(p)-s\sum_i v_i(w_i/p_i)^3+O(s^2 Q).
                                                                    \tag{9}
$$

$Q$ 在站参数 $p$ 的开右半平面乘积上全纯且实部非负。具体地，有限图取任意一枚远站，倾斜权为 $\prod_i(1+z_i\sigma_i)$。$| (1-z_i)/(1+z_i)|<1$，故由多变量 Lee–Yang 得配分不为零，远站磁化实部非负。未加场的站先给正场再送零，由 Hurwitz 与实正参数下的正性即可（真实 $p_i\in(0,1)$ 的一点即够）。自由耗尽后再除以远端二点送远，支撑固定，分子分母多项式系数逐项收敛，分母用同一原理。$z_i=1$ 本来就在域内。因此 $z\mapsto Q(p-zv)$ 在单位圆盘实部非负，中心为正的 $Q$，其各正阶系数模至多 $2Q$，得到
$$
       Q(p-sv)=Q(p)-s\sum_i v_i\partial_{p_i}Q+O(s^2 Q).
$$
只对 $s>0$ 的真实站参数应用 (1) 首式。此时 $e$ 不增，磁荷也不增。两式相减，先沿表列再令 $s\downarrow0$，对全部 $0\le v_i\le p_i$ 有一致 $o(Q)$ 的导数差。分别选正负差所在的站群即证 (1) 次式。这个证明只在左侧使用磁荷的变分近似，未假定 $p_i>1$ 仍为真实外场。

## 范围

切线版与可变剂量的推论见[连续版本](continuum.md)。此前[树上精确三次幂](tree.md)允许某些胞有强荷，但须计入局部导数代价。(1) 只要求球内实际荷弱，允许有序、无序、任意多位置和尺度。其导数误差在乘 $p_i$ 后可求和，未把三次根的总误差控制在 $o(Q)$。

[matrix]: ../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性
[ext]: ../../20261211-ising-c4-09/cosine/exterior.md
[stop]: ../../20261211-ising-c4-09/cosine/stopping.md
[dilute]: ../../20261211-ising-c4-09/cosine/dilute.md
[packet]: ../../20261211-ising-c4-09/cosine/packet.md
[stretch]: ../../20261211-ising-c4-09/cosine/stretch.md
[three]: ../../20261211-tangent-uniqueness/rigidity/vertex.md
[cap]: ../../20261211-tangent-uniqueness/defect/capacity.md
[value]: ../../20261211-ising-c4-09/deform/value.md
