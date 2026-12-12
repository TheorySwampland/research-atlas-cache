# 盒边的 Simon–Lieb 比较与热臂的全宽下界

采用[热乘积](../thermal/product.md)、[偶混合与无根双臂](../thermal/even.md)、[小盒命中](../core/hit.md)和[局部 Harnack](../harnack/local.md)。记 $p_s=P(1,s)$，$q_s=G(se_1)$，$g_s=\sqrt{q_s}$。结论是
$$
           \boxed{\quad P(r,R)\gtrsim\frac{\chi_r}{\chi_R}
                     \gtrsim(r/R)^{2-\eta}
                            \qquad(1\le r\le R).\quad}              \tag{1}
$$
末步用[另一端的严格幂](../rigidity/upper.md)。这把[固定起点下盖](energy.md)改为任意起点的比较，不需要先知任何热指数。它没有压过 $3/2$。

## 以盒代替单个边界点

有限零场铁磁图 $H$ 上，记 $m^T_B(x)$ 为自由诱导图 $T$ 中把集合 $B\cap T$ 钉正后的 $x$ 点磁化。取 $S\subset H$，用 $W_j\subset S$ 覆盖 $S$ 的内顶点边界 $I$。若 $x\in S\setminus I$、$z\notin I$，则
$$
  0\le G_H(x,z)-G_S(x,z)
            \le\sum_j m_{W_j}^S(x)\,m_{W_j}^H(z).                  \tag{2}
$$
$x,z$ 互异，$G_S$ 在删处补零。更精确地，第二个因子可换为自由 FK 中 $z$ 簇碰到 $W_j\cap I$ 的概率。

确实，分别给定 $\sigma_z=+$ 和 $-$ 时，$x$ 点磁化半差是 $G_H(x,z)$。用同一自由 FK 图和同一批其他簇符号来耦合两种条件下 $I$ 上的自旋。两种图样只在 $z$ 簇命中的位置不同。对每个给定图样，在 $S$ 内重新求 $x$ 点磁化，若 $z\in S$ 也保留其固定值。先只改变 $z$ 的固定值，半差由 [Ding–Song–Sun 的任意场比较][DSS] 至多为 $G_S(x,z)$。若 $z$ 在外，给定 $I$ 后无此项。再改动边界图样，将所有差异站分配到所碰到的 $W_j$ 中，逐块使用同一比较。每个块的半差至多为 $m_{W_j}^S(x)$，因为去掉其他固定场后，把该块所有改变的站从负翻到正所得半差就是这些站全正的磁化。这里只需给各固定站加外场再送无穷。平均即证。最后把 $W_j$ 接线只会增加 FK 命中率。

## 随机孔必有足够的近边界响应

取四个固定比例分离的磁点 $x,z,b,d$，例如边长 $R$ 的正方形四角。宿主 $H$ 为足够大的自由盒。在两色 $bd,\varnothing$ 的电流中揭完整根 $K$，记 $D=H\setminus K$。换源给
$$
          E[G_H(x,z)-G_D(x,z)]
                    =U_H(x,z,b,d)/G_H(b,d)\ge c q_R ,              \tag{3}
$$
其中 $U_H=-\kappa_{4,H}/2$，下界由[固定四点缺口](../paper/pointwise.tex)及固定 $R$ 的充分大自由耗尽。可以只保留
$$
     \mathcal A=\{K\subset B_{M R}(b),\
              \operatorname{dist}(K,\{x,z\})\ge\delta R\}
$$
且将下界减半。为证，任意零场图 $T$ 和目标 $W$ 上有
$$
 G_T(b,d)\Pr_T^{bd,\varnothing}(K\cap W\ne\varnothing)
                         \le m_W^T(b)m_W^T(d).                      \tag{4}
$$
在 $W$ 上施正场，取两色都施场。$bd$ 根不接鬼的总质量为截断二点，逐根相对原零场带源权的密度是 $\exp(-2[P_T-P_{T-K}])\le1$，$P$ 为归一对数磁压。全钉正极限中遇 $W$ 的根对此项贡献零，故该极限截断二点至多为零场避开 $W$ 的质量。未截断二点则由 GKS 至少为 $G_T(b,d)$，得 (4)。于 $B_{\delta R}(x)$ 和 $B_{\delta R}(z)$ 用[小盒磁化上盖 (3)](../core/hit.md)，概率费用至多 $Cq_R/q_{\delta R}$。于 $\partial B_{MR}(b)$ 用全正臂，费用至多 $C q_{MR}/q_R$。删图损失逐项不超过 $Cq_R$，故先选小 $\delta$ 和大 $M$ 即可。

