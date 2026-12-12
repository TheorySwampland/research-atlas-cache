# 低秩转移与有序约化逆链

设 $N=8k+2$，$n=N/2$，$D=2^{n-1}$，$M=\binom N4$。[题面](../../problem.md)正宇称块上的四次方向为 $Q_e=-\gamma_e$，下标集按递增次序相乘。这里给出两个确定性估计。第一项控制任意低秩子空间的四次转移量，第二项控制经过核外约化逆传播、有指定次序的乘积。两项均不要求谱隙下界，均不能单独推出中心密度有限。

## 任意低秩子空间

令 $S_4(X)=M^{-1}\sum_e Q_e X Q_e$，$\operatorname{Tr}$ 为未归一化迹。对任意秩 $r\ge1$ 的正交投影 $P$，

$$
0\le\frac{\operatorname{Tr}P S_4(P)}r
=\frac{1}{Mr}\sum_e\|P Q_e P\|_2^2
\le C\frac{(1+\log r)^2}{N^2}.
\tag{1}
$$

这里 $\|\cdot\|_2$ 是 Hilbert–Schmidt 范数，$\|\cdot\|_1$ 是迹范数。该界允许事后根据样本选取 $P$，例如任意 $r$ 个能级的谱投影。对两个非零矩阵 $U,V$，记

$$
R_U=\|U\|_1^2/\|U\|_2^2,\qquad
L_U=\log(2\sqrt 2 R_U),\qquad
b_N(L)=\frac{16N^2(L^2+2L+2)+(6N-8)4N(L+1)+3N(N-2)}
{N(N-1)(N-2)(N-3)} .
$$

更一般地，

$$
\left|\operatorname{Tr}U^* S_4(V)\right|
\le \|U\|_2\|V\|_2\sqrt{b_N(L_U)b_N(L_V)}.
\tag{2}
$$

由于 $1\le R_U\le\operatorname{rank}U$ 且投影取等号，(2) 蕴含 (1)。

### 部分转置

将正宇称矩阵在负宇称块上补零，嵌入完整空间 $\mathcal H$。嵌入保持两个范数，且与所有偶次单项式的共轭相容。固定正交归一基，约定 $\operatorname{vec}(U)=\sum_{a,b}U_{ab} e_a\otimes\overline{e_b}$，于是 $A\otimes\overline B$ 表示 $U\mapsto AUB^*$。在 $\mathcal H\otimes\overline{\mathcal H}$ 中令

$$
B_i=\gamma_i\otimes\overline{\gamma_i},\qquad X=\sum_i B_i .
$$

$B_i$ 是两两对易的 Hermitian 对合。计算中使用整个空间，因为单个 $\gamma_i$ 会交换宇称。记第二因子的部分转置为 $\mathrm{PT}$，在固定基下按普通矩阵转置定义。对实数 $s$，展开 $\prod_i(\cosh s\,I+\sinh s\, B_i)$。含 $j$ 个不同指标的项在第二因子转置后变成逆序的 $\gamma$ 乘积，重新排序带来 $(-1)^{j(j-1)/2}$。此符号等于 $\Re[(1-i)i^j]$。各 $\gamma_i\otimes\gamma_i$ 两两对易且 Hermitian，故有

$$
(e^{sX})^{\mathrm{PT}}
=\Re\left[(1-i)\prod_i(\cosh s\,I+i\sinh s\,\gamma_i\otimes\gamma_i)\right].
$$

此处 $\Re A=(A+A^*)/2$。括号内每一矩阵因子的范数均为 $\cosh(2s)^{1/2}$。由 $\cosh t\le e^{t^2/2}$ 得

$$
\|(e^{sX})^{\mathrm{PT}}\|_{\rm op}
\le \sqrt2\cosh(2s)^{N/2}\le \sqrt2 e^{Ns^2}.
$$

