# 同格双层反对称相关长度的全尺度比较

取两份相同的三维最近邻临界格，分别记自旋为 $\sigma,\tau$，同站加竖键 $t\sigma_i\tau_i$，$t>0$，取自由耗尽。记
$$
 q_s=G(se_1),\quad g_s=\sqrt{q_s},\quad
 u_s=s^3 q_s,\quad v_s=s^3g_s,\quad
 \mathcal D_t(x,y)=\langle\sigma_x\sigma_y-\sigma_x\tau_y\rangle_t,
$$
$G$ 是临界单层二点，$u_s\asymp\sum_{B_s}G$。$B_s(z)$ 是最大范数盒，省略中心时取原点。对充分小的 $t$，令 $\xi=\xi(t)$ 是满足 $tu_s\ge1$ 的首个二幂。相邻二幂可比给 $tu_\xi\asymp1$。

**结论。** 在[全尺度平方泡](../higher/bootstrap.md)、[另一端严格幂](../rigidity/upper.md)、[分歧薄簇界](../box/thin.md)与[双层删簇](deletion.md)的输入下，存在与 $t$ 无关的 $c,C>0$，使
$$
 \boxed{\quad \mathcal D_t(0,x)
         \le C q_\xi e^{-c |x|_\infty/\xi}
                          \qquad(|x|_\infty\ge\xi).\quad}             \tag{1}
$$
结合[均匀竖键的轴向比较](deletion.md)，指数衰减率满足
$$
       c/\xi\le -\lim_{n\to\infty} n^{-1}\log\mathcal D_t(0,ne_1)
                       \le C/\xi .                                  \tag{2}
$$
关键是先估两层符号相反的 FK 簇穿过一枚固定厚壳的概率。这个估计对壳外任意分区与实键记录一致。以下用
$$
 c(r/R)^{3/4-\delta}\le g_R/g_r\le C(r/R)^{1/2+\delta}
                              \quad (1\le r\le R)                   \tag{3}
$$
表示上述两端严格幂，$\delta>0$ 可减小。变量 $v_r^2=r^3u_r$。

## 任意有号边界下的小盒倾斜

先在边长 $O(r)$ 的完整立方格盒 $V$ 上取两份独立临界单层，外邻自旋可任意固定，且两份的边界可以不同。对 $|b_i|\le1$，置 $Z=\sum_{i\in V}b_i\sigma_i\tau_i$。有
$$
                        E e^{h(Z-EZ)}\le e^{C h^2 u_r^2}
                                       \qquad(h\in\mathbb R).       \tag{4}
$$
单层可以有自由面，盒长与 $r$ 可差任意固定因子。此处减去的是实际边界下的均值。

记 $X_i=\sigma_i\tau_i$，$X_i^{(s)}$ 为给定 $B_s(i)$ 外两份自旋后的条件均值，交盒边界时只保留 $V$ 内的待抽站。写 $d_i\ge1$ 为 $i$ 到 $V$ 外的距离。由独立性和正边界上界，原单层均值均至多为 $C g_{d_i}$ 的绝对值。条件单层均值与原均值之差至多为 $C g_s$。确实，将可变的外部自旋夹在全正全负之间，保留诸固定边界作共同场。用[实场差比较](../box/posterior.md)去掉共同场，再用 GKS 恢复完整的 $s$ 盒与正外壁。于是
$$
         |X_i^{(s)}-E X_i|\le C(g_{d_i}g_s+q_s).
$$

按 $s=1,2,4,\ldots$ 将 $X_i-E X_i$ 望远镜展开，首项为 $X_i-X_i^{(1)}$，其后每项为 $X_i^{(s)}-X_i^{(2s)}$。到 $s\gtrsim r$ 便已结束。每个 $s$ 将 $V$ 按边长 $s$ 的方盒分组。在任何一盒 $J$ 内，当前差的带权和绝对值至多为 $C s^3 q_s$。这是因为
$$
       \sum_{i\in J\cap V}g_{d_i}
            \le C\left(s^3g_s+s^2\sum_{d\le s}g_d\right)
            \le C' s^3g_s
