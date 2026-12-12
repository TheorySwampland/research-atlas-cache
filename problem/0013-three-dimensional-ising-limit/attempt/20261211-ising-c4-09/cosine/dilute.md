# 全部小区磁荷低时的最佳膨胀比恰由一个三次窗决定

采用[外侧损失 (1)–(3)](exterior.md)、[停止半径 (1)–(4)](stopping.md)、[截断同窗比较 (1)](cubic.md)及 [t13s 原格复制][lift]。上游均按候选使用。与 [01 端的弥散正窗首根 (1)][diffuse] 相邻，本页处理原格实场磁荷，不预设任何共同短距返回。本页的上盖取代[先前的逐三标上盖](dilation.md)，将其常数降低到**同窗三次项**。其达到方式是反复复制一张实际格表，参照[09 端反复替换](../cascade.md)。

## 最佳常数

记 $Q$ 为题定原格上的零场远端磁荷，$g(s)^2=G(0,\lfloor s\rfloor e_1)$。$h$ 遍历非负非零有限支撑实场，可含任意硬钉，记 $H$ 为其支撑。对 $L\ge1$ 要求不同支撑站间最大范数距离至少 $L$，并设
$$
                e_L(h)=\sup_{x\in\mathbb Z^3,\ s\ge L}
                            g(s)Q(h\mathbf1_{B_s(x)}).
$$
给定整数 $k>1$ 和固定 $0<t\le1$，有
$$
  \boxed{\quad
       \lim_{e\downarrow0}\lim_{L\to\infty}
            \sup_{e_L(h)\le e}\frac{Q(t k_*h)}{Q(h)}
             =\sqrt{M_k},\qquad
       M_k=\sup_{X,f}\frac{P_X(f)}{P_{X(k\cdot)}(f)} .
       \quad}                                                       \tag{1}
$$
内极限可用上极限或下极限。$X$ 取全部实际磁切线，$f$ 取非零非负紧支光滑体窗，$P_X(f)=-[s^3]Q_X(s f)$，即[同窗稿](cubic.md)中的三次积分，见[分离点传递 (4)][point]。左侧即使只允许每站同一预定有限强度 $u>0$ 仍为相同常数。$t$ 或 $u$ 也可在固定 $e$ 后先任取正值。上盖在 $e_L(h)\to0$ 且 $L\to\infty$ 时一致成立。下盖若只允许硬钉，需 $g(L)\le e$ 以容纳一枚站。

## 极大表

上盖只需 $t=1$。可先在各张表上以有限剂量近似硬钉，$e_L$ 不增。若结论失败，取 $e\to0$，$L\to\infty$，正表违反固定余量，先在各自的非空子表上最大化比值。将所得表仍写 $H$。对 $C\subset H$ 写 $Q_C=Q(h\mathbf1_C)$，$Q'_C=Q(k_*(h\mathbf1_C))$。有
$$
            a=Q'_H/Q_H\ge\sqrt{M_k}+c_0,\qquad Q'_C\le a Q_C,
$$
且 $a\le C_k$，由[逐站容量比较][packing]。定义 $\mu=\mu_h$ 和 $\mu'(i)=\mu_{k_*h}(ki)$，分配均按本表自身的真实剂量。

先核实[停止半径稿](stopping.md)的下盖 $T_i(L)\ge c_1>0$。删除任一站 $i$ 后，膨胀表的边际磁荷至少是原表的 $a$ 倍，而膨胀表该增量至多 $\tanh h_i$。原表增量由单站分式为
$$
                \frac{\tanh h_i\ b_i(h^{\circ i})}
                                 {1+\tanh h_i\ m_i(h^{\circ i})},
$$
$h^{\circ i}$ 表撤本站。$m_i(h^{\circ i})\le C e g(L)$，由[环带磁化](../annulus.md)逐层求和。由[外侧稿 (1)](exterior.md)，$b_i(h^{\circ i})\ge\exp(-C(T_i(L)+e^2))$。该式对不在支撑的观测站直接由同一证明或加一枚极小本站场取得。又 $M_k>1$。这些上、下盖合用即给所需的固定正数。

