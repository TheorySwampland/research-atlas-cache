# 原变分可将共同控制测度逼到低维

Lacia，ising-09。沿用[硬端变分 (1)–(4)](../polar/variation.md)、[局部接触 (1)–(5)](../polar/contact.md)、[紧化选权 (1)–(4)](../audit/compact.md)、[真实磁荷二阶上盖 (4) 前](../coefficient/effective.md)、[同根导数](../exchange/response.md)及其候选输入。这里 $t\downarrow0$，两份场用**同一**控制 $y$，分别施加 $y/t,y$。只有 $Y$ 层加一笔小奖励。没有给 $X$ 加质量费或双针费。与[有限能量逃逸](escape.md)相比，这里给出每一枚正极限控制测度上的局部维数限制。它仍不足以解决硬钉序。

## 命题

$X$ 为一条实际磁切线的固定正倍数，$Y=X(k\,\cdot)$，$k=2,3$ 中固定一个。取有界开集 $D$ 和与 $\overline D$ 正距的非负光滑紧支概率窗 $f$，$y$ 为 $D$ 内非负有界紧支体密度。写
$$
 \begin{gathered}
 B(x)= b_X(x)[f]-\epsilon(Q_X(x)+m_X(x)[f]),\qquad
 D_1(y)=b_Y(y)[f],\qquad b_Z=DQ_Z,\\
 r_j=2^{-j},\qquad K_j=K_Y(r_j),\qquad g_j=\sqrt{K_j},
           \qquad w_j=(1+j)^{-2},\quad j\ge0 .
 \end{gathered}
$$
每层取均匀随机平移的边长 $4r_j$ 半开网格 $\mathcal P_j$。下标 $C$ 表切到胞内。定义
$$
   W(y)=\sum_{j\ge0} w_jg_j\,E\sum_{C\in\mathcal P_j} Q_Y(y_C)^2.
$$
另用一套固定二进细分，根为含 $\overline D$ 的大立方，记第 $j$ 层分胞磁荷之和为 $R_j(y)$。两套网格可不同。

取 $\epsilon,\delta,\theta>0$。对固定的 $v_j\ge0,\ \sum_j v_j\le\delta/8$，定义
$$
 J_t(y)=B(y/t)-D_1(y)-\delta|y|+\theta W(y)+\sum_{j\ge0}v_j R_j(y),
 \qquad M_t=\sup_y J_t(y),\qquad M_0=\lim_{t\downarrow0}M_t .       \tag{1}
$$
取 $\theta$ 充分小。存在一套 $v_j$，若 $M_0>0$，则任意预定 $t_n\downarrow0$ 上可取近极大列 $y_n$，$J_{t_n}(y_n)-M_{t_n}\to0$，有如下性质。

* $y_n\,dz$ 有弱极限子列，每枚极限 $\mu$ 非零、质量有限、三点直径能量有限。$\mu$ 的三点能量还是该子列的能量极限。
* 对任意满足 $0\le\nu\le\mu$ 的子测度，有统一常数 $C$ 使
$$
  \boxed{\qquad
    \sum_{j\ge0} w_j g_j\int \nu(B_{r_j}(z))\,d\nu(z)
       \le C\left(|\nu|^2+P_Y(\mu,\nu,\nu)\right).
  \qquad}                                                           \tag{2}
$$
$P_Y$ 是 $-[s^3]Q_Y(s\,\cdot)$ 的对称极化，按核 $\rho_Y/6$ 积分。球用最大范数。
* 有 $a>0$ 使
$$
    \boxed{\qquad
       \limsup_{j\to\infty}\frac{g_j\mu(B_{r_j}(z))}{w_j}\ge a
                              \quad\text{对 }\mu\text{ 几乎处处的 }z .
    \qquad}                                                         \tag{3}
$$
因此 $K_Y*\mu=+\infty$ 在 $\mu$ 几乎处处。若滑动幂为 $1/2<\alpha\le\beta<3/4$，则 $\mu$ 集中在一个 Hausdorff 维数至多 $\beta$ 的 Borel 集上，而且不给维数小于 $\alpha$ 的集合质量。这里未断言拓扑支撑的维数上界。

若[硬钉梯度序](../polar/order.md)被违反，可先固定 $D,f,\epsilon,\delta$ 使不含两笔奖励的目标有正的硬端下盖，再选 $\theta$、$v$，故上述命题适用。也可要求 $\theta,\sum_jv_j$ 任意小且 $\theta>0$。结论是可选极值列的必要结构，未将实际弱极限 $\mu$ 直接视作有有限方差的磁源。

