# 用酉共轭平均的谱隙消去规范电荷

这是固定 $m>0$ 下的条件性路线。构造来自本次 `macro` 子代理的思路，本端整理证明及适用范围。谱隙是位置矩阵生成的有限维共轭平均之隙，和 BFSS 的哈密顿量谱隙不同。这里不假设矩阵条目独立。

## 结论

在秩 $n$，对 Hermitian 九元组 $X$，随机选 $U$，以概率 $1/2$ 取 $I$，以各 $1/36$ 取 $e^{\pm i X_j}$。在复矩阵 HS 空间上记
$$
 \Phi_X(Y)=\mathbb E\,U^*Y U,\qquad
 g(X)=1-\|\Phi_X|_{\operatorname{Tr}=0}\|_{2\to2}.
$$
$\Phi_X$ 是自伴正半定收缩，保持单位和迹。记 $\rho$ 为秩 $n$ 全环境中的状态，$\langle H^{\rm amb}_{n,m}\rangle_\rho\le C n^2$，$\langle\mathcal C_n\rangle_\rho\le C n^2 r$，$1\le r\le n$。取 $n^{-1}\le\gamma<1/2$，$d=2\lceil C_*\gamma^{-1}\log(en)\rceil$，$C_*$ 为足够大的绝对常数。定义 $\eta=\Pr_\rho\{g(X)<2\gamma\}$。对正紧区间上的逆温，若 $d r\le n$，则
$$
 \frac{S(\rho)-\beta\operatorname{Tr}\rho H^{\rm amb}_{n,m}
                  -\log Z^s_{n,m}(\beta)}{n^2}
 \le C'\left(\eta+\sqrt{\frac{d r}{n}}\right).
\tag{1}
$$
这里 $C'$ 可依赖 $m$、输入常数和逆温区间。若以 $1-o(1)$ 的概率有固定正的谱隙下界，式 (1)将把[双向秩比较](two-way-rank.md)的范围扩到 $r=o(n/\log n)$。若只知道 $\gamma$ 可以衰减，则判据要求 $\eta=o(1)$ 且 $r\log n=o(n\gamma)$。没有证明实际角块态满足此条件。

## 一次微分和随机字

以下固定 $g(X)\ge\gamma$。用 $a$ 遍历九个无迹空间的实正交方向，$\partial$ 也可为任一实方向。记
$$
 D_a(U)=U^*\partial_a U,\quad B_a=\mathbb E D_a(U),\quad
 Z_a=(1-\Phi_X)^{-1}B_a.
$$
逆只在无迹空间取。$D_a$ 反 Hermitian，$\operatorname{Tr}D_a=0$。由指数的 Duhamel 微分，
$$
 \|D_{\partial}(U)\|_2\le|\partial|,\qquad
 \sum_a D_a^* D_a,\ \sum_a D_a D_a^*\le n I .
\tag{2}
$$
后两式用积分的 Cauchy–Schwarz 和 $\sum_a(t^a)^2=(n-1/n)I$。又 $D(U^{-1})=-UD(U)U^*$，所以
$$
 |\langle B_\partial,Y\rangle|
 \le\tfrac12|\partial|\big(\mathbb E\|Y-U^*YU\|_2^2\big)^{1/2}.
$$
因此线性映射 $\partial\mapsto (1-\Phi)^{-1/2} B_\partial$ 的 HS 到 HS 范数至多常数，$\partial\mapsto Z_\partial$ 的范数至多 $C/\sqrt\gamma$。用实反 Hermitian 正交基对这一映射作矩阵展开，正算符比较及平方和恒等式给
$$
 \sum_a Z_a^*Z_a,\ \sum_a Z_a Z_a^*\le C n I/\gamma.
\tag{3}
$$

独立取 $U_1,\ldots,U_k$，$W_j=U_j\cdots U_1$，$W_0=I$。当 $k\ge\gamma^{-1}\log(en)$ 时有
$$
 \sum_a \mathbb E(\partial_a W_k)^*\partial_a W_k\le C n k I ,
 \qquad
 \sum_a \mathbb E(\partial_a W_k)(\partial_a W_k)^*\le C n k I .
\tag{4}
$$
第二式由逆字对称性得到。第一式的线性 $k$ 依赖需要下面的估计，直接对插入点作三角不等式会损失一个 $k$。

