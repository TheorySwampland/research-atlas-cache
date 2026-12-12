# 有序积分上的任意时间接触配对

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。将 [多时刻弱方程](weak.md) 中的对偶测试扩大到 [相邻阶接触](collision.md) 的任意有序核。另一侧的有序核可以在任意其他时刻，不要求跨碰合面的光滑对称延拓。这里先处理一侧为单自旋的时间导数。

## 结论

沿用 [多时刻弱方程](weak.md) 式 (1) 的 $S_{c,m}=T_{-m V_c}D_{ic}^m$，将测试范数改成
\[
 d=c^2m^{147/160},\qquad
 \|X\|_{\mathscr E}=\|X\|_2+
  \sup_{c>0,\ m\ge1}\frac{\|(S_{c,m}-I)X\|_2}{\min(1,d)^{5/8}} .
 \tag{1}
\]
则该文式 (7) 仍成立，有
\[
 \boxed{\displaystyle
 \left\| d\langle X,E C_l^a(g)\rangle-
      i\omega\,d\langle X,E W^a(g)\rangle\right\|_{\rm TV}
 \le C_{\eta,g}\,l^{1/124}\|X\|_{\mathscr E} \quad(0<l\le1) .}
 \tag{2}
\]
这里 $g$ 为实 Schwartz 测试，$E$ 为包含时间的联合谱，$C_l$ 采用 [任意有限时间接触项](response.md) 的约定。任意有限乘积
\[
 X=\prod_j U_j I_{n_j}(h_j)
 \tag{3}
\]
都在 $\mathscr E$，范数界与所有 $U_j$ 无关。每个 $U_j$ 为有限个物理时空、实快度及正半平面载体的有符号位移的乘积，每个核为闭有序区域上有紧支光滑延拓的核。一次配对
$\langle X,\mathcal T_t W^a(g)\rangle$
在全部实时间可连续微分，导数用 $\langle X,\mathcal T_t C_l^a(g)\rangle$ 逼近的误差为式 (2) 右端。特别是对每个固定的 $I_n(h)$，这给演化后的单自旋的第 $n$ 阶有序核的弱时间导数。

## 更换探针参数

在 [多时刻弱方程](weak.md) 式 (4)–(5) 的证明中，把六层改成七层。仍取
\[
 r_i=2^{i-1},\qquad B_i=r_i+1+i/8,\qquad
 m_i=\lceil R^{r_i}\rceil,\qquad c_i=\xi R^{B_i/2},
 \qquad H=\xi^{-2} .
\]
现在对充分大的 $H$ 用 $H^{1/800}\le R\le H^{1/124.75}$。各层的低次压缩小参数仍至多 $CR^{-1/16}$，取 [低阶压缩](low-rank.md) 的固定阶数 $4096$。$\sum r_i=127$，故各层平方余项 $O(R^{-256})$ 可吸收，未作动量补偿的平均点范数至多 $C R^{-127/2}$。对投影误差，
$\xi^2\sum m_i/c_i^2\le C R^{-9/8}$，
所以 [切口输出](output.md) 式 (4) 给出 $O(R^{-576})$，可取 $O(R^{-512})$。左端截断同样只需增大截断长度中固定的对数系数。因 $R^{1024-127}\ge H$，重复 [任意有限时间接触项](response.md) 的条件 Gram 矩阵证明，得到对 [多时刻弱方程](weak.md) 同样的差 $Z$ 有
\[
 \|Z\|_2\le C\sqrt H,\qquad
 \|P_R Z\|_2\le C\sqrt{H\log R}\,R^{-127/2},\qquad
 \|(I-P_R)X\|_2\le C\|X\|_{\mathscr E}(R^{124.75}/H)^{5/8}.
\]
最后一项用 $B_7+(147/160)r_7=124.675<124.75$。首次坏集合的全变差界中 $H$ 次数为
$1/2-(5/8)(1-124.75/800)<-1/124$。最后好集合的次数为
$1/2-127/(2\cdot124.75)<-1/124$。中间各层有 $R$ 的正幂 $124.75\cdot(5/8)-127/2$，可求和并吸收对数。得到 $O(H^{-1/124})$。极限识别、外推去矩和换成 $l$ 的步骤不变，给出 (2)。

