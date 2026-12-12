# 两个自由端盒之间的全部偶观测量

取零场近临界格图，两个半宽 $R$ 的完整盒 $A,B$，中心距至少 $10R$，各盒热剂量在固定有界段。允许外部任意有限零场铁磁图。在每盒内各取一对标准分离点，记相应自旋乘积为 $P_A,P_B$。两个点在半宽 $R/4$ 内，间距为固定正比例 $R$。记
$$
                W=\langle P_A;P_B\rangle,\qquad
                           b=W/q_R^2 .
$$
取两份独立同律样本，分歧域 $D$ 和一致域 $E$ 各取双倍耦合的 FK 实键，如 t16v [分区 (1)–(4)](../20261211-tangent-uniqueness/box/sector.md)。两种簇在原双域记录中读取。令 $A_0,B_0$ 分别是半宽 $R/4$ 的内盒。则
$$
  \boxed{\quad
       \Pr\big(A_0\xleftrightarrow{D}B_0,\
                          A_0\xleftrightarrow{E}B_0\big)\le C b .
     \quad}
 \tag{1}
$$
从而对支撑分别在 $A_0,B_0$ 的有界**翻号偶**单份函数 $F,G$，
$$
                |\langle F;G\rangle|
                           \le C b\,\|F\|_\infty\|G\|_\infty .
 \tag{2}
$$
这一比较利用[有序外键 (1)](transport.md)及按该稿移用的[薄簇尾 (2)](../20261211-tangent-uniqueness/box/thin.md)。相对于 t16w [两枚固定外标的 (6)–(8)](../20261211-conformal-locality/thermal-seam/thermal.md)，这里两端都没有固定外标，四个入口各用一个独立小盒。下文只计概率，不把多个起点擅自连为一个 FK 根。

## 已经读到四个格点时

在各半宽 $3R/4$ 的内区，$u,v$ 属于 $A$，$x,y$ 属于 $B$。当每对间距至少 $\zeta s$，$1\le s\le R$，各点互异时，有
$$
   \Pr(u\xleftrightarrow D x,\ v\xleftrightarrow E y)
         \le C\langle \sigma_u\sigma_v;\sigma_x\sigma_y\rangle
         \le C_\zeta (R/s)^N W .
 \tag{3}