固定 $L$ 充分大。只看 $1\le r\le c_* R$，$c_*$ 充分小，使 $Lr\ll\delta R$。对每份保留记录令 $S$ 从 $D$ 再删去 $K$ 的 $Lr$ 邻域得到。用以边界站为中心的半径 $r$ 盒 $W_j$ 覆盖 $S$ 的内边界，中心两两相距至少 $r$，例如取极大分离子集。这里的内边界只相对 $H$ 定义，故全都沿孔。$D$ 含每个中心半径 $Lr/2$ 的完整缓冲。由[有缓冲的缩盒证明](../core/hit.md)在 $D$ 中先对 $W_j$ 应用小背景吸收，继而用[内点 Harnack](../harnack/local.md)，
$$
         m_{W_j}^S(x)\le m_{W_j}^D(x)
                   \le \frac{C}{r^3g_r}\sum_{y\in W_j}G_D(x,y).
$$
用全正臂上盖于所有半径，故所需缓冲倍数一致。又 $m_{W_j}^H(z)\le C q_R/g_r$。由 $G_S\le G_D$、(2) 与覆盖的有界重叠，在 (3) 的保留记录上取期望后得到
$$
   \chi_r\le C
   \sum_{\substack{y\in B_{2MR}(b)\\|y-x|_\infty\ge\delta R/2}}
         E\big[G_D(x,y)\mathbf1_{\{K\cap B_{C_*r}(y)\ne\varnothing\}}\big].
                                                                    \tag{5}
$$
这里 $\chi_r\asymp r^3 q_r$，$C_*$ 固定。右边丢掉了 $\mathcal A$。

## 将孔的命中转为相反两域的宏观实臂

记 $B=B_{C_*r}(y)$，$s=\min(|y-b|_\infty,|y-d|_\infty)$。在 (5) 的每个期望中，两枚分开的根分别为 $xy,bd$。改为先揭 $xy,\varnothing$ 完整根 $L'$，余域记为 $T=H\setminus L'$。再用 (4) 得
$$
 \begin{aligned}
  &G_H(b,d) E[G_D(x,y)\mathbf1_{\{K\cap B\ne\varnothing\}}]\\
  &\qquad\le G_H(x,y) E^{xy,\varnothing}_H[m_B^T(b)m_B^T(d)] .
 \end{aligned}                                                       \tag{6}
$$
若 $s\le C' r$，原期望至多 $C q_R$ 即够。以下取 $s>C'r$，可令较近端为 $b$，则 $|y-d|_\infty\gtrsim R$，有 $m_B^T(d)\le C q_R/g_r$。常数 $C'$ 可取充分大以容纳下面所有固定缓冲。

对另一磁化，在 $T$ 中取两份独立自旋的分区和实键，域名为 $\mathsf D,\mathsf E$，与余图 $D$ 区别。对固定大 $C_1$，有
$$
  m_B^T(b)\le C\,\Pr_T
            (b\xleftrightarrow{\mathsf E} B_{C_1 r}(y)).           \tag{7}
$$
若 $b$ 被删或 $B\cap T$ 为空则左边为零。否则先把 $B\cap T$ 接成一个自由站，磁化等于此站与 $b$ 的二点。按双副本分区，后者是两点在 $\mathsf E$ 物理 FK 图中相连的概率的两倍。只保留到 $B_{C_1r}(y)$ 的首次进入，真实路径在到达前不用任何新接线。接线后的两份原自旋律分别等于给定 $B\cap T$ 全同号。这对外部图样密度的影响一致有界，见[任意删图的相对比较 (4)](../fk/mixing.md)，因为把两组接线后的二点用 GKS 增域可上盖到原格。两份自旋再独立加实键，故可撤去这一条件，得 (7)。

