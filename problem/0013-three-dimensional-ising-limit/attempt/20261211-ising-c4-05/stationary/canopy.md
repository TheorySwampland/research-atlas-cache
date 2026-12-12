# 临界尺度的分离树也排除同时磁荷发散

**ising-05，Lacia，候选条件证明。** 本稿接 01 端[同时发散集 (1)](../../20261211-c4-01-dilation-order/terminal/peak.md)及 09 端[分离树 (1)–(12)](../../20261211-ising-c4-09/rank/branch.md)。使用该分离树的壁消息递推和零磁荷收缩，另用本端[任意壁 (1)](../zero/wall.md)、[方向导数](../zero/direction.md)，以及文中逐项所引输入。这里删去 09 端的沿链平方和前提，因而允许每条链的归一质量都在正紧集内。证明分为本页、[复参数的校准](calibrate.md)和[根处导数的矛盾](canopy-pick.md)。最后一页的 Pick 性只对重新构造的参照源使用。**没有对接近首根的实际源作统一复反演。**

01 端的[临界球质量障碍](../../20261211-c4-01-dilation-order/terminal/feedback.md)同时有同一结论及相近的校准证明。该稿用[有限选权](../../20261211-c4-01-dilation-order/audit/selection.md)使每条保留链都取得任意大的分枝量。本稿另以饱和流及例外链的指数矩处理，未调用该选权结果。

## 结论

$Z_i$ 为题定无壁磁切线的正倍数，$g_i(r)^2=E[Z_i(0)Z_i(r e_1)]$，$g_i(1)=1$。取子列使各固定正尺度 $g_i(r)\to g(r)$，只用下述树的可数个尺度也可。二点满足共同滑动幂
$$
    c(R/r)^\alpha\le g_i(r)/g_i(R)\le C(R/r)^\beta
                       \qquad (0<r\le R),\quad 0<\alpha\le\beta<1 .
$$
用 $F$ 表正窗首根倒数，$J$ 表虚磁荷，$DJ(0)[u]=\int u$。假设存在非负有界紧支体窗 $v_i$ 和非空紧集 $E\subset\mathbb R^3$，满足
$$
 \boxed{\quad
       F_{Z_i}(v_i)<1,\qquad
       J_{Z_i}(v_i\mathbf1_O)\longrightarrow\infty
         \quad\text{对每个与 }E\text{ 相交的开集 }O .
       \quad}                                                       \tag{1}
$$
给定 $0<\sigma<1$。取充分大的固定整数 $L$，允许依赖 $\sigma$。取尺度 $r_j=r_0 L^{-j}$。设有一棵有根树，每个节点 $C$ 是与 $E$ 相交的非空紧集，第 $j$ 层直径至多 $r_j$，同层各集合两两相距至少 $\sigma r_j$。距离均为最大范数。儿子是父集的子集，允许只有一个儿子。则

> 不存在根质量严格正的非负可加树流 $m_C$，满足
> $$
>        m_C=\sum_{D\text{ 为 }C\text{ 的儿子}}m_D,\qquad
>                       \sup_C g(r_{|C|})m_C<\infty .               \tag{2}
> $$

例如 $E$ 在上述每层都有互隔的紧集分割，分割逐层细化，且 $E$ 上有非零有限测度 $\nu$ 满足 $\nu(Q_r(x))\le C/g(r)$，则取 $m_C=\nu(C)$ 已违反结论。若先有某个固定网比的分割，可抽每 $l$ 层把网比改成充分大。这里尚未对任意紧集自动使用这种分割。

## 选取几乎每条链反复达到门槛的流

反设有 (2)。令 $g_C=g(r_{|C|})$，质量上限为 $1/g_C$。各层有限，儿子数至多固定 $N_{L,\sigma}$，由三维装球。缩小原流后可满足这些上限。对每个节点记 $k_C$ 为其子树在所有上限下容许的最大入流。由紧性取到，根处严格正，且
$$
                      k_C=\min(1/g_C,\sum_D k_D) .
