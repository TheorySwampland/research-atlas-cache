# 弱四次信号在精确临界点的保留

## 模型与弱耦合输入

设 \(P\) 为三维最近邻简单游走核，\(K=c^{-1}(I-P)\)，常数 \(c>0\) 固定使 \(K^{-1}(0,0)=1\)。每条无向边只计一次。12.0 的格点作用为

\[
 \tfrac12 x^\mathsf TKx+\sum_z(\lambda x_z^4+\nu x_z^2/2).
\]

因此站间铁磁耦合 \(j_0=1/(6c)>0\)，单站先验为 \(\rho_R(dx)\propto\exp[-\lambda x^4-(c^{-1}+\nu)x^2/2]\,dx\)。固定小 \(u>0\)，取 \(\lambda=u/R\)，质量 \(\nu\) 取 12.0 式 (10) 的值。为避免混淆，下面调整站间耦合 \(j\) 时，**整份 \(\rho_R\) 保持固定**。记 \(j_c(\rho_R)\) 为该先验在标准三维最近邻格上的临界耦合。

取固定非负、非零的光滑紧支撑形状 \(f\)，写 \(M_f(r)=\sum_x f(x/r)x_x\)。下标 \(w\) 表示在 \(j_0\) 的无限体积自由态，\(V_w(f,r)=\langle M_f(r)^2\rangle_w\)。12.0 的输入为

\[
 \chi_w\asymp R^2,\qquad
 V_w(f,R)\asymp_f R^5,\qquad
 -\kappa_{4,w}(M_f(R))\ge c_f u R^{10}.
 \tag{1}
\]

