# 固定场插入与两场配对范数的增长

2026-12-11，Lacia。下述估计从 [KQR v2 §2.3](https://arxiv.org/html/2104.02090v2#S2.SS3) 及其 [§3 的至多两场 Hilbert 空间结论](https://arxiv.org/html/2104.02090v2#S3) 推导，尚待独立复核。它允许任意自旋、后裔和重数，对固定场给出任意小正次幂的比较界。弱公理给出每个有限能量截断的配对范数有限。本文没有推出该范数随截断的先验指数上界，因而尚未得到 [Atlas #108](../../problem.md) 的无条件全点正性。

## 外侧配对

在单场 Hilbert 空间 \(\mathcal H\) 取径向量子化，\(D\) 为非负径向能量算子。有限能量态对应零点处的有限局域场组合，bra 对应无穷远处按径向伴随约定的插入。下文只使用至多两场对两场的内积。记 \(F\) 为固定的齐次局域场分量，允许初级场及有限阶后裔的同维线性组合，维数为 \(\delta\)。固定单位向量 \(e\)。\(F(e)\) 起初只表示三点函数的矩阵元。

对有限能量态 \(u,v\)，考虑 \(x=e+Ry\)，取 \(R=1/2\)。零点和无穷远在以 \(e\) 为中心、半径 \(R\) 的球外。把 \(u,v\) 对应的两个插入移到 \(y\) 坐标，并按单位球反射为球内两场态，得到 \(U_{u,v}\in\mathcal H\)，其 bra 包含两外场变换的全部因子。具体地，对于球内 \(y\) 坐标的一个或两个齐次场，

\[
\langle U_{u,v}\mid F_1(y_1)\cdots F_m(y_m)|0\rangle
=R^{\sum_j\delta_j}
\langle u| F_1(e+Ry_1)\cdots F_m(e+Ry_m)|v\rangle ,
\quad m=1,2 .
\tag{1}
\]

左侧表示与球内点态的内积。平移、正伸缩对齐次后裔仍给出这里的纯幂因子。外侧的反射与坐标变化在有限阶后裔上只涉及有限个分量。无穷远处的后裔用反演后的局部坐标定义。因反射后两点是 \(0,-Re\)，二者互异且均严格在球内，§3 的两场结论及有限差分即给出此向量。公式 (1) 对一次和二次插入分别是三点、四点恒等式。若有局部零范数态，按同一低点正性它在这些内积中解耦。

取任意与 \(D\) 对易的正交投影 \(P\)，其像包含于能量区间 \([h,h+b]\)，其中 \(h,b\ge0\)。排除无须估计的零投影。定义

\[
M(P)=\max\left\{1,\,
\sup_{\substack{u,v\in P\mathcal H\\ \|u\|,\|v\|\le1}}
\|U_{u,v}\|\right\}.
\tag{2}
\]

局部有限谱使 \(P\mathcal H\) 有限维。故每个固定 \(P\) 的 (2) 有限，计算它只需一个固定几何下的外场四点函数。用算子范数形式的上确界可避免对一个越来越大的重数空间求迹。

## 定理

对任意 \(a>0,\ \varepsilon>0\)，存在只依赖于理论、\(F,e,a,\varepsilon\) 的有限常数，使

\[
\boxed{\quad
\left\|P F(e) P\right\|+\left\|e^{-a(D-h)_+} F(e) P\right\|
\le C_{F,e,a,\varepsilon}\,(1+b)^\delta M(P)^\varepsilon .
\quad}
\tag{3}
\]

这里 \((D-h)_+=\max(D-h,0)\)。左侧的定义是在输出能量基中给矩阵元乘上指定权重。对给定的有限 \(P\)，其存在性也可直接由有径向间隔的两场向量推出。式 (3) 的常数与绝对输入能量 \(h\)、带宽 \(b\) 及投影空间的维数无关。

特别地，由 \(e^{-aD}\le e^{-a(D-h)_+}\) 也得到 \(\|e^{-aD} F(e)P\|\) 的相同上界。当 \(P={\bf1}_{[0,E]}(D)\) 时，记 \(M(E)=M(P)\)，于是两种范数均由 \(C(1+E)^\delta M(E)^\varepsilon\) 控制。取单位宽能带时，右侧只有 \(M(P)^\varepsilon\) 可能随能量增长。

## 改善指数

记 \(\mathcal B(\beta)\) 为如下命题。对于每个固定齐次场 \(L\)，存在常数 \(C_L\)，对上述所有 \(P,h,b\) 有

\[
\|P L(e)P\|\le C_L(1+b)^{\Delta_L} M(P)^\beta .
\tag{4}
\]

由 (1) 在 \(y=0\) 处的单插入公式，

\[
\langle U_{u,v}\mid L\rangle=R^{\Delta_L}\langle u|L(e)|v\rangle ,
\]

故 \(\mathcal B(1)\) 成立。关键是

\[
\mathcal B(\beta)\ \Longrightarrow\
\mathcal B(\beta')\quad\text{对每个 }\beta'>\beta/2,\quad\beta\ge0 .
\tag{5}
\]

同一步还将直接得到 (3) 中的指数 \(\beta'\)。\(\mathcal B(\beta)\) 对每个场分别允许不同常数，证明只在取定有限个场时用到这些常数。

### 正的径向展开

写 \(F(e)^\sharp=\sum_j F_j(e)\) 为径向伴随在单位点的有限分解，\(F_j\) 齐次、维数 \(\delta_j\le\delta\)，系数吸收到各分量中。初级场的伴随含约定的张量反射。对后裔，只需对反演后的初级场及其协变因子按链式法则求有限次导数，后裔阶数不会增加。取

\[
F^\sharp_r=\sum_j r^{\delta_j-\delta}F_j(re),\qquad
F_r=F(re),\qquad r>0 .
\]

则在有限能量矩阵元上，

\[
F^\sharp_r=r^{-\delta} r^D F(e)^\sharp r^{-D},
\qquad F_r=r^{-\delta}r^D F(e)r^{-D}.
\tag{6}
\]

取单位向量 \(w\in P\mathcal H\)，\(0<s\le1/4\)，令

\[
r_\pm=1\pm s,\qquad \rho=r_-/r_+,\qquad
u=r_+^{-(D-h)}w,\qquad v=r_-^{D-h}w .
\]

因 \(D-h\ge0\) 在 \(P\mathcal H\) 上成立，\(u,v\) 仍在此空间且范数不超过一。由两场点态的径向 Hilbert 展开及 (6)，

\[
\begin{aligned}
\langle u|F^\sharp_{r_+}F_{r_-}|v\rangle
&=(1-s^2)^{-\delta}
\sum_A \rho^{E_A-h}\,|\langle A|F(e)|w\rangle|^2\\
&=(1-s^2)^{-\delta}
\left\|\rho^{(D-h)/2}F(e)w\right\|^2 .
\end{aligned}
\tag{7}
\]

这里 \(|A\rangle\) 为任一齐次正交归一基，\(E_A\) 为相应能量。确切地说，在单位球内取 \(F_{r_-}\) 与 \(v\) 的两场态，球外取 \(u\) 与 \(F^\sharp_{r_+}\) 的两场 bra，分别投到同一基再作内积。因两边都由 §3 实现，这一步具有 Hilbert 收敛性，无需先定义两个无衰减场的算子乘积。\(r_+^D u=r_+^h w,\ r_-^{-D}v=r_-^{-h}w\)，正是这两个因子给出 \(\rho^{-h}\)，消除了常数对绝对能量的依赖。

若 \(\rho\ge e^{-2a}\)，(7) 的和支配 \(\|e^{-a(D-h)_+} F(e)w\|^2\)。若还有 \(s\le 1/(4(1+b))\)，则 \(\log(1/\rho)\le 3s\)，所以 \(\rho^b\ge e^{-3/4}\)。保留输出在 \(P\) 中的部分，(7) 也支配 \(e^{-3/4}\|P F(e)w\|^2\)。

### 交叉配对和有限低能部分

固定 \(s_0=1/4\)。在 (1) 的球内取两场态

\[
V_j=(s_0/R)^{\delta+\delta_j}
\left|F_j((s_0/R)e)F(-(s_0/R)e)\right\rangle
\in\mathcal H .
\]

它们与 \(P,h,b\) 无关。用球内两场向量的伸缩协变，把 (7) 左侧精确写为

\[
\sum_j r_+^{\delta_j-\delta}\,
s^{-(\delta+\delta_j)}
\left\langle U_{u,v},(s/s_0)^D V_j\right\rangle .
\tag{8}
\]

例如可投到每个有限能量态检查伸缩律，所得三点公式给出向量的全部系数。式 (8) 只重写一个四点函数，不需要关于无限级数的逐项谱微分。

假设 \(\mathcal B(\beta)\) 成立。固定 \(\eta>0\)，选常数 \(0<c_a\le1\) 使 \(s_0 c_a\le \tanh a\)，取

\[
\tau=s/s_0=\frac{c_a}{1+b}\,M(P)^{-\eta},\qquad K=\lceil1/\eta\rceil .
\tag{9}
\]

这给出了 (7) 后所需的两项条件。对 \(D>K\)，

\[
\left|\left\langle U_{u,v},
{\bf1}_{(K,\infty)}(D)\tau^D V_j\right\rangle\right|
\le M(P)\tau^K\|V_j\|\le\|V_j\|.
\tag{10}
\]

对 \(D\le K\)，取每个基向量 \(|A\rangle\) 的一个固定齐次局域场代表 \(L_A\)，包括所需后裔。由 (1)、(4) 与 (9)，

\[
\tau^{E_A}|\langle U_{u,v}\mid A\rangle|
\le (\tau R)^{E_A} C_{L_A}(1+b)^{E_A} M(P)^\beta
\le C_{L_A} M(P)^\beta .
\tag{11}
\]

此处只对不随 \(P\) 变化的有限个 \(A\) 求和。于是

\[
|\langle U_{u,v},\tau^D V_j\rangle|
\le C_{j,\beta,\eta} M(P)^\beta .
\tag{12}
\]

由于 \(\delta_j\le\delta\)，(8) 中每个标量前因子至多为 \(s^{-2\delta}\)。结合 (7)–(12)，对 \(w\) 取上确界并开方即得

\[
\|P F(e)P\|+\|e^{-a(D-h)_+}F(e)P\|
\le C (1+b)^\delta M(P)^{\beta/2+\eta\delta}.
\tag{13}
\]

对任意指定的 \(\beta'>\beta/2\)，可对每个固定 \(F\) 分别选 \(\eta>0\)，使 \(\beta/2+\eta\delta\le\beta'\)。这证明 (5)，并且同一次证明给出两种算子范数的界。由 \(\beta_0=1,\ \beta_{k+1}=3\beta_k/4\) 归纳，有限步后就能达到任何给定 \(\varepsilon>0\)。

## 后果与未闭合处

令 \(P_n={\bf1}_{[n,n+1)}(D)\)，空带取 \(M_n=1\)，其余取 \(M_n=M(P_n)\)。若有额外估计 \(M_n\le C e^{cn}\)，则每个固定场 \(F\) 和每个 \(a,b'>0\) 都满足

\[
e^{-aD}F(e)e^{-b'D}\in B(\mathcal H).
\tag{14}
\]

确实，取 \(c\varepsilon<b'\)，由 (3) 对输入单位能带求和，算子范数和被 \(\sum_n C' e^{-(b'-c\varepsilon)n}\) 控制。原来的粗界 \(\mathcal B(1)\) 本身没有给出任意小的衰减间隔。

还可排除一种更弱的增长障碍。若存在有限多个固定场 \(L_j\) 和有限常数 \(p,c,C\ge0\)，使

\[
M_n\le C e^{cn}
\left(1+\max_j\|P_n L_j(e)P_n\|\right)^p ,
\]

则由 (13) 取 \(p\varepsilon<1\) 可直接移项，重新得到 \(M_n\) 的指数上界。故要在某个正间隔破坏插入有界性，外侧配对范数的增长必须超出这种由有限个固定通道提供的控制。

对任意一维齐次投影也可取 \(b=0\)。因此固定场的对角耦合甚至压低到该态外侧配对范数的任意小正次幂。[混合四点例子](mixed.md) 的初始数据和任意指定有限轮的变体中，耦合随 \(i\) 增大，而该配对范数是耦合的至多固定多项式阶。式 (3) 说明完整四点系统不允许此类增长关系。

**尚缺的界。** (2) 的有限性只来自固定的有限能量空间与既有四点范数。局部有限性没有提供这些范数对 \(n\) 或 \(E\) 的定量增长率。本文未从弱公理证明 \(M_n\le Ce^{cn}\)，也没有构造使此式失败的完整系统。把 \(\varepsilon\) 取成随 \(n\) 变小并不能消除此缺口，因为 (11) 中低能截断及常数随 \(\eta\) 改变。要利用 (3) 完成原题，仍需控制所有新交换场共同参与时的配对范数，或取得只针对实际 OPE 向量的更精细估计。