$$
可行流缩小后仍可行，故上式取等。令根流等于最大入流，逐节点按任一固定次序给儿子分配，依次用足各自 $k_D$ 后再给下一个，直至分完。去掉零流分枝，保留所得 $m_C$。以下只读保留的节点。以 $m_C/m_{\rm root}$ 为柱集概率，记 $b_C=g_C m_C\le1$。

几乎每条链有无穷多个 $C$ 满足 $b_C\ge1/2$。确实每个节点至多有一个儿子满足 $0<m_D<k_D$。最后一直沿这种儿子向下的链至多可数，且每链质量为零，因为 $g_C\to\infty$。故几乎处处反复有 $m_C=k_C$。对每枚已满节点 $C$，其中所有从 $C$ 起每层 $b_D<1/2$ 的链合计质量必为零。否则只在该子树中将这些链的质量加倍，所有增加入流的节点仍满足上限，却使 $C$ 的入流超过 $k_C$。取可数并即得所称性质。

记
$$
            p_D=m_D/m_C,\qquad
            a_C=1-\sum_D p_D^3,\qquad
            d_C=b_C^2 a_C .
$$
$D$ 遍历当前 $C$ 的儿子。取 $L$ 充分大使 $g_D/g_C\ge4$。若 $a_C<1/2$，则有唯一儿子 $D_*$ 满足 $p_{D_*}>1/2$，因为 $\sum p_D^3\le\max p_D^2$。对其余儿子 $D$，即使走进很小质量的分枝，$b_D$ 也可能比 $b_C$ 小。下面给出同时顾及这类路径的形式。

对一条链的头 $n$ 步，记
$$
         A_n=\sum_{j<n}d_{C_j},\qquad B_n=\sum_{j<n} b_{C_j}^2 .
$$
有
$$
      \boxed{\quad B_n\longrightarrow\infty,\quad
                A_n\longrightarrow\infty\quad\text{几乎处处}.\quad} \tag{3}
$$
第一项已证。若下一步 $p_D\ge1/2$ 则 $b_D\ge2b_C$。其余步的条件概率至多 $4a_C/3$，因为 $a_C=\sum p_D(1-p_D^2)$。于是
$$
 B_n\le \tfrac14(B_n+1)+
                    \sum_{j<n} b_{C_j}^2\mathbf1_{\{p_{C_{j+1}}<1/2\}}.
$$
在 $A_n$ 首次超过任一固定 $M$ 时停止，停止前最后一步也计入。上式末项的期望至多 $4(M+1)/3$。故在 $A_\infty\le M$ 上 $B_\infty$ 几乎处处有限，证 (3)。最后一页还将用到在 $A_n$ 小的链上控制导数，届时逐步比较须保留偏小儿子的实际概率。不能逐链直接假设 $B_n\le C(1+A_n)$。

## 固定树深以后取原格

每个深度 $k$ 做一次试验。先固定全部节点，取 $x_C\in E\cap C$，令 $h=\sigma/16$。按 (1) 取足够晚的一条 $Z_i$，使所有第 $k$ 层盒 $D$ 在小开球 $Q^\circ_{\rho r_k}(x_D)$ 中的限制窗磁荷至少为 $2m_D$，$\rho>0$ 为比 $h$ 小足够多的固定常数。要求 $g_i$ 在树的有限个尺度上与 $g$ 在固定倍以内。再沿该切线取足够细的原格，物理一对应 $N$ 个格距，磁乘数 $U>0$。在本次原格上简写
$$
    l=\ell_{\rm lat}/U,\quad M(u)=E e^{i\sigma(u)},\quad
                      q(u)=l(\sin\sigma(u))/M(u).
$$
左边的树分离常数 $\sigma$ 与自旋和 $\sigma(u)$ 由是否带括号区分。用[有界体窗传递 (1) 前后](../zero/limit.md)及[单腿磁泛函 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)。取得非负有限站表 $v_D$，支在各自半宽 $2\rho r_k$ 的物理球内，且
$$
      F_{\rm lat}(\sum_{|D|=k}v_D)<1,\qquad q(v_D)\ge m_D,\qquad
         U g_{\rm lat}(N r_j)\asymp g(r_j)\quad(0\le j\le k).
                                                                    \tag{4}
