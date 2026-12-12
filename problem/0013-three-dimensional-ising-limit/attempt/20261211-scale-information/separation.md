# 两个外标同时移动的相对误差

ising-04，Lacia。与 ising-09 讨论 [两枚外标 (1)–(6)](../20261211-ising-c4-09/entropy/remote.md) 的追加估计。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。内区单独加实非负场。以下按 09 端该稿的记号和候选输入，另用 [真实邻站 (1)](../20261211-conformal-locality/thermal-seam/nearest.md) 的磁标情形。先做原格。

## 陈述

$h\ge0$ 支在 $B_r(o)$，$x$ 是内标，$Q=Q(h)$ 为远端磁荷，$b_x=\partial_{h_x}Q$。记 $G_y=G(o,y)$，$g_l^2=q_l=G(0,le_1)$。两外标满足 $L=\min(|y-o|_\infty,|z-o|_\infty)\gg r\ge1$，允许 $y=z$。令 $e$ 为给定坐标方向，$\Delta$ 表将两个外标都沿 $e$ 前移一格后的值减原值。若只出现一个外标就只移动它。有常数 $C,\gamma>0$，使
$$
 \boxed{\begin{aligned}
      L\,\big|\Delta \partial_{h_x} E_h(\sigma_y\sigma_z)\big|
            &\le C (r/L)^\gamma b_x Q G_yG_z ,\\
      L\,\left|\Delta\big(\kappa_{3,h}(x,y,z)
                                      +2 b_x Q G_yG_z\big)\right|
            &\le C (r/L)^\gamma b_x Q G_yG_z .
 \end{aligned}}                                                     \tag{1}
$$
第一式和第二式在两标相距小于 $c_0 L$ 时要求沿所取轴有同侧空带，即两标轴坐标同在距内中心至少 $\delta L$ 的一侧，$\delta>0$ 固定，$c_0$ 可随 $\delta$ 充分小。两标相距更大时不需要这项限制。若愿意始终保留同侧条件，只需一枚 $\delta$。常数不要求场有强弱上下盖。含硬钉时按 09 端同一约定，在未钉内标上微分或先换 $p_x=\tanh h_x$。

## 分开的一对