## 辅助位移的端点和面积

记 $D=D_{ic}$，$v=V_c$，$S=S_{c,m}$。对单槽和空间位移用 [双向重构](wiener.md) 的可加增量，特别是
\[
 Q_{D}=2c n_{ic},\qquad
 Q_{D^j}=\sum_{k<j}D^k Q_D,\qquad
 Q_{T_x}=W_x=W([0,x]),\qquad
 Q_S=T_{-mv}(Q_{D^m}-W_{mv}).
\]
和从 $k=0$ 开始。取 $b=c^2m^{2/3}\Lambda(m)^C$，其中 $\Lambda$ 如 [一致平移界](uniform-comoving.md)。有
\[
 \|Q_S\|_{\rm av}\le Cb,\qquad
 \|Q_S\|_2\le C\sqrt b,\qquad
 \|(S-I)W(g)\|_2\le C b\|g'\|_2 .
 \tag{4}
\]
事实上与 [任意有限时间接触项](response.md) 式 (4) 后的条件谱传递相同，这次用 [一致平移界](uniform-comoving.md) 式 (1) 而非较弱的版本，在几乎每个 $p$ 上有
\[
 \mathbb E[|Z_{ic}^m-e^{imvp}|^2\mid p_0=p]\le C\min(1,b^2p^2).
\]
乘以 $dp/(2\pi p^2)$ 即得 $Q_S$ 的谱界。取密度的本质上确界、积分以及乘 $p^2|\widehat g(-p)|^2$ 后积分，依次得到 (4)。$\|\cdot\|_{\rm av}$ 见 [定量局域性](local.md) 式 (2)。由于 $Q_{D^m}$ 为独立球之和，$W_{mv}$ 为高斯，对每个固定有限 $q\ge2$ 还有
\[
 \|Q_S\|_q\le C_q c\sqrt m .
 \tag{5}
\]

给这些词使用 [实谱输运](holonomy.md) 式 (4) 和 [时间面积](area.md) 式 (10) 的定义。$D$ 对应的单因子输运是
\[
 M_D(u)=\frac{I_2-icu\, n_{ic}\cdot\sigma}{\sqrt{1+c^2 u^2}},
 \qquad A_D=0 .
\]
该式在零附近由 [射影公式](projective.md) 的有理因子作行列式一归一化得到。它与每个空间段的乘积在扩大后的变换中对易，由有限标签列表换序后按 [实谱输运](holonomy.md) 式 (4) 的证明取布朗极限即可。故 $Q,A$ 的乘法规则适用于本节全部有符号词，有
\[
 A_{UV}=A_U+U A_V+Q_U\times U Q_V,\qquad
 A_{D^j}=\sum_{0\le k<l<j}D^k Q_D\times D^l Q_D .
\]
我们需要平均速度平移后的误差。对任意 $\epsilon>0$，
\[
 \boxed{\displaystyle
 \|A_S\|_2\le C_\epsilon c^2 m^{11/12+\epsilon}.}
 \tag{6}
\]

取 $\mathcal N=\lceil m^{1/6}\rceil$，将 $0,\ldots,m$ 用 $\mathcal N$ 个长度至多 $2m/\mathcal N$ 的整数区间分割，端点为 $j_l$。比较折线顶点
$X_l=Q_{D^{j_l}},Y_l=W_{v j_l}$。两个折线的面积分别为 $\sum_l X_l\times (X_{l+1}-X_l)$ 及其 $Y$ 版本。第一条折线与 $A_{D^m}$ 的差是各区间独立、中心的面积之和，每项二阶范数至多 $Cc^2m/\mathcal N$，直接对球面的叉积用正交性即可。第二条与 $A_{T_{mv}}$ 的差有同一估计，用空间布朗二重积分等距。因此两项总余量的二阶范数都至多 $Cc^2m/\sqrt{\mathcal N}$。

