# 严格升温磁场的全阶解析域与物理质量

## 1　模型与结论

沿[长波恢复][charge]的真实升温路线。取任一实现原临界磁切线的格列，在该列上用
$$
    \beta_R(t)=\beta_c-t\lambda_R/(3R^3),\qquad
    Y_R(f)=\frac{u_R}{R^3}\sum_{x\in\mathbb Z^3} f(x/R)\sigma_x ,
           \qquad t>0 .
$$
临界单位 $u_R\asymp g_R^{-1}$，$g_R^2$ 为临界轴距 $R$ 的二点，$\lambda_R$ 是热单位。记实际升温极限为 $Y$，轴向物理质量为 $m=\lim Rm_R>0$，$m_R$ 是格点单位的质量。采用 t1 [输入][input]、[升温][hot]、[质量 (1)][mass]、[极限 (1)–(2)][limit]，结果库 210 [首根 (1)–(3)][zero]，以及下文所列前提。其余各候选状态不变。$t$ 在正紧段时所用尺度上盖可统一。

连通 $N$ 点以最后一点为锚，写 $u_N(x_1,\ldots,x_{N-1})$，$x_N=0$，$F_N$ 为其 Fourier 变换，约定指数为 $e^{-i\sum p_i\cdot x_i}$，$\sum p_i=0$。$N$ 为偶数。置
$$
 d\mu_N=(-1)^{N/2-1}u_N\,d^{3(N-1)}x,\qquad
       d(x)=\max_{i,j}|x_i-x_j|_\infty .
$$
则 $\mu_N$ 非负。对任意 $0<a<m$，存在 $C_a<\infty$，同时对所有偶数 $N\ge2$ 有
$$
 \boxed{\qquad
   \int e^{a d(x)}\,d\mu_N\ \le N! C_a^N .
 \qquad}                                                            \tag{1}
$$
特别地，令 $b_i=\operatorname{Im}p_i$，
$$
           \mathfrak b(p)=\frac12\sum_{i=1}^N |b_i|_1 .
$$
则 $F_N$ 在 $\mathfrak b(p)<m$ 的管域全纯，在 $\mathfrak b(p)\le a$ 有 $N! C_a^N$ 上盖。令全部腿沿一轴，此预算就是 $\max_{S}|\sum_{i\in S} b_i|$。它在任意高的某些阶上不能再加大，见[奇数对分](eftthreshold.md)。这里使用的是动量守恒后的**总**虚动量预算。

因此还得到一个实际收敛的局域有效展开。若 $\sum k_i=0$ 为实，$b=\sum_i|k_i|_1/2$，$D_{N,l}$ 表 $F_N$ 的 $l$ 次齐次 Taylor 项，则
$$
   |D_{N,l}(k)|\le N! C_a^N(b/a)^l,\qquad
   \left|F_N(k)-\sum_{l=0}^{j-1}D_{N,l}(k)\right|
           \le N! C_a^N (b/a)^j .                                   \tag{2}
$$
第二式即使 $b\ge a$ 也成立。对任意 $b_0<a$，选每阶总预算不超过 $b_0$ 的动量表，按总变差至多 $z^N/N!$ 的任意权在该阶积分，若 $C_a z<1$，则腿数与梯度阶数的双级数绝对收敛，可以交换。这里不要求高腿数分别使用同一个非零动量。

## 2　统一的小场半径

有限自由子图取任意实非负耦合不超过 $\beta_R(t)$。由 GKS 和质量上界，结果库 210 所需的二幂二点包络，可取在 $r=2^j\le R$ 时为 $g_r^2$，超过 $R$ 后为 $g_R^2(r/R)^{-8}$。跨接处允许固定比较常数。临界滑动幂给该记录 (1)，远端指数用质量的指数尾。记 $c_R=u_R/R^3$。若逐点场的模至多 $\rho c_R$，同稿三点直径能量满足
$$
            D^2\lesssim \rho^2 c_R^2\sum_{j\ge0} 2^{6j}q_j
                         \lesssim \rho^2 .
$$
这里 $q_j$ 专指上述包络。证明固定三元组的第一端，其余两端在同一半径里计数，再对第一端求和即消掉分母。故有与图、体积及 $R$ 无关的 $\rho>0$，小复场多圆盘没有零点。

连通核的交错号及绝对值随每条耦合非降，用 Camia、Jiang、Newman 的 [勘误定理 1 和注 1][cjn]，含重合插槽。亦见 210 对删图非负差的使用。取边长 $L$ 的有限自由盒 $\Lambda$，其常源对数配分比
$\log E_\Lambda\exp(z c_R\sum \sigma_x)$ 在 $z=0$ 取零支。对 $|z|\le \rho$，实部上界由零场次高斯界给
$$
                  C\rho^2 c_R^2 |\Lambda|\chi_R
                           \le C'|\Lambda|/R^3 .
