# 同一自由宿主内的体重叠

取自由立方宿主 \(D\)，内置边长 \(w\) 的立方 \(W\)。两份相互独立的临界原自旋分别为 \(\sigma,\sigma'\)，仍写 \(q_x=\sigma_x\sigma'_x\)。令
\[
 Z_D(W)=w^{-3}E\!\left(\sum_{x\in W}q_x\right)^2
       =w^{-3}\sum_{x,y\in W}G_D(x,y)^2.                              \tag{1}
\]
等式只用副本独立性。另给两份自旋各配其原温 Edwards–Sokal 图，得相互独立的两份原 FK 图。若 \(C,C'\) 分别遍历两图的簇，\(m_{CC'}(W)=|W\cap C\cap C'|\)，则 \(Z_D(W)=w^{-3}E\sum_{C,C'}m_{CC'}(W)^2\)。它和[蓝簇之间的键能方差](contact-energy.md)是两个可在同一对原自旋上测量的量。后者使用两类重叠域间的物理边，(1) 使用两份原簇都占到的**体站**。

## 盒内可测的泡图归一化

设所有方差归一磁化场子列都高斯，\(W\) 与 \(D\) 外壁的距离至少为 \(a w\)，\(a>0\) 固定。则对每个这样的盒列，
\[
                            Z_D(W)/B_w\longrightarrow1.               \tag{2}
\]
证明先在无限自由原格中求相同的和。每个位移 \(z\) 的权为 \(\prod_i(1-|z_i|/w)_+\)。它不超过 1，在 \(\|z\|_\infty\le\epsilon w\) 内至少为 \((1-\epsilon)^3\)。全高斯反设使 \(B_{\epsilon w}/B_w\to1\)。先取大 \(w\) 再令 \(\epsilon\downarrow0\)，得到无限体积版本。[原格泡图缓变及磁化四点缺口](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [已有的无限体积重叠场二点极限](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/vacuum-bridge.md)

对有限宿主，Camia–Jiang–Newman 的六面骨架反射比较以六个像点的原二点上盖 \(G_\infty(x-y)-G_D(x,y)\)。该式在加入高维幂律假设之前得到。这里各像点距 \(x\) 至少 \(c_a w\)，故误差均至多 \(6g(\lfloor c_a w\rfloor)\)，其中 \(g(k)=G_\infty(0,ke_1)\)。用 MMS，在 \(\ell^1\) 半径处于 \([c_aw/2,c_aw]\) 的 \(O(w^3)\) 个点上，二点均至少为 \(g(\lfloor c_aw\rfloor)\)（取整可略缩壳）。这批点都在两个固定倍数的立方之间且有 \(\asymp w^3\) 个。因此 \(w^3g(\lfloor c_aw\rfloor)^2=o(B_w)\)。在所有 \(x,y\in W\) 上对核误差取平方和并除以 \(w^3\)，所得至多 \(36 w^3g(\lfloor c_aw\rfloor)^2\)。平方范数的三角不等式即给 (2)。为处理整点面位置，也可先用一个留有 \(c_aw\) 余量的小自由立方从下方夹住原宿主。[原论文式 (58)](https://arxiv.org/html/2011.02814#S3) · [仓内六面比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

特别地，前文的跨孩子**键能**方差密度 \(H_D(W)\) 在全高斯时必须满足 \(H_D(W)/Z_D(W)\to0\)。这一比值的分子分母都由同一盒、同一对原自旋计算。另一方面，在任意自由盒上总有 \(Z_D(W)\le B_w\)，故一列无界尺度上的 \(Z_D(W)\ge c w^\delta\) 本身已经足够。

## 直接数两个独立原簇同时跨过孩子的重量

将 \(W\) 等分成八个孩子 \(W_i\)，\(Q_i=\sum_{x\in W_i}q_x\)。定义
\[
 F_D(W)=1-\frac{\sum_i E Q_i^2}{E(\sum_i Q_i)^2}
       =\frac{E\sum_{C,C'}\sum_{i\ne j}m_{CC'}(W_i)m_{CC'}(W_j)}
              {E\sum_{C,C'}m_{CC'}(W)^2}.                             \tag{3}
\]
每个原簇对占到的体站在孩子内外分别计数。(2) 对各孩子也成立，在这同一宿主内 \(Z_D(W_i)\sim B_{w/2}\sim B_w\)。所以全高斯要求 \(F_D(W)\to0\)。只需证明某固定 \(\epsilon>0\) 在一列无界 \(w\) 上有 \(F_D(W)\ge\epsilon\)，就能推出原磁化场的非高斯子列。分母在两份自旋上是一个平方的期望，等式 (3) 中的比是先分别取均值再相除。

这个检验也定位到可比的真实四点尺度。若 \(\eta\in(0,1)\)，两孩子间距离 \(\le\eta w\) 的位移在方块内最多从 \(Cw^2(\eta w+1)\) 个起点跨界。按每格体积计，这一部分至多 \(C(\eta+w^{-1})B_w\)，远段至多 \(C(B_{Cw}-B_{\lfloor\eta w\rfloor})\)。若从 \(b w\) 到 \(Cw\) 的泡图增量很小，取 \(b>0\) 充分小且固定，前述像点和估计也给 \(Z_D(W)\ge c B_{Cw}\)。这是因为无限方块至少保留 \((1-b)^3 B_{\lfloor b w\rfloor}\)，而有限核的平方误差至多是这段泡图增量的常倍（\(b\) 还须小于像点壳的内半径比例）。因此 \(F_D(W)\ge\epsilon\) 时，取足够小的 \(\eta,b\)，某个与 \(w\) 可比的倍尺壳必须占 \(B_{Cw}\) 的正比例。原反泡图式在该尺度给平滑磁化的正四点缺口。

给 (3) 的分子作下估时，可以只保留各自一部分真实开键，两个副本各有自己的删键方案。任意给定跨孩子站对必须在两副本都连通才计入，删键逐样本只会减少计数。若第一份原图中选出两个已连通的站集 \(A_i,A_j\)，先固定第一份报告，则第二图对它们的精确平均为
\[
 E_2\sum_{C'} |A_i\cap C'|\,|A_j\cap C'|
       =\sum_{x\in A_i,\ y\in A_j}G_D(x,y).
\]
两份原图可真正独立抽取，不涉及把同一宿主的两张叶面拆开再配的条件偏差。这项简化仍需一个新的几何下界。只把宏观站对的第二腿一律按 \(g(cw)\) 计价时，即使计入第一图的全部连通站对，每格总量上界也是 \(g(cw)u_{Cw}=o(B_w)\)（全高斯时 \(w^3g(cw)^2=o(B_w)\)，\(u_{Cw}\le Cw^{3/2}\sqrt{B_{Cw}}\)）。这个保守的替换本身无法关闭反设。

逐层调节还可以只在各自的副本中工作。设两份独立揭边报告中已知分量的有序对为 \(h=(a,b)\)，\(M_i(a,b)\) 数孩子 \(i\) 中同时落入这两个已知分量的站。各副本可用自己的删边图、树或保留束路径给条件接通概率下界 \(K_1(a,a')\)、\(K_2(b,b')\)。两份条件余图在这对报告下独立，因而 (3) 的分子至少为
\[
 E\sum_{i\ne j}\sum_{a,b,a',b'} M_i(a,b)M_j(a',b')K_1(a,a')K_2(b,b').
\]
单个副本内部不同目标的成路可以相关。只用两份报告固定后分别成立的连通下界即可，对一对目标先相乘、再在线性求和中计价。例如在两图都只保留固定的内部子盒时，分子直接取裁小后仍然跨孩子的交集质量乘积，分母用原图。若能证明上式达到所有孩子内部原重量之和的固定比例，(3) 的完整份额便有无界下界。这把已知泡图判据改写成可逐层下估的原格簇量。

若采用通常的临界纯幂作数值参照，\(G(r)\) 的指数为 \(2\Delta_\sigma\)，\(Z\) 的候选幂为 \(3-4\Delta_\sigma\)，而热方差远距部分的候选幂为 \(3-2\Delta_\epsilon\)。共形自举数值分别给约 \(0.9274\) 与 \(0.1747\)。因此热方差与 \(Z\) 的比下行也容许相互作用的标度。两个原 FK 簇的跨孩子体站份额 \(F_D\) 是独立的另一项目标。这些数值参照不进入 (2) 或 (3) 的证明。[自举标度维数](https://arxiv.org/abs/2411.15300) · [同盒测量](../probe/overlap-energy-result.md)
