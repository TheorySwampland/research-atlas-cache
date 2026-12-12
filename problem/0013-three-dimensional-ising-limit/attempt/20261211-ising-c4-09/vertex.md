# 正场远端响应的极大值只能在顶点取到

本端 ising-c4-09。采用[三阶斜率](slope.md)、[环带磁化](annulus.md)、t13v [逐站膨胀 (4)](../20261211-ising-kac-fold/packing.md)和 t13s [磁荷 (2)–(5)](../20261211-tangent-uniqueness/transport/charge.md)的候选输入。给[硬钉序](polar/order.md)的一个变分归约。这里的单向比较还缺硬端。标题中的顶点结论允许把对读数没有任何影响的坐标置零。

## 原格

固定 $k\ge1$ 为整数，在题定无限自由态上选两张站表 $i\mapsto i,\ i\mapsto ki$，分别记作 $X,Y$。取 $u=1/\sqrt{G(0,R e_1)}$，**两边同取**，$R\ge1$ 为整数。场支撑表 $D$ 在半径 $C_0R$ 内，非负探测权 $f$ 质量为一，离 $D$ 至少 $c_0R$，也在此大盒内。源的参数 $h_i$ 使原格站剂量为 $u h_i$。对任一表 $Z$，在参数 $h$ 下记
$$
 \begin{aligned}
    Q^Z&=Q_{\rm lat}/u,& m_i^Z&=u E_h\sigma_{Z(i)},&
    m_f^Z&=\sum_j f_j m_j^Z,\\
    b_i^Z&=\partial_i Q^Z,& c_i^Z&=\partial_i m_f^Z,&
    b_f^Z&=\sum_j f_j b_j^Z,\qquad \ell_i^Z=-\partial_i b_f^Z .
 \end{aligned}
$$
记号 $Z(i)$ 指该表的站，$\partial_i$ 指对本表的参数求导，允许在 $D$ 外作测试。$Q_{\rm lat}$ 是[斜率稿](slope.md)的原格磁荷。有限剂量下各 $\ell,c,b$ 非负。以下容许任意多站强制钉正，未钉处照样求导。导数和单站分式都可先对固定有限表的自旋图样写出，再用正号硬钉事件的严格正概率取极限。

允许在两表另取 $U_Z(h)\ge0$，在每个坐标单调非减且在所用闭盒上连续。在有限坐标的内点需有
$$
         \partial_{ii} U_Z=-2m_i^Z\partial_i U_Z .                 \tag{1}
$$
例如 $U_Z$ 可为任意固定递增局部读数的带场均值减去零场均值。特别是可以在 $D$ 上另置任意非负权的磁化代价。取 $\delta,\epsilon>0$，置
$$
   J(h)= b_f^X(h)-b_f^Y(t h)-\epsilon(Q^X(h)+m_f^X(h))
                    -U_X(h)-U_Y(t h).
$$
有 $t_0=t_0(k,c_0,C_0,\epsilon,\delta)>0$，对 $0<t<t_0$ 和任意 $0\le L_i\le\infty$，若 $J$ 在 $\prod_{i\in D}[0,L_i]$ 的最大值不小于 $\delta$，则
$$
       \boxed{\quad \max_{0\le h\le L} J(h)
                      =\max_{h_i\in\{0,L_i\}} J(h) .\quad}          \tag{2}
$$
更强地，任一这样的极大点上，所有内点坐标都可逐个置零而不改变最大值。结论一致于场的强度、多寡、表中各站的间隔和 $U_Z$。若 $L_i<\infty$ 且全表无硬钉，极大点本身就是顶点。

## 证明

此处所有 $X$ 量取于 $h$，所有 $Y$ 量取于 $t h$。先证对 $J(h)\ge\delta$ 和 $i\in D$，
$$
       m_i^X\ge a\delta,\qquad m_i^Y\le A m_i^X,\qquad
                                      \ell_i^Y\le A .             \tag{3}
$$
常数只依几何和 $k$，以 $t\le1$ 为限。因 $1-b_f^Y\ge\delta$，由 GKS 或[斜率稿 (3)](slope.md) 得 $\delta\le Q^Y m_f^Y$。探测端有空盒，故由接线臂上盖 $m_f^Y\le C$。按[逐站膨胀](../20261211-ising-kac-fold/packing.md)和正场单调，$Q^X\ge c Q^Y$。再对 $i$ 用[环带式 (1)](annulus.md)，每层的原格 $q$ 至少为 $c/u^2$，各层磁荷之和至少为总磁荷，得第一式。用同一环带式，两表的定倍对应层可用常数个相邻层覆盖，逐层使用膨胀磁荷比较、$q$ 的倍增和 $t\le1$，即得第二式。最后用[斜率 (2)](slope.md)，$i$ 与探测站之间的 $u^2 G$ 有统一上界。