$$
$\chi_R$ 是无限格磁化率，$\chi_R\lesssim R^3g_R^2$。用圆盘实部上界及 Cauchy，零点的 $N$ 阶导数模至多 $|\Lambda|R^{-3}N!C^N$。因同号，这也是绝对值之和。除以 $|\Lambda|/R^3$，先取固定 $R,N$ 并将盒内位置截于锚点的固定距离，内点由平移比较与自由耗尽取极限，再撤截断。得到
$$
      R^3 c_R^N \sum_{z_1,\ldots,z_{N-1}}
      |\kappa_{\beta_R}(\sigma_{z_1},\ldots,\sigma_{z_{N-1}},\sigma_0)|
                \le N! C^N .                                       \tag{3}
$$
在任意有限子图、任意锚点也成立，按定理 1 的逐项上盖。不能只用有限盒平均值替代这个固定锚的上界。

## 3　两点插入传递给全部阶

取两个边长 $R$ 的格胞 $A,B$，中心的宏观最大范数距离为 $d$。用 $Y_R(A)$ 表 $c_R$ 乘胞自旋和。先在包含两胞的任一有限自由盒中，在全盒加每站 $zc_R$，记
$$
              f(z)=\operatorname{Cov}_{zc_R}(Y_R(A),Y_R(B)).
$$
由 (3) 对 $A$ 中各锚求和，固定小圆盘 $|z|\le r_0$ 内 $|f(z)|\le C$，常数与 $d$ 无关。实直径上有
$$
              |f(x)|\le C e^{-m_R R d}.
$$
实场用翻号、FKG 与 GHS，零场用 GKS 补回无限格。零场指数率用[升温块谱底 (2)][block]沿最远坐标作用于两整胞，胞内二次矩由滑动界一致有界。

对任意 $\eta>0$，可选与 $R,d$ 无关的 $0<r_\eta<r_0$ 使
$$
             |f(i r_\eta)|\le C e^{-(1-\eta)m_R R d}.
$$
在上半圆盘对 $\log |f|$ 用调和测度，$i r_\eta$ 处弧的测度随 $r_\eta/r_0\downarrow0$ 趋零。关键是**虚场点的整个 Taylor 和没有抵消**。因此固定前两腿落在 $A,B$，其余 $N-2$ 腿任置，有
$$
   c_R^N \sum_{x_1\in A,\,x_2\in B,\,x_3,\ldots,x_N}
                 |\kappa(\sigma_{x_1},\ldots,\sigma_{x_N})|
       \le C (N-2)!\,r_\eta^{2-N}e^{-(1-\eta)m_R R d}.              \tag{4}
$$
先在有限盒取系数，再自由耗尽得同式。这里只需一个复参数。

为保留完整质量 $m$，不能只量锚点到最远腿的距离再乘二。将锚点在一个单位胞内求和，全部点按胞分组，指定实现最大胞径 $k$ 的一对。两端胞均在锚胞的 $k$ 邻域，有 $O((1+k)^6)$ 种位置、至多 $N^2$ 种腿号。固定这两端后去掉其余限制，包括原锚胞限制（若锚是端点则保留其胞）。(4) 足够求和，因为 $d(x)\le k+O(1)$，且可选 $(1-\eta)m>a$。舍弃有界 $R$ 后有格上 (1) 的相同上界。宏观胞宽取 $\lceil R\rceil/R$ 时在距离和指数两处同步使用此因子。以上按单位宏观体积计。

固定 $N$ 后的局部收敛由实际升温磁窗的矩收敛及交错号测度得到。零场局部 Wick 上盖排除对角质量，见[长波稿第 2 节][charge]。用总空间中的平滑锚函数取积分一即可去掉锚点平移，截断指数权再单调收敛得 (1)。沿同一列，严格内带上各固定阶 Fourier 变换及导数局部一致收敛，尾部选稍大的 $a$ 支配。

最后对每一坐标在点集投影区间中点做平移，由总动量零得 $|\sum b_i\cdot x_i|\le\mathfrak b(p)d(x)$。对实指数的 Taylor 余项用 $|u|^j/j!$，再用 $(a d)^j/j!\le e^{a d}$，证 (2)。

## 4　这里的 EFT 是什么

(1) 直接给任意小有界背景源处压力的连通顶角展开。具体取有限支持 $f$，零阶以外的 $N$ 阶项绝对值不超过 $C^N\|f\|_1\|f\|_\infty^{N-1}$。在格上先将配分比按上述级数展开，再取同列极限，或在连续场用指数矩及零点附近恒等定理，两者给同一解析函数。对扩大的方盒除体积取极限可逐阶进行。例如对周期源逐项作平移平均即可，见[单频稿](eftwave.md)。

本页为连通生成泛函。真正的一粒子不可约顶角需要再反演二点，见[勒让德稿](eftvertex.md)。只在[前稿][charge]的每个 $N$ 分别知道一条未定宽度的带，既不能作以上统一求和，也读不出高阶奇性趋近原点的速度。

[input]: ../../20261212-ising-cft-independent/input.md
[hot]: ../../20261212-ising-cft-independent/hot.md
[mass]: ../../20261212-ising-cft-independent/mass.md
[limit]: ../../20261212-ising-cft-independent/limit.md
[zero]: ../../20261211-ising-c4-09/radius.md
[charge]: ../../20261213-single-source-dynamics/work/charge.md
[block]: ../../20261213-single-source-dynamics/work/critical.md
[cjn]: https://arxiv.org/pdf/2611.09151#page=1
