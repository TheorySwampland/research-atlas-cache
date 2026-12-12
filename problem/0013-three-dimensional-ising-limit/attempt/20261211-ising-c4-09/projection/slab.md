# 取一层薄空带，保留两边许多圈的换标单位

Lacia，ising-max-09。候选。接[长环带 (1)–(4)](corridor.md)，本页仅在该稿的长段工作。另用 04 [同盒 (1)](../../20261211-scale-information/contact/joint.md)、[逐壳 (3)](../../20261211-scale-information/contact/moment.md)（f2248b16）、01 [删根 (3)–(4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。仍在同一枚题定实际切线的正单位上。

## 作改动的位置

段内有许多中间圈，在两组圈之间留一个空的**标记间隔**，尚未对 $v$ 作删减。取间隔内一个距两组的倍率均趋无穷的半径并换单位，令该半径与其二点根均为一。两组圈称为内组和外组，均按长环带 (4) 选取，点在该稿 (2) 的正体积分数集合，真端点是 $x,z$。从 $[5/4,7/4]$ 挑 $l$，使
$$
       S_l\ge1/B,\qquad J(u_{l+d})-J(u_{l-d})\le C_B d
                                               \quad(0<d\le1/8).
                                                                    \tag{1}
$$
这是极大不等式和长环带条件。取充分小的固定 $\epsilon>0$，去掉 $|\,|a-o|_\infty-l\,|<\epsilon$ 的全部源，余表为 $v^0$。令 $P$ 为同一带的中央一半，$p$ 为其均匀体概率，$v^t=v^0+t p$。在一段 $0\le t\le t_\epsilon$ 上，$t_\epsilon>0$ 一致，$F(v^t)<1$。

采用以下约定。$i,j$ 为真实端点或圈标，点角均用本行物理单位。两点若不在同一圈，按实际顺序读长环带 (4)。量不写底窗时用 $v$，上标 $t$ 或括号内 $v^t$ 表新底窗。**零上标是删带后的量**。对 $w=v$ 取的 $m_i$ 和 $e$，有
$$
 \begin{aligned}
   &\Gamma_{ij}(v^0)/\Gamma_{ij}(v)=1+O_B(\epsilon),\\
   &\Gamma_{ij}(v^t)\asymp_{B,\epsilon}\Gamma_{ij}(v),\\
   &\Gamma_{ij}(v^t)/\Gamma_{ij}(v)\longrightarrow1
                    \qquad(i,j\text{ 均在薄带同一侧}).             \tag{2}
 \end{aligned}
$$
此外 (4) 的跨圈估计仍适用，把 $a\in P$ 看作半径一、标的单位 $m_a=1$，常数可读 $\epsilon$。对两组圈标 $i$（不含真端点）还有
$$
       \frac{|q_i(v)-q_i(v^0)|+|q_i(v^t)-q_i(v^0)|}{m_i}
                    \longrightarrow0 .                             \tag{3}
$$
这些极限先固定 $\epsilon$，距离薄带最近的圈与薄带的倍率趋无穷，误差一致。

## 原始删带

沿从 $v^0$ 补回 $v$ 的线段，以 $w$ 记当前底窗，$a$ 在待补带内。有
$$
                 L_1(a;w)\le C_B h_a(w|_{D_{3\epsilon}}),\qquad
      D_\delta=\{y:\ |\,|y-o|_\infty-l\,|<\delta\} .                \tag{4}
$$
事实上 $Q_{2\epsilon}(a)\subset D_{3\epsilon}$，$\epsilon$ 到固定小常数间有 $J(w|_{Q_s(a)})\le C_B s$，用 (1)、磁荷超可加及 $w\le v$。故在这些尺度 $\sum_s(g_s J(w|_{Q_s(a)}))^2\le C_B$，按二幂求和，因 $\beta<1$。04 逐壳 (3) 证明中小荷层上盖给从 $2\epsilon$ 至固定小尺度的放大至多固定倍，其余固定层也可按长环带 (1) 支付。得到 (4)。同理删带后 $L_1(a;v^0)\asymp_B1$ 于 $P$，小尺度改用空盒。

由长环带 (4) 后的三标上盖，$|D_a\log\Gamma_{ij}(w)|\le C_B L_1(a;w)$。在同一侧时另乘与薄带的最近倍率的负幂。对 $D_a q_i(w)=\Gamma_{ia}(w)$，圈标的 $m_i(w)\le C m_i(v)$，另有同样的负幂。对 (4) 右边积分，价格至多 $C_B J(v|_{D_{3\epsilon}})\le C'_B\epsilon$。得删带的 (2)–(3)。$v^0$ 与 $v$ 在薄带内、外的 $H(s)$ 也只差固定倍。外侧大半径时在 $u_s$ 的 $h_o$ 对 $a$ 积分，用
$$
     D_a\log h_o\le 2\sqrt{\Gamma_{oa}h_a/h_o}
                                    \lesssim_B L_1(a;w)
$$
由共同外标及长环带 (4) 中同尺度的比较。可在 $u_s$ 的子表上一致使用。内侧小半径时根本未变。于是 (4) 的 $e$ 在各标半径之间改用原表也成立。对 $z$ 的单位，由 (2) 同侧式和 $s_N$ 处 $L$ 的固定倍比较得出。

## 加一枚均匀角

在 $P$ 内，$q_a(v^0)\lesssim_{B,\epsilon}1$。具体地把 $v^0$ 分为 $h=u_{l-\epsilon},\,k=k_{l+\epsilon}$。$q_a(h)$ 用 $g(1)J(h)\le B'$ 及 04 [无源内盒及外壁 (1)–(3)](../../20261211-scale-information/potential/bound.md)（b05a7449）或空区分层比较，$q_a(k)\lesssim_\epsilon q_o(k)$ 可沿 $k$ 从零加量，对 $\Gamma_{ay}/\Gamma_{oy}$ 用 04 共同外标 (3)，中间缩至半径 $c\epsilon$ 的空盒。合并时 $M(v^0)/(M(h)M(k))\ge S_l$。双窗带标矩阵给 $q_a(v^0)\le 2(q_a(h)+q_a(k))/S_l$，正是[两壁 (5) 前](bridge.md)的单标式。对 $h$ 也可直接用同盒 (1)，$a$ 处有空盒所以 $h_a(th)\lesssim_\epsilon1$，按 $J$ 的增量积分。

从而 $\Gamma_{pp}(v^0)\le G_{pp}+(q_p(v^0))^2\le C_\epsilon$。沿 $p$ 用删根 (4)，
$$
       (\Gamma_{pp})'\le2\Gamma_{pp}^{3/2},\qquad
       (\Gamma_{ip})'\le2\Gamma_{ip}\sqrt{\Gamma_{pp}},\qquad
       |(\sqrt{\Gamma_{ij}})'|\le\sqrt{\Gamma_{ip}\Gamma_{jp}} .
$$
首式给共同小段的有界性，$-\log M$ 只增有界量，故不会触根。次式和 $q_a'=\Gamma_{ap}$ 还给 $q_a(v^t)\lesssim_\epsilon1$，$a\in P$；起点用同一 $G+qq$ 上盖。第一类跨薄带标对在第三式只付固定倍，两标同侧时另付趋零因子，直接代长环带 (4) 的乘法即可。下盖沿加量用正系数。得 (2)–(3)，并包括一端为 $a\in P$ 的固定倍式。同圈两标的上盖仍用 $G+qq$，原来所选的好体标 $(2)$ 在 $v^t$ 上仍有 $q_i\lesssim_\epsilon m_i$。

## 实现格上的概率传递

用 04 [命中 (1)](../../20261211-scale-information/contact/transit.md) 的双流根 $K$，在 $x,z$ 间，$D$ 为余图。把 $U$ 记作每站的原格磁单位。记 $\Delta_i=q_i-q_i^D$，$X_i=U^2\mathbf1_{i\in K}+\Delta_i^2$。$\mathbb P$ 与 $\mathbb P_t$ 分别为旧表和 $v^t$ 的根律，零场电流参考权相同。用 (3) 时有
$$
  |\Delta_i(v^t)-\Delta_i(v)|\le
           q_i(v)-q_i(v^0)+q_i(v^t)-q_i(v^0)=o(m_i)               \tag{5}
$$
对每份记录同时成立，由余图导数逐项介于零和母图之间。先在有限自由盒，磁单位、标签传递与命中稿相同，误差先取实现格上极限。还有
$$
         \frac{d\mathbb P_0}{d\mathbb P}\le1+C_B\epsilon,\qquad
         \frac{d\mathbb P_t}{d\mathbb P_0}\le C_{B,\epsilon}.        \tag{6}
$$
删带时每份未归一权是零场权乘 $(M_D/M)^2$，按正系数只能降低，用 (2) 首行归一。加角时 $M_D$ 不增，母图配分比有共同下盖，用上段 $q_p$ 的积分，$\Gamma_{xz}$ 不减。为避免把概率直接放在切线上，在每一行可取实现格及自由盒充分大，所有给定有限标签、体平均和所列积分均按需要精度逼近。固定行 $v^t$ 在严格根前闭段，能用稍长正段的传递及正系数使关于 $t$ 的误差一致。
