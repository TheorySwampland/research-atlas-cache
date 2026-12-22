# 带完整中心方向的法向坐标

本节使用旧单元的[全局最近点](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/fixed-spectator-reach.md)、[水平行列式](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/spectator-horizontal-jacobian.md)与[法向标架](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/normal-screen-frame.md)。给出适用于完整 Hermitian 空间的短证和新用到的高斯微分估计。$n=p+q$，空间方向总数为九，$C=(X,Y)$，$X$ 为前三个内部矩阵。此处 $B$ 是[辅助三元组](code.md)补六个零。记 $H_*=s^4$，只在前三方向的矩形最小奇异值及辅助伴随最小非平凡奇异值都大于 $H_*$ 的开集上工作。

## 底流形和唯一性

在 $D=C\oplus B$ 处取 $\mathcal A$ 为九个任意 Hermitian 左上角块，$\mathfrak m$ 为跨块反 Hermitian 矩阵与右下 $\mathfrak{su}(q)$ 的正交和，$P_\mathcal A$ 为正交投影。令
$$
 O_D K=([K,D_i])_i,\quad K\in\mathfrak m,\qquad
 \Gamma=O_D^*O_D\ge H_*^2 I.
$$
所有位置及李代数都用实 HS 度量，跨块在上下两处同时计入。所有 $D$ 的酉共轭的切空间为 $\mathcal A\oplus O_D\mathfrak m$。由矩形隙和辅助伴随隙，$D$ 的辅助嵌入由交织方程 $D_i V=V B_i$ 加 $V^*V=I$ 唯一确定到标量相位。因此参数的唯一冗余是 $U(p)\times U(1)$ 的右作用，前者在 $C$ 上按共轭改变坐标。局部满秩和这个唯一性给出嵌入。具体地，若像收敛到一个规则点，表示它的酉矩阵可取收敛子列，$C$ 因 HS 有界也可取收敛子列，极限表示与给定点等价，故逆映射连续。

写 $\eta$ 为法向量，$a=\max_i\|\eta_i\|$。法向条件为 $\eta_{pp}=0$ 以及
$$
 \sum_i(C_i R_i-R_iB_i)=0,\qquad
 \sum_i [B_i,T_i]=0,\qquad
 R_i=\eta_{pq,i},\quad T_i=\eta_{qq,i}.
$$
对任意 $D'=U(C'\oplus B)U^*$，有
$$
 |\langle\eta,D'-D\rangle|\le
        12 a\,\|D'-D\|_2^2/H_* .