## 代价与选权

由[整盒磁荷上盖][cap]，$g_j Q_Y(y_C)\le C_0$。故对任意非负方向 $u$，
$$
           0\le D W(y)[u]\le 2 C_0\|w\|_1 |u|,\qquad
           0\le D R_j(y)[u]\le |u|.
$$
取 $2\theta C_0\|w\|_1\le\delta/8$。非负目标或近极大点上的质量有共同上盖，因为 $B-D_1\le1$。若 $M_0>0$，质量还有正下盖，由 $1-D_1(y)\le C|y|$，见[分离探针导数 (1)](../polar/contact.md)。下文所有常数可统一于这些权 $v$。

固定 $t>0$ 及 $y$，沿[微替换 (2)](../polar/variation.md)所给的脉冲表，$W$ 与 $R_j$ 都传到该表的有效 $Y$ 剂量，$|y|$ 保持。每个固定胞先把跨壁脉冲整枚舍去，损失按质量计并趋零，因为中心的经验测度弱趋于有界密度。余者在胞内使用同一替换，得到所需极限。可先对有理顶点的可数表同时传递，再按质量上盖夹到每份固定平移。有限层的平移平均按质量一致有界，余尾用 $\sum w_j,\sum v_j$。因此原微替换不等式仍成立，代价中的 $Y$ 导数多出
$$
        \theta DW(y)[y]+\sum v_j D R_j(y)[y]\le (\delta/4)|y| .
$$
沿固定全局倍数作二阶 Taylor 的统一性也保持。$Q_Y(s y_C)$ 的一、二阶对数导数在 $1/2\le s\le2$ 分别由 $C Q_Y(y_C)$ 支付，按[正实部与 Harnack](../polar/contact.md)即可，故每层平方项的相应导数按质量支付。于是[硬端变分 (3)–(4)](../polar/variation.md)的同一右差分和变分值积分给
$$
 \begin{gathered}
    0\le M_t-M_0\le C_2 t^2,\\
    H_X(x)=\ell_X(x)+\epsilon(b_X(x)+D m_X(x)[f]),
       \qquad \ell_Z(u)=-D(b_Z(u)[f]),\\
    \limsup_{l\to\infty} H_X(y_l/t)[y_l/t]\le C_3 t^2
       \quad\text{若 }t\text{ 固定且 }J_t(y_l)\to M_t .          \tag{4}
 \end{gathered}
$$
$H_X$ 在此是正密度，$D m_X(x)[f]$ 表函数 $x\mapsto m_X(x)[f]$ 的导数。最后一式只用整份源的微替换，不需逐站版。首式也可直接从[反复替换 (6)](../cascade.md)得到，先把原源扩大 $1+O(t^2)$ 倍，使有效 $Y$ 剂量不变，额外只付原质量费。

在全部 $(t,y),\ 0<t\le1$ 上最大化 $J_t(y)-(C_2+1)t^2$。由 (4) 上确界为 $M_0$，其近极大列等价于 $t\to0$ 且 $J_t-M_t\to0$。对 $(t,y)$ 联合应用[紧化选权 (1)–(3)](../audit/compact.md)，$R_0,R_1-R_0,\ldots$ 作增量，极限权取 $\delta/8$ 并把该倍的 $|y|$ 预加回，选出 (1) 的 $v_j$，则
$$
        \lim_{l\to\infty}\limsup_n (|y_n|-R_l(y_n))=0              \tag{5}
$$
对全部联合近极大列成立。应用抽象引理时可先把质量限制在固定大上盖内，其外目标对所有 $v$ 均严格低于零源。该限制不改变上确界或近极大列。

## 选有逐点下盖的近极值

固定 $t$，先令 $y$ 有定密度上限、支在 $D$ 的固定内部紧集上。此类中可取精确极大点。用弱星紧性，有界密度的二点近对角可积及 Wick 保证固定测试传递，逐胞成立，$W,R_j$ 再用可和尾。逐步放宽上限、穷竭 $D$ 便逼近 $M_t$。对任一这样的极大点，可向下删任意子源。故在 $y\,dz$ 几乎处处，
$$
   \ell_Y(y)\ge 3\delta/4,\qquad b_Y(y)\ge\zeta>0 .                  \tag{6}
