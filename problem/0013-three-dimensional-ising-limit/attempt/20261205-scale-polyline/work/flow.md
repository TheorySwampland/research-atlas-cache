# 周期格的逐层相互作用和四点返回

## 当前周期格的整张权重

记 \(\Lambda_s=(\mathbb Z/s\mathbb Z)^3\)，\(A_j\) 是第 \(j\) 层的对数权重，差一个加法常数无关紧要。保留映射为 \(B_j\sigma(x)=\sigma(2x)\)。给当前格的每个位置加上同一规则 \(U_j\)，再对未保留的自旋求和，

\[
 e^{A_{j+1}(\tau)}
 =\sum_{\sigma\,:\, B_j\sigma=\tau}\exp\!\left(A_j(\sigma)+U_j(\sigma)\right).
 \tag{1}
\]

首先在原格上把每一条最近邻键从 \(\beta_*=0.221654626\) 调到同一个较弱的 \(J_-(L)\)。后面各层可调的两个方向为

\[
 N(\tau)=\sum_{x,i}\tau_x\tau_{x+e_i},\qquad
 H(\tau)=\tfrac12\sum_{x,i<k}\tau_x
      \big(\tau_{x+e_i+e_k}+\tau_{x+e_i-e_k}\big).
\]

坐标均按当前边长取模。边长为 2 时，同一对端点可能以几个周期像出现，式中按重数计。基本试验取 \(U_j=\lambda_j(N+H)\)，\(\lambda_j\ge0\)。选键试验分别改变 \(N\) 和 \(H\) 的系数。到 \(2^3\) 后做最后一次全格调节，再对四个互补自旋求和可读出四个标记自旋的联合分布。相邻两层共用同一个块原点。每一次调节在当前格上平移不变，放回原格后铺在遍及全盒、步长为 \(2^j\) 的子格上。

对于原格上任意可观测量 \(Q\)，按 (1) 同时推进未归一化的权重以及乘有 \(Q\) 的权重，二者总和之比给出 \(Q\) 在修改模型中的期望。磁窗始终定义在最初的细格上。以 \(B^{(j)}\) 代表前 \(j\) 次保留的复合，下面的祖先自旋分布给出同样的边缘和原格读数，

\[
 \mu_J(\sigma)\ \propto\
 \exp\!\left[J_-(L)N(\sigma)+\sum_{j=1}^n U_j(B^{(j)}\sigma)\right].
 \tag{2}
\]

