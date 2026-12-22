# 平膜两种固定边界的自由能差与原格非高斯性

模型是三维单位最近邻 Ising，耦合精确取 \(\beta_c\)。在 \([1,W]^2\times\{0,\ldots,n\}\) 上保持侧边自由，底、顶两层分别取指定符号。配分函数记为 \(Z^{++}_{W,n},Z^{-+}_{W,n}\)。取无量纲自由能，定义
\[
 I(W,n)=\log\frac{Z^{++}_{W,n}}{Z^{-+}_{W,n}},\qquad
 i(n)=\lim_{W\to\infty}\frac{I(W,n)}{W^2}.
\]
\(i(n)\) 是两种固定边界的残余自由能密度之差。先在固定厚度取横向热力学极限。本文把这个平膜量与**零场、无限体积自由态的固定光滑体磁窗**联系起来。

## 直接判据

若
\[
 \liminf_{N\to\infty}\frac1N\sum_{j=1}^N 2^{2j}i(2^j)<\infty,                \tag{1}
\]
则有一个固定非负光滑体窗，在一列无界尺度上满足 \(d=-\kappa_4/\operatorname{Var}^2\ge c>0\)。按参考宽窗方差归一的标度磁场因此有非高斯子列。特别，\(i(n)\le K/n^2\) 于全部充分大厚度就足够，\(K\) 可以是任意有限常数。

存在逐尺度版本。写 \(\chi_n=\sum_{Q_n}G(0,x)\)、\(h_n=\chi_n/n^3\)。预先固定 \(b>1,\eta>0\)。当 \(\chi_{\lfloor bn\rfloor}/\chi_n\ge1+\eta\)，可以用同一个体窗 \(F\) 得到
\[
 d_n(F)\ \ge\ \frac{c_{b,\eta}}{1+n^2 i(n)}.                              \tag{2}
\]
故在任意 \(n_k^2i(n_k)\) 有界的子列，只要某个固定倍径仍有正比例磁化率增长，就有原格非高斯子列。如果所有原场聚点均高斯，则在每条这样的廉价厚度子列上，对每个固定 \(b>1\) 必有 \(\chi_{\lfloor bn_k\rfloor}/\chi_{n_k}\to1\)。

### 从无限平膜传到一枚实际自由柱

固定 \(n\) 时，两种边界的横向压强极限分别存在。拼接或切开横向方块产生的配分函数对数误差至多为交界物理键数乘 \(\beta_c\)，除以总面积后给标准固定高度热力学极限。同理可用横向周期边界计算相同的 \(i(n)\)。

在横截面边长 \(mW\) 的膜内切成 \(m^2\) 枚宽 \(W\) 的小柱。暂时释放两端共同符号，把底层全部认同为一个自旋、顶层全部认同为另一个。若两自旋的相关为 \(r\)，则 \(I=2\operatorname{artanh}r\)。切开侧缝后，给定两端符号，各柱独立，故总费用恰为 \(m^2 I(W,n)\)。用 GKS 补回原横键，\(r\) 单调增大，端层内的键仅贡献共同常数。因此
\[
                         I(W,n)\le W^2 i(n).                               \tag{3}
\]
(3) 给有限柱的是上界，侧面必须保持自由。

### 在同一厚度保住原磁通量

在 \(Q_{\lfloor bn\rfloor}\setminus Q_n\) 中有至少 \(\eta\chi_n\) 的磁质量。由 MMS，半径 \(n\) 以外每站的磁腿不超过 \(q(n)=G(0,ne_1)\le C h_n\)。取足够小的固定 \(\epsilon=\epsilon_{b,\eta}>0\)，第一层厚 \(\epsilon n\) 的壳至多占其中一半。对余壳用相同的轴向上界与体积上界，得 \(q(\lfloor(1+\epsilon)n\rfloor)\ge c_{b,\eta}h_n\)。在高度 0 的下方和高度 \(n\) 的上方各取一枚总磁权为一的光滑正窗 \(A,B\)，使所有跨窗点对的 \(\ell^1\) 距离小于 \((1+\epsilon)n-O(1)\)。两窗的深度和直径始终为 \(n\) 的固定正比例。全格的跨窗协方差因而至少为 \(c_{b,\eta}h_n\)。

