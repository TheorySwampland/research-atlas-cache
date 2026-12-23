# 第一层交换哪些相互作用

## 块磁化和固定数量的原格点

磁窗 \(M_i\) 是原格上非负、权和为 1 的宽窗，\(V_R\) 为原模型的单窗方差。设 \(\langle M_i M_l\rangle\le A V_R\)，并有 \(\sup_z\langle M_i\sigma_z\rangle\le A V_R\)，包括 \(z\) 落入窗内的情形。这是仓内自由格既有的固定宽窗估计。对一般周期盒使用以下推导时，需带入该盒相应的二点上界。[原格磁腿估计](../../20261205-local-interaction-tuning/signed-bond-response/transfer.md)

零外场最近邻铁磁 Ising 中，若调节只依赖至多 \(k\) 个原格点的自旋，固定 \(k\)，则对 \(2m\) 个窗有
\[
 \left|\left\langle\prod_i M_i\right\rangle_{\rm tuned}
       -\left\langle\prod_i M_i\right\rangle_I\right|
 \le C_{k,m,\beta,A}V_R^{m+1}.
 \tag{1}
\]
这里调节可为这些自旋任意非负的重加权函数，只要求权重总量为正。它甚至可以固定某几枚自旋。

证明从原铁磁模型开始。对两组带标记的偶数个站 \(D,E\)，随机电流换源给
\[
 0\le\operatorname{Cov}(\sigma_D,\sigma_E)
 \le\sum_{x\in D,\ z\in E}
    \langle\sigma_x\sigma_z\rangle
    \langle\sigma_{D\setminus x}\sigma_{E\setminus z}\rangle .
\]
在源为 \(D\mathbin{\triangle}E\) 加一份无源的双电流中，协方差只计有分量含奇数个 \(E\) 标记的情形。该分量也含奇数个 \(D\) 标记。对其中任选一个跨组标记对的连通事件作并集上界，再把这两个源换到无源电流中，即得右侧。重合的标记保留重数。同一换源对一份偶源矩按第一个标记所接的其它标记作并集上界，递推得 Wick 配对上界。用它展开上式右边剩余的矩，两组各剩奇数个标记，因此还有一对跨组配对。把 \(D\) 的标记逐一按磁窗求和，\(E\) 是调节用的有限点。若共有 \(2l\ge2\) 对跨组配对，贡献至多为常数乘 \(V_R^{2l}V_R^{m-l}\)，故原协方差为 \(O(V_R^{m+1})\)。[随机电流换源原理](https://annals.math.princeton.edu/2021/194-1/p03)

将指定点自旋取值的指标函数写成 \(2^{-k}\prod_{j=1}^k(1+\eta_j\sigma_{x_j})\)。奇数单项式在原零场偶磁矩的协方差中为零，常数项也消掉。任意指定的 \(k\) 个号在原律下的概率至少为 \((1+e^{12\beta})^{-k}\)，来自每一站的有限能。因此分别条件化的矩偏差有 (1) 的上界。任意重加权只是这些条件律的混合。对保持变号对称的权重，二点偏差为 \(O(V_R^2)\)，普通四点偏差为 \(O(V_R^3)\)，因而以 \(V_R^2\) 归一的四点信号至多改变 \(O(V_R)\)。这个结论适用于从原测度只动有限个末端原格点，并未限制前面各层遍及全格的改动。

还可从条件均值看同一问题。FKG 和变号对称把任意 \(k\) 个点给定后的 \(|\mathbb E(M\mid\eta)|\) 上盖为全正钉扎的均值。GHS 对非负场给磁化的次可加性，将 \(k\) 个正场依次加上再送到无穷，得该均值至多 \(\sum_j\langle M\sigma_{x_j}\rangle\)。故有限点对磁窗方差的可解释比例至多 \(k^2 A^2 V_R\)。保留所有磁窗标记能另外携带被积掉的波动。[GHS 不等式](https://doi.org/10.1063/1.1665211) · [周期格上的直接对照](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/native-carrier.json)

## 一个立方块的精确消元

取第一层一个 \(2^3\) 块，\(s=\sum_{x\in B}\sigma_x\)，\(E_B\) 是块内 12 条不同最近邻键的自旋乘积和。块外给八个角点产生边界场 \(h_x\)。记
\[
 Z_s^\beta(h)=\sum_{\sigma:S_B=s}\exp(\beta E_B+h\cdot\sigma),\qquad
 v(s)=\log\frac{Z_s^\beta(0)}{Z_s^0(0)} .
\]
用 \(v(s)\) 替换内部键，对每个均匀场 \(h_x=h_0\) 都精确保住各 \(s\) 的权重。写 \(d_x=h_x-\bar h\)。在任意固定 \(s\) 下，立方对称使替换前后每个自旋的均值都是 \(s/8\)。误差只剩两份条件律下 \(\log\mathbb E e^{d\cdot\sigma}\) 的差。各自位于 \([0,\|d\|_1^2/2]\)，下界来自 Jensen，上界来自有界中心变量的 Hoeffding 引理。因此单块对数误差至多 \(\|d\|_1^2/2\)。

进一步令 \(D_i=8^{-1/2}\sum_{x\in B}(-1)^{x_i}\sigma_x\)，\(D=\sum_{i=1}^3 D_i^2\)。\(D_i\) 读出块在第 \(i\) 个方向两半的磁化差。给每个允许的 \(s\) 选 \(\gamma_s\)，使均匀条件律乘 \(e^{\gamma_s D}\) 后的 \(\langle D\rangle\) 等于带 12 条原键的条件值，再选 \(v_1(s)\) 保住该 \(s\) 的零外场权重。当 \(D\) 有涨落时，\(\partial_\gamma\langle D\rangle=\operatorname{Var}D>0\)，两份条件律满支撑使目标位于可达范围内。若 \(D\) 是常数可取 \(\gamma_s=0\)。

对任意纯方向场 \(d_x=\sum_i b_i(-1)^{x_i}\)，这一步给出严格估计
\[
 \left|\log Z_s^\beta(h)-
 \log\sum_{\sigma:S=s}\exp[v_1(s)+\gamma_s D+h\cdot\sigma]\right|
 \le \frac{\|d\|_1^4\cosh\|d\|_1}{24}.                               \tag{2}
\]
事实上，反射单一坐标使 \(D_iD_l\) 的非对角均值为零，坐标置换使对角三项相等，匹配 \(D\) 即匹配 \(d\cdot\sigma\) 的二阶矩。翻转三个空间坐标使 \(d\cdot\sigma\) 的条件分布对称，即使固定的 \(s\ne0\) 也成立。两份指数矩都等于 \(\mathbb E\cosh(d\cdot\sigma)\)。扣掉相同的零次和二次项，每份余项均在 \([0,\|d\|_1^4\cosh\|d\|_1/24]\)。指数矩至少为 1，取对数保持这一差界。

实际格点外部自旋会同时激发其它方向。对全部 \(4^8\) 种可能的 \(h_x/\beta\in\{-3,-1,1,3\}\)，在 \(\beta=0.221654626\) 可直接枚举 256 种块内状态。只留块和时，各 \(h,s\) 对数误差绝对值的最大值为 \(0.76927\)，保留三个方向的平方和后降至 \(0.35202\)。例如取 \(b=(t,t/2,-t/4)\)，在 \(t=0.1\) 时相应最大误差从 \(0.02248\) 降到 \(0.00002062\)。这些是有限和的浮点读数，(2) 对任意 \(\beta\) 给出解析阶数。[表格与全边界枚举](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/local-replacement.json)

## 逐层校准磁化涨落

若可算终点和原模型对全格总磁化 \(Y=\sum_x\sigma_x\) 有相同的二阶矩 \(v\)，取 \(T=Y^2/v\)。在一段交换 \(A+tO\) 的每一处，根据当前模型调一个真实二体作用 \(b(t)T\)，使 \(\mathbb E_t T=1\)。任意有限正权图上 \(0=\min T<1<\max T\)，故该参数存在且唯一，并沿段光滑。它在相邻段端点取相同值。按精确原二阶矩校准时，原模型和已配准的终点均无须额外加项。块磁化相加就得到 \(Y\)，所以该调节在每一层可读。

给约束求导后，当层的实际响应方向为
\[
 O_\perp=O-\frac{\operatorname{Cov}_t(O,T)}{\operatorname{Var}_t T}\,T,\qquad
 K'(t)=\operatorname{Cov}_t(6C P_2-P_4,O_\perp).
\]
这是消去均匀磁化涨落的一个具体办法，降低该方向的方差。它在有限 torus 上会加入作用于全盒的长程项。原无限格的结论还需要控制磁窗与盒长之比以及这些调节的四点返回费用。小块的方向估计 (2) 也要在真实的多尺度边界分布下配上四个原磁窗，才能用到全程的费用中。