折线间的差可将一个顶点替换为 $X_l-Y_l$ 配以一个 $X$ 增量，另一个和用分部求和改成 $Y$ 的增量配以 $X_{l+1}-Y_{l+1}$，再加末端项 $Y_{\mathcal N}\times(X_{\mathcal N}-Y_{\mathcal N})$。端点差由 (4) 在二阶范数为 $O_\epsilon(c m^{1/3+\epsilon})$。用 (5) 插值，在某个略高于二的固定阶数下仍有此界，可以先将 (4) 的 $\epsilon$ 减半。另一个因子用所需的高阶矩，每个增量为 $O(c\sqrt{m/\mathcal N})$，末端为 $O(c\sqrt m)$。总计二阶代价至多
$C_\epsilon c^2m^{1/3+\epsilon}\sqrt{m\mathcal N}$。
由乘法规则，$A_S$ 是对面积差再扣去上述末端叉积并平移，得到 (6)。没有要求两条折线独立。

## 有序核的位移估计

对 [相邻阶接触](collision.md) 的全部测试有
\[
 \boxed{\displaystyle
 \|(S-I)I_n(h)\|_2\le C_{h,\gamma}\min(1,d)^\gamma,\qquad
 \begin{cases}
 0<\gamma<1,& n=1,2\text{ 或核有光滑对称延拓},\\
 0<\gamma<2/3,& n\ge3\text{ 一般情形}.
 \end{cases}}
 \tag{7}
\]
先设 $d\le1$。一次场由 (4) 立即得到，光滑对称延拓靠截断 Fourier 级数和任意高阶的高斯矩插值。二阶中，颜色对称部分以及反对称部分的零迹余项与 [相邻阶接触](collision.md) 前两阶的证明相同，将时间因子 $|t|^{2/3}$ 换为 $d$。余下只需要 [单自旋接触项](contact.md) 式 (2) 的 $Y_\rho(f)$。

在该文式 (3) 将 $\mathcal T_t,Q(0,t),A(0,t)$ 换成 $S,Q_S,A_S$，完全相同的等式成立，因为只用两条乘法规则和对易性。面积项由 (6) 控制，$11/12<147/160$。置 $q(r)=T_r Q_S$，对有界紧支 $k$ 用 (4)–(5)，以权重 $0<\beta<1$ 插值，有
\[
 \left\|\int k(r)q(r)dr\right\|_{L^{4/(2-\beta)}}
 \le C b^{1-\beta}(c\sqrt m)^\beta
      \|k\|_2^{1-\beta}\|k\|_1^\beta .
\]
前因子至多 $C_\beta d^{1-\beta/2}$，因为 $m$ 上的幂次 $(2/3)(1-\beta)+\beta/2$ 严格小于 $(147/160)(1-\beta/2)$ 且 $\Lambda(m)^C=m^{o(1)}$，这里取充分小的 $\beta$。配高斯因子用 $L^{4/\beta}$。对 $W_r\times q(r)$ 项仍按该文式 (5) 后的二进步函数证明，每个宽度 $l$ 的层在 $d^{1-\beta/2}$ 后有 $l^{\beta/2}$，可以求和。因此 (7) 对二阶成立。

任意阶照 [相邻阶接触](collision.md) 式 (3)–(4) 的直径分层和分离核逼近。在宽度 $l$ 的空间区域缩放回单位时，$c$ 换成 $c/\sqrt l$，$m$ 不变，故 $d$ 换成 $d/l$。乘积的增量估计仍只需有限阶混沌的高阶矩界及插值。于是直径 $l$ 的整层界为
\[
 C_{h,\mu}\min\{l^{(n-1)/2},\ d^\mu l^{n/2-1-\mu}\}.
\]
$n=3$ 可取 $\mu$ 任意接近一，插值至 $d^\gamma$ 后 $l$ 的幂次为
$1-(1+2\mu)\gamma/(2\mu)$，在 $\gamma<2/3$ 时可以取正。$n\ge4$ 直接取 $\gamma<\mu<2/3$，第二项已有正幂。这给 (7)，并由静态范数处理 $d>1$。最后 $5/8<2/3$，对 (3) 各项留出严格余量，再插值至略高于二的概率矩即可用乘积差和 Hölder。由所有 $U_j$ 等距、保测并和 $S$ 对易，得所称一致界。

式 (2)–(3) 允许直接读出带其他时刻有序积分的近邻叉积极限。欲对一个已经有跳跃的有序核所代表的随机变量本身求时间导数，还须研究碰合面随时间的贡献。这里没有把这一项设成零。
