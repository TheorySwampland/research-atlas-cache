# 分撒内胞上按易感率调钟的磁振幅下界

沿用[均匀钟的杀灭总量估计](killed-mass.md)的三维最近邻临界无限自由态、符号和幂尺度可比假设。记 $L=\log\log(10+R)$，$J=u_R^2/R^3$，$W(R)=R^{3/2}q(R)$，$d$ 为原宽窗的归一负四阶。则逐半径有
\[
 J^{39}d^{17}\gtrsim L^{-296},\qquad J^{56}\gtrsim B_R^{17} L^{-296},
 \qquad W(R)\gtrsim(\log R)^{17/78}L^{-148/39}.                       \tag{1}
\]
特别是双侧可比的 $r^{-3/2}(\log r)^\alpha$ 原两点包络强制 $\alpha\ge17/78=0.2179487\ldots$。

**原出口及预选内胞。** 在格胞内积 $\langle v,w\rangle_n=R^{-3}\sum_xv_x w_x$ 下，原协方差 $A=G/u_R$、同格参照 $B=F(\mathcal L)/u_R$。沿用原反射出口的同一 $a=1+J\sqrt\eta$、$b=1+J\eta$ 及 $\lambda=u_l/u_R\asymp\epsilon_0/b$，$a\ge b\ge1$。$I$ 是稀格上半宽 $l$ 的内胞之并，集中于 $Q_{R/30}$ 内，每胞的内源 $f\ge0$ 在远离胞边的中心平台上可取支持在 $Q_{l/8}$，按格胞内积总量一。缩小固定比例只改 $\|f\|_\infty\le C/\lambda$ 和原方差 $\langle f,Af\rangle_n\le C$ 的常数。首次从 $I$ 出来的折叠出口落于 $P=Q_{2R}\setminus I$，其可逐站上盖于 $C a\,\mathbf1_P$，适用于每份确定删域。因而当 $g\ge0$ 是固定外球的有界源，对任何以下非均匀真实清除仍有 $\mathcal A(f,g)\le Ca\langle\mathbf1_P,\mathcal A g\rangle_n$。这一步只用预选出口与删域单调；真实的钟可以在 $I$ 及外源位置运行。[原反射出口 (6)–(8)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/reflected-source-escape-rate.md) · [分撒内胞、确定钟区源及保留根 (7)–(10)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/graded-separator-absorption.md)

**钟的逐点设计。** 选固定 $s_0$ 足够大、$\varepsilon>0$ 足够小和 $T\ge2s_0$。$D_k$ 是最终剂量的对角矩阵，在 $K=Q_{6R}$ 外为零。在 $K$ 令 $j_x=1/k_x$，
\[
 j_x=T^{-1}+\varepsilon\lambda\,\Phi_x+(s_0^{-1}-T^{-1})\omega_x.    \tag{2}
\]
每个内胞放一枚按 $l$ 缩放的光滑泡，值在 $[0,1]$，在中心 $Q_{l/2}$ 恒一，在本胞边界前归零，$\Phi$ 是这些泡之和。$0\le\omega\le1$ 是宏观光滑测试，$1-\omega$ 紧支撑于 $K$ 内；$\omega$ 在 $Q_{2R}$ 恒零，在外球 $\operatorname{supp}\psi$ 及 $K$ 边界附近和外部恒一。可将外球预先选在距 $Q_{2R}$ 固定宏距的 $Q_{4R}$ 中。内胞泡和 $\omega$ 的支撑分开。取 $\varepsilon\le1/(2s_0)$，故 $T^{-1}\le j\le1/s_0$；$P$ 上剂量恰为 $T$，保护平台 $k\le1/(\varepsilon\lambda)$，外势 $\psi$ 所在处剂量恰为 $s_0$。

记 $Q=u_R\Psi(\mathcal L)$ 为参照的全格精度。小胞的数目不进入下式：分离且在本胞内向零光滑收束的各个泡满足 $\|\Phi\|_\infty\le1$、$\|\mathcal L\Phi\|_\infty\le C/l^2$。由 Bernstein 表示和格热半群收缩，
\[
 \|\Psi(\mathcal L)\Phi\|_\infty\le C\Psi(l^{-2}),\qquad
 u_R\Psi(l^{-2})\asymp u_R/u_l=1/\lambda .
\]
对 $\omega$ 同理取 $R$，右侧乘 $u_R$ 后为 $O(1)$。全格常数只产生非负的杀灭项。将 $j$ 按 (2) 在 $K$ 外延拓为 $1/s_0$，因此全格 $Qj\ge-C\varepsilon-C/s_0$。迹精度 $Q_K=B_{KK}^{-1}$ 对应调和外延，外延值由次 Markov 性至多 $1/s_0$，而全格精度非对角项非正，故 $Q_K j\ge(Qj)|_K$。固定 $s_0,\varepsilon$ 使 $(Q_K+D_k)j\ge1/2$。正预解比较遂给，对支撑于 $K$ 的有界 $w$，
\[
 \|D_k (Q_K+D_k)^{-1}w\|_\infty\le2\|w\|_\infty.                      \tag{3}
\]
同一上解在原库只用一枚宏观光滑泡；此处的缩胞高度 $\lambda$ 和直径 $l$ 恰好使其精度仍有统一上界。[原非均匀钟的逆率上解与迹过程比较，在式 (7) 的证明内](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/short-root-shell-return.md) · [谱表示、$F(l^{-2})\asymp u_l$、同格 ridge 的幂精度](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md)