令 $F=\operatorname{vec}(U)/\|U\|_2$。若 $d_j$ 为 $U$ 的非零奇异值除以 $\|U\|_2$，则 $FF^*$ 的部分转置的非零特征值为各 $d_j^2$ 和各 $\pm d_jd_k$（$j<k$）。这是在 Schmidt 基中逐个看对角坐标及由 $(j,k),(k,j)$ 张成的二维块所得，局部酉换基在转置因子上变为共轭酉换基，不影响谱。于是 $\|(FF^*)^{\mathrm{PT}}\|_1=(\sum_jd_j)^2=R_U$。由部分转置保持迹配对，

$$
\langle F,e^{sX}F\rangle
=\operatorname{Tr}[(FF^*)^{\mathrm{PT}}(e^{sX})^{\mathrm{PT}}]
\le\sqrt2 R_U e^{Ns^2}.
$$

对 $F$ 给出的 $X$ 的谱分布，两侧分别取 $s=\pm t/(2N)$，得

$$
\Pr_F(|X|\ge t)\le \min(1,2\sqrt2 R_U e^{-t^2/(4N)})\quad(t\ge0).
\tag{3}
$$

### 通道矩

由 (3)，$X^2/(4N)$ 的谱分布尾部不超过 $L_U$ 加单位均值指数变量的尾部。因此

$$
\langle F,X^2F\rangle\le4N(L_U+1),\qquad
\langle F,X^4F\rangle\le16N^2(L_U^2+2L_U+2).
$$

在 $B_i$ 的共同特征基中它们只是 $N$ 个符号，四个互异符号乘积的平均值可由 Newton 恒等式求出。还原为算子即

$$
\widehat S_4=
\frac{X^4-(6N-8)X^2+3N(N-2)I}{N(N-1)(N-2)(N-3)}.
$$

$\widehat S_4$ 是 $S_4$ 在完整空间向量化下的作用。右端为偶次多项式，因而保持正宇称矩阵的嵌入。按标量多项式取绝对值得 $\langle F,|\widehat S_4| F\rangle\le b_N(L_U)$。对自伴算子 $\widehat S_4$ 以 $|\widehat S_4|$ 作权的 Cauchy–Schwarz 不等式给出 (2)。特例 (1) 的左端非负可直接从压缩平方和看出。

(1) 控制稳态系数方向噪声在一个指定谱子空间内的平均强度。即使 $r=1$，上界也只有多项式精度，未给出候选均值间距量级的转移下界。

## 正宇称块上的有序乘积

令 $\mathcal S$ 为正宇称块上四次方向的复线性张成空间。以下所有维数都取复维数。设 $H$ 为该块上任一有非零核 $K$ 的 Hermitian 矩阵，$P$ 为核投影，$R$ 在 $K^\perp$ 上等于 $H$ 的逆，在 $K$ 上等于零。取复线性子空间 $\mathcal T\subseteq\mathcal S$。下面两种情形下均存在某个长度 $j$ 和 $A_1,\ldots,A_j\in\mathcal T$ 使

$$
P A_j R A_{j-1} R\cdots R A_1 P\ne0
\tag{4}
$$

其中 $j=1$ 时规定左端为 $P A_1 P$。长度分别满足以下上界。

* 若 $\mathcal T=\mathcal S$，可取 $j\le\lceil(n-1)/4\rceil=k$。
* 若 $\operatorname{codim}_{\mathcal S}\mathcal T<n-2$，可取 $j\le\lceil(n-1)/2\rceil=2k$。

若 $\mathcal T$ 是实 Hermitian 方向空间的复化，多线性展开表明 (4) 中可用原实方向。若 $H$ 就是四次 Hamiltonian，且 $P\mathcal T P=0$，则 $j\ge2$。

### 子空间扩张

令 $b_m(a)$ 为 $m$ 维二进制立方体中 $a$ 个点的闭邻域最小大小，邻域包含原点集，邻接关系为 Hamming 距离一。用 $b_m^{\circ d}$ 表示迭代 $d$ 次。对任意非零复子空间 $U$，记 $\mathcal T U=\operatorname{span}\{Au:A\in\mathcal T,\ u\in U\}$。上述两个条件分别给出

$$
\dim\mathcal T U\ \ge\ b_{n-1}^{\circ d}(\dim U),\qquad
d=4\ \text{或}\ 2 .
\tag{5}
$$

