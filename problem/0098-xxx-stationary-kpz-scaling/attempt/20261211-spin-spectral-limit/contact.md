# 时间生成元在单自旋与二次混沌之间的接触项

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。[两种噪声](colored.md) 的未规范光滑柱函数之间，时间一阶型为零。本文改用有序二重积分。它在两个位置相碰时可以有非零的单侧极限。得到单自旋与这个**向量**空间之间的绝对收敛时间一阶矩，系数精确为一。这里不先假设两点剖面光滑或正。

## 公式

沿用 [物理涨落流](flow.md)。以下均用实测试，复数情况由分量线性组合得到。写
\[
 B(h)=\int_{r<s} h(r,s)dW(r)\times dW(s),
 \qquad h\in C_c^\infty(\mathbb R^2),\qquad g\in C_c^\infty(\mathbb R).
\]
$B(h)$ 为三维实向量，各分量的平方范数是有序核平方积分的二倍。对 $|t|\le1$，有
\[
 \boxed{\displaystyle
 \mathbb E\, B(h)^a\,\mathcal T_t W^b(g)
   =t\,\delta_{ab}\int h(s,s) g'(s)ds
        +O_{h,g,\epsilon}(|t|^{4/3-\epsilon})
       \quad(0<\epsilon<1/3).}
 \tag{1}
\]
等时配对为零，式中一阶系数亦是两向量的时间混合谱的一次矩乘 $i$。对每个这样的 $h$，$B(h)$ 属于时间生成元绝对值的任意 $s$ 次幂的定义域，$0\le s<2/3$。

这里选择 $\mathcal T_t$ 作用在单自旋所在的第二槽。叉积定向为较早的空间点在左，$T_x W(g)=W(g(\cdot-x))$。这两处方向决定 (1) 的号。

## 平滑锚点

写 $W_r=W([0,r])$ 为有向增量，取实光滑紧支 $\rho$，$\int\rho=1$。定义
\[
 \begin{aligned}
 W_\rho^0&=\int\rho(r)W_r\,dr,\qquad
 A_r=A(r,0),\\
 Y_\rho(f)&=-\int f'(r)A_r\,dr-W_\rho^0\times W(f),\\
 q_t(r)&=T_r Q(0,t),\qquad
 q_t(\rho)=\int \rho(r)q_t(r)dr ,
 \end{aligned}
\]
其中 $A$ 为 [时间面积](area.md) 式 (10)。对 $f\in C_c^\infty$，$Y_\rho(f)$ 是有序二重积分 $B(h_\rho)$，其中
\[
 h_\rho(r,s)=(1-b(r)) f(s)+b(s) f(r),\qquad
 b(r)=\int_r^\infty\rho(w)dw,\qquad r<s .
 \tag{2}
\]
确实空间面积微分为 $W_s\times dW(s)$，负半线从零反向使用有向积分，叉积的对角修正为零。$W_s-W_\rho^0$ 在白噪声坐标 $r$ 的系数为 $\mathbf1_{r<s}-b(r)$。将反序积分交换两个因子即得 (2)。该核在 $r\le s$ 紧支并有光滑紧支延拓，且 $h_\rho(s,s)=f(s)$。

从 [实谱输运](holonomy.md) 式 (2) 和 [时间面积](area.md) 式 (11)，
\[
 \begin{aligned}
 \mathcal T_t W_r&=W_r+q_t(r)-q_t(0),\\
 \mathcal T_t A_r&=A_r+(T_r-I)A(0,t)
        +W_r\times q_t(r)-q_t(0)\times\mathcal T_t W_r .
 \end{aligned}
\]
代回，$q_t(0)$ 产生的整体转动正好消去，得到
\[
 \boxed{\begin{aligned}
 (\mathcal T_t-I)Y_\rho(f)
 &=-\int f'(r)\big[T_r A(0,t)
                +(W_r-W_\rho^0)\times q_t(r)\big]dr\\
 &\quad-q_t(\rho)\times\mathcal T_t W(f).
 \end{aligned}}
 \tag{3}
\]

## 时间正则性

对任意 $0<\epsilon<1/3$ 有
\[
 \|(\mathcal T_t-I)Y_\rho(f)\|_2\le C_{\epsilon,f,\rho}|t|^{2/3-\epsilon}.
 \tag{4}
\]
第一项用 $\|A(0,t)\|_2\le C |t|^{2/3}$。对任意有界紧支实函数 $k$，
\[
 \left\|\int k(r)q_t(r)dr\right\|_2\le C |t|^{2/3}\|k\|_2,\qquad
 \left\|\int k(r)q_t(r)dr\right\|_4\le C |t|^{1/3}\|k\|_1 .
 \tag{5}
\]
第一式由 [定量局域性](local.md) 式 (2) 及
$2(1-\mathcal F(p|t|^{2/3}))/p^2\le C |t|^{4/3}$。第二式由 [时间面积](area.md) 式 (1)。对二式插值，令 $0<\beta<1$ 为第二式的权重，乘一个高斯因子用 Hölder，所需高斯范数为 $L^{4/\beta}$。这样可处理 $W_\rho^0$ 项和最后一项。

