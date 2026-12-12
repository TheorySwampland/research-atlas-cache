# 保留总色电荷的动量相位

本节与[大子空间标架](bulk-frame.md)、[扰动小球估计](phase-volume.md)合用，替代[局部平移](defect-noise.md)的噪声。不再需要后六个选定方向的动能趋零。关键在两次消去色指标。对受检测的行先取矩形矩阵的右绝对值，留下的列指标只在阻尼标架可逆的大子空间上。再用标架将它们收缩成无色标签。

## 约定

沿用上述 $K,a,L,\tau,d,A(X),B(X),F_X$，其中 $X$ 为前三个无迹矩阵。后六个位置 $Y_i$ 临时添加独立的迹方向，取与原质量相同的六个中心振子。入口态在中心取基态。记添回后的完整环境算符为 $\mathcal H$，总色 Casimir 为 $\mathcal C$。中心能量增量为 $3m$，在最终物理热迹中只增加因子 $(2\sinh(\beta m/2))^{-6}$。全程固定 $m>0$，逆温在正紧区间。设
$$
 t=n^{-82a},\qquad \varepsilon=n/t .
$$
$t$ 仍为扰动幅度。将后六个矩阵作通常酉 Fourier 变换，变量 $p_i$ 为**未除以 $n$** 的 Hermitian 动量，$Y_i^b=\mathrm i\partial_{p_i^b}$。这里 $b$ 遍历完整 Hermitian 正交基。混合变量 $(X,p)$ 彼此对易。

对 $(X,p)$ 定义
$$
 V(p)=[B p_1 A\ \cdots\ Bp_6 A],\quad
 H_\varepsilon(V)=\sqrt{V^* V+\varepsilon^2 I}-\varepsilon I,\quad
 \mathcal M(X,p)=F_X^{\oplus36}(H_\varepsilon(V(p))),
\tag{1}
$$
其中按 $6\times6$ 个 $n\times n$ 块分别作 $F_X$，输出复空间取实化，保持 HS 范数。令 $Z$ 为该有限维实空间的标准正态向量，定义
$$
 S_Z(X,p)=\frac{t}{\sqrt n}\langle Z,\mathcal M(X,p)\rangle_{\mathbb R},
 \qquad W_Z=\exp(\mathrm i S_Z).
\tag{2}
$$
$W_Z$ 是混合表象中的标量酉乘子，对费米子作用平凡。对每个 $Z$，该乘子都与整个色群对易。确实 $V$ 的左边在共轭变换中乘 $g$，右边乘六份 $g^*$。$H_\varepsilon$ 消去了左边的 $g$，其各块按共轭变换，[标架式 (4)](bulk-frame.md)给剩余收缩的不变性。特别地不是只在平均后才对易。

对环境态 $\rho$，定义
$$
 \sigma=\mathbb E_Z W_Z\rho W_Z^* .
$$
则 $S(\sigma)\ge S(\rho)$，$\operatorname{Tr}\sigma\mathcal C=\operatorname{Tr}\rho\mathcal C$。前者是混合酉信道的熵凹性，亦可先对每个 $j$ 用 Ky Fan 原理比较前 $j$ 个本征值和，再用熵的 Schur 凹性。后者由总群作用的谱分解立得。

## 代价定理

若 $\operatorname{Tr}\rho\mathcal H\le C_0 n^2$，则存在与态无关的常数使
$$
 \operatorname{Tr}\sigma\mathcal H
 \le\operatorname{Tr}\rho\mathcal H+
 C n^2\big(t+t^2 d^2 L n^a\big).
\tag{3}
$$
因 $d=100L/\tau$，第二项的相对量为 $O(n^{-19a}L^3)$。同时 $\operatorname{Tr}\sigma\sum_i\operatorname{Tr}Y_i^2=O(n)$。只控制平均能量，不对每一固定 $Z$ 断言该上界。

### 三个位置方向的导数

$H_\varepsilon(V)$ 是自伴膨胀 $\left(\begin{smallmatrix}0&V\\V^*&0\end{smallmatrix}\right)$ 上标量
$f_\varepsilon(x)=\sqrt{x^2+\varepsilon^2}-\varepsilon$
的右下角块。故 $\|H_\varepsilon(V)\|_2\le\|V\|_2$，其 HS 微分范数至多绝对常数。若 $\mathcal M$ 或其一阶微分非零，则在活动区。由 (1) 及前文的[标架式 (3)、(5)](bulk-frame.md)、[检测矩阵式 (9)](defect-detector.md)，
$$
 \sum_\ell \|\partial_{X^\ell}\mathcal M\|^2
 \le C n d^2 L n^a |p|^2 .
\tag{4}
$$
具体地，标架的导数直接给 $Cnd^2 L |p|^2$。对 $V$ 的导数用
$\sum_\ell(\partial_\ell B)^*(\partial_\ell B)\le
 C n^{1+a} L \tau^{-2}I$，$A$ 的对应上界为 $C n d^2 L I$。这两式由 HS 到 HS 微分上界与[标架中对单位向量求和的论证](bulk-frame.md)得到，左右乘的两种次序都成立。乘以 $p_i$ 并求迹即得 (4)。