在正宇称 Fock 基中，以 $n$ 位偶重量字作标号。删除末位与 $(n-1)$ 维立方体一一对应。删位后若距离不超过偶数 $d$，则补回宇称位后的距离仍不超过 $d$，因为奇距离最多加一，偶距离不变。

每个位置有两个定向翻转 $C_i^+,C_i^-$，分别是将 $0$ 变 $1$ 和将 $1$ 变 $0$ 的产生、湮灭算子。它们是同一位置的两个 Majorana 的复线性组合，在不允许的源字上为零。在完整空间中取对角变换

$$
D_t |s\rangle=t^{\sum_i 3^{i-1}s_i}|s\rangle,\qquad t>0 .
$$

它保持宇称，并以共轭把 $C_i^\pm$ 分别乘以 $t^{\pm3^{i-1}}$。所有四次单项式在正宇称块上线性无关，因为不同两项的乘积为次数在二到八之间的非空偶次单项式，块迹为零。后者可用一内一外两个指标的二次单项式共轭变号来验证。四次空间在 $D_t$ 共轭下分解为以下权空间。

* 权零空间由所有 $Z_i Z_j$ 张成，其中 $Z_i=-i\gamma_{2i-1}\gamma_{2i}$。
* 固定两个不同位置及翻转方向时，权空间由 $C_i^\alpha C_j^\beta Z_l$ 张成，$l\notin\{i,j\}$。
* 固定四个不同位置及翻转方向时，权空间由四个定向翻转的乘积张成。

这些类型对应四个 Majorana 指标分布在二、三、四个位置。各固定翻转模式的权重为若干 $\pm3^{i-1}$ 之和，平衡三进制保证不同模式的权不同。由 [26 个 Majorana 的证明](size26.md) 中的子式极限论证，$D_t U$ 在 $t\downarrow0$ 时退化为同维坐标子空间 $U_0$，因为所有基字的权均不同。对 $\mathcal T=\mathcal S$，$\mathcal S U_0$ 包含与每个源字距离为 $0,2,4$ 的所有目标字，分别用上述三类方向。当源字与目标字距离为二时，总有一个可用的旁观 $Z_l$。取极限后秩只可能下降，故 $\dim\mathcal S U$ 至少为删位后坐标集的半径四闭邻域大小，得到 (5) 第一种情形。

### 在有限余维限制下保留二位翻转

下面证明 (5) 第二种情形。只计算每个二位翻转的旁观指标数并不足够，因为一个旁观 $Z_l$ 的线性组合可能在某些源字上为零。我们先作一次保持四次结构的换基，再取极限，使所有二位翻转方向完整保留。

以双线性迹配对 $\operatorname{Tr}(AB)$ 取 $\mathcal T$ 在 $\mathcal S$ 内的零化子 $\mathcal E$。配对由四次基的正交性非退化。写 $c=\dim\mathcal E<n-2$，$c=0$ 已处理。考虑在正宇称块上由以下可逆变换生成的群。

* 所有 $D_t$ 的限制。
* $\exp(z X)$，$z\in\mathbb C$，其中 $X=C_i^\alpha C_j^\beta$，$i\ne j$。

它们以共轭保持 $\mathcal S$。对于第二类，这是因为任一二次 Clifford 单项式与任一四次单项式的交换子，只在有一个公共 Majorana 指标时可能非零，结果仍为四次单项式。考察共轭作用在 $\bigwedge^c\mathcal S$ 上的表示。固定表示 $\mathcal E$ 的非零可分解外积 $p$。在整个群轨道中，选一个 $g$ 使 $g\cdot p$ 出现的最低权 $m_0$ 达到所有轨道点所能出现的最小值。权集合有限，故这样的点存在。令

$$
p_0=\lim_{t\downarrow0}t^{-m_0} D_t\cdot(g\cdot p).
$$

这是非零纯权外积，表示极限子空间 $\mathcal E_0$。它按照上述各权空间分解，因为 $D_t$ 共轭保持 $\mathcal E_0$。