**真实平方跳的误差至多正比于剂量平方。** 以 $C_0=D_k/T$ 为相对钟率，$0\le C_0\le I$，$K$ 外补零。$A_t=(I+tA C_0)^{-1}A$ 为同格原确定 ridge，$M_t$ 是双真空时钟清除的随机余图磁算子，$\mathcal A=E M_T$。所有算子只需作用于固定倍数工作盒。对每一枚确定源 $w$ 置
\[
 w_t=(I+t C_0 A)(I+T C_0 A)^{-1}w
     =w-(T-t)C_0 A_Tw .
\]
在 (3) 中以原 $A_T$ 代参照时，$\|D_k(A_T-B_T)w\|_{2,n}\le R^{-\zeta+o(1)}\|w\|_{2,n}$，由 $D_k^{1/2}$ 共轭的两次预解式以及 $T=R^{o(1)}$。对 $w=\mathbf1_P,g$ 因而有 $\sup_t\|w_t\|_{2,n}\le C$。

写 $Y_t=(M_t-A_t)w_t$。冻结终端的真实磁漂移给出 $dY_t=-M_t C_0Y_t\,dt + d\mathcal M_t\,w_t$，$Y_0=0$，其中 $d\mathcal M_t$ 为补偿跳。$C_0$ 半范数的漂移耗散非负。平方跳率在此半范数中的期望上盖为 $C\Xi\|w_t\|_{2,n}^2$，$\Xi=C_K dL$。原因是响钟率、输出平方范数都只比单位率减少；对有号确定源先取绝对值，原跳的正核由原未清除图四阶与磁腿上盖。在固定公共平移上用 $\sum_x|w_{x+i}w_{x+j}|\le\sum_xw_x^2$，余下的核是扩大固定倍数正平台的 $\mathcal N_R$。初始使用同一个固定工作盒足以容纳所有 $w_t$。故 $E\|C_0^{1/2}Y_t\|_{2,n}^2\le C t\Xi$。冻结终端恒等式恰为
\[
 (A_T-\mathcal A)(w,w)=\int_0^T E\|C_0^{1/2}Y_t\|_{2,n}^2dt
                  \le C T^2\Xi.                                      \tag{4}
\]
这一步对 $C_0$ 的最小正本征值没有依赖。[非均匀钟下的插值漂移、正误差积分、统一平方跳，式 (3) 和 (7) 后](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/short-root-shell-return.md) · [冻结终端原正恒等式 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-free-tangent/work/bulk-mask-increment.md) · [同图正核及逐壳平方预算](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/magnetic-shell-noise.md)

由 (3)，$P$ 上的参照外源势至多 $C/T$。对 $\mathbf1_P,g$ 用 (4) 和正误差的半定 Cauchy，可得
\[
 \mathcal A(f,g)\le C a(T^{-1}+T^2\Xi)+R^{-\zeta+o(1)}.              \tag{5}
\]

**受保护的原根仍有正常数份额。** 令 $x$ 为某胞中心平台内源的任一站，就近对 $y\in x+Q_{\theta l}$ 按 $G(x,y)$ 取权，$\theta$ 固定足够小。原六面反射保留的结论适用于中心 $Q_{l/2}$ 这个保护平台，因为所有 $x$ 与其边界有 $c l$ 距离：磁端权中至少一半的真实 $xy$ 源加真空完整根 $C$ 留在保护平台。具体穿越费用至多 $C(\theta l)^3q(c l)/u_{\theta l}\le C'\theta$，由滑动红外界。另用真实一次访问开源等式
\[
 \sum_{y\in x+Q_{\theta l}}G(x,y)E^{xy,0}|C\cap Q_{l/2}(\mathrm{中心})|
   =\sum_{y\in x+Q_{\theta l},z\in Q_{l/2}(\mathrm{中心})}G(x,z)G(z,y)
   \le C u_l^2.
\]
除以 $u_{\theta l}\gtrsim_\theta u_l$ 后，用 Markov，可同时保留正常数磁权使整根留在保护平台且 $|C|\le C_\theta u_l$。该批根的真钟总费 $\sum_{z\in C}k_z/u_R\le C_\theta u_l/(\varepsilon\lambda u_R)=C_\theta/\varepsilon$。权 $e^{-\sum k_z/u_R}$ 有统一正下盖，对所有胞、$x,R,T$ 共同有效。因此
\[
                         \mathcal A(f,\mathbf1_I)\ge c\lambda.        \tag{6}
\]
[真实留胞六面比较及原磁量，式 (9)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/graded-separator-absorption.md) · [完整源根任意站的一访换源等式，式 (5) 的证明](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/short-root-shell-return.md)