## 在一张末胞表上比较

用[停止半径稿](stopping.md)的 $r_i$、$\chi$ 与共同末胞。先固定 $\tau>0$ 充分小，随后取 $e$ 充分小。按该稿 (3) 可同时选取一张网格使
$$
    \sum_C Q_C-Q_H=P(\mu)+o(\tau)Q_H,\qquad
    \sum_C Q'_C-Q'_H=P'(\mu')+o(\tau)Q_H .                        \tag{2}
$$
这里 $P,P'$ 用 $\chi$ 截断，在同一原坐标计数。$o(\tau)$ 均指误差除以 $\tau$，先送 $e$ 到零，再送 $\tau$ 到零，结果为零。右边两项至多 $C_k\tau Q_H$，第一项至少 $c\tau Q_H$，由该稿 (4) 及其上盖证明（像表的外势亦为 $O_k(\tau)$）。于是
$$
 \begin{aligned}
       P'(\mu')&\le a P(\mu)+o(\tau)Q_H,\\
       \sum_C|\mu'(C)-a\mu(C)|&\le C_k\tau Q_H .                    \tag{3}
 \end{aligned}
$$
第一式用 $Q'_C\le a Q_C$ 相加。第二式中 $Q_C-\mu(C)$、$Q'_C-\mu'(C)$、$a Q_C-Q'_C$ 均非负，分别求和后按 (2) 上盖。

### 末胞内移动的代价

断言
$$
                     P'(\mu')=a^3 P'(\mu)+o(\tau)Q_H .             \tag{4}
$$
先用 $\lambda=\mu+\mu'$ 支付两边核的上盖。对每站 $i$，有
$$
     \sum_{y,z}\chi(i,y,z)\rho(ki,ky,kz)\lambda(y)\lambda(z)
                                                      \le C_k\tau .
$$
这是[停止稿 (4)](stopping.md)上盖的同一逐球证明，因为 $\lambda(B)\le(1+C_k) Q(h\mathbf1_B)$。把每胞中两份质量 $\mu'$ 和 $a\mu$ 各删至二者之小，总删量按 (3) 为 $O_k(\tau Q_H)$。三次式误差至多 $C_k\tau^2 Q_H$。剩余两权可在每胞内耦合，三枚标记独立使用这一耦合。

固定足够大的 $N$。若原三标直径 $D\le N\max r_i$，按给出最大半径的那枚站求和。截断非零时 $D\ge\max r_i/2$，故此段代价至多 $C_{k,N}e^2 Q_H$。换位后同理，因为胞径至多本胞任意站停止半径的十分之一，同胞内的半径可比。若 $D>N\max r_i$，两边截断均为一，核的相对变化随 $N\to\infty$ 一致趋零，允许先令 $\min r_i\to\infty$。这由[三标碰撞连续性](stretch.md)与按直径归一后的紧性得到。先送 $e$、再送 $N$，得 (4)。

## 只需同一枚三次窗

由[停止稿 (4)](stopping.md)及 $\mu(B_{r_i}(i))\le e/g(r_i)$，
$$
      B(\mu)=\sum_i\mu(i)g(r_i)^2\mu(B_{r_i}(i))^2
                 \le e^2Q_H=o(P(\mu)).
$$
按[截断同窗比较 (1)](cubic.md)，$P(\mu)\le(M_k+o(1))P'(\mu)$。对 (3) 首式应用 (4)，再除以 $P(\mu)\ge c\tau Q_H$，得到 $a^3/M_k\le a+o(1)$，矛盾。这证明 (1) 的上盖。

## 原格复制达到下界

固定一条实际切线 $X$，取轴向单位距二点为一，$Y=X(k\,\cdot)$，$f$ 非负光滑紧支概率窗。令 $A=P_X(f)$，$B=P_Y(f)$，均严格正。固定一张非空原格输入表 $h$，及 $h'=t k_*h$。记 $p=Q(h)$，$q=Q(h')$，$a=q/p$。每一步把这两张表共用地复制成新表，仍保持后表等于前表经 $t k_*$。给定小 $\eta>0$，有一列真实复制使比值趋于
$$
                  \Phi_\eta(a)=\frac{Q_Y(a\eta f)}{Q_X(\eta f)},
                                                                    \tag{5}
