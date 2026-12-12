# 单份整数电流路径与逐对的场单位变化

**范围。** 前三节是有限图恒等式。思路参考 01 端[两份自旋的路径](../../20261211-c4-01-dilation-order/phase/path.md)及[双电流均匀配对](../../20261211-c4-01-dilation-order/phase/pair.md)。这里仅展开一份自旋，沿路的站振幅缩小，条件于振幅后每条边的铁磁性都弱于原图。这给出[场单位变化](../plane/weight.md)在每一对标记上的非负性，并可与[面内伸缩 (3)](../plane/opening.md)并列。没有证明两种逐对权相同。

## 一份表上的积分分部

取无自环有限铁磁 Ising 图，零场、公平先验。写
$$
       Z=2^{-|V|}\sum_\sigma e^{\sum_{ab}J_{ab}\sigma_a\sigma_b},
             \qquad K_{ij}=E[\sigma_i\sigma_j].
$$
每条无向边在指数中只计一次。对一条从 $i$ 到 $j$ 的有向游走 $\gamma=(v_0,\ldots,v_n)$，允许任意重复，令 $m_a=\#\{l:v_l=a\}$，特别 $n=0$ 时原站的 $m_i=1$。对 $-1\le t\le1$ 置
$$
 \lambda_0=\tfrac12(\delta_{-1}+\delta_1),\qquad
 \lambda_m(dt)=\frac{(1-t^2)^{m-1}}{2^{m-1}(m-1)!}\frac{dt}{2}
                           \quad(m\ge1).
$$
定义正测度
$$
 W_{ij}[H]=\frac1Z\sum_{\gamma:i\to j}
  \left(\prod_{l=1}^n J_{v_{l-1}v_l}\right)
       \int H(A)e^{\sum_{ab}J_{ab}A_a A_b}\prod_a\lambda_{m_a}(dA_a).
                                                                    \tag{1}
$$
对闭立方上的 $C^1$ 函数 $H$，有
$$
  \boxed{\quad
       E[\sigma_i H(\sigma)]
             =\sum_j W_{ij}[\partial_j H(A)],\qquad
       W_{ij}[1]=K_{ij},\qquad W_{ij}=W_{ji}.
        \quad}                                                      \tag{2}
$$

在第 $i$ 站，给定其它站的值后，若以前共有 $m$ 次访问，当前一次的活动因子为 $t$。对任意 $C^1$ 函数 $P$ 有
$$
                \int t P(t)\,\lambda_m(dt)
                         =\int P'(t)\,\lambda_{m+1}(dt).
$$
$m=0$ 是 $\tfrac12[P(1)-P(-1)]$ 的基本积分公式。$m=1$ 用 $\tfrac14(1-t^2)\,dt$ 分部才会给出左侧 $\tfrac12 t\,dt$。一般 $m\ge1$ 时对 $(1-t^2)^m$ 求导，补足因子 $2m$。取 $P$ 为带全部原边权的 $H$，导数落在 $H$ 上就终止，落在边权上就取 $J_{ij}A_j$ 中的一项，活动标记走到 $j$。整个过程中所有边仍只出现在同一指数中，回访不删边也不另添边。重复用这一式便得 (1)–(2)。无穷步余项绝对值至多 $C^{n+1}\|H\|_\infty/\lfloor(n-|V|)/|V|\rfloor!$ 对 $n\ge |V|$ 成立，取访问最多的站估计其质量即可。取 $H(\sigma)=\sigma_j$ 给总质量，路径逆转给核对称。

另一核对是将 $\sigma_i H(\sigma)$ 的单项式标签作为外半边，把边权展开为一份整数电流。在每站的所有内外半边上均匀配对，沿起始外半边走到某枚外标。若某站的路径预定 $m$ 对半边，余下 $d$ 枚半边，$d$ 偶，则预定配对发生的概率恰为
$$
            \frac{(d-1)!!}{(d+2m-1)!!}=\int t^d\,\lambda_m(dt).
$$
每边的有序副本选择数抵消该边已用次数对应的阶乘。终点的标签选择数给 $\partial_j H$。这是单份电流的配对，没有双份电流的着色权。

## 逐对的非负泛函

取第二份独立自旋 $\tau$。对实表上的 $C^2$ 函数 $G$，记 $\partial_{ij}$ 为按连续表变量取两次偏导。用[场单位稿](../plane/weight.md)的
$$
 R_o(G)=E[(\sigma_o-\tau_o)G(\sigma-\tau)]
   -E\left[(\sigma_o+\tau_o)
         \sum_i(\sigma_i+\tau_i)(\partial_iG)(\sigma-\tau)\right].
$$
则
$$
 \boxed{\qquad
 R_o(G)=-2\sum_{i,j} W_{ij}\left[
           E_\tau\big[(A_o+\tau_o)\,\partial_{ij}G(A-\tau)\big]
                                    \right] .
 \qquad}                                                           \tag{3}
$$
奇部以外两侧皆为零，以下取 $G$ 奇。第一项在 $\sigma_o$ 上用 (2)，再用两层交换，给 $2\sum_j W_{oj}[E_\tau\partial_j G(A-\tau)]$。第二项先交换两层，合成含 $\sigma_i$ 的两倍，再对 $\sigma_i$ 用 (2)。导数击中 $\sigma_o$ 时给 $2\sum_i W_{io}[E_\tau\partial_i G(A-\tau)]$，因核对称与第一项相消。导数击中 $\partial_iG$ 的部分即为 (3)。