$\mathbb E|\nabla_X S_Z|^2=(t^2/n)\sum_\ell\|\partial_{X^\ell}\mathcal M\|^2$。在 $X$ 的动能中交叉项因 $Z$ 均值为零而消失。$\langle |p|^2\rangle_\rho=O(n^3)$，且动能系数为 $1/(2n)$，故额外代价至多 $C n^2 t^2 d^2 L n^a$。后六个动能完全不变。

### 变换后的坐标

写 $\xi_i=\sum_b(\partial_{p_i^b} S_Z)t^b$。在混合表象中有 $W_Z^*Y_i W_Z=Y_i-\xi_i$。对每一固定 $(X,p)$，所有 $\xi_i$ 的联合实协方差算符至多 $Ct^2 I/n$，因为 $p\mapsto V$ 和 $V\mapsto H_\varepsilon(V)$ 的 HS 微分有界，且 $F_X$ 的上界在活动区内一致。因此
$$
 \mathbb E_Z\max_i\|\xi_i\|_{\rm op}^j\le C_j t^j\quad (j=2,4),\qquad
 \mathbb E_Z|\xi|^2\le C n t^2 .
\tag{5}
$$
对单位复向量 $v$ 在二次型 $v^*\xi_i v$ 上用标量高斯尾，取 $1/4$ 网及并集积分即可，不要求矩阵元独立。一次位移的质量项、Yukawa 项和位置矩界已由 (5) 及 $\langle |Y|^2\rangle_\rho=O(n)$ 得到。Yukawa 均值因线性而不变，质量能增量至多 $C_m n^2 t^2$。

### Hessian 项

在两种后六坐标的对易子中，将 $Y_i-\xi_i$ 的各项正规排序，把所有动量乘子放在微分左边。令 $f$ 为光滑向量。含一项 $\xi$ 的一阶项在 $\mathbb E_Z$ 后平方范数至多 $C t^2 \sum_i\|Y_i f\|_2^2$，由 (5) 和颜色矩阵乘法得出。含两项 $\xi$ 的乘法项至多 $C n t^4\|f\|^2$。移过导数产生的额外矩阵除符号和 $\mathrm i$ 外是
$$
 D_{ij}=\sum_{b,c}[t^b,t^c]\,
          \partial_{p_i^b}\partial_{p_j^c} S_Z .
$$
不能忽略这一项。对所有 $(X,p)$，
$$
 \mathbb E_Z\|D_{ij}\|_2^2
 \le C n(t^2/n)\, n^3/\varepsilon^2
 \le C n t^4 .
\tag{6}
$$
第一因子用结构常数的平方和 $\sum_{b,c}f_{bca}f_{bca'}=2n\delta_{aa'}$（仅无迹输出）。第二因子来自高斯等距。第三因子是 $\mathcal M$ 关于 $p$ 的二阶导数张量 HS 范数平方的上界。其证明如下。

在自伴膨胀的本征基中，空间维数 $7n$。标量谱函数的二次微分第 $(u,v)$ 项为
$$
 \sum_w f_\varepsilon^{[2]}(\lambda_u,\lambda_w,\lambda_v)
       (P_{uw}Q_{wv}+Q_{uw}P_{wv}).
$$
该公式由多项式逐项微分、对重复节点用连续差商得到。对一般光滑函数在包含有限谱的小区间上一并逼近到二阶即可，或用围住谱的解析积分，因为本函数在实轴邻域解析。二阶差商绝对值至多 $\sup|f_\varepsilon''|/2\le1/(2\varepsilon)$。按复矩阵单位求两个输入和一个输出的平方和，每项只有三个自由指标，所以总和至多 $C n^3/\varepsilon^2$。实 Hermitian 正交基也是复矩阵空间正交基，限制到实输入不会增加该界。$p\mapsto V\mapsto$ 自伴膨胀是有界实线性映射；取右下块及标架亦有界，故逐指标作算符范数比较即可。这里没有矩阵维数四次方的损失。

前后三方向交叉的对易子只涉及 $X$ 与 $\xi$ 的乘法，按 (5) 估计即可。综上，新旧各对易子作用于态之差的平方和平均为 $O(n t^2)$，旧的平方和为 $O(n)$。故完整四次势代价为 $O(n^2(t+t^2))$。与其余三项合并即得 (3)。

以上在混合表象 Schwartz 核上计算。固定秩时各系数光滑，与所需阶数的导数至多多项式增长，有限维高斯有各阶矩。对一般有限能量态，先在有限混合的光滑向量上估算，利用固定正质量的正形式 $T+V+W+1$ 与平移后总能量形式等价，以及上述求和的平均形式界，作形式范数逼近和下半连续性延拓。作用本身始终为酉乘子，极限态无需额外归一化。