每个负权的 $X=C_i^\alpha C_j^\beta$ 都满足 $[X,\mathcal E_0]\subseteq\mathcal E_0$。事实上 $\exp(zX)\cdot p_0$ 是相应缩放轨道点的极限，仍没有低于 $m_0$ 的权分量。另一方面，$\operatorname{ad}_X$ 在外积表示中的导出作用严格降低权，故指数作用在 $p_0$ 上除常数项外只能产生低于 $m_0$ 的权分量。两者合并得 $\exp(zX)\cdot p_0=p_0$。对它所表示的子空间求导即得包含关系。

若 $\mathcal E_0$ 含有非零二位翻转权向量

$$
B=C_i^\alpha C_j^\beta\sum_{l\notin\{i,j\}}a_l Z_l,
$$

取 $k_0$ 使 $a_{k_0}\ne0$。对每个其他旁观位置 $h\notin\{i,j,k_0\}$，把 $k_0,h$ 从小到大记作 $u,w$。两个 $X=C_u^\sigma C_w^-$（$\sigma=\pm1$）都是负权。由于 $[C_l^\sigma,Z_l]=2\sigma C_l^\sigma$，且偶次不交单项式对易，$[X,B]$ 是相应四位翻转乘以 $2(\sigma a_u-a_w)$。至少一种 $\sigma$ 给出非零系数。不同 $h$ 得到 $n-3$ 个不同翻转支撑，均在 $\mathcal E_0$ 中，连同 $B$ 迫使 $c\ge n-2$，矛盾。

若 $\mathcal E_0$ 含有非零零权向量 $\sum_{i<j}a_{ij}Z_iZ_j$，取 $a_{ij}\ne0$ 及第三个位置 $h$。对 $i,h$ 作上面的两个负权二位翻转交换子。取 $a_{ij}=a_{ji}$ 的对称记法，同样至少一种符号给出旁观 $Z_j$ 系数非零的二位翻转权向量。这也矛盾。因此 $\mathcal E_0$ 仅含四位翻转权。

由迹配对在共轭下不变，子空间极限

$$
\mathcal T_0=\lim_{t\downarrow0}(D_t g)\mathcal T(D_t g)^{-1}
$$

是 $\mathcal E_0$ 的零化子。只有相反权空间可能有非零迹配对，因此 $\mathcal T_0$ 包含全部零权与二位翻转权空间。同时退化 $D_tg U$ 得到同维坐标子空间。变换前后的作用像等维，在极限处秩只可能下降。按删位后的距离计数就给出 (5) 第二种情形。

### Wong 序列与顺序问题

从 $V_0=K$ 出发，作子空间递推

$$
W_j=\mathcal T V_{j-1},\qquad
V_j=H^{-1}(W_j)=\{v:Hv\in W_j\}.
$$