\tag{1}
$$
事实上令 $W=DU-U(C'\oplus B)$，$Q=|W|^2$，$E$ 为右下块标准嵌入，调 $U$ 的右下列相位使 $\operatorname{Tr}U_{qq}$ 实非负。由 $W E$ 两块的隙，
$$
 Q\ge H_*^2\left(\|U_{pq}\|_2^2+
       \|U_{qq}-q^{-1}\operatorname{Tr}(U_{qq})I\|_2^2\right).
$$
括号恰为 $q(1-(\operatorname{Tr}U_{qq}/q)^2)$，从而 $\|(U^*-I)E\|_2^2\le2Q/H_*^2$。配对 $\eta$ 与弦差，只需把 $(2R_i,T_i)$ 按列叠起，与 $-W E-W(U^*-I)E$ 作实 HS 配对。第一项由法向条件消失，第二项用每个叠列的算符范数 $\le\sqrt5\,a$ 和 Cauchy–Schwarz 即得 (1)。

所以 $a<H_*/48$ 时 $D$ 为唯一最近点，法向加法全局单射。在弦差中取二阶变化，形算符 $S_\eta$ 满足 $\|S_\eta\|\le24a/H_*<1/2$。将法向丛切向量写成底部变化 $\xi$ 与法向联络下的垂直变化 $\zeta$，法向加法的微分为
$$
 (\xi,\zeta)\mapsto (I-S_\eta)\xi+\zeta .
\tag{2}
$$
这是把沿底流形平行移动的法向量的导数投影到切空间得到的，具体为 $\dot\eta=-S_\eta\xi$。由逆函数定理得到开管中的光滑坐标。实 Lebesgue 体积在代表元处为
$$
 c_{p,q}\, dC\,d\bar U\,d\eta\, \mathcal J,\qquad
 \mathcal J=(\det\Gamma)^{1/2}\det(I-S_\eta).
\tag{3}
$$
$d\bar U$ 是酉商空间的概率测度。选择代表元截面时，其导数的 $\mathfrak u(p)$ 部分只加内部切向分量，可作三角消元，$U(1)$ 部分在底点不动。法向标架的联络也只形成同类三角项，故 (3) 中只有两个 Gram 因子。$c_{p,q}$ 仅是常数。

## 密度的梯度

在管内有
$$
 |\nabla^h\log\mathcal J|+|\nabla^v\log\mathcal J|
 \le C n^{3/2}/H_* .
\tag{4}
$$
上标 $h,v$ 指底流形度量下水平导数和法向平直导数。写 $U_0=O_D\Gamma^{-1/2}$，$W_0=O_\eta\Gamma^{-1/2}$。在 $\mathcal A\oplus\mathfrak m$ 的正交标架中，
$$
 S_\eta=
 \begin{pmatrix}0&-P_\mathcal A W_0\\
        -W_0^*|_{\mathcal A}&-U_0^*W_0\end{pmatrix}.
$$
对曲线 $e^{rK}(D+rA)e^{-rK}$ 的二阶导数与 $\eta$ 配对即得此式，轨道块的对称性来自 $[K,K']$ 产生的切向量与 $\eta$ 正交。因此取 Schur 补给
$$
 \mathcal J=\det \mathcal P/(\det\Gamma)^{1/2},\qquad
 \mathcal P=\Gamma+\operatorname{sym}(O_D^* O_\eta)
                         -O_\eta^*P_\mathcal A O_\eta
 \ \ge\ \Gamma/2 .
$$
末个不等式由 $I-S_\eta\ge I/2$ 在固定第二分量时取第一分量的极小值得到。把这两个行列式看成底点和法向量的自由光滑函数。对任意单位 HS 方向 $H$，$\|O_H\|_{\rm HS}\le C\sqrt n$，因将定义域扩大到全 $\mathfrak u(n)$ 后，平方和为 $2n$ 乘各 $H_i$ 去迹部分 HS 平方和。微分所得各个迹是常数倍的
$$
 \operatorname{Tr}\big(\mathcal P^{-1} O_H^* V\big),
 \qquad V=O_D,\ O_\eta\text{ 或 }P_\mathcal A O_\eta ,
$$
或 $\mathcal P$ 换成 $\Gamma$。有 $\|V\Gamma^{-1/2}\|\le 1+6a/H_*$，$\|\mathcal P^{-1/2}\|_{\rm HS}\le C n/H_*$。以 $O_H$ 与 $V\mathcal P^{-1}$ 的 HS 范数之积估计，得到 (4) 的自由微分界。

实际水平变化 $\xi=A+O_DK$ 取随动块标架，两自变量导数为
$$
 A,\qquad -S_\eta\xi-[K,\eta].
\tag{5}
$$
$\|K\|_2\le|\xi|/H_*$，故两者范数和 $\le C|\xi|$。这给出 (4) 的水平部分，垂直部分直接成立。对纯轨道方向，(5) 第二项还等于 $-P_N[K,\eta]$，$P_N$ 为总法向投影。可由对随轨道转动的法向量求导，得到 $P_T[K,\eta]=-S_\eta O_DK$。

## 只用前三个坐标的标架

取 $W=M_{p,q}(\mathbb C)$，$L:W\to W^3$ 定义为 $(X_i Z-ZB_i)_{i=1}^3$。存在光滑酉对应
$$
 V(X):W^2\ \longrightarrow\ \ker L^*\subset W^3
$$
按跨块补六个零后坐落在总跨块法向空间。它与剩余 $U(p)\times U(1)$ 协变，严格只依赖 $X$。在最小奇异值 $\ge H_*$ 的区域有
$$
 \|dV[H]\|\le C |H|/H_*,
 \qquad
 \|d^2 V[H,H']\|\le C |H|\,|H'|/H_*^2 .
\tag{6}
$$
这里标架范数是两矩形 HS 空间间的算符范数。

证明沿用旧法向标架的虚数路径。以 $J_3$ 表示第三方向嵌入，令 $N_u=L+\mathrm i u J_3$。由于 $L_3$ 自伴，$N_u^*N_u=L^*L+u^2 I$。置
$$
 D_u=(N_u^*N_u)^{-1}N_u^*,\quad
 P_u=N_u D_u,\quad T'_u=[P'_u,P_u]T_u,\quad T_0=I.
$$
$P_u$ 为正交投影，$T_u$ 酉，$T_uP_0T_u^*=P_u$。无穷远的 $P_u$ 趋于第三方向投影，导数范数为 $O(\|L\|/u^2)$，从 $N_u/u$ 的投影微分可见。因此 $T_\infty^*$ 对前两方向的限制给 $V$，且构造具所述协变性。

记 $\ell_u=\sqrt{H_*^2+u^2}$。对 $N_u$ 的变化 $F$，有
$$
 \delta P_u=(1-P_u)F D_u+D_u^* F^*(1-P_u),\qquad
 \delta D_u=-D_u F D_u+(N_u^*N_u)^{-1}F^*(1-P_u).
$$
$\|D_u\|\le1/\ell_u$。用 $F=\mathrm i J_3$ 后再对 $L$ 变化，可见 $[P'_u,P_u]$ 的一次微分为固定有限项之和，每项是
$$
 A_u\,dL[H]\,B_u\quad\text{或}\quad
 A_u\,dL[H]^*\,B_u,\qquad
 \|A_u\|\,\|B_u\|\le C/\ell_u^2 .
\tag{7}
$$
二次微分范数至多 $C|H|\,|H'|/\ell_u^3$，再用同式一次即可，逆 Gram 的微分也可用 $(N_u^*N_u)^{-1}=D_u D_u^*$。对酉传播作 Duhamel 积分，(7) 两侧仅多酉因子，二次微分还含两个一阶积分的乘积。由此得 (6)。

## 高斯方向的微分

设 $\zeta$ 是矩形三元组中的中心实高斯，允许奇异，其实协方差至多 $\sigma^2 I/p$。定义
$$
 \mathcal D_X(\zeta)=
 \sup_{|H|=1}\|(dV[H])^*\zeta\|_2 .
$$
有以下两个与 $X$ 的幅度无关的界，
$$
 \mathbb E\,\max_i\|\zeta_i\|\le C\sigma,\qquad
 \mathbb E\,\mathcal D_X(\zeta)\le C\sigma/H_* .
\tag{8}
$$
第一式对任意固定的双单位向量，矩阵元实、虚部方差至多 $\sigma^2/p$，再用双球面定精度网、积分尾界及 $q\le p$。对 Hermitian $n\times n$ 矩阵也同样成立，因 $n\le2p$。

对第二式，在 $dV^*$ 的积分表示 (7) 中，将靠近 $\zeta$ 的固定算子移入高斯，协方差的平方根至多多乘该算子的范数。中间的 $dL[H]$ 为 $Z\mapsto(H_i Z)_i$，伴随为 $(Z_i)\mapsto\sum H_i Z_i$。二者作用后取 $|H|=1$ 的上确界，均至多为输入各矩形矩阵最大算符范数的常数倍。对这个上确界应用第一式，再乘另一侧算子的范数，积分上界为 $C\sigma\int_0^\infty \ell_u^{-2}du$。这证明 (8)，没有对任意 HS 酉要求它保持矩阵算符范数。