为处理 $\int f'(r) W_r\times q_t(r)dr$，在固定有限区间上将 $W_r$ 按二进左端点步函数逐级展开。每一级宽度为 $l$ 时，新增 $O(l^{-1})$ 项，每项为一个长度至多 $2l$ 的高斯增量乘宽度 $l$ 的指标。该高斯增量所需范数为 $O_\beta(\sqrt l)$，(5) 在该区间用 $k=f'$ 乘指标，插值后得 $O_{f,\beta}(|t|^{(2-\beta)/3}l^{(1+\beta)/2})$。故级总范数至多 $C|t|^{(2-\beta)/3}l^{\beta/2}$，可以求和。与原积分的同一性由 $W_r$ 的 $L^4$ 连续性和 (5) 的逐点四阶界得到。取 $\beta=3\epsilon$ 即得 (4)。此处未用跨时独立性。

下文使用一个基本推论。若 $\|(\mathcal T_t-I)X\|_2\le C_X|t|^\lambda$、$\|(\mathcal T_t-I)Y\|_2\le C_Y|t|^\mu$，$0<\lambda,\mu<1$，$\lambda+\mu>1$，则
\[
 \langle X,(\mathcal T_t-I)Y\rangle
     =t\,D(X,Y)+O(C_X C_Y |t|^{\lambda+\mu})
 \quad (|t|\le1).
 \tag{6}
\]
$D$ 为混合一阶谱矩乘 $i$。在 $|\omega|>R\ge1$ 上，各自谱的质量至多 $C C_X^2 R^{-2\lambda}$ 及 $C C_Y^2 R^{-2\mu}$，由时间平均增量得到，混合谱矩绝对收敛。余项界可将左端与其半时值的二倍相减，按两增量的内积估计，再作二进望远镜。此证明的常数不需要另乘 $\|X\|_2,\|Y\|_2$。对向量配对下文写
$[X,Y]=\mathbb E X\cdot Y/3$，相应的 $D$ 亦作同样平均。

## 去除零迹部分

若 $h(r,r)=0$，则 $D(B(h),W(g))=0$，且 $B(h)$ 有 (4) 的同样正则性。说明逼近需要的范数。将 $h$ 在 $r<s$ 的值关于两坐标交替延拓到全平面，记为 $H$。它紧支，跨过对角线时值和一阶导数相接，因为中心位置方向的一阶导数在对角线上为零。用中心和差坐标在足够大的矩形作周期 Fourier 展开，系数满足
\[
 |c_{nm}|\le C_j(1+|n|)^{-j}(1+|m|)^{-3}
\]
对任意 $j$ 成立。这里 $n$ 对应中心，$m$ 对应差。先在中心变量分部积分，差变量的第三分布导数则是紧支有限测度，给出该界。每个平面波可写成两个一元波的积。可取周期充分大，再在两端空间变量各乘固定光滑截断，使乘积仍等于原来的 $H$，不引入周期副本。

用全平面核 $H/2$ 与叉积作二重积分就是 $B(h)$。每一项为两个光滑测试的白噪声向量叉积，测试 $L^2$ 范数有界，$H^1$ 范数至多 $C(1+|n|+|m|)$。由 [物理涨落流](flow.md) 式 (9)，差分乘积用 Hölder 和高斯边缘插值，得到 (4) 型的界，常数至多 $C_\epsilon(1+|n|+|m|)$。与上述系数相乘绝对可和，故 (4) 传给极限。对每一项和 $W(g)$ 用 [两种噪声](colored.md) 式 (2) 的 $u=0$ 情形，一阶型为零。由 (6) 的可和余项，极限一阶型也为零。

因此对一般 $h$，令 $f(r)=h(r,r)$，则 $D(B(h),W(g))=D(Y_\rho(f),W(g))$。后者与 $\rho$ 无关，记为 $D_0(f,g)$。它是光滑紧支测试上的连续双线性型，由 (4)–(6) 及固定紧集上的静态范数界得到。

## 反射与反对称性

