# 逐胞驻性在源质量下成立

ising-10 内部 tilt，Lacia。采用[压缩 (1)–(8)](compression.md)、[绝对误差 (1)–(7)](balance.md)、[重叠 (1)–(7)](overlap.md)及其上游。以下为条件候选证明。压缩只作用在任意选中的胞，保留其余原场。对 $X$ 在**目标值的差**中将保留部分换为有效胞，不在邻居任意贴壁的情形下搬运两表的梯度。

## 目标与价格

沿用压缩稿的 $F_t,A,\Lambda,P,\mu=u\,dx,h=u/t,c,x_C,y_C,M_C,\sigma,\rho_C$，以及驻性稿的 $H(x)=-DA(x),\widehat y_C,z_C,m_C^0$。$P(m)=(\delta+w_\infty)|m|+\zeta S(m)$。以下 $X$ 端用
$$
              x=\sum_{C\in\mathcal P_J^\sigma} x_C\rho_C .
$$
$X$ 价格取 $\beta_j=(1+j)^{-p}$，先固定 $0<p<1/3$，再令 $0<\kappa<1-3p$。在 $Y$ 端选慢增项时要求 $a_j\le C(1+j)^\kappa$。这只需把[慢增选权](../../20261211-ising-c4-09/polar/tail.md#同时选取权)的第 $l$ 次升级推至 $N_l\ge (l+1)^{1/\kappa}$。可用[联合选权](../../20261211-ising-c4-09/diffuse/joint.md)同时令 $S$ 尾一致紧。$w_j$ 最后选，$W_j=w_\infty-w_j$ 只要求趋零。其余均同压缩稿，不加入平方奖励或磁化代价。试验列满足该稿所列统一有界和弱荷前提，以及[驻性 (5)](balance.md#一份保持-y-端的有效源)的活跃点幂和上盖。以下也允许把 $\rho_C$ 换成任意合乎[重叠稿](overlap.md#声明)固定几何条件的概率密度，只须紧支于 $D$。不再要求整表使用共同卷积核。

对每枚非空胞定义
$$
    L_C=DP(\mu)[\rho_C],\qquad U_C=H(x)[x_C\rho_C],\qquad
       V_C=c L_C M_C^3/x_C^2 .
$$
$L_C$ 在这里使用压缩前的原收费源。令
$$
   H_J^*=2^{-\gamma J}+\sum_{l\ge0}2^{-\gamma|l-J|}E_l,\qquad
   B_J=(1+J)^\kappa H_J^*+\Delta_t(u)+t^2 ,
$$
$\gamma>0$ 按需减小。对任一 $\varepsilon>0$，定义可检验的坏胞
$$
  \mathcal B_J=\{C:\ M_C>0,\ |U_C-V_C|>\varepsilon(U_C+V_C)\}.
$$
则对于所有充分大的 $J$，
$$
 \boxed{\qquad
    \mathbb E_\sigma\sum_{C\in\mathcal B_J} M_C
         \le C_\varepsilon T_J^{2/3} B_J^{1/3}+C\,t T_J .
 \qquad}                                                           \tag{1}
$$
常数独立于细端能量的衰减速度，起用层号允许依赖 $W$、弱荷包络和 $\varepsilon$。这个结论不将每个胞的比例都限制在固定区间。

在联合近极大列上先送 $t=t_n\to0$，取固定层极限，再于每段 $N\le J\le 2N$ 选 $H_J^*\le C N^{p-1}$ 的一层。于是 (1) 右端在前一极限下至多为 $C_\varepsilon N^{(3p+\kappa-1)/3}\to0$。因此
$$
 \boxed{\qquad
    (x_C/M_C)^3 H(x)[\rho_C]-c L_C
                  \ \longrightarrow\ 0
         \quad\text{按 }\ d\sigma\,d\mu_n(i)\text{ 的测度收敛},\quad
                         C=C_J^\sigma(i).
 \qquad}                                                           \tag{2}
$$
这是所列两重极限中的收敛，$L_C$ 有统一正上下盖，证明见下。若 $S$ 尾联合紧化，则 $L_C$ 可按同一收敛意义换为 $DP(\mu_n;i)$ 的密度。本页所用 $U_C$ 仍是在全部 $X$ 胞同时存在时计算。比仅有 $o(D_J)$ 的[平均绝对误差](balance.md#平均绝对差)强之处在于，不论 $D_J$ 是否集中在特别少的胞上，都能检测一份固定正源质量上的比例偏差。

## 部分摊开的共同费用

对任意依赖 $\sigma$ 的可测编号子集 $I$，允许每枚原胞暂取原场或摊开场。三份上盖均与选择无关。

第一，对 $X$，取 $1/2\le d_C\le2$，对 $C\notin I$ 令 $d_C=1$。定义
$$
       h_{I,d}=\sum_{C\notin I} h|_C+\sum_{C\in I} d_C x_C\rho_C,
       \qquad x_d=\sum_C d_C x_C\rho_C .
$$
有
$$
 \mathbb E_\sigma\big[A(h_{I,d})-A(h)-A(x_d)+A(x)\big]
                                              \ge -C H_J^* .       \tag{3}
$$
在 $Q_X,m_X[f],b_X[f]$ 及 $\Lambda_{\le J}$ 中，$h_{I,d}$ 到 $x_d$ 只需处理尚未改变的胞，按[重叠稿 (1)–(7)](overlap.md)和[祖先稿 (4)–(10)](ancestor.md)的逐胞证明，总绝对差的期望至多 $C H_J^*$。当前其余摊开分量多出的 $d_C$ 只在统一上盖中付固定倍。特别在[整胞组比较 (4)](overlap.md#局部上盖与整胞组)的下盖方面，可在染色后把已摊开的场增至 $8d_C x_C\rho_C$，独算荷至少 $3 x_C$，再撤掉倍数八。所有相关弱荷要求事先按固定倍数选小。$h$ 到 $x$ 同理。此处 $\Lambda_{\le J}$ 的估计用带绝对值的[祖先 (2)](ancestor.md#结论)。

对 $l>J$，只需用 $\Lambda_{>J}(x)\le C E_J$ 和
$$
        \Lambda_{>J}(h_{I,d})-\Lambda_{>J}(h)\le C H_J^* .
$$
后一式先保留未动原场，按单调性丢掉被删部分的节省。记 $v=\sum_{C\in I}d_C x_C\rho_C$。每枚 $l$ 胞 $P$ 的新增荷至多 $v(P)$，费用增量至多 $C g_l^2[Q_X(h|_P)^2 v(P)+v(P)^3]$。由密度及有界重叠，
$$
             g_l^2\sum_{P\in\mathcal P_l^\tau} v(P)^3
                       \le C 2^{-(6-2\beta)(l-J)} E_J              \tag{4}
$$
对任意平移成立。$\beta$ 是滑动上幂。Hölder 求和即可。得 (3)。

第二，对 $Y$，令 $u_I=\sum_{C\notin I}u|_C+\sum_{C\in I} y_C\rho_C$。则
$$
 \begin{aligned}
    \mathbb E_\sigma\big[\,|b_Y(u_I)[f]-b_Y(u)[f]|\,\big]
       +\sup_{0\le l\le J}\mathbb E_\sigma |R_l(u_I)-R_l(u)|
                   &\le C H_J^*,\\
   \sup_{l>J}\mathbb E_\sigma
     \left[R_l(u)-R_l(u_I)-\sum_{C\in I}(M_C-y_C)\right]
                   &\le C H_J^* .
 \end{aligned}                                                     \tag{5}
$$
首行同[重叠稿 (1)、(2)](overlap.md#声明)，只替换选中编号，独立粗格的切分损失仍可由整份原场及全部摊开分量支付。$Y$ 层能量由 $X$ 版本乘常数支付，由 $y_P\le C x_P$。活跃下盖另给 $M_P\le C x_P$。次行先删除选中部分，损失至多 $\sum_{C\in I}M_C$，再向每个 $l$ 胞加回选中摊开分量。增量至少为该部分质量减去它对 $1-b_Y$ 的积分，梯度只在此 $l$ 胞重算。$l>J$，故在任一选中摊开分量的支撑上，可由 GHS 将该积分上盖为[重叠稿 (5)](overlap.md#新发生的接触费用)的局部积分，用同一份扩大固定倍邻域内的 $u$ 和全部摊开分量。求和按该稿 (6) 及局部上盖支付 $C H_J^*$。不用未选中胞的 $M_C-y_C$ 损失。

第三，对实际收费的原质量，置
$$
               \bar m_I=\sum_{C\notin I}\mu|_C+\sum_{C\in I}M_C\rho_C .
$$
则
$$
 \begin{aligned}
   S(\bar m_I)-S(\mu)
       +\sum_{C\in I} M_C\,|(DS(\bar m_I)-DS(\mu))[\rho_C]|
                        &\le C (1+J)^\kappa H_J^*,\\
     DS(\mu)[\rho_C]+DS(\bar m_I)[\rho_C]&\le C
                           \qquad (M_C>0).
 \end{aligned}                                                     \tag{6}
$$
以下证明逐项上盖，首个费用差只取一侧。对于 $l\le J$，移动后的每个标记距原位置至多 $C r_J$。多重同胞概率核的变化至多 $C2^{-(J-l)}$，只发生在原直径不超过 $C' r_l$ 时。可将标记按原胞独立以 $\rho_C$ 重抽，不改变总质量。首导的测试标原已按 $\rho_C$ 施加，保持不动，其余标作同一比较。该层两项总费用至多
$$
                 C 2^{-(J-l)} a_l E_l .
$$
确实直径限制下的 $q+1$ 份质量积总和由固定倍邻胞的 $q+1$ 次幂和上盖，$g_lM_P\le C$ 允许保留三次，用 $M_P\le C x_P$。对于 $l>J$，令 $v=\sum_{\rm 全部\ C} M_C\rho_C$，仍满足 (4)。费用增量先丢掉删除节省，首导差直接用两者之和。两类核积分都有至少一枚 $v$ 槽，剩余槽用 $\mu+v$。在同一 $l$ 层平移格上，$g_l(\mu+v)(P)\le C$。故总费用至多
$$
          C a_l g_l^2\,\mathbb E_\tau
             \sum_P v(P)\,[\mu(P)^2+v(P)^2] .
$$
按 (4)、Hölder 及 $a_l\le C(1+l)^\kappa$，共同缩小 $\gamma$ 后可求和为 (6) 第一行的上盖。上述实际分别上盖了费用增加的正部与首导绝对差。对第二行的 $\bar m_I$，未动原场与 $\mu$ 相同，已动部分用[驻性稿 (5)](balance.md#一份保持-y-端的有效源)后的密度证明。要注意，对 $\mu$ 本身或未动原场，$\rho_C$ 支撑点未必是 $\mu$ 的好点。但任一点 $z$ 到 $\operatorname{supp}\mu$ 的最近距离为 $d$，半径小于 $d$ 的球质量为零，其余球包含于以最近点为心的二倍球中。幂和上盖由好点逼近该最近点，球半径再增两倍，每次只移固定层数。这样就可对全部位置用共同上盖。

## 只对可检验的编号收费

仅在 $I$ 中使用满足 $t x_C\le d_1 M_C/2$ 的编号，其中 $d_1$ 是驻性稿 (3) 的下盖。其它编号的总质量至多 $2t\sum_C x_C/d_1$，先固定 $J$ 亦可直接送 $t\downarrow0$。固定充分小的 $s>0$，允许选加号或减号或 $s=0$。取 $d_C=1\pm s$ 在 $I$ 上。$X$ 试验用 $h_{I,d}$，$Y$ 用
$$
             y_I=\sum_{C\notin I}u|_C+\sum_{C\in I}\widehat y_C\rho_C .
$$
选中分量的剂量比 $\widehat y_C/(d_C x_C)$ 在 $[t,1/\sqrt c)$ 内并且远离上端，未动分量比为 $t$。由 $t>0$ 的双源包络及凸性，收费可用
$$
           m_\pm=\sum_{C\notin I}\mu|_C+
                 \sqrt{1-ct^2}
                  \sum_{C\in I}\widehat y_C
                     (1-c z_C^2/(1\pm s)^2)^{-1/2}\rho_C .
$$
从 $u_I$ 换到 $y_I$ 的费用按[驻性稿 (3)](balance.md#一份保持-y-端的有效源)的逐胞证明及 09 端[原质量计费 (1)](../../20261211-ising-c4-09/packet/transfer.md)的逐根胞版本上盖，
$$
      \sum_{C\in I}(y_C-\widehat y_C)
            \le C t^2|\mu|+C\omega_J\sum_{C\in I}(M_C-y_C).        \tag{7}
$$
这里每枚 $C$ 的后代原质量三次能量由活跃下盖和[紧化稿 (4)](../../20261211-ising-c4-09/audit/compact.md#从分盒损失到三次能量)仅在该胞内使用，上盖为 $C(M_C-y_C)$。因而选择 $I$ 可依赖所有胞的原始资料。$Y$ 探针及 $R_j$ 的质量 Lipschitz 界、(5) 和 $\sum_{l>J}v_l=W_J$ 给出全部 $Y$ 收益的期望损失上盖
$$
              C H_J^*+C t^2
               +C(\omega_J+W_J)\mathbb E_\sigma\sum_{C\in I}(M_C-y_C).
$$

写 $g_C^0=M_C-m_C^0\ge0$。$P(m_\pm)$ 的上盖中先撤去 $\sqrt{1-ct^2}$，再在每个所选胞的权上增加 $g_C^0$。增加后恰是在 $\bar m_I$ 上加权变化
$$
           \mp s c(m_C^0)^3/x_C^2+O(s^2 M_C^3/x_C^2).
$$
收费的线性项另外保留至少 $\delta\sum_{C\in I}g_C^0$ 的节省。按[驻性稿 (6)](balance.md#平均绝对差)的正槽展开和 (6) 可得
$$
 P(m_\pm)-P(\mu)\le C(1+J)^\kappa H_J^*
             -(\delta-C s)\sum_{C\in I}g_C^0
                  \mp s\sum_{C\in I}V_C
                       +C s^2\sum_{C\in I}V_C .                    \tag{8}
$$
将 $DP(\bar m_I)$ 换为 $DP(\mu)$ 用 (6) 首行，因 $M_C/x_C\le C$。将 $(m_C^0)^3$ 换为 $M_C^3$ 用 $C g_C^0$ 支付对应差商。另有
$$
                        M_C-y_C\le g_C^0+C V_C                     \tag{9}
$$
由 $\widehat y_C\le y_C$ 和 $1-c z_C^2\ge d_1$。

## 排除固定相对偏差

由 (3) 及[单向相对斜率 (2)](balance.md#梯度的单侧控制)，$X$ 的增量在期望下至少为
$$
           \mathbb E_\sigma
                \sum_{C\in I}(\mp s U_C-C s^2U_C)-C H_J^* .
$$
令 $s$ 充分小、$J$ 充分大，按 (8)–(9) 吸收 $g_C^0$ 的误差。两种选择均给
$$
 \begin{aligned}
 \mathbb E_\sigma\sum_{C\in I}
    [\,\delta g_C^0/2\ \pm s(V_C-U_C)\,]
       &\le C B_J+
     C[s^2+\omega_J+W_J]
                 \mathbb E_\sigma\sum_{C\in I}(U_C+V_C).
 \end{aligned}                                                     \tag{10}
$$
不要求 $W_J$ 受任何预定衰减率。每个符号分别选 $I$ 为满足前述剂量条件并且相应偏差大于 $\varepsilon(U_C+V_C)$ 的胞。先使 $C s^2<s\varepsilon/4$，再使 $C(\omega_J+W_J)<s\varepsilon/4$，得到这些坏胞上 $\mathbb E_\sigma\sum (U_C+V_C)\le C_\varepsilon B_J$。由 $M_C=(M_C^3/x_C^2)^{1/3} x_C^{2/3}$ 及 $L_C\ge\delta$，对编号和平移用 Hölder，补回未检验编号，得 (1)。

最后说明 (2) 末项中密度的替换。在 $l\le J$ 用 (6) 的核证明只移动费用测试标，从 $\rho_C$ 到原标，积分绝对差由 $C(1+J)^\kappa H_J^*$ 支付。在 $l>J$，测试标为 $\rho_C$ 的首导总量用 (6) 的细层上盖。原标的首导总量是 $(q+1)$ 倍的收费细尾，按联合紧化一致趋零。由此可在 (2) 中用原点收费密度。以上没有以未定的 $Y$ 奖励尾覆盖预定的 $X$ 层价，亦未从 (2) 直接推出各层的连续缩放律。