将 (7) 连同 $G_H(x,y)$ 和 $L'$ 的平均一起读。先抽 $xy,\varnothing$ 电流，已揭 $L'$ 后在 $T$ 中仍为两份无源电流。各并分量赋公平域标，要求 $L'$ 被赋 $\mathsf D$，再按[补边式 (4)](../thermal/hit.md)补真实键。在 $T$ 上正好得到 (7) 右端的真空分区律；这些实路不受 $L'$ 影响。整图的带源补边给 $\mathsf D$ 中 $x,y$ 的连通。因而
$$
 G_H(x,y) E_H^{xy,\varnothing}m_B^T(b)
   \le C\,\Pr_H\big(x\xleftrightarrow{\mathsf D}y,\
                 b\xleftrightarrow{\mathsf E}B_{C_1r}(y)\big).       \tag{8}
$$
这里两边都只要求存在实路，补边使其他路径增加不会妨碍这个上盖。

对 (8) 右边，先取下列必要条件，所读区域间各留充分大的固定比例缓冲。若 $s$ 是 $R$ 的小固定倍以下，

* $y$ 出一枚半径 $r$ 的 $\mathsf D$ 单臂，费用 $C g_r$。
* 在 $B_{C_2 r}(y)$ 与 $B_{\epsilon s}(y)$ 之间，两域各有实臂，费用 $C P(r,s)$，用[无根双臂比较](../thermal/even.md)。先取大 $C_2$ 及小 $\epsilon$，再选 $C'$ 大。
* $b$ 出一枚小固定倍 $s$ 的 $\mathsf E$ 单臂，费用 $C g_s$。
* 从包住 $y,b$ 的半径 $C_3 s$ 盒到半径 $\epsilon' R$ 的盒有一条 $\mathsf D$ 实臂，费用 $C g_R/g_s$，由[分区小盒上盖](../thermal/separation.md)或将两端接线后用[小盒到外壁](../fk/mixing.md)。
* $x$ 有半径小固定倍 $R$ 的 $\mathsf D$ 单臂，费用 $C g_R$。

这些必要事件可先在固定 $R$ 时留在有限盒，随后令 $H$ 耗尽。由[相对混合](../fk/mixing.md)在两份自旋上逐组乘开，费用至多 $C g_r q_R P(r,s)$。次序可先移去 $y$ 附近的内单臂，再移去双臂环带，接着是 $b$ 的单臂、外圈穿越与 $x$ 的单臂。若 $s\asymp R$ 则不用外圈穿越，另四个区域取与 $\delta,M$ 相容的固定比例即可，仍有相同上盖。

由 (6)–(8)，(5) 中这一枚期望至多 $C q_R P(r,s)$。于是
$$
 \chi_r\lesssim q_R\left[r^3+
             \sum_{\substack{C'r<s\le C R\\s\ \mathrm{dyadic}}}
                                    s^3 P(r,s)\right]
                       \lesssim q_R R^3P(r,R).
$$
最后一步只需[热级数 (2)](thermal-series.md)中的 $d<3$ 与准乘性。若 $r$ 与 $R$ 定倍可比，则 (1) 直接由固定倍径比较。这结束证明。

## 对热 Taylor 估计的影响

证明 (1) 的上游只用热级数稿首节的临界粗下盖，无需该稿的 Taylor 结论或任何近临界控制。现在可在热 mgf 中仅删除一、二阶纯热项，仍保留全部圆盘结论。确实，对 $3\le k\le5$ 用[能量稿 (3)](energy.md)证明中逐层的费用，得到
$$
   |\kappa_k(S)|\le C_k R^3\sum_{s\lesssim R} s^{3(k-1)} p_s^k
       \le C_k' \mathcal T_R^k
          \sum_{\substack{s\lesssim R\\s\ \mathrm{dyadic}}}
                 (s/R)^{3(k-1)-k(2-\eta)}
       \lesssim_k\mathcal T_R^k .
$$
第一项求和仍按二幂。最后指数为 $k-3+k\eta>0$。故在 $|z|\le c/\mathcal T_R$ 内，乘回三至五阶指数的代价为 $\exp(O(c^3))$，适当缩小 $c$ 就保留原界。普适的磁观测温度窗口不变。

[DSS]: https://arxiv.org/abs/2107.09243