对内点坐标，原格自旋平方为一，故
$$
   \partial_{ii} Q^Z=-2m_i^Z b_i^Z,\qquad
   \partial_{ii}m_f^Z=-2m_i^Z c_i^Z,\qquad
   \partial_{ii} b_f^Z=2m_i^Z\ell_i^Z-2 b_i^Z c_i^Z .               \tag{4}
$$
末式为首式沿 $f$ 求导。一阶静止条件为
$$
   H_i:=\ell_i^X+\epsilon(b_i^X+c_i^X)+\partial_i U_X
                 =t(\ell_i^Y-\partial_i U_Y)\le At.
$$
因此由 (1) 和 (4)，
$$
 \begin{aligned}
 \tfrac12\partial_{ii} J
   &=(m_i^X-t m_i^Y)H_i-b_i^X c_i^X+t^2 b_i^Y c_i^Y\\
   &\ge \left[(1-At)a\delta-\frac{At}{4\epsilon^2}\right] H_i
                                           +t^2 b_i^Y c_i^Y .       \tag{5}
 \end{aligned}
$$
这里 $4\epsilon^2 b_i^X c_i^X\le H_i^2$。取 $t$ 使方括号严格为正，极大点上必有 $H_i=b_i^Y c_i^Y=0$。无硬钉时 $b_i^X>0$，可用 t13v [实场下盖 (2)](../20261211-ising-kac-fold/weak.md)。否则还须说明坐标可删。

对任一表，一次读数的导数由 (1) 型方程传播。$b_i^X,c_i^X,\partial_iU_X$ 在该点为零，故沿这一个坐标始终为零。由 (4) 同理 $b_f^X$ 不变。在 $Y$ 表，$b_i^Y,c_i^Y$ 至少一项在整个坐标上为零，故 $b_f^Y+U_Y$ 满足同样的一次读数方程，此点导数为零，沿坐标不变。把坐标置零仍取极大，余下内点重复处理，得 (2)。

## 实际切线的内点版本

在单位任选的同一实际切线 $X$ 和 $Y=X(k\,\cdot)$ 上取相同的 $J$，$Q,m,b$ 取连续定义，$U$ 取非负光滑权磁化的非负组合。取有界盒内正距的非负光滑源和概率探针。对固定 $\epsilon,\delta>0$ 及充分小的 $t>0$，没有 $J\ge\delta$ 的非零光滑源能对 $\{h>0\}$ 中全部双向实光滑扰动取局部极大。允许每条扰动有自己的参数邻域。

证明沿用 (3) 和 (5) 的密度版本。对格近似，探针与源隔开使各 $\ell_i$ 一致有界，可由远端泛函作用于指数和磁窗乘积传导数。两表同取实现 $X$ 的格胞单位，膨胀表可先在每个 $k$ 格胞中集中到一站，分离核收敛与近对角可积使该替换的均方代价趋零，参见[单组传递 (3)](polar/comparison.md)。$\delta$ 可先改成 $\delta/2$，单位固定倍数计入常数。故 (3) 传至几乎处处。另由[实场下盖 (2)](../20261211-ising-kac-fold/weak.md)，任意固定光滑源的两个端点平方势有一致上界，因每层的正场质量至多为 $C_h u (r/R)^3$ 当 $1\le r\le R$，更大层用 $C_h u$。于是 $b_i^X$ 的连续极限密度有严格正下盖，可依赖 $h$。

对任一非零非负光滑 $\psi$ 紧支于 $\{h>0\}$，把 (4) 的两个同点槽换成同一枚以 $x$ 为中心、宽 $\eta$ 的光滑单位磨光窗，对 $\psi(x)\,dx$ 积分并取 $\eta\downarrow0$。这是 [t13s 磁荷 (5)](../20261211-tangent-uniqueness/transport/charge.md) 的取迹法。对末式可直接在分子分母恒等式中另沿 $f$ 求导，中心化平方项即使多乘一次固定 $X(f)$ 也由指数矩、[中心化平方](../20261211-tangent-uniqueness/rigidity/square.md)、[短点对自平均](../20261211-tangent-uniqueness/entropy/recovery.md)和磁泛函一次界消失。其余项是有界一阶密度的磨光乘积，按逼近恒等收敛。磁化代价只需在普通倾斜均值上同做。内点极大的一阶条件给密度恒等式，二阶型在每枚磨光窗上非正。可 (5) 的积分严格为正，因为 $H_i\ge\epsilon b_i^X$，矛盾。

## 剩余问题

[硬钉梯度序](polar/order.md)若违反，则可先使 $\epsilon$ 小，再令 $t>0$ 充分小，最后取支持于该图样的大强度，得到 $U=0$ 时的严格正例。顶点化仍允许全部非零坐标都饱和。正体积硬区可由加入 $Y$ 表磁化罚项限制，但零体积点表未必受同一项控制。本页没有声称该极值必在有限非零剂量取到。