$$
用 (3)。首项按 $s=1$ 的有界量单算。

将各 $J$ 着固定有限种颜色，同色各盒的 $2s+1$ 邻域互不接触。给定同色所有 $2s$ 邻域之并以外的自旋，各盒的当前带权差条件独立且条件均值为零。独立性用最近邻 Markov 性，每项只看相应的 $2s+1$ 邻域。均值零用条件期望塔式，因为已给出的站都在该项的 $2s$ 盒之外。故 Hoeffding 给每一色之和的次高斯参数至多为 $C (r/s)^{3/2}s^3 q_s$。跨颜色、跨尺度用 Hölder，将参数相加即可。由 (3)，
$$
     \sum_{s\le C r,\ s\ {\rm dyadic}} (r/s)^{3/2}s^3 q_s
                            \lesssim r^3 q_r .
$$
这证明 (4)。

因此在上述盒内加任意 $0\le\lambda_i\le A/u_r$ 的竖键，倾斜密度的 $L^2$ 范数至多为 $e^{C A^2}$，分母用 Jensen 即可。该密度比较允许在自旋之后加入相同的条件实键抽样。

## 厚壳及其两个自由端

用[分区稿](../box/sector.md)的记号
$$
    S_i=(\sigma_i-\tau_i)/2,\quad T_i=(\sigma_i+\tau_i)/2,\qquad
    D=\{i:S_i\ne0\},\quad E=D^c .
$$
给定分区，$D,E$ 两个诱导图分别为双倍原键的零场 Ising，取各自的 FK 实键。竖键 $\lambda_i\ge0$ 只给 $i\in D$ 的分区权乘 $e^{-2\lambda_i}$，全局常数略去。因此[分区单调性](../box/sector.md)适用，减小任意竖键会增大 $D$ 及其 FK 实键。特别地
$$
         \mathcal D_\lambda(a,b)=2\langle S_a S_b\rangle_\lambda
                           =2\Pr_\lambda(a\xleftrightarrow{D} b).    \tag{5}
$$

取穿越 $B_R$ 到 $\partial B_{4R}$ 的事件，只看从内面至外面的路径，除端点外须在开环带 $R<|x|_\infty<4R$ 内。任意给定开环带外的分区和外外实键，路径所用的跨边不预先给定。由[同一单调性](../box/sector.md)，将外面全改为 $D$，并全部接在一起，只会增大该穿越概率。给这个公共端固定正号，即两份原自旋在两个面上分别全正、全负。

引入辅助单层图，将内、外边界分别接成两个**不同**的自由点 $a,b$，开环带内仍用原格键。取两份这样的图，竖键只加在
$$
                      U=B_{3R}\setminus B_{2R} .
$$
任意非负强度均有
$$
              \Pr_\lambda(S_a=S_b=1)\ge c_0>0.                     \tag{6}
$$
在竖键为零时，每层两端全正或全负的概率至少 $1/4$。各层给定两端符号后，$U$ 上的自旋律相对于未指定两端时的律有统一正密度下界。这是[固定间距的图样密度比较](../box/posterior.md)在该环带上的应用。具体可从完整单层自由盒出发，在 $U$ 与两端集合之间用有限分块的极端交叉比上盖，先定两端图样再在全同号图样之间混合，接线只改变混合权。两层相乘后以同一个正函数 $\exp(\sum_{i\in U}\lambda_i\sigma_i\tau_i)$ 倾斜，便得到 (6)。给定 $S_a=S_b=1$ 正是上一段的极端边界。故穿越概率至多为 $\mathcal D_\lambda(a,b)/(2c_0)$。当实际各站竖键较大时，可先按分区单调性降到这组键。

## 截断揭根

在辅助图中，取任一中间面 $\Pi=\partial B_\ell$，$2R\le\ell\le3R$。用 $O((R/r)^2)$ 个 $J=B_r(z)$ 覆盖面，中心在面上，三倍盒有界重叠，$r\le c R$。令 $C_a$ 为 $a$ 的完整 $D$ 簇，若 $a\notin D$ 则为空。我们有
$$
          \mathcal D_\lambda(a,b)
               \le C\frac{g_R}{g_r}\sum_J\Pr_\lambda(C_a\cap J\ne\varnothing).
                                                                        \tag{7}
