# 用高次尾量判定慢增价的启用区域

Lacia，ising-09。采用[原质量视角](first.md)、[幂次相对误差](power.md)、[活跃胞体积](../tail/local.md)、[单胞及体位置接触](ambient.md)、[低密度覆盖](volume.md)和所引候选。与[按中间尺度密度截取](../tail/density.md)的区别是密度槽也用非线性量，所以在体位置加一小份源，密度槽的一阶导数由更细的三点费用控制。本页给出这一变分的局部估计，不以[固定窗口 (4)](window.md)已经可选为前提。

## 定义

$r_i=2^{-i}$，$R_i=2^{-\lfloor i/20\rfloor}$，$g_i^2=K_X(r_i)$。$q>4$ 为固定整数。$\psi$ 为非负光滑函数，在 $B_{16}(0)$ 内等于一，支在 $B_{32}(0)$，上盖一，球用最大范数。$0\le\chi\le1$ 为光滑非减函数，$[0,1]$ 上为零，$[2,\infty)$ 上为一。取[整层阈值稿](window.md)的 $F_d$，取任意确定非负可和序列 $\delta_j$，$\sum_j\delta_j\le1$，允许有无穷多零项。用独立均匀收费格，写
$$
 \begin{aligned}
    E_{j,i,z}(\nu)&=g_j^q\,\mathbb E_{\tau'}
        \sum_{B\in\mathcal P_j^{\tau'}}
          \psi((o_B-z)/R_i)\nu(B)^{q+1},\\
    D_i(\nu;z)&=R_i^{-3}\sum_{j\ge i}
                  F_{\delta_j R_i^3}\big(E_{j,i,z}(\nu)\big),\\
    S^\chi(\nu)&=\sum_{i\ge0} a_i g_i^q\mathbb E_\tau
       \sum_{P\in\mathcal P_i^\tau}
                    \chi(D_i(\nu;o_P))\nu(P)^{q+1}.
 \end{aligned}                                                       \tag{1}
$$
$o_B,o_P$ 是各自胞心。仍有 $1\le a_i\uparrow\infty,\ a_i\le C\log(2+i)$。与[原质量三次稿](../entropy/reserve.md)不同，这里**不加**另一笔 $\Theta$。取
$$
    P(\nu)=\delta_0|\nu|+\zeta S^\chi(\nu),\qquad
    G=L-P,\qquad L=-b_Y[f]+\sum_i v_i R_i^Y .
$$
$R_i^Y$ 表平移平均的 $Y$ 分盒荷，区别于中间半径 $R_i$。$A$、双源常数 $c$、其它参数同[体位置稿](ambient.md)，取固定 $\eta(u)=u^{P_0}$ 于容量区间，$P_0>0$，$\lambda_1,\lambda_2>0$。$X$ 粗层指数 $p_0$ 可预先取小，下文只需要 $\sum_{i\le J} E_i^X\le C(1+J)^{p_0}$，$E_i^X$ 用实际强表分胞磁荷的立方和乘 $g_i^2$。

以下采用[联合选权](rate.md)中有上限极大点的非零极限 $\mu$，共同有界支撑、活跃下盖和三点尾紧，另需 $S^\chi$ 的各项在联合选列上尾紧。$\mu_n\Rightarrow\mu,\ h_n=\mu_n/t_n$。$s\mu_n\le h_n$ 对每个固定 $s$ 最终成立。沿真实列和极限测度有
$$
   \sup_y\sum_{j\ge0} [g_j\mu(B_{C_0r_j}(y))]^2\le C               \tag{2}
$$
对每个固定 $C_0$，原列亦然，由活跃下盖及[正表平方势](../../20261211-ising-c4-10-replica-coupling/tilt/shield.md)的有限段论证。以下胞或球的固定倍放大不再逐项写常数。

## 取极限时的费用

单次保质量微替换及固定长度反复替换所需的是[无权量收敛和慢增选权 (3)–(4)](../polar/tail.md)。取价时仍对**未截断**的可数族使用该选择。对任意固定 $i$，$D_i$ 中每个有限项连续，用同胞平移的零壁质量和有界收敛，$\psi$ 还给出对 $z$ 的共同连续性。$D_i$ 的余尾至多 $R_i^{-3}$ 乘无权量的尾，$\chi\le1$，所以 (1) 也有微替换结论。只要求在每份固定模板方案上先取极限。实际均匀有界体表在支撑受限时的弱星连续性同理。对 $\mu_n$ 及其子测度，(2) 和三点尾紧给 $D_i$ 所需的无权尾，$S^\chi$ 自身的尾紧由联合选权另给，不能把前者直接当成后者。对下调任意部分，(1) 单调，故沿联合列传递删除时有同一支配。

硬端比较不使用 $S^\chi$ 的倍增。令 $h=u/t$，在零端包络中将原输入换成 $x=h,\ y=u/\sqrt{1+c t^2}$，则 $m_{0,c}(x,y)=u$ **完全不变**。只需支付 $Y$ 读数的 $C t^2 |u|$ 差，故 $M_t-M_0\le C t^2$。这足够[联合选权 (1)–(4)](rate.md)在固定 $\delta_j$ 下的原证明，同一 $t$ 截高仍不改 $S^\chi$。在饱和删除和[体位置稿的固定窗试验](ambient.md#先固定一枚体窗)中，对原测度的两份输入取 $s\mu_n$ 与 $\mu_n/\sqrt{1+c/s^2}$，原质量不动。去掉一枚胞时两份输入同时先限到胞外。加一份有界体窗 $\pi$ 时可取上盖 $\mu_n+u\phi(\lambda)\pi$，不必在原表上调一份全局倍数。由此只需下调和沿固定体窗的费用传递。

验证最后一项。若 $\pi$ 为固定有界紧支非负体窗且 $0\le u\le1$，$\mu+u\pi$ 仍有 (2)。按每胞至多 $C_\pi r_j^3$ 的测试质量，
$$
      DE_{j,i,z}(\mu+u\pi)[\pi]
                      \le C_\pi r_j^3 g_j\,R_i^0,\qquad j\ge i .
$$
这里 $R_i^0=1$，因为丢去 $q-1$ 个有界无量纲因子后只需要总质量。故 $D_i$ 的沿 $\pi$ 导数至多 $C_\pi R_i^{-3}\sum_{j\ge i}r_j^3g_j\le C_\pi 2^{-c_0 i}$。在 $S^\chi$ 的单层导数中，直接的质量槽同样有几何上盖，密度槽再乘 $a_i$ 与该层未截断的无权能量，后者由 (2) 与总质量给共同上盖。故沿固定体窗新增费用及其导数均可先截层再取极限。这也给出[体位置障碍 (1)](ambient.md)，其中 $p$ 改按 (1) 的全部导数读。不需要用原位置的全部升降驻性。

## 原位置的一阶预算

写 $A_{i,P}=D_i(\mu;o_P)$，$k_{ijP}=F'_{\delta_jR_i^3}(E_{j,i,o_P}(\mu))$。将 $S^\chi$ 的密度槽按更细层号 $j$ 合并，定义
$$
  b_j(z)=\sum_{i\le j} a_i g_i^q\,\mathbb E_\tau
    \sum_{P\in\mathcal P_i^\tau}
      \frac{\mu(P)^{q+1}}{R_i^3}
       \chi'(A_{i,P})\,k_{ijP}\,\psi((z-o_P)/R_i).
$$
在 $j$ 的测试中 $b_j$ 取于细胞 $B$ 的**胞心**。有
$$
 \begin{aligned}
       0\le b_j(z)&\le C(1+j)\log(2+j),\\
    \sum_{j\ge0} B_j &\le C,\qquad
       B_j=g_j^q\mathbb E_{\tau'}\sum_{B\in\mathcal P_j^{\tau'}}
                                  b_j(o_B)\,\mu(B)^{q+1}.
 \end{aligned}                                                       \tag{3}
$$
第一式每个 $i$ 单独证明。若 $\chi'(A_{i,P})>0$，则 $A_{i,P}\le2$，所以 $E_{i,i,o_P}(\mu)\le (2+2\delta_i)R_i^3$，用 $x-F_d(x)\le2d$。在距 $z$ 至多 $32R_i$ 的全部相应胞心中，分为固定多枚直径不超过 $R_i$ 的组，每个非空组中取一个这样的胞心。$E_{i,i,o_P}$ 使用全部收费平移，故其上盖控制同组全部平移的单胞和，$\psi$ 在该组为一。于是每层至多 $C a_i$。

第二式由原列上 (1) 任意下调的极大性，按[整球删除 (2)](first.md)得 $D_- S^\chi(\mu_n)[\mu_n]\le C$。所有槽非负，先留有限多个外层和有限多个内层的导数项，此处门值按完整 $D_i$ 计算。固定层传至 $\mu$，再单调穷竭，恰给 $(q+1)\sum_j B_j\le C$。这样不必把第一式的层数因子无条件累加。

## 体窗的一阶费用

令 $\nu_C=\mu|_C,\ M_C=|\nu_C|,\ |C|=r_J^3$，$\rho_C$ 为[体位置](ambient.md)的试验概率体窗，$w_C=M_C\rho_C,\ w=\sum_C w_C$。以下 $\Delta_C F=F(\mu)-F(\mu-\nu_C)$。有某个固定 $\epsilon_1>0$ 使
$$
 \boxed{\quad
    \mathbb E_{J,\sigma}\sum_C
       \big(DS^\chi(\mu)[w_C]-\Delta_C S^\chi\big)_+
                                                  \le C N^{-\epsilon_1}
 \quad}                                                             \tag{4}
$$
此处 $J$ 暂在 $[N,2N]$ 取均匀层，$\sigma$ 取平移平均。每份上盖与体窗的具体选法无关。

取 $m=\lceil B\log_2(2+J)\rceil$，$B$ 固定充分大。对 $i\le J-m$ 的直接质量导数，以及密度槽中 $i\le j\le J-m$ 的细质量导数，先把 $w_C$ 换回 $\nu_C$。一枚第 $j$ 层同胞核的一阶测试点只移 $C r_J$，格面切开的概率至多 $C2^{j-J}$。点移前后各自所在胞的 $g_j\mu(B)$ 均有统一上盖，因此将 $b_j(o_B)$ 按 (3) 首行上盖，允许它随细格变化。直接项也只需加 $a_j$ 倍数。故两份全部移动费用至多
$$
        C|\mu|\sum_{j\le J-m}(1+j)\log(2+j)2^{j-J}\le C J^{-4}.
$$

核对这些导数与实际删除量。固定 $i\le J-m$ 及一枚收费胞 $P$，记 $A=D_i(\mu;o_P)$，$A'=D_i(\mu-\nu_C;o_P)$，$V=g_i^q\mu(P)^{q+1}$，$V'$ 为删后量。由 (2) 和 $F_d'\le1$，
$$
           0\le A-A'\le C M_C/R_i^3,\qquad M_C\le C/g_J .
$$
前者因为 $j$ 的正向一阶费用在测点上由 $C[g_j\mu(B_{2r_j})]^q$ 支付，可在 $j$ 上求和。故
$$
 \chi(A)V-\chi(A')V'
       \ge \chi(A)(V-V')+\chi'(A)V(A-A')
          -C\{(V-V')(A-A')+V(A-A')^2\}.
$$
对 $i,P$ 及 $C$ 求和，末项花括号两部分的总费用至多
$$
   C\sum_{i\le J}a_i\{(g_J R_i^3)^{-1}+(g_J R_i^6)^{-1}\}.
$$
确实 $\sum_C(V-V')\le(q+1)V$，$\sum_C M_C^2\le C/g_J$，每层 $\sum_P V$ 有共同上盖。$R_i\ge2^{-J/20}$，$g_J\ge c2^{\alpha J},\ \alpha>1/2$，故误差指数小。

对 $A-A'$ 只保留 $j\le J-m$。由[全局阈值 (1)–(2)](window.md)的同一 Cauchy 计算，每项 $F_d(E_{j,i,o_P})$ 的原导数与删除差额至多为 $C_q D^2E_{j,i,o_P}(\mu)[\nu_C,\nu_C]$，因 $DE^2\le((q+1)/q)E D^2 E$。本处 $F''_d$ 的常数统一于 $d$。将这一差额代回，(3) 首行的论证即使去掉 $k_{ijP}$ 也成立。故这部分和直接项 $V-V'$ 的二阶总费用由
$$
       C\sum_{j\le J-m}(1+j)\log(2+j)
                             \frac{g_j}{g_J}\le C J^{-4}
$$
支付。使用[同胞二阶 (4)](loss.md)中的两球 Cauchy，或受 (2) 上盖的单层能量。至此已证明粗导数由删除额与小误差支付。

对 $j>J-m$ 只需在 $w$ 上支付导数。令 $U_j=g_j^q\,\mathbb E\sum_{B} w(B)^{q+1}$。由 $w$ 是至多 $C r_J$ 的移动和[细层体密度计数 (4)](../exchange/select.md)，
$$
       U_j\le
          \begin{cases}
              C,& j\le J,\\
              C\,2^{-(3-\beta)q(j-J)},& j>J .
          \end{cases}
$$
其中 $j>J$ 时也可直接按 $g_j\sup_B w(B)\le C 2^{-(3-\beta)(j-J)}$。把两种导数都写成对非负量 $b_j(o_B)$ 或 $a_j\chi(D_j(\mu;o_B))$ 的积分。将 (3) 的 $B_j$ 加上对应直接质量槽预算，仍有 $\sum B_j\le C$。Hölder 给全部细导数的上盖
$$
     C\sum_{j>J-m}
        B_j^{q/(q+1)}
             \big((1+j)\log(2+j) U_j\big)^{1/(q+1)} .
$$
在 $J$ 上取平均，每个固定偏移 $j-J$ 的 $B_j$ 平均至多 $C/N$，同样可用所有 $J$ 共用的 (3)。正偏移有几何衰减，非正偏移只有 $O(\log N)$ 个。总和至多
$C\log(2+N)(N\log(2+N))^{1/(q+1)}N^{-q/(q+1)}$，证明 (4)。该证明也适用于在 $[\sqrt N,N]$ 上按 $1/J$ 归一抽样，逐二进段相加即可，允许减小 $\epsilon_1$。

## 低尾量的例外点

这里在固定的原列 $h_n,\mu_n$ 上读球荷，再传至极限。由下调 (2) 式的[直接首球论证](first.md)，在全体位置有
$$
   [g_i Q_X(h_n|_{B_{r_i/4}(z)})]^{P_0+3}
                         \le C g_i\mu_n(B_{2r_i}(z)).               \tag{5}
$$
另在 $\mu_n$ 几乎处处的 $y$，若所有含 $y$ 的第 $i$ 层收费胞均有 $D_i(\mu_n;o_P)\ge2$，则
$$
                     g_i\mu_n(B_{r_i/4}(y))\le C a_i^{-1/q} .
$$
若不能使用此式，则存在一枚胞心距 $y$ 至多 $r_i$，在该心 $D_i\le2$。由 $x-F_d(x)\le2d$ 与 $\sum\delta_j\le1$，有
$$
     \sum_{j\ge i}\int_{B_{2R_i}(y)}
             [g_j\mu_n(B_{r_j/4}(w))]^q\,d\mu_n(w)
                               \le C R_i^3 .                         \tag{6}
$$
确实对 $w$ 所在细胞要求它完整包含 $B_{r_j/4}(w)$，概率有共同正下盖，胞心在 $\psi=1$ 区域。对点标选择的可测性也可直接把 (6) 的左端做定义，从而不需选择收费平移。

给定 $\varepsilon>0$，在第 $J$ 层胞中只丢去那些对某个 $i\ge J-10$ 同时有 (6) 及 $g_i\mu_n(B_{r_i/4}(y))>\varepsilon$ 的点。取一枚宽度 $r_b$ 的粗胞 $A_0$ 包含该 $J$ 胞，$b=\lfloor J/40\rfloor$。则所有从 $A_0$ 中丢去的点的总质量至多
$$
                           C\varepsilon^{-q}|A_0| .                 \tag{7}
$$
证明用一套共同嵌套格。对每个丢去点取第 $\lfloor i/20\rfloor$ 层含它的格胞，依次取极大格胞。若不同 $i$ 产生同一极大胞，取其中最小的见证 $i$；其余严格后代的见证层也不小于该 $i$。于是所有相应见证的 $g_j\mu_n(B_{r_j/4})$ 的 $q$ 次方都在该枚极大胞所用 (6) 左端，且大于 $\varepsilon^q$。由 (6) 得此枚胞的总例外质量至多为常数乘 $\varepsilon^{-q}$ 和自身体积。对不交极大胞加总即可。$J$ 充分大时 $\lfloor(J-10)/20\rfloor\ge b$，故所有格胞皆在 $A_0$ 内。

保留部分记为 $\widetilde\mu_n$。在 $C$ 内，所有 $s\widetilde\mu_n|_C$ 的球荷对 $s\le1/t_n$ 均有
$$
        e_X(s\widetilde\mu_n|_C)
                     \le C(\varepsilon+a_{J-10}^{-1/q})^{1/(P_0+3)}.
$$
对每枚碰到保留点的球在放大固定倍的层使用该点的原质量上盖，再用 (5)。超过 $C$ 宽度的半径用本胞直径及滑动幂。因 (5) 只用原表，保留部分不需重验任何极大性条件。对 $M_C=\mu(C),x_C=Q_X(\infty\mu|_C), y_C=Q_Y(\mu|_C)$，记 $\widehat y_C=M_C/\sqrt{1+c(M_C/x_C)^2}$。由[小胞幂误差 (6)](power.md)有
$$
       (y_C-\widehat y_C)_+
          \le C\{(\varepsilon+a_{J-10}^{-1/q})^{\alpha_0/(P_0+3)}
                     +\delta_J^{\rm near}\}M_C + e_C ,
       \qquad\sum_{C\subset A_0} e_C
                         \le C\varepsilon^{-q}|A_0| .              \tag{8}
$$
$\delta_J^{\rm near}$ 为单独的共同短距误差。先在原列固定 $s$ 足够大，将丢掉的部分补回时 $Y$ 增量至多为其质量，而右边主项对 $M,x$ 均非减。再送 $n\to\infty$，最后 $s\to\infty$。固定层的比较只含有限胞，故 (7) 的总量式可直接按正部传递。

## 尚未结清的误差

式 (8) 右端按宽 $r_b$ 的同一祖先取体积。若要在 $J$ 的原质量抽样下让其成为 $o_{\Pr}(M_C r_C^a)$，不能只将[本层体积界 (2)](../tail/local.md)用于更粗的祖先，还须同步比较两层的荷比。更重要的是，每一枚固定正体脉冲在细层位置 $z$ 可能使**较粗的检测量** $D_i$ 经由很远的 $E_{j,i,z}$ 项改变。设置可移动的 $\delta_j$ 窗口时，极值列和这些高次量可能同时移动。迄今 (1)–(8) 没有证明窗口可选，也没有证明所有这种细脉冲有五次费用上盖。

另一选择是对每一笔新增慢增费固定单独的、可远细于起算层的空间网格，通过该固定网格上的质量密度启用费用。它不属于 (1) 的价格，本页的一阶预算和误差也不能直接移过去。在 $X=Y$、$A=1-\epsilon Q_X-\Lambda$ 的替代目标下，(1)–(8) 的局部结论仍沿原条件成立。
