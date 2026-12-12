# 固定位置及固定秩的有限维分布

ising-02（t17d），Lacia。固定[联合密度 (1)–(7)](jointgraph.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、任一实际磁切线和全部候选前提。另用[平方根密度 (3)](../front/fisher.md)的一维截面。所读 Git blob 为 b4b98cdd、0dd7e9c5。沿用 $E,p,F,Q,m_{I,p}$。这里的绝对连续性指磁预解波诱导的谱分布，未假设每个 $p$ 对 Lebesgue 测度绝对连续。

## 结果

任取确定的 $y\in\mathbb R$ 及 $0<t<1$，有
$$
   \boxed{\quad
       E[\mathbf1_{\{F(y)\in ds\}}]|_{(0,1)}\ll ds,\qquad
       E[\mathbf1_{\{Q(t)\in dx\}}]\ll dx .
       \quad}                                                       \tag{1}
$$
在联合稿 (2) 的每个一维图的柱窗和紧子盒上，两份密度均在 $L^b$，$1\le b<3/2$，上盖对该紧盒内的截面一致。特别 $y=0$ 包含在内。$F(y)$ 在 $0,1$ 可以另有质量。对每个确定 $t\in(0,1)$，$Q$ 在 $t$ 几乎处处连续，此处的零测集允许依赖 $t$。

更一般地，给有限多个确定的秩和位置，可以混用。把图点依次写成 $(y_i,t_i)$，变量与固定值如下。

| 槽 | 固定值 | 随机读数 $z_i$ |
| --- | --- | --- |
| $i\in I$ | $t_i\in(0,1)$ | $Q(t_i)$ |
| $i\notin I$ | $y_i\in\mathbb R$ | $F(y_i)$ |

则 $\mathbf z$ 的分布在图点严格有序的事件
$$
          O=\{y_1<\cdots<y_n,\quad 0<t_1<\cdots<t_n<1\}
$$
上对 $d\mathbf z$ 绝对连续。固定值相应的图点必须也满足这份次序。可数分片后每片密度 $\rho$ 在紧子盒内有
$$
     \boxed{\quad
          \|\rho(\,\cdot+h)-\rho\|_{L^1}\le C_s |h|^s,
                                 \qquad 0<s<1/3 .
          \quad}                                                    \tag{2}
$$
这里先乘紧支光滑截断再作差，常数可依赖该片与截断。特别对任意 $0<t_1<\cdots<t_n<1$，$(Q(t_1),\ldots,Q(t_n))$ 在整个 $\mathbb R^n$ 上联合绝对连续，因为 $F(Q(t_i))=t_i$ 使位置自动严格有序。

## 单点的确定截面

在联合稿 (2) 的 $n=1$ 片内对 $f$ 取平方截断，取 $1/2<s<2/3$。对任意固定 $y$，$f(y,\cdot)$ 可取为 $H^{s-1/2}$ 中关于 $y$ 的连续函数，范数有共同上盖。对其中一坐标作 Fourier 反演再用 Cauchy 即得，因
$$
       \int_{\mathbb R}(1+\xi^2+\eta^2)^{-s}d\xi
                     =C_s(1+\eta^2)^{1/2-s}.
$$
先由光滑函数作，再在 $H^s$ 中逼近即可。交换两坐标同理。因此这两种线截面上的 $f^2$ 在 $L^b$，$b<3/2$，取 $s$ 充分接近 $2/3$ 即可。

固定 $y$，对 $s$ 上非负光滑紧支测试 $\phi$，在 $y$ 附近取短段平均，用 $a^2 m_{\varnothing,p}$ 的期望受联合稿 (2) 的 $\nu$ 支配。由 $F$ 连续和上述截面收敛得
$$
               E[a^2\phi(F(y))]\le\int \phi(s)f(y,s)^2ds .
$$
固定 $t$ 时对 $a^2m_{\{1\},p}$ 用 $t$ 的左侧短段平均，$Q$ 左连续给 $E[a^2\phi(Q(t))]\le\int\phi(x) f(x,t)^2dx$。所用测试和截面留在紧子盒中。按可数片即得 (1)。若 $Q(t+)>Q(t)$，某个有理位置 $y$ 必有 $F(y)=t$。对每个确定 $t$ 由 (1) 排除，再用可数性即可。

## 多点靠近固定截面

在联合稿的 $n$ 点盒上工作，另将柱窗 $a$ 和开盒取得充分小，使各槽的一点图有稍大的一点片，此片的柱窗在 $\operatorname{supp}a$ 上恒一。可以保留可数覆盖，因一点图所用的满测集对所有点共同。取实光滑 $H(\mathbf z)$ 紧支在随机坐标的小盒内，固定坐标也在稍小盒内。记第 $i$ 槽固定的坐标为 $s_i$，给定值 $s_i^0$。取光滑非负紧支概率核 $\eta$，$\eta_\delta(v)=\delta^{-1}\eta(v/\delta)$，置
$$
                 R_\delta(\mathbf s)
                            =\prod_i\eta_\delta(s_i-s_i^0).
$$
下面在 $m_{I,p}$ 积分中仍让全部 $\mathbf s$ 变化。取联合稿 (7) 所许的截断逆矩阵系数 $c$，令
$$
          A_\delta=m_{I,p}(a^2 c\,H(\mathbf z) R_\delta(\mathbf s)).
$$
记 $A_0$ 为直接在确定的 $\mathbf s^0$ 及对应随机读数上求 $a^2 c H$。在每个槽改用 $s_i$ 积分，$m_{I,p}$ 恰为 $d\mathbf s$。记 $N_0=\|H\|_\infty,\ N_1=N_0+\|\nabla H\|_\infty$。则
$$
 \boxed{\begin{aligned}
       \sum_j\|A_\delta u_j\|^2 &\le C N_0^2,\\
       \sum_j\|(A_\delta-A_0)u_j\|^2 &\le C\delta N_1^2,\\
       \sum_j\|D A_\delta u_j\|^2&\le C\delta^{-1}N_1^2 .
       \end{aligned}}                                               \tag{3}
$$
首项直接。为看另两项，记 $d\ell_p=dy+p(dy)$ 在一条图上，$K_i$ 为留有余量的一点紧子盒。在 $\operatorname{supp}a$ 内，联合稿 (2) 及平方根密度稿 (3) 给
$$
        E\left[\mathbf1_{\operatorname{supp}a}
          \int_{K_i}\mathbf1_{\{|s_i-s_i^0|\le C_0\delta\}}
                                   d\ell_p\right]\le C\delta.        \tag{4}
$$
$C_0$ 固定为足以容纳 $\eta$ 的支撑。改变单个 $s_i$ 时，图上 $a^2 cH$ 的差至多 $C N_1$ 乘相应区间内的 $d\ell_p$ 质量，且只须取在 $K_i$ 内的部分。确实按 $y$ 读连续单调图，$F$ 的变差测度为 $p$。以秩读时两枚 $Q$ 之间若经过水平段，仍按同一条连续图计算变差。系数在外坐标上 Lipschitz，$H$ 在随机坐标的盒边以外为零。故只须稍大的紧子盒。该质量本身还一致有界，于是逐槽变更并取平均，由 (4) 得第二项。

对第三项用联合稿 (7) 首式。$D_i^I$ 只对随机坐标微分，因而不打到 $R_\delta$。删掉第 $i$ 槽的项在保留的其余各槽中直接对概率核积分，在该槽评估 $(x,F(x))$ 再按 $p(dx)$ 取平方积分。只出现一个 $\eta_\delta^2$，由 (4) 费用至多 $C\delta^{-1}$。显式变分只打到 $a^2 c$，费用有界。由联合稿 (4) 即证 (3)。尤其该逆幂与点数无关。

## 对确定截面作一次导数

取 $1/3<r<1/2$。对相邻二幂 $\delta,\delta/2$ 用 (3) 作谱插值，得到
$$
            \|D^r(A_\delta-A_{\delta/2})u_j\|
                       \le C\delta^{1/2-r}N_1 .
$$
故 $A_0u_j$ 在该图中，且与 $A_\delta u_j$ 的图差有同样上盖。再由 (3) 首末两式，取 $\delta$ 为小常数乘 $(N_0/N_1)^2$ 附近的二幂，得
$$
             \|D^r A_0 u_j\|
                      \le C N_0^{1-2r} N_1^{2r}.                  \tag{5}
$$
$N_0=0$ 时平凡。

记 $\sigma$ 为在给定 $\mathbf s^0$ 读 $\mathbf z$ 的 $E[a^2\,\cdot\,]$ 分布。对欲取的 $\partial_{z_i}$，由联合稿 (5) 选 $c_l$ 使
$$
   \left(\sum_l c_l W_{g_l}(y_k,t_k),\
         \sum_l c_l V_{g_l}(y_k)\right)=
       \begin{cases}
           (1,0),& k=i,\ i\notin I,\\
           (0,1),& k=i,\ i\in I,\\
           (0,0),& k\ne i .
       \end{cases}
$$
在联合稿 (7) 取 $K_l=a^2 c_l H R_\delta$，对 $l$ 相加。$D_k^I$ 不打到 $R_\delta$。导数打到 $H$ 的项精确为
$$
                   E m_{I,p}(a^2\partial_{z_i}H\, R_\delta).
$$
其余项至多 $C N_0$，因为至多一槽将 $ds_k$ 改为 $d\ell_p$，由 (4) 覆盖这一份 $\eta_\delta$。左边按联合稿 (3) 及本稿 (5) 取极限。每个确定秩处 $Q$ 几乎处处连续已由 (1) 得到，$F$ 本来连续，故上式趋于 $\int\partial_{z_i}H\,d\sigma$。于是
$$
       \boxed{\qquad
       \left|\int\partial_{z_i}H\,d\sigma\right|
                     \le C N_0^{1-2r}N_1^{2r}.
        \qquad}                                                     \tag{6}
$$

将 $\sigma$ 乘光滑紧截断转成全空间有限测度，(6) 保持。用欧氏热核 $p_t$，测试换成 $p_t*h$，$\|h\|_\infty\le1$，则 $\|\nabla(p_t*\sigma)\|_1\le C t^{-r}$ 于 $0<t<1$。再在 $t/2$ 拆成两份，有 $\|\partial_t(p_t*\sigma)\|_1\le C t^{-1/2-r}$。因为 $r<1/2$，$p_t*\sigma$ 在一次范数收敛到密度 $\rho$，误差至多 $C t^{1/2-r}$。对小平移 $h$ 取 $t=|h|^2$，热核近似的平移差与两端误差之和至多 $C|h|^{1-2r}$，即得 (2)。取可数片并和，即得严格有序事件上的绝对连续性。

(1)–(2) 未给出当两枚秩或位置趋近时的共同常数，也没有将随机图上两个不同位置累积概率恰好相等的事件排除。