**修正外势所受的固定剂量。** 原有限有号源 $v$ 在 $Q_{7R}$ 满足 $Bv=\psi$，在 $I$ 上 $v\le-c$，其正部支撑于固定外球。取 $v'=v+s_0\psi$。因 $D_k\psi=s_0\psi$ 且 $K\subset Q_{7R}$，有 $(B_Tv')|_K=\psi|_K$。$v'$ 范数一致有界，其正部仍由固定外球的有界源 $g$ 支配。对 $v'$ 使用同一个冻结插值时，$D_k B_Tv'=s_0\psi$ 在整格成立（$K$ 外剂量零且 $\psi$ 支撑在 $K$），故仍有 (4)。原二点与同格参照的算子误差及 $\|f\|_{2,n}\le C/\sqrt\lambda$ 给 $|\langle f,A_T v'\rangle_n|\le R^{-\zeta+o(1)}$。再用 $0\preceq A_T-\mathcal A\preceq A$ 及 $\langle f,Af\rangle_n\le C$，得 $|\mathcal A(f,v')|\le CT\sqrt\Xi+R^{-\zeta+o(1)}$。另一方面，(6) 及 $v'\le g-c\mathbf1_I$ 要求 $\mathcal A(f,v')\le \mathcal A(f,g)-c'\lambda$。结合 (5)，
\[
 c\lambda\le C a/T+C aT^2\Xi+C T\sqrt\Xi+R^{-\zeta+o(1)}.
\]
取 $T=C_1a/\lambda\asymp ab$，$C_1$ 固定充分大。若余下第二项支付则 $\Xi\gtrsim(ab)^{-3}$，若第三项支付则 $\Xi\gtrsim a^{-2}b^{-4}\ge(ab)^{-3}$，因为 $a\ge b$。故
\[
                              \Xi(ab)^3\gtrsim1.                       \tag{7}
\]
[外势有限源、符号及移盒扫回](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/graded-separator-absorption.md)

**振幅指数。** 原反射热端上盖给 $a\le1+CL^4J^{7/8}d^{1/8}$、$b\le1+CL^8J^{3/4}d^{1/4}$。两次项均大于一时，(7) 给 $1\lesssim L^{37}J^{39/8}d^{17/8}$。仅 $a$ 的次项大则 $1\lesssim L^{13}J^{21/8}d^{11/8}$，由 $J\gtrsim1$ 可推出 (1) 首式。$a$ 有界时 $b\le a$ 与 $\Xi\lesssim Ld\to0$ 冲突。最后代入原投影 $d\asymp J/B_R\lesssim1/\log R$ 及 $J\asymp W(R)^2$ 即得 (1)。这些不等式尚容许更大的对数振幅及原场的全高斯聚点。[原全尺度比较、平方预算和端口热上盖，式 (9) 后](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/reflected-source-escape-rate.md)

**确定自由立方出口。** 设 $m_R=\beta_c\sum_{x\in Q_R,y\notin Q_R,\,x\sim y}G^\mathrm{f}_{Q_R}(0,x)$。同一个幂尺度可比假设下，
\[
                 m_R\gtrsim \Xi^{-1/3}
                        \gtrsim(\log R/L)^{1/3}.                      \tag{8}
\]
只取一枚固定比例内胞，其 $\lambda\asymp1$，内源 $f$ 取有界光滑正权。对每个内站在单个平移 $x+Q_R$ 使用普通 Simon–Lieb 出口，不迭代，全部出站位于 $P$。$f$ 有界且出口为平移卷积，统一壳源逐站上盖为 $C m_R\mathbf1_P$。上述 (2)–(6) 全部保持。于是 $c\le Cm_R/T+Cm_RT^2\Xi+CT\sqrt\Xi+R^{-\zeta+o(1)}$。若 $m_R\ge\Xi^{-1/3}$ 已足够，否则 $m_R=R^{o(1)}$，取充分大固定倍数的 $T\asymp\max(1,m_R)$。由于 $\Xi\to0$，该式给 $m_R\gtrsim\Xi^{-1/3}$。此处 $m_R$ 是确定自由立方的物理边界磁量。[原固定立方出口和真实钟控制](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/graded-separator-absorption.md)