$$
第一式使用 $H_X\ge0$ 及两笔奖励导数的上盖，第二式用 $\ell_Y(y)\le2m_Y(y)[f]b_Y(y)$，分离磁化由质量上盖控制。$\zeta$ 可固定。给定 $t_n$，按每个固定 $t_n$ 的 (4) 选择上述极大点足够靠后，使
$$
    \Delta_n=M_{t_n}-J_{t_n}(y_n)\le t_n^8,\qquad
              b_X(y_n/t_n)[y_n]\le C t_n^3.                      \tag{7}
$$
最后一步用 $H_X\ge\epsilon b_X$。这里用到了 $\epsilon>0$。

记 $d\mu_n=y_n\,dz$。对固定网格，由 (5)–(6) 及[合并损失的望远镜 (4)](../audit/compact.md)，三点直径能量尾一致趋零。特别有
$$
              \lim_{l\to\infty}\limsup_n
                  \sum_{j\ge l}K_j\int\mu_n(B_{r_j}(z))^2\,d\mu_n(z)=0.
                                                                    \tag{8}
$$
球和固定胞网格的层和比较只用同层邻胞计数和 $a b^2\le(a^3+2b^3)/3$。取任意弱极限 $\mu$，由核非负和直径截断可得其有限三点能量、无原子及同一尾结论。$\mu$ 非零由质量下盖。去掉小直径后核连续，包括只重合两标的碰撞情形。因此三点能量及对固定连续乘子加权的三标积分都收敛。


## 用二阶变分去掉 $X$ 的巨大剂量

先写出所需的正场界。对 $Z=X,Y$，有界非负体密度 $v,u$ 均支于 $D$，记 $p=b_Z(v)$。有
$$
 \begin{aligned}
    0&\le-D^2 Q_Z(v)[u,u]\le6 P_Z(v,u,u),\\
   -2p[u]K_Z(u,f)
       &\le D^2(b_Z(v)[f])[u,u]\\
       &\le 2m_Z(v)[f]\,(-D^2Q_Z(v)[u,u])+2p[u]K_Z(u,f).           \tag{9}
 \end{aligned}
$$
首行见[完全单调差的推论 (4) 前](../coefficient/effective.md)。后两行按[删根导数 (2)](../exchange/response.md)的证明，先在有限图的 $i$ 到远端 $z$ 根上令 $T=e^{-2(P_G-P_{G\setminus K})}$，$\Delta$ 表未删与删后之差。用一次 $u$ 和一次 $f$ 方向导数，
$$
        \partial_u\partial_f T
          =\big(4\Delta m[u]\Delta m[f]-2\Delta\Gamma(u,f)\big)T.
$$
第一项非负且至多为 $2m[f](-\partial_u T)$，第二项括号内绝对值至多 $2K_Z(u,f)$，用两图协方差的非负性及零场上盖。按 $i$ 落在 $u$ 上的权求和，归一送远，再取格极限，得 (9)。在 $X$ 侧只用其下盖，$-Q_X,-m_X[f]$ 沿正方向二阶非负。$Y$ 侧用上盖，$m_Y(v)[f]$ 在质量有界且分离时统一有界。

以下固定 $n$，略下标，写 $y=y_n,\ t=t_n,\ h=y/t$。任取 $0\le u\le y$，令 $y_s=y+s u,\ |s|\le h_0=t^3<1/2$，这里 $h_0$ 为实数步长。按 (9) 有
$$
       \frac{d^2}{ds^2} B(y_s/t)
           \ge -\frac C{t^2}|u|\, b_X(y_s/t)[u].
$$
由 GHS，
$$
 \begin{aligned}
       b_X(y_s/t)[u]
       &\le b_X((1-h_0)h)[y]\\
       &\le b_X(h)[y]+ C t h_0
         \le C(t^3+t h_0).
 \end{aligned}
$$
第二行用 $r\mapsto Q_X(rh)$ 在 $[1/2,1]$ 上二阶导数有共同上盖，来自固定支撑的饱和上盖及 Harnack，见[变分 (3) 后](../polar/variation.md)。所以 $X$ 侧的二阶下盖统一为 $-o(1)$。这一步对于 $u$ 处处一致，不需要 $\int u$ 有下盖。

$Y$ 侧的 $-D_1$ 二阶下盖由 (9) 为 $-C(|u|^2+P_Y(y,u,u))$。各 $R_j$ 的二阶下盖为 $-9P_Y(y,u,u)$，因为只需用 (9) 首行及 $y_s\le 3y/2$，同胞三标是全体三标的子集。对 $W$ 的单胞项有
$$
 \begin{aligned}
  \tfrac12 g_j\,\partial_s^2 Q_Y((y_s)_C)^2
    & =g_j\big(b_Y((y_s)_C)[u_C]\big)^2
          +g_jQ_Y((y_s)_C)D^2 Q_Y((y_s)_C)[u_C,u_C]\\
    &\ge \mathbf1_{\{s\le0\}}\zeta^2 g_j |u_C|^2
                            -9 C_0 P_Y(y_C,u_C,u_C).
 \end{aligned}