固定单位向量 $v$，取 $\rho_j=\Phi^j(vv^*)$。记
$$
 V=\sum_{j=0}^{k-1}\sum_a\mathbb E
   \|(Z_a-U^*Z_aU)\sqrt{\rho_j}\|_2^2 .
$$
展开平方，以 $\Phi Z_a=Z_a-B_a$ 并望远镜求和，得
$$
 V\le Cn/\gamma+
    2\operatorname{Re}\sum_{j,a}\operatorname{Tr}\rho_j B_a^* Z_a .
\tag{5}
$$
最后一和按逆元配对。令 $R_j=\sqrt{\rho_j}$，$R'_j=U^*R_j U$，以 $U$ 和 $U^{-1}$ 的两项之平均表示每一项，得到
$$
 \tfrac12\mathbb E\left[
 \langle D_a R_j,Z_a R_j\rangle-
 \langle D_a R'_j,(U^*Z_aU)R'_j\rangle\right].
$$
只改变 $Z_a$ 的项由 (2) 和 Cauchy–Schwarz 界为 $C\sqrt{nk V}$。再逐个改变两个 $R_j$ 因子，按 (2)、(3) 合计代价至多
$$
 \frac{Cn}{\sqrt\gamma}\sum_{j<k}\mathbb E\|R_j-R'_j\|_2
 \le Cn\sqrt{k\log n/\gamma}.
$$
为证末步，密度矩阵的相对熵满足
$D(\sigma\Vert\tau)\ge -2\log\operatorname{Tr}\sqrt\sigma\sqrt\tau
\ge\|\sqrt\sigma-\sqrt\tau\|_2^2$，在两者本征基的重叠概率上用标量 Jensen 即得。取 $\sigma=U^*\rho_jU$、$\tau=\rho_{j+1}$ 后平均，相对熵恰是 $S(\rho_{j+1})-S(\rho_j)$。因恒等步概率为一半，$R_j$ 到 $\sqrt{\rho_{j+1}}$ 的平方距离也至多两倍该熵增。三角不等式、熵望远镜和 Cauchy–Schwarz 给上式。由 (5) 解得 $V\le Cnk$。

最后 $W_k^*\partial_a W_k$ 是 $W_j^* D_a(U_{j+1}) W_j$ 的和。以
$D_a(U)-Z_a+U^*Z_aU$ 替代 $D_a$，得到条件均值零的鞅差。它们作用于 $v$ 的平方范数和在期望下由 (2) 和 $V$ 控制。差额望远镜为 $Z_a-W_k^*Z_a W_k$，由 (3) 控制。这给 (4)。

## 等距映射

记长度 $d=2k$ 的所有字为 $w$，值为 $W_d$，概率为 $p_w$。定义
$$
 (F_X Y)_w=\sqrt{np_w}\operatorname{Tr}(W_d^*Y),\qquad
 G_X=F_X^*F_X,\qquad V_X=F_X G_X^{-1/2}.
$$
$F_{g X g^*}(gYg^*)=F_X(Y)$。因 $\|\Phi^k-\operatorname{Tr}(\cdot) I/n\|_{2\to2}\le e^{-\gamma k}$，任意长至少 $k$ 的子字的二阶矩与 Haar 的每个对应项相差至多 $e^{-\gamma k}$（在矩阵单位上展开）。故 $G_X=I+O(n^{-40})$，将 $C_*$ 取大即可。$V_X$ 为等距，且有
$$
 \sum_a(\partial_a V_X)^*\partial_a V_X\le C n d I,\qquad
 V_X^*\partial_a V_X=\operatorname{ad}_{Z_{k,a}}+O(n^{-20}),
 \quad Z_{k,a}=\sum_{j=0}^{k-1}\Phi^j B_a .
\tag{6}
$$