$$
首项只需格上的整段配分趋于在固定试验中严格为正的极限，原窗各球的并是子窗。整数取整和 $N r_k\to\infty$ 可为本次试验留任意余量。每步先取定 $k$，不使用随 $k$ 的格极限速度。

令节点 $C$ 的内部区域是所有物理坐标到紧集 $C$ 距离不超过 $h r_j$ 的格站，壁 $S_C$ 为其内侧顶点边界。不同兄弟区域互隔，儿子全部区域包含在父区域内，距父壁至少 $h r_j/2$。所有本节点源距自身壁至少 $h r_j/2$。不要求区域连通。给定所有子壁，子区域内部彼此独立，外部与内部亦条件独立。用 $\mathcal P_C$ 表给 $S_C$ 后的条件期望。对任一节点内无壁上源的表 $u$ 写
$$
             1+e_C+i o_C=
                 E[e^{i\sigma(u)}\mid S_C]/M(u).
$$
$e_C,o_C$ 分别是翻号偶、奇部分，均中心化，可为复值。$l(o_C)=q(u)$，因为远处配对通过此壁。令 $D$ 遍历儿子，若 $u$ 是各儿子源的和，则
$$
 \begin{aligned}
        P&=\prod_D(1+e_D+i o_D),\qquad R=E P ,\\
         M(u)&=R\prod_D M(u_D),\qquad
          1+e_C+i o_C=\mathcal P_C P/R .
 \end{aligned}                                                      \tag{5}
$$
$R\ne0$ 时取后一式。实际源在正实参数下全为 (4) 的子窗，故这时所有配分都严格正。

对只读 $S_D$ 的中心化奇读数 $V$ 及中心化偶读数 $W$，
$$
 \begin{aligned}
   \|\mathcal P_C V\|_\infty
      &\le C_\sigma g_C |l(V)|
               +\theta(g_C/g_D)\|V\|_\infty,\\
   \|\mathcal P_C W\|_\infty
      &\le\theta(g_C/g_D)^2\|W\|_\infty,\qquad
                 \theta=C_\sigma L^{-\xi}<1/32 .
 \end{aligned}                                                      \tag{6}
$$
另有 $|l(V')|\le C \|V'\|_\infty/g_C$ 于整份节点区域内的读数，$l(\mathcal P_C V')=l(V')$。理由与 09 端[分离树 (9)](../../20261211-ising-c4-09/rank/branch.md)相同，子区域装进半宽 $2r_{j+1}$ 的盒，父壁距此盒至少 $h r_j/3$。用 t13s [有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)及 (4)。先固定分离常数 $\sigma$，再取统一充分大的 $L$。实虚两部分分别使用只改固定常数。

对节点区域内正实参数的虚源 $u$，其支撑距壁至少 $h r_j/2$，若在首根前且 $g_C q(u)$ 足够小，则
$$
 \begin{aligned}
      \|o_C\|_\infty&\le C_\sigma g_C q(u),
          &\|e_C\|_\infty&\le C_\sigma (g_C q(u))^2,\\
      \|\dot o_C\|_\infty&\le C_\sigma g_C \dot q,
          &\|\dot e_C\|_\infty&\le C_\sigma g_C^2 q(u)\dot q .
 \end{aligned}                                                      \tag{7}
$$
点号为沿同一区域任意非负方向，支撑仍保持相同间隔。由[任意壁 (1)、(10)](../zero/wall.md)，全部费用至多 $C_\sigma g_C q(u)$，相位导数以 $C_\sigma g_C\dot q$ 上盖。再用[方向稿的有限图部分](../zero/direction.md)及[复鞅差 (3)–(4)](../zero/martingale.md)中的 $|X|\le D$、$|Y-Q|\le C B D$，即得相应方向导数。这里始终在原格使用壁，不把不规则壁上的条件期望直接传给切线。

下一步见[逐层反解与收缩](calibrate.md)，然后在[根处](canopy-pick.md)证明 (1)、(2) 不能并存。
