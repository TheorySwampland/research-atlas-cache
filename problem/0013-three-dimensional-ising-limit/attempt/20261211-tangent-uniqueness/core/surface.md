# 一张格面的磁压损失与正场磁化率的空间紧性

固定三维最近邻临界自由态，沿用[单层响应](response.md)的 $u_R,v_R,b_R,w_R$。设 $C_h$ 为全空间齐次正场 $h$ 下的截断二点。若 $m(h)\le K\sqrt{v_R}$，则
$$
                  h^2\sum_z |z|_1 C_h(0,z)\le C_K/R^2 .             \tag{1}
$$
特别地，固定 $t>0$、任意 $w_R$ 有界的尺度列上，
$$
         \sum_{|z|_\infty>LR} C_{t b_R}(0,z)\le C_t u_R/L.           \tag{2}
$$
这给出既有[磁化率逃逸判据][escape]所需的紧性。以下直接给出有限窗口的磁压比较，不需要在选定切线上先假设伸缩不变性。

## 一个带约束的删键不等式

任意有限铁磁图上，记 $P_J(h)=\log Z_J(h)-\log Z_J(0)$，$h$ 可以是实向量。删去一批键，每键至少一端在固定站集 $F$ 内，得到 $J'$。则
$$
                 P_{J'}(h)\ge\inf_{b:\,\mathrm{supp}\,b\subset F}P_J(h-b).
                                                                    \tag{3}
$$
沿线性路径恢复这些键，每个时刻在 $F$ 的场上重新极小化。所有自旋配置的概率严格为正，故有限维函数严格凸且强制增长，Hessian 正定，唯一极小点光滑，$F$ 上磁化全为零。对极小值求导时场的导数因此消失。每条恢复键 $ij$ 的系数就是带场二点减零场二点。因为至少一端磁化零，前者等于截断相关，由 [Ding–Song–Sun 的协方差比较](https://arxiv.org/abs/2107.09243)不大于后者。于是极小值非增，得 (3)。

## 对称面上的极小化只需一枚剂量

取边长 $2n$ 的周期格，沿第一坐标切成两半 $A,B$。删掉两道接缝的全部跨缝键。$F$ 选 $A$ 在这两道缝上的两层内边界，$|F|=2(2n)^2$。在未切图中 $F$ 上各点对称，外场齐次，故 (3) 右边的唯一极小点必为 $b=s\mathbf1_F$，$s\ge0$。

需要一个非负场 $H$ 与 $U$ 的比较，
$$
 m_i(H-U)\le 2m_i(H)-m_i(H+U)\le2m_i(H)-m_i(U).                    \tag{4}
$$
首式是沿 $U$ 积分 $C_{H-uU}\ge C_{H+uU}$，参见[双副本比较 (11)][pm]。简证如下。两份独立自旋的同号站集合为 $S$，条件于 $S$，同号域和异号域各有一份双倍耦合的独立自旋，前者受双倍场，后者零场。因此截断二点是两倍异号域的平均零场二点，删处补零。$H+uU$ 下 $S$ 的权重为 $Z_S(2H+2uU) Z_{S^c}(0)$，对数超模，因为在每个诱导图上各点场和各边强度的对数配分混合导数与一阶导数非负，且边的两个端点同时入集的指标超模。换成减号后相对密度正比于 $Z_S(2H-2uU)/Z_S(2H+2uU)$。将这两组正场接两枚鬼点，此比为两鬼异号和同号权之比，随 $S$ 增大而下降，由 GKS。FKG 给减号的异号域二点更大。末项用磁化的场单调性。

取 $r=\lfloor c_K R\rfloor$，$c_K>0$ 待定。$F$ 的一层内放边长 $r$ 的方片 $E$，令 $Y=\sum_{i\in E}\sigma_i$。对固定 $R$、充分大 $n$，环面零场的 $E Y^2\ge c r^4 v_r$，由固定距离热力学极限与点态比较。取 $s_0=1/(r^2\sqrt{v_r})$，翻号对称与凸性给
$$
 s_0\langle Y\rangle_{s_0\mathbf1_E}\ge\log E e^{s_0Y}\ge c'>0.
$$
故只施 $s_0\mathbf1_F$ 时，每个面点的磁化至少为 $c'\sqrt{v_r}$。用 $v_r/v_R\gtrsim R/r$，可令此值严格大于 $2(K+1)\sqrt{v_R}$。于是 (4) 确保 $s\le s_0$。固定 $R$ 后再取大环面，$h$ 场下的磁化至多 $(K+1)\sqrt{v_R}$。由凸性，(3) 的极小化最多省去
$$
       s_0 |F|(K+1)\sqrt{v_R}\le C_K |F|/R^2 .                     \tag{5}
$$
小 $R$ 可直接用删键代价每键至多 $2\beta_c$。

## 磁化率的第一矩

全图两组正源的交叉磁压 $P_J(h)-P_J(h\mathbf1_A)-P_J(h\mathbf1_B)$ 至多为 $P_J(h)-P_{J'}(h)$，因为切开后的压可加，单组源磁压随耦合增强而增加。另一方面在两组源强的矩形 $[0,h]^2$ 上积分混合导数，GHS 给该交叉磁压至少为
$$
                        h^2\sum_{x\in A,y\in B} C_h(x,y).
$$
对固定位移 $z$，有 $(2n)^2|z_1|$ 个起点使 $x\in A,x+z\in B$，只要 $|z_1|\le n$。先求有限个位移，用 (5) 除以 $(2n)^2$ 再取热力学极限，最后扩大位移集并对三方向相加。这证明 (1)。[正场反泡稿 (1)](../field/positive-field.md)给 $m(tb_R)\lesssim_t\sqrt{v_R}$ 于 $w_R$ 有界的半径，故 (2) 成立。

## 两种压力的极限次序

记 $P(h)$ 为每站齐次磁压，$P_n(h)=n^{-3}\log E_0\exp(h\sum_{[0,n)^3}\sigma_i)$，其中 $E_0$ 用无限临界零场。沿 $w_R\le K$，任意 $0<t\le T$、$n\ge R$ 有
$$
 0\le R^3(P(tb_R)-P_n(tb_R))\le C_{T,K}(R/n)^{1/11}.                \tag{6}
$$
确实，先以 $s b_R$ 的均匀正场为背景，$0<s\le1$。对 $0\le u\le T$，由 GHS，向 $u b_R$ 全空间场再加背景的每站增量至多 $m(s b_R)$。从已有背景和盒内 $u b_R$ 源出发，将盒外补至相同强度，盒内均值增加至多
$$
 \frac{u b_R}{n^3}\sum_{x\in[0,n)^3,y\notin[0,n)^3} C_{s b_R}(x,y)
          \le \frac{u b_R}{n}\sum_z |z|_1 C_{s b_R}(0,z).
$$
将已有背景从盒源撤去也至多损失 $m(s b_R)$。这些比较可先在有限体积分，或从无限正背景逐个有限外盒增加，使用正场唯一性。由此，归一后每站磁化差除以 $\sqrt{v_R}$ 至多 $C_{T,K}(s^{1/5}+R/(ns^2))$，其中 (1) 的常数对 $s\le1$ 一致。取 $s=(R/n)^{5/11}$ 再对 $u$ 积分即得 (6)。

沿任一上述半径的磁场收敛子列，用 $b_R M_R$ 作规范，极限为 $X$。在 $n=\lfloor LR\rfloor$ 先取场极限，锐窗可由光滑包络逼近，边界层的归一方差由行和上界趋零，Wick 上界保证指数矩一致可积。再让 $L\to\infty$，(6) 给
$$
          \lim_R R^3P(tb_R)=\lim_{L\to\infty} L^{-3}\log E e^{tX(\mathbf1_{[0,L)^3})}.
$$
两个极限的存在也由 (6) 和固定 $L$ 收敛的上、下极限夹逼给出。若使用参考窗规范，沿所取子列需同步保留单位换算因子。该等式识别每条切线的真实体压；不同切线所选压力是否相同仍须比较。

[escape]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/pressure-escape.md
[pm]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-spde/work/rotor-three-root-response.md