$$
竖键可在面两侧都存在。

只揭出沿 $|x|_\infty\le\ell$ 内部路径可达的 $a$ 簇 $C$，及其内部实键，不固定颜色。若 $a\notin D$ 无贡献。每条从 $C$ 到截断区内未知站的边若该站属 $D$ 就必须闭，故该边给未知站一个 $D$ 惩罚 $e^{-2J_e}$，若属 $E$ 则权一。跨出截断区的边暂不读。给定此记录，把 $C$ 收为 $D$ 端并取正号，其仅余外接键从 $C\cap\Pi$ 出发。去掉上述惩罚与所有余下竖键，只会提高接通 $b$ 的概率。此时是两份独立原自旋在该端分别固定正负，故接通率为相应单层图中的正端磁化，仍允许在 $C$ 以外经截断区回接。

将 $C\cap\Pi$ 的站恢复为分别钉正的站，按 GKS 补回格内缺失，再扩大到所有碰 $C\cap\Pi$ 的 $J$ 都钉正。单层 GHS 使 $b$ 的磁化至多为各个单盒的贡献之和。单盒对 $b$ 的贡献至多为 $C g_R/g_r$，由[小盒与远外壁接线](../fk/mixing.md)。最后 $C\subseteq C_a$，取平均得 (7)。这一揭示只用入面以前的根，不把先前未读的外部回接固定。

## 逐带开启竖键

取充分大的固定整数 $K$。令 $N$ 为大整数，$r=\lfloor R/(KN)\rfloor\ge1$。在 $U$ 依次选 $N$ 道互不交的连续厚度 $Kr$ 的立方环带 $U_j$。第 $j$ 步仅在 $U_j$ 将竖键从零开至 $1/u_r$，保留此前各带。记 $\mathcal D_j$ 为做到这一步以后的核，$\Pr_j$ 为其分区与实键律。只要原均匀竖键 $t\ge1/u_r$，每道新键都可用于前述上盖。

令
$$
        a_j=\sum_{i\in U_j}\mathcal D_j(a,i)
            =2 E_j |C_a\cap U_j| .
$$
[删簇导数 (8)](deletion.md) 的证明允许在已有非负竖键上另开新键。为看清这一点，记 $Z(\lambda)$ 为双层相对配分。对任意非负向量 $\lambda$，[揭出源根 (9)](deletion.md) 给
$$
 \mathcal D_\lambda(a,b)
   =G_H(a,b)E_H^{ab,0}
         \left[e^{-\lambda(K_{ab})}
           \frac{Z_{H-K_{ab}}(\lambda)}{Z_H(\lambda)}\right].
$$
对 $\lambda_i$ 微分，配分比的导数非正，因删域上的竖键二点不超过全图。指数因子的负导数给加权根包含 $i$ 的质量。按[同一删簇表示](deletion.md)，先揭已删分量后它为 $E_\lambda^* [Q_{\rm rem}(a,i)Q_{\rm rem}(i,b)]$，这里 $Q_{\rm rem}$ 是余图单层二点。特别地用 $a=b$ 与 Jensen，
$$
      -\partial_{\lambda_i}\mathcal D_\lambda(a,a)
                    \ge \mathcal D_\lambda(a,i)^2 .
$$
右侧沿这一步非增。故
$$
  1\ge \mathcal D_0(a,a)-\mathcal D_N(a,a)
     \ge \sum_{j=1}^N \frac{a_j^2}{u_r |U_j|}
     \ge c_K \sum_{j=1}^N \frac{a_j^2}{N^2 v_r^2}.                  \tag{8}
$$
末步用了 $|U_j|\le C_K N^2 r^3$。同样可一次性在全部环带上沿同一强度积分，并使用全开以后的各 $a_j$。