(2) 由有限求和直接交换次序得到。一种实现按 (1) 存盘，再从粗格文件推进。另一种实现按 (2) 独立采样，保留全部祖先作用量。前者在 \(4^3\) 可对所有细态精确求和，在 \(8^3,16^3,32^3\) 用经验权重近似。原格耦合取自临界温度的数值估计。[临界耦合的数值来源](https://arxiv.org/abs/1806.03558)

## 全格调键后的返回量

以 \(I\) 表示原 torus，\(-\) 表示只做最初全格削弱的 torus，\(J\) 表示再添加非负 \(N,H\) 的最终模型。按照 (2) 在同一个细格上看，\(-\le I,\ -\le J\) 逐键成立。四个非负原始磁窗组成对称四面体，六项两点相等。写 \(W_A=3C_A^2,\ K_A=W_A-F_A\)。负四阶 Ursell 对铁磁键单调，普通四点由 Griffiths 不等式单调，于是精确地有

\[
 K_I\ \ge\ K_-\ =\ W_--F_-\ \ge\ W_--F_J
 =K_J-(W_J-W_-).                                                   \tag{3}
\]

因此只需比较两个不同模型的 \(C_-\) 与 \(F_J\) 就有一个返回下界。其代价 \(W_J-W_-\) 是可以度量的。固定弱模型时，单用 (3) 添加更多正键会增加 \(F_J\)，所以下界至多等于弱模型本身的 \(K_-\)。走这条路的证明收益要来自某个 \(J\) 的四点确实较容易估计。正负方向都开放的选键试验中，负的粗格加项可能回到细格上成为负键，(3) 的逐键铁磁比较在那一族上失去依据。[Camia–Jiang–Newman 的四阶单调性，修正证明定理 1](https://arxiv.org/html/2611.09151v1) · [原仓的双向调键返回式](../../20261205-local-interaction-tuning/signed-bond-response/transfer.md)

若恰有 \(C_J=C_I\)、\(C_-=\rho C_I\)，把代价除以 \(C_I^2\) 得 \(3(1-\rho^2)\)。例如 \(\rho=0.8\) 已用掉 \(1.08\) 个这样的单位。数值调参配准的是终点四个标记自旋的两点。宽窗用自己实测的 \(C_-\)、\(F_J\) 和原格单窗方差 \(V_0\) 代入 (3)。

## 四个保留自旋的计算

在 \(4^3\) 原格给定留下的八个角点之后，先逐点求和 32 个奇子格自旋，再精确枚举其余 24 个偶子格自旋。立方对称和全局翻转把 256 种角点赋值分成 14 类。整数计数文件同时适用于两种温度。\(2^3\) 的权重完整包括所有偶阶相互作用。小格上的进一步试验先把对面的四自旋组之一留下，这一步由八个自旋迹到四个，四个端点间组成四面体。[整数计数](https://github.com/ACACIA0047/analytic-eft-space/blob/main/research/analytic-rg/input/Ising_RG/sources/research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/output/exact-histogram.tsv.gz) · [检验](https://github.com/ACACIA0047/analytic-eft-space/blob/main/research/analytic-rg/input/Ising_RG/sources/research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/output/exact-check.txt) · [256 个输入权重](https://github.com/ACACIA0047/analytic-eft-space/blob/main/research/analytic-rg/input/Ising_RG/sources/research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/output/exact-logweight.tsv)

对全局翻转和四面体置换对称的四个自旋，写 \(X=\sum_{i<k}\eta_i\eta_k\)，\(P=\eta_1\eta_2\eta_3\eta_4\)。整张 16 态概率表精确等于 \(p(\eta)=2^{-4}(1+CX+FP)\)。对数权重的四次系数
\[
 g(C,F)=2^{-4}\sum_\eta P(\eta)\log p(\eta)
 =\frac18\log\frac{(1+6C+F)(1-2C+F)^3}{(1-F)^4}.
\tag{4}
\]
给这四个端点直接加任意二体相互作用，四次系数 \(g\) 精确保持。若在尚有隐藏自旋时调键，然后再对隐藏自旋求和，\(g\) 一般会变。在 \(4^3\) 的基本试验中，原格 \(g=-0.0420075\)，全格削弱后为 \(-0.0274873\)，在 \(2^3\) 给 \(N+H\) 加权并对互补四点求和后为 \(-0.0299957\)。末端再加一项 \(\ell X\) 可以把 \(C\) 配准到原值，\(g\) 保持在 \(-0.0299957\)。[逐层读取的八自旋表](https://github.com/ACACIA0047/analytic-eft-space/blob/main/research/analytic-rg/input/Ising_RG/sources/research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/output/exact-stage-one.tsv) · [四面体输入](https://github.com/ACACIA0047/analytic-eft-space/blob/main/research/analytic-rg/input/Ising_RG/sources/research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/output/exact-tetra-input.tsv) · [调后的四面体](https://github.com/ACACIA0047/analytic-eft-space/blob/main/research/analytic-rg/input/Ising_RG/sources/research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/output/exact-stage-two.tsv)

在 \(2^3\) 给 \(N\) 加正量、给面对角线和 \(2H\) 加负量，调整最近邻使这一层的 \(C\) 回补原格削弱所损失的一半。再在四面体上调 \(\ell X\)，使最终 \(C=C_I\)。把有效面对角线系数保留四分之一和减到零这两个选点的最终 \(K/C^2\) 分别为 \(1.623371\) 和 \(1.631590\)，夹住原值 \(1.627326\)。在这两个选点的 \(2^3\) 对数权重间线性插值，末端的 \(\ell\) 连续可调，因为 \(\partial_\ell C=\operatorname{Var}(X)/6>0\)，其可达区间为 \((-1/3,1)\)。中间有一组参数同时配准 \(C,F\)，因而四个标记点上的 16 态律也匹配。按完整状态表求得 \((\delta_N,\delta_{2H},\ell)\simeq(0.0614531,-0.0183067,0.0154852)\)，保留的面对角线系数约为原来的 \(17.1\%\)。这是使用已知原 \(F\) 的有限格插值。[小格计算与对照](https://github.com/ACACIA0047/analytic-eft-space/blob/main/research/analytic-rg/input/Ising_RG/sources/research-atlas-cache/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/output/exact-flow.json)

## 对四个宏观磁窗只需跟踪哪个误差

从每个原始磁窗按归一化的非负窗权独立抽一个位置，取相应的自旋 \(\eta_i\)。条件于原自旋构形，各窗独立抽样给 \(\mathbb E[\prod_{i\in S}\eta_i\mid\sigma]=\prod_{i\in S}M_i\)。因此 (4) 同样适用于原始磁窗的 \(C,F\)。这组随机标记的位置和 \(2^3\) 的固定角点是两种可观测量。

在 \(3C^2<1\) 时可定义 \(D(C,F)=g(C,3C^2)-g(C,F)\)。由 (4) 得 \(\partial_F g=\tfrac18[(1+6C+F)^{-1}+3(1-2C+F)^{-1}+4(1-F)^{-1}]\)。当 \(C\to0\) 且 \(F=O(C^2)\) 时该导数一致趋于 1，因此 \(D=(1+o(1))K\)。等价地 \(g=-K+8C^3+O(C^4)\)。单独一个局部四自旋系数的符号不足以读出这个量。

沿着某一层的改动 \(tO\)，保留终点的四个标记并对其余自旋求和，四次系数的精确响应为
\[
 \frac{dg}{dt}
 =\frac1{16}\sum_{\eta}P(\eta)\,\mathbb E_t[O\mid\eta]
 =\tfrac18\mathbb E_t[O\mid ++++]-\tfrac12\mathbb E_t[O\mid +++-]
   +\tfrac38\mathbb E_t[O\mid ++--].
 \tag{5}
\]
第二个等号使用四面体对称。所有与终点符号无关的量和只含两点的项都在这三个条件平均的组合里消掉。对每层积分，连同原格的初次改动求和，所得 \(\sum_j\Delta g_j=g_J-g_I\)。于是即使调键有正有负也有恒等式

\[
 D_I=D_J+g(C_I,3C_I^2)-g(C_J,3C_J^2)+\sum_j\Delta g_j.            \tag{6}
\]

若磁窗两点精确匹配，中间两项抵消。小格基本试验已用 (5) 的积分独立再算各调节方向在 \(2^3\) 上的 \(\Delta g\)。在无界尺度上，若修改模型给 \(D_J\ge bV_R^2\)，需要控制 (6) 的返回损失，使剩余信号仍占 \(V_R^2\) 的固定正比例。在已有无限格的好尺度写 \(w(R)=R^{3/2}q(R)\)，固定宽窗满足 \(V_R\asymp R^{-3/2}w(R)\)，故这里要控制的是 \(R^{-3}w(R)^2\) 量级的四点误差。此次试验既未给出这项一致估计，也未比较固定窗尺寸与周期边长之比时 torus 和原无限格的归一化误差。[无限格的宽窗尺度](../../20261205-four-source-bubble/four-point.md)
