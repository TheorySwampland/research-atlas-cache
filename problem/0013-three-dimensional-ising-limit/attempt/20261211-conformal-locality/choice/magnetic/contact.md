# 一枚热键识别有序外图的全部内区差异

用[有序图传播](propagate.md)、[整块图样](record.md)和[热秩一](../../../20261211-tangent-uniqueness/thermal/rank.md)及各自输入。取两张有序零场图，均在固定连通开集 $U$ 的紧子集上最终为同一临界原格，尺度为 $R$。允许在外部加任意铁磁键，只要求两图在共同站集上逐键有序，外部没有直接接入所称完整内区的新键。记 $E_\pm$ 表两图各自的期望，$\Delta E=E_+-E_-$，$\Delta G=G^+-G^-$。记 $\varepsilon_x=\sigma_x\sigma_{x+e}$，$e$ 为任一坐标单位向量，$p_s=P(1,s)$ 如[热臂稿](../../../20261211-tangent-uniqueness/thermal/product.md)。

**一键。** 对任一 $x_R/R\to x\in U$，条件

$$
                       \Delta E\,\varepsilon_{x_R}=o(p_R)           \tag{1}
$$

与[整块图样稿 (1)–(2)](record.md)等价。只检验一条原格键，不对任何邻域取平均。

**全部短碰撞。** 对 $z/R$ 在 $U$ 的一个固定紧子集，$r=|y-z|_\infty$，$1\le r\ll R$，一致有

$$
 \boxed{\quad
     \Delta G(z,y)=A(y-z)\,\Delta E\,\varepsilon_z
                   +O\big(q_r P(r,R)(r/R)^\eta\big),
             \quad A(w)=L(\sigma_0\sigma_w)\asymp q_r/p_r .
 \quad}                                                             \tag{2}
$$

其中 $A$ 的比较在 $|w|_\infty=r$ 使用。若在任意一对固定宏观分离点有 $\Delta G\ge c q_R$，则对上述紧集及所有足够近的对，

$$
     \Delta E\,\varepsilon_z\asymp p_R,\qquad
     \Delta G(z,y)\asymp q_r P(r,R),\qquad
     c'(r/R)^{1-\gamma}
        \le \frac{\Delta G(z,y)}{q_R}\le C'(r/R)^\gamma              \tag{3}
$$

其中 $\eta,\gamma>0$。未假设尺度律或已知热指数。各正常数可依赖宏观几何及起始下界。

## 局部展开

在任一固定比例完整小盒的格面上，以全格自由态的真实边际为参考，两图各自的边际密度均有统一上盖。只须在更大的完整缓冲外给定任意自旋，再按各自外部分布平均，由[任意事件相对混合](../../../20261211-tangent-uniqueness/fk/mixing.md)或[实场交叉比 (3)](../../../20261211-tangent-uniqueness/box/posterior.md)即得。这也说明[传播稿](propagate.md)与[整块稿](record.md)在容许强外键时照用，详见[有序接缝](join.md)中的外键说明。

对两图格面密度之差用全格热秩一。密度差均值为零，格面内的条件律相同。可将 $\sigma_z,\sigma_y$ 先各自在半径 $c r$ 的完整小盒内投到盒面，条件均值绝对值至多 $C g_r$，两盒不交，$r$ 有界时直接以单站作代表。因此两者之积有 $Cq_r$ 的一阶范数，保持原热系数及与格面密度差的配对。用该稿 (1) 得到 (2)，$A$ 的两侧界见[两点热系数](../../../20261211-tangent-uniqueness/thermal/charge.md)。同一论证给 $|\Delta E\,\varepsilon_z|\le C p_R$。若已知整块图样之比一致趋一，则两格面密度之差的上确界趋零，故有 (1)。这一步用的是热投影后的上盖，不能仅凭未归一的单键差趋零得出 (1)。

## 外部正消息的热投影不能消失

反设存在一对宏观分离点的二点差沿一列至少为 $c q_R$，而某一选定的内部热键差为 $o(p_R)$。以下沿此列。以该键起点 $z$ 为中心，用[双副本热锥](../../../20261211-tangent-uniqueness/thermal/cone.md)的格面 $\Sigma_i$，半径 $r_i=D^i$，$D$ 充分大固定。选 $r_j$ 在固定比例完整缓冲内，$r_j\asymp R$。以两份独立**全格**为参考，记 $\pi_j$ 为面边际，$\pi_{\pm,j}$ 为一份大图和一份小图的独立样本在该面上的联合边际。令

$$
   b_j=\operatorname{proj}_{\rm oo}
              \left(\frac{d\pi_{\pm,j}}{d\pi_j}\right),\qquad
   \mathcal I F=\frac{F(\sigma)-F(\tau)}{\sqrt2},
$$

其中 $\rm oo$ 表 $S=(\sigma+\tau)/2$、$T=(\sigma-\tau)/2$ 分别翻号时都变号的空间。如[传播稿 (3)–(4)](propagate.md)，外图每条边在两个域内及跨域的耦合分别为 $J^++J^-$ 及 $J^+-J^-$，均非负。故 $b_j$ 是反向锥中上确界有统一上盖的消息。对格面内任一偶读数 $F$ 有

$$
                 E[(\mathcal I F)b_j]=\Delta E\, F/\sqrt2 .         \tag{4}
$$

这里 $E$ 表两份全格乘积。以 $P_{ij}$ 表从内格面到外格面的条件期望。

有 $\|P_{j-1,j}^* b_j\|_2\ge c_1>0$。事实上在第 $j-1$ 面内选两枚相距及离面均可比于 $r_{j-1}$ 的小体窗，取其均匀磁均值之积除以 $q_R$ 作 $F$。由[零值传播](propagate.md)反向使用，窗间每一对的二点差均至少 $c' q_R$，否则可以取坏点收敛子列并传回原先的宏观正差。故 (4) 有严格正下界。$F$ 的全格二范数有界，按第 $j-1$ 面分隔即得。

取内端正向热消息

$$
              a_i=p_{r_i}^{-1} E[\mathcal I\varepsilon_z\mid\Sigma_i].
$$

它的上确界一致有界，且 $\|P_{i,i+1}a_i\|_2\ge c_2>0$。上界由热秩一稿 (2)，下界用第 $i+1$ 面之外一对固定倍径的分离磁窗，按 $q_{r_{i+1}}$ 归一后作 $\mathcal I$。由[双臂分离 (1)](../../../20261211-tangent-uniqueness/thermal/separation.md)与[准乘](../../../20261211-tangent-uniqueness/thermal/product.md)，配对下界为 $c p_{r_{i+1}}/p_{r_i}\ge c_D>0$，测试二范数有界。

此时两端的一步下界及上确界均已固定，方选择[严格热配对 (1)](../../../20261211-tangent-uniqueness/thermal/strict.md)的块长 $m$，置 $i=j-m$。由 (4) 及内外条件独立，

$$
               \Delta E\,\varepsilon_z
                  =\sqrt2\,p_{r_i}\,E[a_i b_j]\ge c_3 p_R ,
$$

与反设矛盾。紧集下界也由相同的取坏点论证。用 (2) 中的正误差幂和 $p_R/p_r\asymp P(r,R)$ 得 (3) 的第二个比较，最后一对界就是[热臂上下幂 (1)](../../../20261211-tangent-uniqueness/thermal/wedge.md)。