固定每条路径及 $r_a=|A_a|$。在 $A_a=r_a\xi_a$ 中，条件符号图的键为 $J_{ab}r_a r_b$，全在 $[0,J_{ab}]$。若 $r_a=0$ 可以给该站另选公平符号。再给定 $q_a=\xi_a\tau_a$，则 $\tau$ 的键为
$$
                    J_{ab}(1+r_ar_b q_a q_b)\ge0
$$
且没有外场。于是 $A_o+\tau_o=(1+r_o q_o)\tau_o$ 递增，各 $A_a-\tau_a=(r_a q_a-1)\tau_a$ 递减。由条件铁磁 FKG 和翻号，对任一坐标递增函数 $H$ 有
$$
          -E[(A_o+\tau_o)H(A-\tau)\mid \gamma,r,q]\ge0 .          \tag{4}
$$
这是在每条路径、每对端点及每份振幅记录上的符号。故若 $\partial_{iju}G\ge0$，(3) 右侧每一对的贡献都非负。更一般地，若 $|\partial_{iju}G|\le c_{iju}$，用递增的 $\sum_u c_{iju}d_u\pm \partial_{ij}G(d)$ 作 (4) 的 $H$，给
$$
 \begin{aligned}
 |R_o(G)|&\le 2\sum_{i,j,u} c_{iju}
                  \big(K_{ij} K_{ou}-W_{ij}[A_o A_u]\big),\\
             0&\le K_{ij} K_{ou}-W_{ij}[A_o A_u]\le K_{ij} K_{ou}.
 \end{aligned}                                                       \tag{5}
$$
最后一行由 (4) 取 $H(d)=d_u$ 及给定振幅时的铁磁二点非负得到。首行在 $G$ 为非负三次核给出的齐次三次式、$c_{iju}=\partial_{iju}G$ 时取等。

## 四点的对称分配

有精确对称性
$$
               W_{ij}[A_o A_u]=W_{ou}[A_i A_j].                    \tag{6}
$$
按上一节的单电流配对描述，两边都对应四个带编号外标中，$i$ 与 $j$ 匹配且 $o$ 与 $u$ 匹配。即使标记重合，按标签计数也完全相同。另一方面在 (2) 中取三次单项式，得到
$$
    -\kappa_4(\sigma_i,\sigma_j,\sigma_o,\sigma_u)
       =\sum_{(ab\mid cd)}
                    \left(K_{ab}K_{cd}-W_{ab}[A_c A_d]\right),
$$
对三种配对求和。由 (5)–(6)，三项各自非负，且任一项不超过全四点缺口。这个分配来自单电流，只是[双电流分配](../../20261211-c4-01-dilation-order/phase/pair.md)的一种替代。

## 平面极限

对[平面磁荷稿](../plane/charge.md)中的 $R(G)$，原格先取真实平面格胞场，把 $G$ 只作用在面坐标。以正单位和格胞积分将 (3) 两个偏导换回位置窗。根 $o$ 在远窗平均并除去远腿二点。此时乃至一般有限非负线性观测，$\partial_{ij}G$ 作用的平面坐标仍是差表的非负线性组合，不妨按相应链式法则理解。依次取自由耗尽、切线极限、远端极限，左端按该稿 (2) 收敛。右端可以保留为这些有限表的积分极限，不需指定单条连续路径。

于是对 $|\nabla^3_{zwu}G|\le c(z,w,u)$，$c$ 为非负连续紧支上盖，由 (5) 的末个上盖、
[平面迹](../../20261211-tangent-uniqueness/fk/trace.md)与[远端近似 (2)](../plane/charge.md)有
$$
            |R(G)|\le 2\iiint K(z,w)c(z,w,u)\,dz\,dw\,du.           \tag{7}
$$
对角带可先删去再送宽度至零，因 $K(z,w)\le C|z-w|^{-2b}$ 且 $2b<2$。在单项式配对上，(5) 的第一行还能把 $K(z,w)$ 改成相应的四点损失。对照[面内伸缩 (3)–(5)](../plane/opening.md)，$B$ 的两点权是 $-|z-w|K'(|z-w|)$，这里的 $R$ 是 $2K(z,w)$，在两份表达式中，剩余第三腿都由一张弱化图对一张完整图作同型的有序比较。

关键差别是两种弱化图的分布。前者从镜面外的反号根电流删除而来，后者从一份有源电流内的配对路径得到站振幅。现有逐项正性与确定上盖并未证明两个正泛函成比例。

## 有限复算

[有理数脚本](verify.py) 可在本目录以 `uv run --no-project python -B verify.py` 执行。对单站、两站一边、三角形、四边形各取全部起点和总次数至多五的奇单项式。先分别乘回 $Z,Z^2$，对各边变量的 Taylor 系数再乘回阶乘，左侧直接枚举符号或判奇偶，右侧枚举路径和余边，按 $(1-t^2)^{m-1}$ 展开逐项积分。

| 图 | 单边最高次数 | 最高总次数 | (2) 首式 | (3) | 核对称 |
| --- | --- | --- | --- | --- | --- |
| 单站 | 0 | 0 | 3 | 3 | 3 |
| 两站一边 | 8 | 8 | 216 | 216 | 324 |
| 三角形 | 3 | 5 | 4488 | 4488 | 8712 |
| 四边形 | 2 | 4 | 16000 | 16000 | 36800 |

全部通过。其中 (2) 首式和 (3) 的非零项分别有 3353、2531 项。此复算检查了重复标签、回访及零步路径的系数，只在表列范围内有效。