在第 $j$ 带中面上用 (7)。若 $C_a$ 碰到某个 $J$ 而在 $3J$ 的质量小于 $\epsilon v_r$，则 $3J$ 内部有一枚碰 $J$ 与 $\partial(2J)$ 的局部 $D$ 簇，质量小于 $\epsilon v_r$，这由一条到达 $a$ 的路径得出。取 $K$ 使每个 $J$ 周围固定大倍数 $Lr$ 的完整缓冲均在 $U_j$ 内。该局部薄簇事件在 $\Pr_j$ 下的概率至多为
$$
                         C e^{-c\epsilon^{-\alpha}}                 \tag{9}
$$
其中 $\alpha>0$ 固定。

为核实 (9)，先给定缓冲外两份原自旋。内区就是两份带固定边界的独立单层加局部弱竖键，实键在自旋后按局部规则产生。由 (4) 与 Cauchy，回到相同边界、无竖键的概率只须开平方并乘常数。对后者，只读 $3J$ 内的两份自旋与内部实键。每一层的这部分自旋律由[固定间距密度比](../box/posterior.md)上盖于缓冲自由单层的固定倍数，条件实键规则相同。因此[自由分区薄簇上界 (2)](../box/thin.md)适用，证毕。固定的是外部自旋，未附加局部 FK 预接线。

用 (9)、三倍盒有界重叠和 (7)，对每个 $j$ 有
$$
     \mathcal D_N(a,b)\le\mathcal D_j(a,b)
       \le C_K\frac{g_R}{g_r}
            \left(\frac{a_j}{\epsilon v_r}
                              + N^2 e^{-c\epsilon^{-\alpha}}\right).
$$
平均各步，(8) 的 Cauchy 上盖为 $N^{-1}\sum_j a_j/v_r\le C_K\sqrt N$。用 (3)，取 $\epsilon=N^{-\delta/2}$，得到
$$
                \mathcal D_N(a,b)\le C_K N^{-\delta/2}.              \tag{10}
$$
由 (6)，任意外记录的厚壳穿越概率也有这一上盖。这里 $\delta>0$ 所用的严格幂来自 (3) 右侧。仅有红外的 $1/2$ 时，(8) 中的 $\sqrt N$ 无法这样吸收。

## 粗格传播

取 $r=\xi$，令 $R=KN\xi$。取 $N$ 足够大且固定，使 (10) 带上 (6) 的常数后小于指定的 $\varepsilon_0$。在实际双层图中，任一中心的 $B_R$ 到 $\partial B_{4R}$ 局部穿越在给定壳外记录下概率均至多 $\varepsilon_0$。同时任一站的 $D$ 臂走到距离 $\xi$ 的条件概率至多为 $C g_\xi$，只须先去掉竖键再用[分区单臂](../box/sector.md)。

设 $l=|x|_\infty$ 充分大于 $R$。按边长 $R$ 的立方格胞铺满空间，格胞用最近邻粗格编号。若 $0,x$ 在 $D$ 中相通，则两端各有距离 $\xi$ 的臂，沿连接路径到距 $0$ 为 $l/2$ 的首次到达处之前，还能读出一条从原点格胞出发、长度 $k=\lfloor l/(3R)\rfloor$ 的简单粗格路径。这可先对所经的格胞路径消去环再截断。除去离两端不超过 $10R$ 的有界个格胞，其余每个格胞均要求以该胞中心为心的上述厚壳穿越。固定粗格路径，按固定次序贪心选取至少 $c_* k-C_*$ 枚中心使彼此距离大于 $10R$，常数只依维数。所选局部穿越事件与端点臂事件使用互不接触的区域，逐个给定外记录，概率积上盖为 $C q_\xi\varepsilon_0^{c_* k-C_*}$。粗格路径至多 $6^k$ 条。取 $\varepsilon_0$ 使 $6\varepsilon_0^{c_*}<1$，由 (5) 得 (1)。只须在足够大的有限自由宿主中做上述比较，所需区域均在固定倍 $l$ 内，最后自由耗尽。余下 $\xi\le l\le C R$ 用 $\mathcal D_t\le G$ 与 $R/\xi$ 固定补齐。

这个证明没有给竖键两端施加保边际权。若把两层乘上非局部的单层函数，(4) 的局部先验与 (7) 的分区单调性均须另行核查。
