# 碰撞管上的中心预解式

这里加强[中心估计](center.md)。只用真分拆的完整产品超荷及欧氏几何。保留整个内部谱。无需选中心动量截断、实谱窗宽度或中心零能阈值附近的额外参数。以下推导为纸面证明，待独立复核。

## 命题

沿用[局部方程](center.md#碰撞集以外的局部方程) 的符号。中心空间 $Z$ 的度量是 $\sum_i n_i|dc_i|^2$，$\sum_i n_i c_i=0$，$\sum_i n_i=N$，$\rho=\min_{i<j}|c_i-c_j|$。设有至少两个块。取 $T>2L\ge2$，$0<a<d/3\le1/3$，$p=\pm1$。在
\[
 \mathcal O=\{|c|<2T,\ \rho>a\}
\]
有列 $v$，满足 $\|v\|_{\mathcal O}\le1$、$\|(D-p)v\|_{\mathcal O}\le e$，且乘以开集内的光滑紧支撑中心截断后属于 $D$ 的图域。这里 $D$ 是任一实单位产品超荷，中心在带标号的完整平直空间上。若附加有限置换对称性，则嵌入此空间计算。

明确地，$D=-i\sigma\cdot\nabla_Z+D_{\rm int}$，其中 $\{\sigma_j,\sigma_l\}=\delta_{jl}I$，$D_{\rm int}$ 自伴且与中心 Clifford 系数反对易，$D^2=-\Delta_Z/2+D_{\rm int}^2$。内部算符可随参数变化，常数不依赖其谱及重数。对目标集 $\mathcal A=\{|c|\le L,\ \rho\ge d\}$ 有绝对常数 $C$ 使

\[
 \boxed{\quad
 \|v\|_{\mathcal A}
 \le C\left[
 L\sqrt{e+T^{-1}}+
 N(a/d)^{7/2}+\sqrt L\,N^{7/4}a^{7/2}
 \right].\quad} \tag{1}
\]

## 分离碰撞源

以下只需处理 $\varepsilon=e+T^{-1}<1/2$。置 $\zeta=p+i\varepsilon$。取径向截断 $\chi$，在 $|c|\le T$ 上为一，支撑在 $|c|<2T$ 内，梯度 $O(T^{-1})$。另取 $\theta(\rho/a)$，其中 $0\le\theta\le1$，在 $[0,5/4]$ 为零，在 $[2,\infty)$ 为一，导数有界。令 $V=\chi\theta v$ 并延零。最近对不唯一的集合零测，因为不同对的距离平方之差是非零多项式。这个 Lipschitz 截断可在 $\mathcal O$ 内以有统一一阶界的光滑截断逼近，梯度几乎处处收敛。由局部图域、乘积公式与闭性可用弱导数。于是

\[
 V=(D-\zeta)^{-1}\left(G_0+\sum_{i<j}G_{ij}\right),\qquad
 \|G_0\|\le C\varepsilon,
\]

其中 $G_0=\chi\theta(D-p)v+[D,\chi]\theta v-i\varepsilon V$。将 $\chi[D,\theta]v$ 按最近对分开，记作 $G_{ij}$。令
\[
 \lambda_{ij}=(1/n_i+1/n_j)^{-1/2},\qquad y=\lambda_{ij}(c_i-c_j).
\]
$y$ 是一组九维正交坐标。在对应分区上 $|\nabla\rho|=\lambda_{ij}^{-1}$，故

\[
 \operatorname{supp}G_{ij}\ \subseteq\ \{|y|\le2\lambda_{ij}a\},
 \qquad \sum_{i<j}(\lambda_{ij}a\|G_{ij}\|)^2\le C .
 \tag{2}
\]

## 普通源

先取任意 $\tau\in(0,1]$，$P_\tau=\mathbf1_{\{|D-p|\le\tau\}}$。该投影的像在 $|D^2-1|\le3\tau$ 内。按内部能量与除两个正交中心坐标外的动量纤维化，剩余二维动量的允许区域形如
\[
 |\tfrac12(\xi_1^2+\xi_2^2)-s|\le3\tau .
\]
面积至多 $12\pi\tau$，包括 $s$ 接近零的情形。对该二维平面用 Hilbert 值傅里叶逆变换及柯西不等式，空间圆盘面积为 $\pi L^2$，故
\[
 \|\mathbf1_{\{|c|\le L\}}P_\tau\|\le C L\sqrt\tau .
\]
在 $|D-p|\le\varepsilon$ 内，预解式的范数至多为 $\varepsilon^{-1}$。在 $\varepsilon<|D-p|\le1$ 上按 $2^j\varepsilon$ 分壳，每壳乘局部投影界，再乘 $C/(2^j\varepsilon)$。在 $|D-p|>1$ 范数至多一。按几何级数求和，

\[
 \|\mathbf1_{\{|c|\le L\}}(D-\zeta)^{-1}G_0\|
 \le C L\varepsilon^{-1/2}\|G_0\|\le C L\sqrt\varepsilon .
 \tag{3}
\]

## 九维相对坐标

固定一对，略去 $\lambda_{ij}$ 的下标。将其余中心方向计入 $D_{\rm rest}$，有 $D=-i\sigma_y\cdot\nabla_y+D_{\rm rest}$。按 $D_{\rm rest}^2=h\ge0$ 作谱分解，因 $\sigma_y$ 与 $D_{\rm rest}$ 反对易而与其平方强对易，且该分解不作用在 $y$ 上，(2) 的支撑逐纤维保留。允许任意纠缠。对输出先把目标放大到 $\lambda d\le|y|\le L$，再按此分解计算。

在固定 $h$ 上，$D_{\rm rest}$ 的范数为 $\sqrt h$。令 $k^2=2(\zeta^2-h)$，取 $\operatorname{Im}k>0$ 的根。由平方公式，预解式在 $y$ 中的核是

\[
 2(-i\sigma_y\cdot\nabla_y+D_{\rm rest}+\zeta)\,G_9(k,|y-y'|),
 \qquad
 G_9(k,r)=\left(-\frac1{2\pi r}\partial_r\right)^3
                 \frac{e^{ikr}}{4\pi r}.
 \tag{4}
\]

这里 $G_9$ 为 $(-\Delta_y-k^2)^{-1}$ 的核。为核对公式，从三维径向解出发，若 $g''+(m-1)g'/r+k^2g=0$，则 $-g'/(2\pi r)$ 满足维数 $m+2$ 的同一径向方程。小球通量的归一化由 $|S^{m+1}|=(2\pi/m)|S^{m-1}|$ 保持，故每步的分布右端仍为单位点质量。指数衰减及 $k^2$ 非实给出预解核。式 (4) 的最后一次一阶求导作用于 $O(r^{-7})$ 的奇性，不产生原点边界项。

直接求导得

\[
 |G_9|\le C r^{-7}(1+|k|r)^3 e^{-r\operatorname{Im} k},
 \qquad
 |\partial_r G_9|\le C r^{-8}(1+|k|r)^4 e^{-r\operatorname{Im} k}.
\]
若 $h\le 2$，则 $|k|,\sqrt h$ 有绝对上界。若 $h>2$，则 $|k|\le C\sqrt h$、$\operatorname{Im} k\ge c\sqrt h$，指数吸收所有 $\sqrt h\,r$ 的固定次幂。于是 (4) 的核算符范数在两种情况下都至多为 $C(r^{-8}+r^{-4})$，对负号 $p$ 也成立。

在源与目标之间 $r=|y-y'|\ge\lambda d/3$，而若目标非空则 $\lambda d\le L$，从而 $r\le 2L$。在此环中核上界的九维 $L^2$ 范数至多为
\[
 C\left(\int_{\lambda d/3}^{2L}(r^{-16}+r^{-8})r^8\,dr\right)^{1/2}
 \le C\left((\lambda d)^{-7/2}+\sqrt L\right).
\]
先用 Minkowski 不等式对 $y'$ 积分，再由 (2) 及柯西不等式把源的 $L^1_y$ 范数界为 $C(\lambda a)^{9/2}$ 乘其 $L^2_y$ 范数，最后积分所有旁观谱。所得界为

\[
 \|\mathbf1_{\mathcal A}(D-\zeta)^{-1}G_{ij}\|
 \le C\left((a/d)^{7/2}+\sqrt L(\lambda a)^{7/2}\right)
                 \lambda a\|G_{ij}\|.
 \tag{5}
\]

对所有对求和时，$\lambda_{ij}^2\le N/4$、$\lambda_{ij}^4\le n_i n_j/4$，故 $\sum_{i<j}\lambda_{ij}^7\le C N^{7/2}$。由 (2) 和柯西不等式，(5) 的和至多为 (1) 的后两项。在目标区 $V=v$，合并 (3) 即得 (1)。

## 用于内禀多块切片

若要求局部范数至多为 $\eta\in(0,1)$，取充分小的绝对 $c>0$，只需

\[
 e+T^{-1}\le c(\eta/L)^2,\qquad
 a\le c\,\eta^{2/7}\min\{d N^{-2/7},\,L^{-1/7}N^{-1/2}\}.
\]

可再要求 $T>2L$、$a<d/3$。这给出[内禀切片](tube.md#尺度和结论) 与[波长逃逸](escape.md#两个几何观察) 所用的多项式参数选择。此处控制的是中心碰撞外的局部质量，仍须估计内部截断误差和完全塌缩原点的质量。
