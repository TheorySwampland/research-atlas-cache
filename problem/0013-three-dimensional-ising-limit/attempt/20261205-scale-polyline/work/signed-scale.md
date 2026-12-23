# 把每层两侧的键分别调强、调弱

取同一组原格磁窗 \(X_i=M_i/\sqrt V\)，\(V=\frac14\sum_i\langle M_i^2\rangle_I\)，并写 \(P=X_1X_2X_3X_4\)、\(W=\sum_{ij\mid k\ell}\langle X_iX_j\rangle_I\langle X_kX_\ell\rangle_I\)。在这套原模型单位里，目标是 \(K_X=W-\langle P\rangle_I\)。

## 确实改变每个父块中的二体键

在当前整格的每个父块 \(p\)，取八个子块平均磁化的一个半块差 \(D_\alpha=\sum_xd_{\alpha x}\sigma_x\)。这里 \(\alpha\) 同时标出尺度、父块及方向。对它加作用 \(t a_\alpha D_\alpha^2/2\)，其中 \(a_\alpha\ge0\)，玻尔兹曼权采用对数权为正号的约定。两点 \(x\ne y\) 间的增量是 \(t a_\alpha d_{\alpha x}d_{\alpha y}\)。同侧为正，异侧为负。第一层也能取块总和，直接调遍原格。每一步用实际到达的模型在轴向与面对角半块差之间选择，再粗粒化并保留继承的有效作用。冻结选择后的总改动为 \(Q=\frac12\sum_\alpha a_\alpha D_\alpha^2\)。

对任意公共强度 \(t\)，在原格乘 \(\exp(tQ)\)，等同于沿冻结路径逐层调节、积分。理由是每一层的新增项只依赖该层所留的块量，故乘因子与更细层已进行的求和相容。四个原窗的加权子和作为标记随块和一起传递。训练时允许由上一层的实际模型选方向，数学比较中对每个 \(t\) 重放同一组选择。

## 只在改过的模型上读四窗

取 \(h>0\)。对 \(\epsilon,\delta=\pm1\)，记四个正配分函数比为

\[
 Z_{\epsilon,\delta}(t)=
 \left\langle e^{tQ}
 \left(1+\frac h2(X_1+\epsilon X_2)^2\right)
 \left(1+\frac h2(X_3+\delta X_4)^2\right)\right\rangle_I .
\]

这些因子在任意自旋构形都为正。定义

\[
 H(t)=\frac1{4h^2}\sum_{\epsilon,\delta}\epsilon\delta Z_{\epsilon,\delta}(t)
     =\langle P e^{tQ}\rangle_I .
\]

后一等式由两次符号求和给出。也可以在修改模型中计算 \(\mathbb E_{I_t}P\)，再乘沿路径由二点积分得到的 \(Z_t/Z_0=\langle e^{tQ}\rangle_I\)。用 \(t>0\) 的若干个真实模型回算 \(H(0)\)，原模型直接四点只作验证。

## 层数一致的回传估计

把每个模式的系数换为绝对值，令 \(S_\alpha=\sum_x|d_{\alpha x}|\sigma_x\)，并以原二点定义

\[
 \Lambda=\sum_\alpha a_\alpha \langle S_\alpha^2\rangle_I.
\]

给定 \(n\) 个互异强度 \(0<a\le t_1,\dots,t_n\le b\)，令 \(\ell_j(0)=\prod_{k\ne j}(-t_k)/(t_j-t_k)\)。任取 \(b<s<1/\Lambda\)，则

\[
 \left|H(0)-\sum_{j=1}^n\ell_j(0)H(t_j)\right|
 \le E_n,\qquad
 E_n=\frac{3}{(1-s\Lambda)^{5/2}}
        \frac{\prod_{j=1}^n t_j}{(s-b)^n}.                         \tag{1}
\]

因此 \(K_X\ge W-\sum_j\ell_j(0)H(t_j)-E_n\)。选定 \(b<1/(2\Lambda)\) 后，可使 (1) 随节点数几何衰减。常数只看用二点计量的总改动以及所选强度，允许格的线度和真实粗粒化层数一同增长。