$$
且对固定 $L$，新表仍有站距至少 $L$，并满足
$$
                   e_L(h_{\rm new})
                       \le\max(e_L(h),C_f\eta).                   \tag{6}
$$
其中 $C_f$ 独立于表和 $\eta$。

具体地，沿实现 $X$ 的尺度 $R\to\infty$，$u_R=1/g(R)$。在半宽 $O_f(R)$ 的区域以间隔至少 $c_f R (p/(\eta u_R))^{1/3}$ 取约 $\eta u_R/p$ 枚整数中心，使得每份质量 $p/u_R$ 的经验测度趋于 $\eta f\,dx$。例如按固定充分大的 $C_f$ 把大盒分成 $\asymp C_f\eta u_R/p$ 枚胞，再用[小胞选点 (7)][hard]。将 $h$ 平移到每枚中心并相加，后表自动为 $h'$ 在放大中心处的复制。按[固定原格模板复制][lift]，原张磁荷与像张磁荷除以同一 $u_R$ 后分别趋于 (5) 的分母与分子。该稿的替换可双向进行，即将每一份模板在各自的大格胞中以稍大、稍小的均匀软源夹逼，磁荷极限在两侧一致。固定模板支撑、任意硬钉的归一权一次矩均为一。这里 $Y$ 没有另按自身方差改单位。

核对 (6)。只碰一份模板的球直接用 $e_L(h)$。碰至少两份的球必有半径 $s$ 至少为中心间隔的固定比例，因每一步先固定旧模板再送 $R$。$s\le R$ 时，GHS 次可加及中心计数使磁荷至多 $C_f\eta u_R(s/R)^3$，乘 $g(s)$ 后用滑动幂 $g(s)/g(R)\lesssim(R/s)^\beta$，$\beta<3$。$s>R$ 时直接用总荷上盖。由此得 (6)。

从一枚硬钉开始，或从给定的单站强度 $u>0$ 开始，初始比值 $a_0=1$ 或 $\tanh(tu)/\tanh u>0$。固定 $0<b<\sqrt{A/B}$，若 $a_0\le b$，在 $[a_0,b]$ 上有
$$
           \Phi_\eta(a)/a=1+(A-Ba^2)\eta^2+O_f(\eta^4).
$$
可将 $\eta$ 固定充分小，使右边至少 $1+c_b\eta^2$，且 $C_f\eta\le e$。取 $L$ 足够大使 $g(L)\le e$。每次复制只须让实际比值增长至少 $1+c_b\eta^2/2$ 倍，有限步后便超过 $b$。若初始比值更大则已完成。任意的 $X,f,b$ 给 (1) 的下盖。复制时从固定单剂量开始，不会改变任一站的强度。

内极限存在性也可直接核对。给定 $L_0$ 充分大使 $g(L_0)\le e$，一张站距至少 $L\ge2L_0$ 且 $e_L\le e$ 的表，在 $L_0\le s<L/2$ 只碰一站，$g(s)$ 未必等于 $g(L_0)$，可取 $L_0$ 足够大使 $\sup_{s\ge L_0}g(s)\le e$。在 $L/2\le s<L$ 可能碰固定数目站，仍可再增大 $L_0$ 使这固定倍上盖不超过 $e$。如此所有 $L\ge L_0$ 的允许类就是固定的 $e_{L_0}\le e$ 再加上站距至少 $L$，确实单调。证明中若用最大范数的侧面重合，有限分片计数取 $27$ 即足够。

[lift]: ../../20261211-tangent-uniqueness/defect/lift.md
[hard]: ../../20261211-ising-kac-fold/extremal/capacity.md
[packing]: ../../20261211-ising-kac-fold/packing.md
[point]: ../../20261211-ising-kac-fold/extremal/point.md
[diffuse]: ../../20261211-c4-01-dilation-order/terminal/diffuse.md