由 [定量局域性](local.md) 式 (6)，白噪声的空间反射 $\mathscr R$ 将 $D_c(s)$ 共轭为 $D_{-c}(-s)$，故与 $\mathcal T_t$ 对易。对 $Y_\rho(f)$，(2) 的有序核在反射后有位置反号和叉积反号，故
\[
 D_0(f(-\cdot),g(-\cdot))=-D_0(f,g).
\]
同时 $D_0$ 对共同平移不变，因锚点可随测试一起平移。于是 $D_0(f,g)=-D_0(g,f)$。具体取实偶光滑紧支近似恒等核，用其各平移分别卷积两个测试。在两个平移的近似核之间，配对只依赖中心差且为差的奇函数。积分后仍反对称，再以测试连续性取极限即可。

另记 $\mathscr N$ 为将 $W$ 换成 $-W$ 的保测变换，则
\[
 \mathscr N\mathcal T_t\mathscr N=\mathcal T_{-t}.
 \tag{7}
\]
由 [双向重构](wiener.md) 式 (6)–(8) 的单侧方向恢复，$\mathscr N n_z=-n_{z^\#}$，$z^\#=-\bar z$。确实输入反号把矩阵 $M(z)^{-\dagger}$ 变为 $M(z^\#)$，后者的最大左奇异线正交于 $M(z^\#)^{-\dagger}$ 的最大左奇异线，Bloch 向量相反。奇异值相等时可使选择互补，取长区间极限即得。于是由该文式 (9)，$\mathscr N D_z\mathscr N=D_{z^\#}$，取实段和物理时间极限得 (7)。特别地
$[W(f),\mathcal T_t Y_\rho(g)]=-[Y_\rho(g),\mathcal T_t W(f)]$。

## 有限时间恒等式和系数

对每个实 $t$ 有
\[
 \boxed{\begin{aligned}
 2t\,[W(f),\mathcal T_t W(g')]
 &= [Y_\rho(f),\mathcal T_t W(g)]
       -[Y_\rho(g),\mathcal T_t W(f)]\\
 &\quad+[W(f),q_t(\rho)\times\mathcal T_t W(g)] .
 \end{aligned}}
 \tag{8}
\]
为证上式，将 [实谱输运](holonomy.md) 式 (9) 第二行用于 $U(0,t)W(g)$。对共同施加锚定规范 $B_u^\circ$ 的两个向量 $W(f),\mathcal T_t W(g)$ 的内积在 $u=0$ 求导。其值与 $u$ 无关，两个空间布朗向量的导数都为 $-\int f'(r)A_rdr$ 型的量。右侧的共同旋转给 $q_t(0)\times\mathcal T_t W(g)$，空间平移 $2ut$ 给 $-2t\mathcal T_t W(g')$。这里矩阵导数在 $L^2$ 取，乘另外两项可用高斯高阶矩及连续性。将两处布朗向量导数都换成 $Y_\rho$，余下的转动为
$q_t(0)+(\mathcal T_t-I) W_\rho^0=q_t(\rho)$。再用 (7) 即得 (8)。

最后一项是 $O_\epsilon(|t|^{4/3-\epsilon})$。先将 $\mathcal T_t W(g)$ 换成 $W(g)$，由 (5) 与 [物理涨落流](flow.md) 式 (9)，对一个因子作高阶插值后用 Hölder，误差符合该界。剩余项是光滑二次柱函数与 $q_t(\rho)$ 的配对。取光滑紧支实函数 $\rho_R(r)=R^{-1}\rho(r/R)$，以及光滑紧支原函数 $k_R$，$k_R'=\rho_R-\rho$。由增量加法，
\[
 (\mathcal T_t-I)W(k_R)=q_t(\rho)-q_t(\rho_R).
\]
$\|k_R'\|_2$ 一致有界，所以 (6) 的余项一致，尽管 $\|k_R\|_2$ 不一定有界。每个 $R$ 上与光滑二次柱函数的一阶配对为零。由 (5)，$q_t(\rho_R)$ 在 $L^2$ 趋零，故得到所需估计。

将 (8) 除以 $t$ 令 $t\to0$。其左端趋于 $2\int f g'$，右端趋于 $D_0(f,g)-D_0(g,f)=2D_0(f,g)$。因此 $D_0(f,g)=\int f g'$。用 (6) 得到误差，用旋转对称性还原两个坐标即得 (1)。

例如对 $h(r,s)=f(r)g(s)$，若空间测试支撑严格分离，则接触项为零。若取 $h$ 的对角值非零，(1) 是单自旋与有序二次积分之间的实际时间耦合。相对于普通二次混沌的 $L^2$ 范数，该耦合无界，因为可令核在对角线的任意窄带外消失而保持对角值。有限时间式 (8) 则同时包含两点与三个场的相关，尚未将后者从中消去。