$$
第一步用 $2\operatorname{Cov}(F,G)=E[(F(\sigma)-F(\tau))(G(\sigma)-G(\tau))]$ 及两种一致域指定的正和。第二步把每对依次移至标准点，另一对当作可由零增添的外键导数。用[变温单端传递 (1)](transport.md)沿不碰另一近点的路径移动。每次间距加倍只需固定次数的固定比例内盒比较，直到达到固定比例 $R$。起点若在 $\zeta s$，额外只花依赖 $\zeta$ 的次数。小到有限格距的首段可用[有限改路](../20261211-conformal-locality/thermal-seam/route.md#有界距离处的改路)同时移开两点。确切地，两种实路从外面分别到达包含两点的小固定格盒的两枚不同入口，保留此前缀，用两条不交路接到指定的分离点，允许交换指派。双份协方差包括两种指派，改动只花统一有限能量常数。故 $N$ 可在 $\zeta$ 之前固定。若 $u=v$ 或 $x=y$，左边为零。

## 给每个入口单独一枚方盒

令 $a,a'$ 可在 $A$ 的半宽 $R/2$ 区域独立移动，$b_1,b_2$ 在 $B$ 中同样。记 $\mathbf c=(a,a',b_1,b_2)$，$Q_s$ 为半宽 $s$ 的格盒。写
$$
       V_s(\mathbf c)=
          \Pr(Q_s(a)\xleftrightarrow D Q_s(b_1),\
                       Q_s(a')\xleftrightarrow E Q_s(b_2)).
$$
不要求 $a$ 与 $a'$ 靠近，另一端也如此。对 $s$ 为各中心到相应允许区外最小距离的充分小固定比例以下，给任意 $\epsilon>0$，有
$$
 \begin{split}
 V_s(\mathbf c)
      &\le C_\epsilon(s^{12}q_s^2)^{-1}
           \sum_{u,v,x,y}^{*}
                      \Pr(u\xleftrightarrow D x,\ v\xleftrightarrow E y)
                         +\epsilon\,\mathcal V_{K s}(\mathbf c) .
 \end{split}                                                       \tag{4}
$$
$K$ 为先固定的绝对常数。星号表示四点各自在原中心 $3s$ 盒中，两对分别相距至少 $\zeta s$，$\zeta>0$ 可依赖 $\epsilon$。$\mathcal V_{K s}$ 为半径 $K s$、在每侧各中心可以取该侧原两中心中任何一个时的最大概率。故两色可同时使用同一中心。$s$ 只要大于一个固定常数即可。

证明先看 $D$ 从 $b_1$ 到 $a$ 的一条路。若成事的某个全簇在 $Q_{3s}(a)$ 内的质量小于 $\delta s^3 g_s$，则该盒内有一枚这样的薄局部穿越簇。给出 $Q_{3s}(a)$ 外记录，来自 $b_1$ 的 $D$ 路须先走到 $Q_{4s}(a)$。另一色从 $b_2$ 来的路若遇到该盒，至少先走到 $Q_{4s}(a)$，未遇到则已在外面完成至 $Q_s(a')$ 的路。若 $Q_s(a')$ 与该盒相交，同样按这两个备选事件处理。所需的两个外部事件只读已给资料，每个概率至多 $\mathcal V_{Ks}$。此时用[薄簇 (2)](../20261211-tangent-uniqueness/box/thin.md)的条件版本，$\delta$ 充分小可将上述坏项压至任意小倍的 $\mathcal V_{Ks}$。其余三个端点分别作同样处理。这里一条路径可以多次进入这些盒，只留下首次抵达以前的部分就够。特别不需要覆盖四处入口的盒相互独立。

于是每个成功的记录除去小误差后可各选一枚贯通的 $D,E$ 全簇，在两侧的相应 $3s$ 盒均有至少 $\delta s^3 g_s$ 个站。要排除一侧点对离得太近。先在 $A$ 侧计所有 $u,v$ 距离小于 $\zeta s$、且分别连到 $B$ 侧对应目标的事件。逐对概率至多
$$
                        C q_s\,\mathcal V_{K s}.
$$
确实在 $u,v$ 周围取一枚半径 $s$ 的共同盒，给出稍大盒外记录后，两色从 $B$ 来的路各必须先到达近盒的外层，两个事件同时的概率由 $\mathcal V_{K s}$ 上盖。再用[双域的反向关联及单臂 (2)](../20261211-tangent-uniqueness/box/sector.md)，两点在内还须分别引出相反颜色的臂，每个至多 $C g_s$。取例如 $K=20$ 即够。$u=v$ 不可能，其余这样的点对数至多 $C\zeta^3 s^6$。故按 Markov 不等式，近对数多于 $\delta^2 s^6 q_s/2$ 的概率至多 $C\zeta^3\delta^{-2}\mathcal V_{K s}$。对 $B$ 侧也如此。先定 $\delta$ 再取小 $\zeta$，吸收到 (4) 的末项中。留下每侧至少 $\delta^2 s^6 q_s/2$ 枚分离点对，取两侧的笛卡尔积即得 (4)。

## 吸收扩大目标的费用

令 $s(\mathbf c)$ 为四个距离的最小值乘小固定 $\lambda$ 再向下取整，$10K\lambda<1$。置
$$
      U_*=\max_{\mathbf c}
              (1\vee s(\mathbf c))^N
                             V_{s(\mathbf c)}(\mathbf c).
$$
当 $s=s(\mathbf c)$ 足够大，将 $\mathcal V_{Ks}$ 中每个盒分别覆盖为固定个半径 $\lfloor s/3\rfloor$ 的盒。所用任意四个新中心仍在允许区内，且它们的 $s(\mathbf c')\ge s/2$，即使两个目标已改用同一个原中心也如此。因此
$$
                 s^N\mathcal V_{K s}\le C_K 2^N U_* .
$$
$N$ 与 $K$ 在 $\epsilon$ 前已选。取 $\epsilon C_K 2^N<1/2$，用 (3) 计 (4) 的首项，因 $q_s\ge c q_R$，得
$s^N V_s\le C R^N b+U_*/2$。$s$ 有界（包括零）时直接求和有限枚四点事件，用 (3) 在一格尺度的上盖即可。故 $U_*\le C R^N b$。原来 $A_0,B_0$ 的每个入口可用固定个 $s\asymp R$ 盒覆盖，四个入口分别选盒，得 (1)。

## 任意偶函数

给定无号记录，每簇的符号均独立对称。若没有 $D$ 簇同时碰到两处支撑，翻转所有碰到第一处的 $D$ 簇，第一处两份自旋互换，第二处不动，差的乘积平均为零。若没有 $E$ 簇同时碰到两处，改翻相应 $E$ 簇，则第一处两份自旋互换并同时翻号，因 $F$ 偶，结论相同。最后用两独立样本的协方差恒等式及上确界得 (2)。可在自由盒耗尽时取极限。