$$
当 $s\le0$，由 GHS 及 (6) 获得正项。另一侧只用平方非负。负项仍能在每层用 $P_Y(y,u,u)$ 支付。可先逐项取二阶差分再相加，正项用单调极限，负部已有可和上盖。

把上式在 $[-h_0,h_0]$ 对三角权 $(h_0-|s|)/h_0^2$ 积分。$J_t(y+h_0u)+J_t(y-h_0u)-2J_t(y)\le2\Delta_n$，这里允许测试超过有限层问题中的原密度上限，因为对比的是全体源的 $M_t$。由 (7)，$\Delta_n/h_0^2\to0$，故得
$$
      \sum_j w_jg_j E\sum_{C\in\mathcal P_j}|u_C|^2
              \le C\big(|u|^2+P_Y(y,u,u)\big)+o_n(1).             \tag{10}
$$
常数可依赖固定 $\theta,\delta,\epsilon,D,f$。左边的同胞概率在两站相距至多 $r_j$ 时至少 $(3/4)^3$。

## 传递与维数

先在 (10) 中取 $u=a y_n$，$a$ 为连续函数，$0\le a\le1$。左边按平移平均的核为各坐标 $(1-|\Delta z_i|/(4r_j))_+$ 的乘积，固定层连续。右边由 (8) 传递，左边取有限段再取上确界，得到 (2) 对 $\nu=a\mu$ 成立。一般 $0\le\nu\le\mu$ 时，对 $d\nu/d\mu$ 作取值在 $[0,1]$ 的连续逼近，沿子列几乎处处收敛。右端用三点能量支配收敛，左端同样先固定层，得到全体 (2)。

按到第一个 $\nu$ 标的两距离之最大值分层，
$$
       P_Y(\mu,\nu,\nu)
          \le C|\mu|\,|\nu|^2+
                C\sum_{j\ge0}K_j\int\mu(B_{r_j}(z))\nu(B_{r_j}(z))\,d\nu(z).
$$
若在一块正 $\mu$ 质量集合 $S$ 上有 $g_j\mu(B_{r_j}(z))\le a w_j$ 对所有 $j\ge l$ 成立，则在 (2) 取支于 $S$ 的子测度，$a$ 预取足够小便可把 $j\ge l$ 的项吸收到左边。吸收时两边有限，右端由三点能量有界。于是左边至多 $C_l|\nu|^2$。可对每个 $m\ge l$ 取一块 $S$ 中直径至多 $r_m$ 且有正质量的限制，左边至少 $w_m g_m|\nu|^2$，与 $w_mg_m\to\infty$ 矛盾。按 $l$ 取可数并得 (3)。

对满足 (3) 的点，沿无穷多个 $j$ 有 $\mu(B_{r_j}(z))\ge a w_j/(2g_j)$。故 $K_Y*\mu$ 在此至少为 $c w_j g_j$，沿这列趋于无穷。每层这样的点可以用至多 $C g_j/w_j$ 个半径 $3r_j$ 球覆盖，取同半径不交见证球的极大族即可。因 $g_j\le C2^{\beta j}$，对任意 $s>\beta$ 总 $s$ 次直径可和，故相应上极限集的 Hausdorff 维数至多 $\beta$。另一方面，(8) 给 $\sum_j K_j\mu(B_{r_j}(z))^2<\infty$ 在 $\mu$ 几乎处处，所以 $\mu(B_r(z))\le C_z r^\alpha$。将 $C_z$ 按整数分层再作覆盖，得所述下界。

## 量词

以上只对选定奖励和 $v$、精确选取的近极大列给出结论。没有把 $\mu$ 的维数结论传到没有奖励的任意近极大列，也未证明任意盒内的 $X$ 有效荷分布必须由 $\mu$ 支配。加入任意固定的 $X$ 侧分盒或磁化罚项会在 (9) 以外再添二阶项，故不能直接同时援用[第一枚强球](../entropy/limit.md)。换成[同模型反测][toy]时 $X$ 侧的 $1-\epsilon Q_X$ 沿正方向二阶非负，(10) 同样成立。排除低维支持本身并非本页的结论。

[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
[toy]: ../../20261211-ising-kac-fold/charge/escape.md