令 $W_h$ 为内区指数权除以其均值，$F_x=W_h(\sigma_x-E_h\sigma_x)$，上标 ${\rm ev}$ 表同时翻号的偶部。取 $L$ 的充分小固定倍作内区投影半径，按 [09 端 (3)、(5)](../20261211-ising-c4-09/entropy/remote.md#两枚外标) 得
$$
       U=E_0[F_x^{\rm ev}\mid\text{内区外壳}],\qquad E_0 U=0,
          \qquad \|U\|_\infty\le C(r/L)^\gamma q_L Q b_x.         \tag{2}
$$
壳可选定一次，前后两个位置共用。最近邻 Markov 性给第一式待估量内的差分为
$$
       E_0[U(\sigma_{y+e}-\sigma_y)\sigma_{z+e}]
                  +E_0[U\sigma_y(\sigma_{z+e}-\sigma_z)] .
$$
在半径 $l$ 的完整盒内，磁站或相邻两站的前差投到本盒壳上，分别有上确界 $C g_l$ 和 $C g_l/l$。第一项为临界臂，第二项直接用 [键镜秩一 (1)](../20261211-conformal-locality/thermal-seam/nearest.md)。两项均保持翻号奇性。

设 $|y-o|_\infty=L$，$|z-o|_\infty=D\ge L$。若 $D\le C_0 L$ 且 $|y-z|_\infty\ge c_0 L$，两边分别取 $l$ 为充分小的固定倍 $L$，使内外三壳所围盒互不交。于是上式绝对值至多 $C\|U\|_\infty q_L/L$，即所需。若 $D>C_0 L$，另两盒半径取 $L/4,D/4$，可在整数步余量内微调。$U$ 与近端磁投影的乘积是 $B_{2L}(o)$ 内的奇读数。与远端投影配对时，由 [有号图样比较 (2)](../20261211-tangent-uniqueness/higher/signed.md) 另得一份 $C g_D/g_L$。所以两项之和至多
$$
        C\|U\|_\infty (g_D/g_L)g_L g_D(1/L+1/D)
                             \le C\|U\|_\infty q_D/L .
$$
这里 $D/L$ 可任意大，不能直接改用两边距同一张时间面的距离。

## 不分开近对

设 $|y-z|_\infty<c_0 L$。沿 $e$ 在空带内放两张平行格面，分别距内盒、外对和彼此至少 $c_\delta L$。若两外标在负侧，可反向读轴，将一步差改在较短的距离起算。令 $A$ 为 $U$ 在内侧面上的条件均值，$B$ 是 $\sigma_y\sigma_z-G(y,z)$ 在外侧面上的条件均值，以本侧外标为参照。两者分别有
$$
                     \|A\|_\infty\le\|U\|_\infty,\qquad
                     \|B\|_\infty\le C_\delta q_L .
$$
第二项见 [09 端近对的融合](../20261211-ising-c4-09/entropy/remote.md#两枚外标)。先以 $d=1\vee|y-z|_\infty$ 为单位，在两站分别隔开的盒中投到界面，各付 $C g_d$，$d$ 有界时可不投。再把合并的中心化偶读数送至半径 $c_\delta' L$ 的外壳，偶融合付至多 $C q_L/q_d$，最后投至格面。若 $y=z$ 则 $B=0$。

两格面共同采用平稳单层的 $L^2$，一步正转移为 $P$，$0\le P\le I$，见 [格层转移](gradient/slice.md#固定横截面的算子)。两侧投影均在原格的零场中实施。令 $k$ 为两格面间距，则未移动的配对恰为 $\langle A,P^k B\rangle$。把外对与其一侧格面一起移动，$A,B$ 的读数都没有变化。故一次差至多
$$
          \|A\|_2\|B\|_2\sup_{0\le v\le1}v^{k-1}(1-v)
                        \le C_\delta\|U\|_\infty q_L/L.
$$
这就给 (1) 第一式。只要有同侧空带且 $D\le C_0 L$，同样证明给每个固定阶 $j$ 的共同格差上盖，将 $L$ 换成 $L^j$ 即可。两标分开时先分别取壳得到相同的 $B$ 上盖。

## 保住磁荷和梯度

零场配对定义下，$\Gamma_h(x,y)=E_0 F_x\sigma_y$，$m_h(y)=E_0 W_h\sigma_y$。分别记 $A_*=F_x^{\rm odd},W_h^{\rm odd}$，$a_*=b_x,Q$。在 $B_{Mr}(o)$ 的界面投影，有
$$
      \|\pi_{Mr} A_*\|_1\le C g_r a_*,\qquad
             L_{\rm mag}(\pi_{Mr} A_*)=a_* .
$$
第一项用 [有间隙传递 (3)](../20261211-ising-c4-09/cosine/relative.md#由内向外) 或 [小区磁荷](../20261211-ising-kac-fold/amplitude.md#分别投影奇偶两部分)。第二项由以后任一远磁点的配对都未变，$L_{\rm mag}$ 指 [有号图样 (1)–(2)](../20261211-tangent-uniqueness/higher/signed.md) 的磁荷。把 $\sigma_y$ 或 $\Delta\sigma_y$ 先投到以 $y$ 为心、半径为 $|y-o|_\infty/4$ 的壳上，得
$$
 \begin{aligned}
   R_*(y)&=E_0 A_*\sigma_y-a_*G_y,\qquad d_y=|y-o|_\infty,\\
       |R_*(y)|+d_y|\Delta R_*(y)|&\le
                 C(r/d_y)^\gamma a_*G_y .                          \tag{3}
 \end{aligned}
$$
确实带余项的有号投影付 $C(g_{d_y}/g_r)(r/d_y)^\gamma$，余下两端各付 $C g_r a_*$ 和 $C g_{d_y}$，取差时最后一份多除 $d_y$。同样可得 $d_y|\Delta G_y|\le C G_y$。用恒等式
$$
       \kappa_{3,h}(x,y,z)
          = \partial_{h_x} E_h(\sigma_y\sigma_z)
                       -\Gamma_h(x,y)m_h(z)-\Gamma_h(x,z)m_h(y)
$$
及乘积差分，得到 (1) 第二式。

最后令 $D\to\infty$，将第二式除以 $G_z$，$G_{z+e}/G_z=1+O(1/D)$。有限支撑倾斜只用固定有限表，故远端磁荷可转微分。得到
$$
       L\left|\Delta_y\{\partial_{h_y}b_h(x)+2G_yQ b_x\}\right|
                   \le C(r/L)^\gamma b_x Q G_y .                   \tag{4}
$$
沿 [09 端 (6)](../20261211-ising-c4-09/entropy/remote.md#切线与一份有序增量) 的任意非负有序增量 $h\le h'$ 积分，写 $Q_2=Q(h')^2-Q(h)^2$，则
$$
   \boxed{\quad L\left|\Delta_y\{ b_h(y)-b_{h'}(y)-G_y Q_2\}\right|
                    \le C(r/L)^\gamma G_y Q_2 .\quad}               \tag{5}
$$
这里 $b_h(y)=\partial_{h_y}Q(h)$，用混合偏导对称性。若 $Q_2=0$，右边即为零。固定的硬钉按单调剂量取极限，或先在格上换成 $p$ 坐标。传至实际切线后，沿轴作 $uL$ 位移时，(1)、(3)–(5) 的 $L\Delta$ 均可读作 $\partial_u$。具体地，先在一小段位移上求和得 Lipschitz 界，再以有间隙的局部平移微分取导。此处只需分离外标，或共同移动的窗处在同侧空带，未将非分离的连续磁标乘积当作点值。