这里取原像。若 $W_j\subseteq\operatorname{im}H=K^\perp$，则 $V_j=K\oplus RW_j$，尤其 $\dim V_j\ge\dim W_j$。只要尚未走出 $\operatorname{im}H$，由 (5) 归纳得到 $\dim W_j\ge b_{n-1}^{\circ dj}(1)$，此式也适用于首次走出的那一步。函数 $b_m$ 单调，因为可删去点使闭邻域不增。[Harper 定理及其初段闭邻域性质](https://arxiv.org/pdf/1806.11061v2#page=2) 给出

$$
b_{n-1}^{\circ a}(1)=\sum_{i=0}^{\min(a,n-1)} \binom{n-1}i .
$$

这里每次取以空集为中心的整层 Hamming 球，其闭邻域恰为半径增加一的球，初段最优性给出等式。因此最迟在 $j=\lceil(n-1)/d\rceil$ 有 $W_j\not\subseteq\operatorname{im}H$，否则 $W_j$ 已是全空间而 $H$ 有非零核。取最先出现此现象的 $j$，将先前各 $V_i=K\oplus R W_i$ 展开。$W_j$ 是长度从一到 $j$ 的所有有序链 $A_l R\cdots R A_1 K$ 的线性张成，较短者已包含在 $\operatorname{im}H$ 内。由 $P W_j\ne0$ 得到 (4)。

**限制。** 设 $A(x)=\sum_i x_i A_i$。在核上对 $H+A(x)$ 作 Schur 消元，齐次 $j$ 阶项为

$$
(-1)^{j-1}P A(x)(R A(x))^{j-1}P .
$$

因此混合导数对应于对全部顺序的求和。(4) 只保证某个指定顺序的乘积非零，不能排除求和后为零。即使能排除这种抵消，控制消元矩阵某一项的消失阶与控制近任意多重零点的最小特征值的可积性之间仍有差距。这里没有从有序长度推断交换 Taylor 展开的接触阶。

## 多步转移的混合时间

设 $\mathcal B_j=(u^{(j)}_a)_{a=1}^D$ 为正宇称块上的任意一列正交归一基，允许逐步换基，也允许基依赖样本。定义双随机矩阵与乘积

$$
T^{(j)}_{ab}=\frac1M\sum_e
|\langle u^{(j)}_a,Q_e u^{(j-1)}_b\rangle|^2,\qquad
K_L=T^{(L)}\cdots T^{(1)}.
$$

存在绝对常数 $c>0$，对 $m=\lfloor L/2\rfloor$ 有

$$
\max_{a,b}|D(K_L)_{ab}-1|
\le \exp\!\left((\log D)e^{-cm/N}\right)-1.
\tag{6}
$$

因此达到任意固定的逐项相对精度 $0<\varepsilon<1$ 用 $O_\varepsilon(N\log N)$ 步足够。这一阶在所有基上一致考虑时最优。即使取固定的 Hamiltonian 特征基，此处的多步矩阵也只描述重复应用四次通道、每步舍去该基下非对角矩阵元所得的链。

### 归一化的二次矩收缩

在本节使用正宇称归一化迹 $\tau_+=\operatorname{Tr}_+/D$ 及完整空间归一化迹 $\tau=\operatorname{Tr}/(2D)$，相应范数写成 $\|A\|_{p,\tau_+}$ 和 $\|A\|_{p,\tau}$。对正宇称块上 $\operatorname{Tr}_+ U=1$ 的半正定矩阵 $U$，令

$$
g(U)=\log\!\left(D\operatorname{Tr}_+U^2\right)
=2\log\frac{\|U\|_{2,\tau_+}}{\|U\|_{1,\tau_+}}
\in[0,\log D].
$$

声称

$$
g(S_4 U)\le (1-c/N)g(U).
\tag{7}
$$

在正宇称块上选取所有偶数次数 $p\le n-1$ 的 Clifford 单项式。它们在 $\tau_+$ 下正交归一，因为不同两项相乘得到的非空支撑长度至多为 $2(n-1)<N$，归一化块迹为零。由于 $n$ 是奇数，取补集将所有偶数支撑分成大小分别小于和大于 $n$ 的一对，故选取了 $2^{N-2}=D^2$ 项，构成完整矩阵基。对应 $p$ 次的 $S_4$ 特征值为 $\kappa_p=\mathbb E(-1)^J$，其中 $J$ 是均匀四元集与给定 $p$ 元集的交数。对 $1\le p\le n-1$，

$$
\Pr(J=0)=\binom{N-p}4/M\ge 1/256,\qquad
\Pr(J=1)=p\binom{N-p}3/M\ge p/(16N).
$$

这里 $N\ge10$，从 $N-p$ 开始的下降阶乘中最小因子至少为 $N/4$。由 $1-|\kappa_p|=2\min\{\Pr(J\text{ 为偶数}),\Pr(J\text{ 为奇数})\}$ 得 $1-\kappa_p^2\ge c_0 p/N$，其中 $c_0>0$ 为绝对常数。

需要一个低次投影界。对于只含次数不超过 $l\le n-1$ 的矩阵 $A$，以相同的低次单项式和系数在完整空间形成 $\widetilde A$。这与上一节部分转置的补零嵌入不同。正交性给出 $\|\widetilde A\|_{2,\tau}=\|A\|_{2,\tau_+}$，而四次矩的两个宇称块贡献都非负，故

$$
\|A\|_{4,\tau_+}\le 2^{1/4}\|\widetilde A\|_{4,\tau}
\le 2^{1/4} 3^{l/2}\|A\|_{2,\tau_+}.
\tag{8}
$$

第二步使用[四次矩的布尔多项式比较](overlap.md)。具体地，展开 $\tau((\widetilde A^*\widetilde A)^2)$ 时只有四个支撑对称差为空的项存活，每项绝对值至多为相应系数绝对值之积。故可用以这些绝对值为系数的布尔多项式的四次矩作上界。对独立均匀符号分解 $f=a+\epsilon b$，有 $\|f\|_4^2\le\|a\|_4^2+3\|b\|_4^2$，这是展开并对交叉项用 Cauchy–Schwarz 得到的。逐位归纳得 $\|f\|_4^2\le\sum_I 3^{|I|}|\widehat f(I)|^2$，证明 (8)。

令 $U_{\le l}$ 为上述低次空间的正交投影。由对偶、(8) 及 Schatten 范数插值，

$$
\frac{\|U_{\le l}\|_{2,\tau_+}}{\|U\|_{2,\tau_+}}
\le 2^{1/4}3^{l/2}\frac{\|U\|_{4/3,\tau_+}}{\|U\|_{2,\tau_+}}
\le 2^{1/4}3^{l/2}e^{-g(U)/4}.
$$

取 $g=g(U)\ge8$ 和 $l=\lfloor g/(4\log 3)\rfloor$，则 $l<n-1$，右端平方至多为 $\sqrt2 e^{-g/4}<1/2$。因此至少一半二次矩位于 $p>l$，其损耗系数 $1-\kappa_p^2$ 至少为 $c_0(l+1)/N$。若 $0\le g\le8$，则恒等方向占二次矩的比例恰为 $e^{-g}$，其余部分至少占 $(1-e^{-8})g/8$，并且损耗系数至少为 $c_0/N$。两种情形合并得到

$$
\|S_4 U\|_{2,\tau_+}^2\le
(1-cg/N)\|U\|_{2,\tau_+}^2 .
$$

通道保正且保迹。取对数并使用 $\log(1-x)\le -x$ 就得到 (7)。

### 正反两段与最优阶

若 $p$ 为概率列向量，令 $U$ 在输入基下对角且对角元为 $p$。输出概率向量 $T^{(j)}p$ 对应 $S_4 U$ 在输出基下的对角部分。舍去非对角部分保持迹和正性，且不增加二范数。因此每步都使 $\log(D\|p\|_{\ell^2}^2)$ 按 (7) 收缩。转置矩阵对应交换输入、输出基，具有相同性质。

为估计 $(K_L)_{ab}$，从 $b$ 出发正向走 $m$ 步，从 $a$ 出发按转置倒序走其余 $L-m$ 步。所得概率向量 $p,q$ 满足 $(K_L)_{ab}=p^Tq$。记均匀概率向量为 $\pi$。两者都满足

$$
D\|p-\pi\|_{\ell^2}^2=D\|p\|_{\ell^2}^2-1
\le \exp\!\left((\log D)e^{-cm/N}\right)-1 .
$$

对 $(p-\pi)^T(q-\pi)$ 用 Cauchy–Schwarz 即得 (6)。

反过来，取各步都为标准 Fock 基，则 $T^{(j)}=T$ 为实对称矩阵。$n$ 个坐标符号函数 $s\mapsto(-1)^{s_i}$ 在均匀偶字测度下与常数函数一同构成正交归一系，对应对角算子 $Z_i$。它们都是 $T$ 的特征函数，特征值

$$
\kappa_2=1-16(N-4)/(N(N-1)).
$$

因此对每个字 $s$ 和每个正整数 $m$，由偶次幂的谱展开，

$$
D(T^{2m})_{ss}-1\ge n\kappa_2^{2m}.
$$

由于 $-\log|\kappa_2|\sim16/N$，要把此量压到固定精度以内，需要 $\Omega(N\log N)$ 步。奇数步的逐项误差不会比下一偶数步小，因为再乘双随机矩阵只会取凸组合。这给出全体基的一致下界例子，并未断言典型 SYK 样本的特征基也达到最慢混合时间。