把两窗放入自由正方柱宿主 \(H\)，底面边长 \(W=\lceil Mn\rceil\)，两窗分别到所有外壁都留出 \(\asymp Mn\) 的余量。六面自由盒比较给，剪去宿主外部的跨窗协方差损失至多为 \(6q(\lfloor cMn\rfloor)\)。滑动红外界 \(\chi_t/\chi_n\le C(t/n)^2\) 与 MMS 给 \(q(\lfloor cMn\rfloor)\le C h_n/M\)。固定足够大的 \(M=M_{b,\eta}\)。于是 \(C_H=G_H(A,B)\ge c'_{b,\eta}h_n\)，且 \(V_\infty=\operatorname{Var}_\infty(A+B)\le C_{b,\eta}h_n\)；后式用窗的逐点权 \(O_{b,\eta}(n^{-3})\) 和固定倍径行和即可。令 \(F=A+B\)，在大尺度只作空间缩放及共同归一。此步具体补足了原硬壁热积分中从闭环带换到平柱时留下的两窗问题。[内区六面比较和滑动红外](../../20261205-scale-polyline/work/interior-transfer.md) · [原硬壁热积分 (3)、(5)、(7)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/hard-face-pressure.md)

在 \(H\) 的中间整段 \([1,W]^2\times[0,n]\) 没有磁源，任意 \(A\) 到 \(B\) 的格路都必须在其中从一端面走到另一端面。用仓内多源电流估计，在该段的两端同钉正号所得的 FK 图中，无实开穿越的概率 \(p_0\) 满足
\[
       C_H^2 \le C\,[-\kappa_{4,H}(F)]\,(1+\log(2/p_0)).
\]
该输入先在同一份 \(2m\) 源加真空电流上取得 \(m\) 量级的不交路径，再以端面接线的普通 FK 律支配无源段中的穿越。因原宿主的侧面已截断，横向没有任何人工接线。固定相反端面只保留同号图中没有真实穿越的配置，所以 \(p_0=\exp[-I(W,n)]\)。由负四阶的铁磁增键单调，\( -\kappa_{4,\infty}(F)\ge-\kappa_{4,H}(F)\)。除以 \(V_\infty^2\)，代入 (3) 和 \(W\asymp_{b,\eta} n\) 即得 (2)。[多源估计、原 FK 权和无路配分比 (1)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/wired-crossing-mass.md) · [Ursell 单调性的勘误证明](https://arxiv.org/abs/2611.09151)

取 \(b=2\)。临界有限集判据给 \(\chi_n\ge cn\)，固定倍径比又一致有上界。将 \(\log(\chi_{2^{j+1}}/\chi_{2^j})\) 相加，知对某个固定 \(\eta>0\)，满足 (2) 增长条件的指标有正下密度。若 (1) 沿一列截止由 \(K\) 上盖，取足够大的固定常数 \(M_1\)，这些截止以前 \(2^{2j}i(2^j)>M_1\) 的占比至多为 \(K/M_1\)。故无界多个指标同时满足两个条件。原场的紧性和矩传递遂给所述结论。该论证不需要为体二点假设渐近指数。[原临界壳质量与有限集判据](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/wired-crossing-mass.md)

## 普通平膜的一站磁化差

在厚 \(n+1\) 的平膜，顶面 \(z=n+1\) 总是全正，底面 \(z=0\) 取全正或全负；活动层没有外场。读紧邻顶面的第一层 \(z=n\) 上一枚自旋 \(x\)，记
\[
 \delta_n=\langle\sigma_x\rangle_{++}-\langle\sigma_x\rangle_{-+},
 \qquad p(n)=i(n)-i(n+1).
\]
存在仅依 \(\beta_c\) 的常数，使所有 \(n\ge2\) 均有
\[
                     c\delta_n\le p(n)\le C\delta_n .                      \tag{4}
\]
这是对平膜真实一站的双边比较。推导时加入的辅助场在 \(\delta_n\) 的定义中为零。

**加一层的精确费用。** 先取有限横向周期截面，边长至少三，面积记为 \(a\)。在 \(z=n\) 的每站同时加无量纲正场 \(s\)。令 \(\delta_{n,a}(s)\) 为此时两种底壁给该层一站磁化的差。沿 \(s\) 对两配分函数的对数比微分，从零积分到无穷，活动层变为新的正钉层，多出的常数在两种底号间相消。因此
\[
       \frac{I_{\rm per}(a,n)-I_{\rm per}(a,n+1)}a
                   =\int_0^\infty \delta_{n,a}(s)\,ds .                   \tag{5}
\]
每个被积量由 FKG 非负。以下常数与横面积无关，写 \(\delta_{n,a}=\delta_{n,a}(0)\)。

**共同的正场压低底壁影响。** 把顶、底固定层删掉而记为场。在两个独立的副本 \(\sigma,\tau\) 中，公共非负场记为 \(h\)，底壁产生的非负场记为 \(b\)，总场分别为 \(h+b,h-b\)。令 \(E=\{z:\sigma_z=\tau_z\}\)。在 \(E,E^c\) 的边界上，两份物理作用的跨边逐条抵消。给定 \(E\)，两边成为独立模型。于是
\[
 \Pr(E)\ \propto\ Z_E(2J,2h)\, Z_{E^c}(2J,2b),\qquad
 \langle\sigma_x\rangle_{h+b}-\langle\sigma_x\rangle_{h-b}
      =2\,\mathbb E\left[{\bf1}_{x\notin E}\langle\sigma_x\rangle_{E^c,2b}\right].       \tag{6}
\]
这里子图只取内部原键。对于非负场，\(\log Z_D\) 是顶点集 \(D\) 上的超模函数：在固定大图以独立自旋为基准，激活 \(D\) 内的场及两端均在 \(D\) 的键。增加一个站时，原有相互作用使每笔增量变大（GKS 二），新邻站还可能开启额外非负键（GKS 一）。自旋数的常数项是模函数。故 (6) 的集合律满足 FKG 格条件。把 \(h\) 换成 \(h'\ge h\) 时，似然比 \(Z_E(2J,2h')/Z_E(2J,2h)\) 随 \(E\) 增大而增大，这由对正场插值及磁化的增域单调性给出。(6) 中的被积函数则随 \(E\) 增大而减小。因此底壁影响随任何共同正场的加强而减小。允许让一部分站的场趋于无穷。这里底壁相反的那张图可以具有混合符号的总场，两次 GKS 用在分解后的非负场图上。

**上盖。** 仅改变站 \(x\) 上附加的场 \(s\)，固定其它各站的场。两种磁化分别形如 \(\tanh(s+t_\pm)\)，其中 \(|t_\pm|\le6\beta_c\)，\(t_+\ge t_-\)。这是对其它自旋求和后的单站有效场，估界只用六邻的有限能量；固定顶层的贡献计入六邻。沿有效场积分 \(\operatorname{sech}^2\) 给
\[
 \tanh(s+t_+)-\tanh(s+t_-)
 \le C_{\beta_c}e^{-2s}[\tanh(t_+)-\tanh(t_-)]\quad(s\ge0).
\]
对右端用 (6) 撤去同层其余各站的新增正场，故 \(\delta_{n,a}(s)\le C_{\beta_c}e^{-2s}\delta_{n,a}\)。

**下盖。** 只取 \(0\le s\le1\)，把同层除 \(x\) 以外的站全部进一步钉正。(6) 使这样得到的两态差成为下界。现在 \(x\) 有五个固定正邻，唯一活动邻点 \(y\) 在下一层。给定 \(y\) 后，\(x\) 的条件磁化差对 \(y\) 磁化差的乘数恰为
\[
 c_\beta(s)=\tfrac12[\tanh(s+6\beta_c)-\tanh(s+4\beta_c)]>0 .
\]
其在 \([0,1]\) 上有正下界。积去 \(x\) 后，较薄膜中只有 \(y\) 的顶壁场由 \(\beta_c\) 降为 \(\operatorname{artanh}[\tanh(\beta_c)\tanh(s+5\beta_c)]\)。底壁影响因此至少为标准较薄膜的 \(\delta_{n-1,a}\)。把顶壁固定在同一位置，底壁退远一层并在旧底壁位置条件化，由 FKG 可知 \(\delta_{n-1,a}\ge\delta_{n,a}\)。代回 (5) 即得有限截面的双边不等式。单站软化与真实壁位移的相关计算见[半空间的一站条件磁化](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/positive-wall-displacement.md)；此处从两个相反底号取差，比较的是普通平膜的 Casimir 费用。

在每个固定厚度送横截面到无穷，周期及自由侧边有相同压强极限。局部自旋均值也有唯一极限：距侧边 \(k\) 的一个站，在任意共同钉扎产生的背景场下，其对不同侧边条件的敏感度至多为零场的侧边影响，继而由以该站为中心、半宽 \(\lfloor k/2\rfloor\) 的全正立方中心磁化的两倍上盖。临界自发磁化连续性使该上盖趋零。可先在任一局部盒内条件化再比较。这样 (5) 和双边估计均过到平膜，给出 (4)。[任意外场的边界影响比较](https://arxiv.org/abs/2107.09243) · [三维临界自发磁化连续性](https://arxiv.org/abs/1311.1937)

(6) 也给一项不含有号抵消的原概率。两副本不加辅助场，在分歧站内只给两份自旋各自同号的物理键，以 \(1-e^{-4\beta_c}\) 独立开边，保留与固定底层的相应键。则 \(\delta_{n,a}/2\) 恰是 \(x\) 经分歧域实边到达底壁的概率。给定分歧域，其中耦合为 \(2\beta_c\)，底壁是唯一固定方向，未触底的簇仍有公平符号，故等式由 Edwards–Sokal 着色直接得到。横向无限时可以取这些有限截面概率的极限。

## 尚待证明的上界

只要 \(\delta_n\le K n^{-3}\) 对全部充分大 \(n\) 成立，便可推出原格非高斯子列。更弱的条件也足够，
\[
              \liminf_{X\to\infty}
              \frac{\sum_{n\le X} n^2 \delta_n}{\log X}<\infty .            \tag{7}
\]
反设所有原场标度子列均高斯。原库四源结果迫使 \(q(r)=r^{-3/2+o(1)}\)。原硬壁热积分在该分支给 \(i(n)\le n^{-2+o(1)}\)，对横面积一致，因而 \(i(n)=\sum_{k\ge n}p(k)\)。由 (4) 和 \(\delta_n\) 的单调性，也有 \(\delta_n\le C i(\lfloor n/2\rfloor)/n\le n^{-3+o(1)}\)。[原四源幂分支](../../20261205-four-source-bubble/four-point.md) · [硬壁热积分 (3)–(5)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/hard-face-pressure.md)

在 (7) 的良好截止取 \(N=\lfloor\log_2 X\rfloor\)。用 (4) 对正项交换求和，
\[
 \sum_{1\le j\le N/2}4^j i(2^j)
 \le C\sum_{k\le2^N}k^2\delta_k+C\,4^{\lfloor N/2\rfloor}i(2^N)
 \le C' N+o(1).
\]
末项用上述原格上盖。于是 (1) 成立，与全高斯矛盾。现有估计仍允许 \(\delta_n\) 按 \((\log n)/n^3\) 衰减，这时 (7) 发散。下一步所需的独立三维几何输入，就是控制 (6) 中一枚顶下站连到相反底壁的分歧概率的对数平均。

对于相同的三维简单立方最近邻 Ising，Hasenbusch 对临界自由能振幅差的拟合为 \(\Delta_{+-}-\Delta_{++}=3.200(5)\)，对应 \(i(n)\sim 3.200/n^2\) 的物理预期。文献式 (33) 定义自由能差，式 (37) 给数值；其厚度差的主项多一个因子二。横向周期与自由在固定厚度的单位面积热力学极限相同。这个数值支持 (1) 应当成立，所需的严格上盖仍开放。普通自由面的数值磁指数则预示面内二点可求和，上轮的大自由面振幅条件缺乏同样的物理依据。[原模型薄膜模拟](https://arxiv.org/pdf/1202.6206) · [普通自由面的数值指数](https://digitalcommons.uri.edu/phys_facpubs/261/)