证明取原二点匹配的高斯 \(\Gamma\)，写 \(Q^\#=\frac12\sum_\alpha a_\alpha S_\alpha^2\)。对 \(H(z)\) 幂级数的每个系数，在微观展开中将 \(d_{\alpha x}\) 换成绝对值，再用原铁磁自旋矩的 Wick 上界，得到

\[
 |[z^k]H(z)|\le \frac1{k!}\langle P (Q^\#)^k\rangle_\Gamma .
\]

右侧非负。置 \(T=\sum_\alpha a_\alpha(C^{1/2}|d_\alpha\rangle)(C^{1/2}|d_\alpha\rangle)^T\)，\(C\) 为原格协方差，\(|d_\alpha\rangle\) 在此式中表示分量为 \(|d_{\alpha x}|\) 的列向量。\(T\) 半正定，\(\operatorname{tr}T=\Lambda\)。在 \(s\Lambda<1\) 时，高斯配分比为 \(\det(I-sT)^{-1/2}\le(1-s\Lambda)^{-1/2}\)。加权高斯的协方差在二次型意义上至多是 \(C/(1-s\Lambda)\)。故每个 Wick 配对积的绝对值至多是 \(\prod_i\sqrt{\langle X_i^2\rangle_I}/(1-s\Lambda)^2\)。四窗方差平均为一，四个标准差之积至多为一。相加三组配对，得到 \(|H(z)|\le3(1-s\Lambda)^{-5/2}\) 对 \(|z|\le s\) 成立。对 \([0,b]\) 上每一点取半径 \(s-b\) 的圆应用 Cauchy 估计，再用多项式插值的实余项即得 (1)。[铁磁自旋矩的 Wick 界](https://arxiv.org/html/1912.07973v4#S6.SS3)

预先选好每层预算 \(\lambda_j\)。在各父块的同一类半块差上分配系数，使 \(\sum_{\alpha\text{ 在第 }j\text{ 层}}a_\alpha\langle S_\alpha^2\rangle_I=\lambda_j\)。只要 \(\sum_j\lambda_j\) 有界，上式便能对所有尺寸用同一组节点。父块总和的原二点确定这个预算。在试验中用训练方差选系数时，实际的 \(\Lambda\) 应用冻结后的系数和真实原二点另算。数据点各自如只有独立误差上界 \(e_j\)，还要加 \(\sum_j|\ell_j(0)|e_j\)。同一批构形可使节点的抽样误差相关，不能把这种数值抵消当成严格的模型误差抵消。

## 这个界对主问题要求什么

在自由盒的一列尺度上，若能用独立的块计算给出 \(W-\sum_j\ell_j(0)H(t_j)\ge c+E_n\) 且 \(c>0\) 固定，就能直接回到原格四点。自由盒按固定几何放大并在精确临界温度估计时，还可用 [自由盒到无限格的方差比较](../../20261205-local-interaction-tuning/critical-quartic-family/aggregate-star.md#如何传到原无限格)。这里的代价是 \(\Lambda\)。在固定比例的全部原最近邻键上作常数量级的修改，逐系数取绝对值时通常产生体积阶预算。这个定理尚未把先前的整个可算层级终点接进该预算。用原样本重加权估出 \(H(t_j)\) 只表明有限尺寸的回传关系可测。主问题仍需在修改模型本身控制这些配分函数的带号组合。

## 实际的有限格

对每边 \(L=8,16,32\) 的周期格与自由盒，首层在所有 \(2^3\) 小块加块和平方。后续在已经调过的权重下选择，所有层均选了三个轴向半块差。实际各层系数、方向、节点及权重都已保存。总计划预算为 \(0.20\)。周期格另按 [两点限幅](scale-allocation.md#在周期格直接用两点分配强度) 重跑等分与几何两种分配。

| 边界与分配 | \(L=8\) | \(L=16\) | \(L=32\) |
| --- | ---: | ---: | ---: |
| 周期限幅等分，整份微观律总变差估计 | 0.001977 | 0.000737 | 0.000513 |
| 周期限幅几何，同一距离 | 0.001458 | 0.000833 | 0.000761 |
| 自由等分，同一距离 | 0.005636 | 0.003698 | 0.002958 |
| 自由几何，同一距离 | 0.006688 | 0.005431 | 0.005115 |

自由 \(L=32\) 的累计作用标准差由等分的 \(0.00763\) 增至几何分配的 \(0.01317\)。满强度对归一化四点的配对改变量分别为 \(+0.000129\pm0.000135,+0.000225\pm0.000242\)。普通原快照的分离四点噪声仍比这个数大。周期格从改过的正强度返回 \(K_X\)，三个尺寸估为 \(0.29946\pm0.00471,0.31153\pm0.01418,0.29951\pm0.01831\)。这些返回量从同一批构形上的改权函数获得，不能据此判断修改端是否能脱离原采样而独立计算。

另用每个构形的 Walsh 平方和望远镜相消算出精确 \(Q_{\max}\)，纯 Walsh 构形实现最大值。故对原物理窗单位下的 \(H(0)\)，还有完全确定的插值误差上盖 \(\prod t_j\,Q_{\max}^n\,3^{\lceil Q_{\max}\rceil}/n!\)，报告归一数时再除以对原方差平方的控制。这项误差可以严格小于抽样误差。节点输入的低精度会被放大，例如 16 个节点的绝对权重之和约为 \(7.17\times10^6\)。同构形试验用指数的稳定差商复算，并存下各节点独立外部计算所需的精度信息。[代码](../script/signed-scale-run.py) · [18 组路径与诊断](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/signed-scale-run.json)

~~~sh
uv run script/signed-scale-run.py
~~~