该笔记还给出四个固定、光滑、非负、非零、紧支撑且互相分离的形状 \(f_i\) 上同阶的未归一化负联合四阶累积量下界。小 \(u\) 的许可范围可以依赖所选形状。用到的是平衡态读数，随机量子化的时间尺度不进入比较。[12.0 所用质量与四个分离磁窗，式 (7)、(10)、(12)–(13)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-spde/work/freeze-langevin-response.md) · [Brydges–Fröhlich–Sokal 的骨架不等式](https://doi.org/10.1007/BF01206055)

## 临界点上的四阶比较

有限易感率给 \(j_0\le j_c(\rho_R)\)，用 GS 模型的易感率阈值定义即可。对同一先验、固定非负磁窗，有两个单向比较。

* 二点随 \(j\) 增加，由 Griffiths 不等式给出。
* 未归一化负联合四阶随 \(j\) 增加。先在有限盒用 Griffiths–Simon 的 Ising 束逼近此先验。增加 \(j\) 只增加相邻束间的正键，站内耦合不动。将块磁化展开成非负系数的微观自旋之和，对每项应用 Camia–Jiang–Newman 的四阶单调性。固定两端耦合和有限盒，依次取束矩极限与原标量模型的自由盒极限。这一步对重合站点同样成立。[Griffiths–Simon 逼近，GPPS 命题 3.24](https://arxiv.org/html/2211.00319v2) · [CJN 订正后的定理 1](https://arxiv.org/html/2611.09151v1)

写 \(c_R\) 表示在 \(j_c(\rho_R)\) 的自由态。最近邻反射正性的红外界给二点二次型上界 \(Cj_c(\rho_R)^{-1}(-\Delta_{\rm lat})^{-1}\)，其中常数只与拉普拉斯的约定有关。可从阈值下方的自由态单调取极限，此处无需给零频常数模加一笔方差。对四次模型，精确临界点也已知无自发磁化。三维游走 Green 核至多为 \(C/(1+|x|)\)，故 \(V_{c_R}(f,R)\le C_fR^5\)，常数对 \(R\) 一致，因为 \(j_c(\rho_R)\ge j_0>0\)。[经典红外界](https://math.caltech.edu/SimonPapers/65.pdf) · [四次模型临界点与零磁化，GPPS 定理 1.3](https://arxiv.org/html/2211.00319v2#S1.SS3)

于是 \(V_{c_R}(f,R)\asymp_f R^5\)，而 (1) 的分子下界全部保留。对单窗及四个分离窗分别得到

\[
 D_{c_R}(f,R):=
 \frac{-\kappa_{4,c_R}(M_f(R))}{V_{c_R}(f,R)^2}\ge c'_f u,\qquad
 \frac{-\kappa_{c_R}(M_{f_1}(R),\ldots,M_{f_4}(R))}
 {\prod_{i=1}^4\sqrt{V_{c_R}(f_i,R)}}\ge c'_{\boldsymbol f}u .
 \tag{2}
\]

各 \(R\) 用自己的临界 Gibbs 律。场 \(\Phi_R(f)=R^{-5/2}M_f(R)\) 在 \(\mathcal S'\) 中紧。具体地，红外界给 \(E|\Phi_R(f)|^2\le C p_6(f)^2\)，其中 \(p_6(f)=\sup_z(1+|z|)^6|f(z)|\)。对格点二重和，距离 \(\le R\) 的 Green 核行和至多 \(CR^2\)，其外核至多 \(C/R\)，而格点源的绝对和至多 \(C R^3p_6(f)\)。该一致二次型界给特征泛函在核空间 \(\mathcal S\) 上的一致等度连续性。GHS 的次高斯磁矩界对正源成立，有号源的偶矩由绝对值包络控制，所以全部固定矩一致可积。于是场的每个聚点都有 (2) 的非零分离四点。这个结论的量词是 \(R\to\infty,\lambda=u/R\)。固定一个正 \(\lambda\) 后再令 \(R\to\infty\) 是另一个红外问题。(2) 的传递用的是线性磁化，符号磁化在近临界弱端有其单独的估计。

## 反泡图在整族中的形式

取任意有限零场铁磁两体图，单站先验正比于 \(e^{-\lambda x^4-a x^2}\)，其中 \(\lambda>0\)。对非负源 \(f\) 和辅助站权 \(w\ge0\) 写 \(M=f\cdot x,\ G_{xy}=\langle x_x x_y\rangle,\ F=Gf\)。从 12.1 有限 Ising 图的反泡图工作引理可推出

\[
 -\kappa_4(M)\ \ge\ \frac19\,
 \frac{(\sum_x w_x F_x^2)^2}
 {\displaystyle\sum_{xy}w_x w_y G_{xy}^2+
             (12\lambda)^{-1}\sum_x w_x^2}.
 \tag{3}
\]

取 GPPS 的等权 \(N\) 自旋逼近 \(Y_x=c_N\sum_i\sigma_{xi}\)，\(c_N=(12\lambda)^{-1/4}N^{-3/4}\)，写 \(A=Nc_N\)。分母系数随场单位一起变换。微观辅助站权取 \(a_{xi}=w_x A^2/N\)。每束内的置换对称性给 \(E[\sigma_{xi}M]=F_x/A\)，分子在每个有限 \(N\) 已经恰为所需的平方，此时 \(M=f\cdot Y\) 且 \(F=G^{(N)}f\)。

对于不同束，任两特定微观自旋的二点等于 \(G^{(N)}_{xy}/A^2\)。同束两微观下标独立均匀抽取时，二点随机取 \(1\)（概率 \(1/N\)）和同束异点相关（概率 \(1-1/N\)），其均值为 \(G^{(N)}_{xx}/A^2\)。因此微观分母精确等于

\[
 \sum_{xy}w_xw_y (G^{(N)}_{xy})^2+
 \sum_x w_x^2\frac{(A^2-G^{(N)}_{xx})^2}{N-1}.
 \tag{4}
\]

在固定有限体积令 \(N\to\infty\)。对角二点收敛且 \(A^4/N=1/(12\lambda)\)，(4) 给出 (3)。对固定支撑的 \(w,f\) 可再作自由边界耗尽。这个推导也允许各站有不同四次系数，采用相应的 \(c_{N,x}\) 后对角加项改为 \(\sum_x w_x^2/(12\lambda_x)\)。[12.1 有限图反泡图，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [GPPS 的 \(c_N\) 约定，式 (3.4)](https://arxiv.org/html/2211.00319v2)

对平台宽窗，取 \(w\) 为内侧固定比例盒的指标，正性、MMS 的固定倍距比较与平移不变性给 \(F_x\gtrsim\chi_R\)、\(V\asymp R^3\chi_R\)。故 (3) 给 \(D_R\gtrsim (\chi_R^2/R^3)/(B_{CR}+1/(12\lambda))\)。在弱临界列，\(\chi_R\asymp R^2\)、\(B_{CR}\le C R\)，又得 \(D_R\gtrsim u/(1+C u)\)。这是对单窗的第二种推导，使用了仓内的反泡图引理。分离窗的结论用 (2)。随单站变硬，对角加项减小，红外平方泡仍完整保留。

## 两个半径上的检验

取 \(1\ll r\le R\)。12.0 式 (7) 将弱端近临界协方差二次型从下控制为 \((1-Cu^2)(K+L^{-2})^{-1}\)，其中 \(L=\sqrt{\chi_w}\asymp R\)。半径 \(r\) 的固定正平台在这个三维有质量游走核下给方差 \(\gtrsim r^5\)，例如保留内窗、距离 \(O(r)\) 和时间 \(O(r^2)\)。沿前述二点单调性和临界红外上界，得到

\[
 c_f r^5\le V_{c_R}(f,r)\le C_f r^5 .
 \tag{5}
\]

这一估计已经能在固定的连续测试上分辨两种标度。取 \(f_\delta(z)=f(z/\delta)\)，先固定 \(0<\delta<1\) 再令 \(R\to\infty\)。在弱临界列，\(V(f,\delta R)/V(f,R)\) 介于 \(c\delta^5\) 与 \(C\delta^5\) 之间，常数与 \(\delta\) 无关。若 #13 中 \(\Delta_\sigma>1/2\) 的标度结论成立，同一个比值在原模型趋于 \(\delta^{6-2\Delta_\sigma}\)。因 \(6-2\Delta_\sigma<5\)，可以先选一枚足够小的固定 \(\delta\)，使该值严格超过 \(C\delta^5\)。每个 \(R\) 的场振幅在比值中精确相消。故微扰窗虽然有正的分离四点，却无法同时复现 #13 指定的磁化标度。对于不预设齐次性的任意原场子列，这一辨别依赖的指数前提仍待证明。[#13 的尺度归一和矩收敛要求](../../../problem.md)

对硬模型，若所有方差归一化场子列极限均高斯，12.1 推得全尾轴向二点 \(q(r)=r^{-3/2+o(1)}\)。MMS 与对固定正形状求和给 \(V_I(f,r)=r^{9/2+o(1)}\)。于是对 \(r=\lfloor R^\theta\rfloor\)、固定 \(0<\theta<1\)，

\[
 \frac{V_I(f,R)/V_I(f,r)}{V_{c_R}(f,R)/V_{c_R}(f,r)}
       = R^{-(1-\theta)/2+o(1)} .
 \tag{6}
\]

若在一列尺度上能把左边从下控制到 \(R^{-(1-\theta)/2+\varepsilon}\)，固定 \(\varepsilon>0\)，便能排除全高斯。弱端只承担分母的标定，分子仍需真正的硬模型输入。该检验使用随 \(R\) 缩小的相对尺度，两模型在固定连续测试上的弱收敛本身并不给这种比较。[12.1 的全高斯必要条件，式 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

## 固定站间耦合的临界族

统一场单位，使站间耦合固定为 \(j_0\)，单站密度写作 \(\exp[-\lambda x^4-a x^2]\)。每个 \(\lambda>0\) 可选临界质量 \(a_*(\lambda)\)。具体地，以 \(\chi=\infty\) 的质量集合的上端点定义 \(a_*\)。大正质量给有限易感率。大负质量时，断开站间键的单站方差趋于无穷，由 GKS 它是有耦合时单站方差的下界，而所有有限易感率态的红外上界是 \(C/j_0\)。故 \(a_*\) 有限。12.0 已证 \(1/\chi\) 关于 \(2a-c^{-1}\) 非减且 1-Lipschitz，故 \(\chi(a_*)=\infty\)。从 \(a>a_*\) 降到 \(a_*\) 时，自由矩可先在有限盒用连续性，再交换两个单调极限。红外方差上界因此保持，排除自发磁化，因为有序自由态的方差含有 \(m_+^2(\sum f)^2\) 一项。结合固定先验的相变锐性，\(j_0\) 正是该先验的临界耦合。[12.0 的质量与易感率比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-spde/work/freeze-langevin-response.md#prescribing-a-finite-soft-susceptibility) · [GPPS 关于临界阈值的定义、唯一性和长程序](https://arxiv.org/html/2211.00319v2#S1.SS3)

对给定 \(\lambda\) 和 \(1\ll r\le u_0/\lambda\)，取 12.0 式 (10) 在 \(r\) 的质量，\(u_0>0\) 取固定小数。它有有限易感率，故质量高于 \(a_*\)。降低 \(a\) 在固定 \(\lambda\) 的等权 GS 逼近中只增强站内正键，场单位 \(c_N\) 及站间键都保持不动。CJN 与 GKS 原样传递负四阶和方差下界。由 (1) 的同一证明及红外上界，在同一临界模型里**同时**有

\[
 V_*(f,r)\asymp_f r^5,\qquad D_*(f,r)\ge c_f\lambda r
 \quad (1\ll r\le u_0/\lambda).
 \tag{7}
\]

对固定形状常数独立于这些 \(r,\lambda\)。四个固定分离磁窗也有 (7) 的相应四阶下界。其他满足 \(j_c(\lambda,a)=j_0\) 的质量也有同一估计，因为临界易感率为无穷，故其 \(a\le a_*\)，而临界红外上界相同。强双井端也可用这个固定站间耦合来写。在先验 \(\exp[-h(y^2-1)^2]\) 的临界态置 \(x=s_h y,\ s_h^2=j_c(h)/j_0\)，则 \(\lambda=h/s_h^4\asymp h,\ a=-2h/s_h^2\)。这个常数换元保留所有方差归一的磁化读数。[同族强双井的磁化比较](bundle-comparison.md#两端都靠近束内平均场临界点)

令 \(U_R=\lambda_R R\)。若某列上 \(U_R\le M<\infty\)，取固定 \(\delta_0>0\) 充分小，使 \(M\delta_0<u_0/2\)。在正平台内平移放入一个半径 \(\delta_0 R\) 的小磁窗，(7) 与二点正性给 \(V_*(f,R)\gtrsim_{M,f}R^5\)，红外界给反向估计。于是对每个固定 \(0<\delta\le\delta_0\)，方差比均为 \(\asymp_{M,f}\delta^5\)，比较常数独立于 \(\delta\)。前述固定测试辨别由此排除**任何有界 \(U_R\) 子列**与 #13 所要求的异常磁化标度相同。要得到该标度，此固定站间耦合的四次族必须走到 \(U_R\to\infty\)。

沿 \(\lambda\downarrow0\) 可以给超出微扰窗口后的损失一个界。取 \(r_0=\lfloor u_0/\lambda\rfloor\)。由 (7)、平移不变性和 MMS 的固定倍距比较，\(\chi_{r_0}\gtrsim r_0^2\)。Cauchy–Schwarz 随即给 \(B_{r_0}\ge\chi_{r_0}^2/|Q_{r_0}|\gtrsim r_0\)。因此在整个 \(R\ge r_0\) 段，式 (3) 分母里的 \(1/(12\lambda)\) 均可吸收到普通平方泡 \(B_{CR}\) 里。在这个尺度以上，修改版和硬 Ising 需要控制同一个两点组合 \(\chi_R^2/(R^3B_{CR})\)，各用自己的临界二点。

要从已有估计得到显式下界，用 \(\chi_{CR}\lesssim\chi_R\)，并以 \(\ell\asymp\sqrt{\chi_{CR}}\) 分割 \(B_{CR}\)。近处用临界点态的 \(G(x)\le C/(1+|x|)\) 得平方和至多 \(C\ell\)，远处用 \(G(x)^2\le C G(x)/\ell\)。这样 \(B_{CR}\lesssim\sqrt{\chi_R}\)。故对一个固定正平台磁窗，

\[
 D_*(f,R)\ \ge\ c_f\left(\frac{\sqrt{\chi_R}}{R}\right)^3
       \ \ge\ c'_f U_R^{-3}
 \quad (R\ge r_0,\ \lambda\downarrow0).
 \tag{8}
\]

这里使用 12.1 的有限图反泡图工作引理。比如 \(U_R=\log\log R\) 已离开所有有界窗口，这条下界仍只以 \((\log\log R)^{-3}\) 消失。它控制一个宽窗的 Binder 缺口。在逼近原模型的列上取得与 \(R\) 无关的正下界，或建立足以传回这一个读数的误差界，仍是实际缺口。