给出误差细节。把 $W_d=W'W''$ 分两半，分别求导。在 $\partial W''$ 项中对 $W'$ 取 Haar 二矩近似，$n\,\mathbb E|\operatorname{Tr}((W'\partial W'')^*Y)|^2$ 的主项为 $\mathbb E\|Y(\partial W'')^*\|_2^2$。另半相反，用 (4) 求和给 $Cnd\|Y\|_2^2$。计算 $F_X^*\partial_a F_X$ 时，对右半即先作用的 $k$ 个插入点，左侧至少 $k$ 个因子可取 Haar 二矩近似。利用 $\partial W=W D_{\rm right}$，相应主项为右乘 $-\Phi^j B_a$，$j$ 从零到 $k-1$。对左半取右侧二矩，用 $\partial W=D_{\rm left}W$ 和 $\mathbb E(\partial U)U^*=-B_a$，得到左乘 $+\Phi^j B_a$。合起来是 (6) 的反 Hermitian 主项。

上述每次二矩替换均为两个矩阵元的乘积求和。具体地，对任意矩阵 $A,B$，把 $n\mathbb E\operatorname{Tr}(W^*A)\overline{\operatorname{Tr}(W^*B)}$ 中的二矩换成 Haar 所致误差不超过 $n^3e^{-\gamma k}\|A\|_2\|B\|_2$，由两个 $n^2$ 项的绝对和即知。固定其余因子后可直接应用此界，单次导数的算符范数至多 $d$。计入两半、所有 $O(n^2)$ 个微分和插入点的求和，只需 $Cn^5(d+1)^2 e^{-\gamma k}$。由 $\gamma\ge n^{-1}$ 可将误差定在 $O(n^{-50})$。于是 $\partial G_X=O(n^{-40})$，在 $I$ 附近对逆平方根用收敛幂级数即得 (6)。对偶空间用复共轭的映射，所有界相同。

## 多指标和热态

在 $\lambda$ 分量使用[同秩比较的等距交织](same-rank.md)，将 $V_\lambda$ 嵌入 $M^{\otimes b}$，$b=\frac12\|\lambda\|_1$。用 $V_X^{\otimes b}$ 处理 $b$ 个矩阵指标，得到等距 $J_\lambda(X)$，对偶版本同理。在 $b\le n^4$ 时
$$
 \sum_a\|\partial_a J_\lambda(X)v\|^2
 \le C \big(nd b+\gamma^{-1}\mathcal C_\lambda+1\big)\|v\|^2 .
\tag{7}
$$
证明时把 $\partial V$ 分成垂直于 $V$ 的像与沿像两项。垂直项在不同位置的像彼此正交，总代价至多 $Cnd b$。沿像的和按 (6) 等于表示 $\lambda$ 上的李代数作用 $d\lambda(Z_{k,a})$ 加算符范数 $O(bn^{-20})$ 的误差，因为所有指标使用同一个 $V$ 和同一个生成元。由 $Z_{k,a}=(I-\Phi^k)Z_a$ 的 HS 映射范数界，平方和至多 $C\mathcal C_\lambda/\gamma$，无需把 $b$ 次导数用三角不等式放大到 $b^2$。

对一般态先按色群平均，能量和 Casimir 不变，熵不减，位置事件不变。再按 $g(X)$ 作二支实乘子分割，好支在 $g\le\gamma$ 时为零，在 $g\ge2\gamma$ 时为一。可取 $\sin\theta,\cos\theta$，$\theta$ 在两阈值间以斜率至多 $C/\gamma$ 从零变到 $\pi/2$。$X\mapsto g(X)$ 在 HS 中一致 Lipschitz，因矩阵指数在实 Hermitian 输入上由 Duhamel 公式控制。故 IMS 代价为 $C/(n\gamma^2)$，相对 $n^2$ 至多 $C/n$。域上可用 Lipschitz 链式法则，$J_\lambda$ 只需在好支支撑上光滑，乘积越过零边界作零延拓。保留两个分支的直和，分支化熵不减，这是先做等距再去掉分支间非对角块。再按表示标签分块，$b>n^4$ 的质量至多 $C r/n^3$，因为 $\mathcal C_\lambda\ge n b$。连同坏支，总丢弃质量 $p\le\eta+C r/n^3$。

不归一的正态 $\sigma$ 的熵记为 $-\operatorname{Tr}\sigma\log\sigma$。迹为 $p$ 的丢弃块对变分值的贡献至多 $p\log(2 Z^{\rm amb})-p\log p$，由 Gibbs 原理且最多有两个分支。固定质量下 $\log Z^{\rm amb}\le C n^2$，$|\log Z^s|\le C n^2$。幸存部分的每个 $\lambda$ 块写成重数态乘 $V_\lambda$ 的最大混态。用等价的交织空间表示该重数态，即用 $\mathscr H\otimes V_\lambda^*$ 内的不变向量空间，把外表示的范数定为通常张量范数。此识别保留重数空间上的能量和位置分布，移去最大混态的熵损失为 $\log\dim V_\lambda\le2 b\log n$ 乘该块质量。

在此交织空间用 $J_\lambda$ 的对偶版作点态等距。其共轭协变性使各分量成为真正的 singlet。所有乘法势，包括完整费米 Yukawa，逐点期望不变。按 (7) 求和，新增梯度部分除以 $2n$ 后至多
$$
 C\big(d\,\langle\mathsf b\rangle+\langle\mathcal C_n\rangle/(n\gamma)+1\big)\le Cdnr .
$$
原总动能为 $O(n^2)$，包括 IMS 误差，由形式下界得出。故保留动能交叉项后的增量至多 $C(dnr+n\sqrt{dnr})$。每个表示的输出副本数至多 $19^{db}$，在这些副本上应用物理 Gibbs 原理时，损失至多 $C d\langle\mathsf b\rangle$。不同表示标签的 Shannon 熵至多 $C\log n+2\log n\langle\mathsf b\rangle$，由 $b\le n^4$ 及每个 $b$ 至多 $n^{2b}$ 个标签得到。平凡表示用恒等映射即可。合并以上各项并用 $dr\le n$ 即证 (1)。

## 对角块的实际适用条件

[双向比较](two-way-rank.md)中升秩态的 Casimir 界已见式 (6)，降秩态可用[旧尝试的角块 Casimir 界](../../20261027-gibbs-confinement/work/corner-gauss-budget.md)式 (17)。后者的物理 Gibbs 位置加权动能由同一 $|X|$ 乘子恒等式得到，且角块坐标是否作统一标量伸缩不影响总生成元。因此当两方向相应输出的坏支概率分别趋零，(1) 和各自原有能量、熵预算就给双向压力比较。

要只改进降秩还可避开对升秩态的谱隙假设，配合[旧单元前向恢复](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md)的单侧相对秩连续性。即使两个方向都成立，也还需要跨倍秩极限机制。

## 一个小秩缺陷

能量有界和物理支撑本身不蕴含固定谱隙。对单位向量 $u\in\mathbb C^n$，令 $P_u=uu^*$，$Q_u$ 为九个矩阵中 $P_u$ 与其补空间之间全部非对角块的实正交投影。取
$$
 A_u=nI+n^2 Q_u,\qquad
 f(X)=C_n\int \exp(-\langle X,A_u X\rangle/2)\,du,
$$
其中 $du$ 是均匀概率，$C_n$ 使 $f$ 归一化。乘费米 Fock 真空得精确 singlet。位置分布是正的高斯混合，每对 $u,v$ 的协方差 $(A_u+A_v)^{-1}\le A_u^{-1}$。故给定该对，$\mathbb E\|Q_u X\|^2\le18(n-1)/(n+n^2)$。以无迹 $P_u-I/n$ 检验 $\Phi$，因 $\|[e^{iX_j},P_u]\|_2\le\|[X_j,P_u]\|_2$，有 $\mathbb E g(X)\le C/n$。

每对高斯的交叉动能除以其重叠及略去系数 $1/(2n)$ 后为 $\operatorname{Tr}(A_u(A_u+A_v)^{-1}A_v)\le\operatorname{Tr}A_u=O(n^3)$，这里的乘积是正的并联和 $A_u-A_u(A_u+A_v)^{-1}A_u$。九个方向在每个条件高斯下独立且协方差至多 $I/n$，故用正双线性平方的协方差单调性得 $\mathbb E\|[X_i,X_j]\|_2^2\le C n$。质量项为 $O_m(n^2)$，Yukawa 均值为零。总能量仍为 $O_m(n^2)$。甚至可以取大固定 $D$ 投影至 $[0,D n^2]$ 后再归一化，因正性和 Markov 不等式，态范数仅改动 $O_m(D^{-1/2})$，坏集仍可有固定正概率。该例没有 Gibbs 最优性，不排除对所需热态成立的更强命题。
