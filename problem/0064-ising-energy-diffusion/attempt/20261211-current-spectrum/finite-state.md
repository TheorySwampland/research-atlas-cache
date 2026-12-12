# 有限维矩阵乘积的刚性

2026-12-12 UTC。纸面推导。本篇与 [简单块](simple.md)、[端点宽度](interface.md) 组成证明。只讨论精确的有限维表示，不对给定误差下的近似键维作假设。

## 定理

取原题参数，或更一般地 $gh\ne0$、$ZZ$ 耦合为一。在任一实动量 $k$ 的涨落 Hilbert 空间中，设 $v$ 的锚定系数有有限维矩阵乘积表示。即存在固定有限方阵 $A_s$、行 $\ell$ 和列 $r$，使对任意首末非 $I$ 的非空 Pauli 字 $w=s_1\cdots s_n$，
$$
v_w=\ell A_{s_1}\cdots A_{s_n}r .
\tag{1}
$$
允许内部有任意多个 $I$。若 $(\delta_k-\lambda)v$ 有有限跨度，$\lambda\in\mathbb C$，则 $v$ 本身有有限跨度。只要求方程逐行成立即可。

因此这种有限维表示中，唯一可能的非零本征向量是 $k=0\bmod 2\pi$、$\lambda=0$ 的能量倍数。零动量电流没有这种精确原像。前一项接 [有限跨度引理](packet.md)，后一项接 [权重稿式 (8)](weight.md#对联合极限的约束)。这也排除了通过此类附加守恒量证明非零弹道权重。有限维表示等价于下述补齐系数的前后缀 Hankel 矩阵有限秩。未声称一般涨落 Hilbert 向量具有该性质。

## 首尾补齐与有限状态

令 $\xi=e^{-ik}$，$D=\delta/2$，$\mu=\lambda/2$。把系数扩展到全部有限字，令
$$
a(I^b w I^c)=\xi^b v_w,\qquad a(I^c)=0
$$
（含空字）。这正是左端在参考点零的绝对位置系数。扩展仍有有限维表示。例如可设开始和结束两个附加状态，开始状态在 $I$ 上乘 $\xi$，结束状态在 $I$ 上乘一。首个非空字母进入旧矩阵，末个非空字母离开，末尾遇非空则该路径为零，单个非空字母另设直接通路。反过来，全部前缀行 $a_u:w\mapsto a(uw)$ 若张成有限维空间，按 $a_u\mapsto a_{us}$ 取转移，以空前缀为初始、空后缀取值为输出即给矩阵乘积。这也证明上节的 Hankel 秩表述。

取所有前缀行的线性包，并模去这样的行，其值只可能在末个占据点距后缀起点不超过某有限常数时非零。纯 $I$ 后缀允许取值。这个条件对有限和及 $a_u\mapsto a_{us}$ 都稳定。所得行空间记 $\mathcal V$，仍以 $\ell$ 表示空前缀行，并在**此商空间**上记转移为 $A=(U,V,P,Q)$，次序 $I,Z,X,Y$。有 $\ell U=\xi\ell$。以下论证假定 $v$ 的跨度无界，以导出矛盾。

对只含非空首字母的前缀，记
$$
\mathcal B_j=\operatorname{span}\{\ell A_w: |w|\ge j,\ w_1\ne I\},\quad
\mathcal B=\bigcap_{j\ge1}\mathcal B_j .
$$
这些空间递降并最终稳定。若 $\mathcal B_j=0$，考察全部长度恰为 $j$ 的上述前缀，有限个后缀上限的最大值给出全局跨度上限。因此 $\mathcal B\ne0$，且 $\sum_i\mathcal B A_i=\mathcal B$。

在 $\mathcal B_1$ 上 $U^n\to0$。确实，先在取商前看单个前缀、后缀的配对。插入 $I^n$ 时，若左边有非空字母，后缀也有非空字母，则所对应的锚定跨度趋于无穷，系数由平方可和性趋零。对纯 $I$ 后缀，插入 $I^n$ 时其值固定。有限维函数空间中有限多个取值就能分离点，故有向量收敛，极限在商中为零。故相应有限维空间上有算子范数收敛，谱半径严格小于一的结论也传到不变子商。**这一步是全文唯一使用平方可和性的地方。** 下文同样适用于每个固定非空左、右段 $u,w$ 均满足 $a(u I^n w)\to0$ 的有限维形式解，这里两段各需至少一个非恒等字母。

## 从整链方程到局部矩阵等式

写
$$
H=(0,-gQ,hQ,gV-hP),\quad F=(0,0,Q,-P),\quad G=(V,U,0,0).
$$
在单个字母上，$H$ 表示 $D$ 的场作用，$F$ 表示 $\tfrac i2[Z,\cdot]$，$G$ 表示 $\tfrac12\{Z,\cdot\}$。在相邻字母上键操作为 $F\otimes G+G\otimes F$。

对非空字 $w$ 定义行 $L(w)$。在 $\ell A_w$ 中，把每一位依次换成 $H$，每一对相邻位依次换成上述键操作，将全部结果相加。再加左外项
$\xi^{-1}\ell V F_{w_1} A_{w_2}\cdots A_{w_n}$，并减去 $\mu\ell A_w$。左外项只来自外位输出 $I$ 的收缩，输入首点在 $-1$，故有相位 $\xi^{-1}$。这些运算可先在补齐的真实标量系数上执行。

**良定义性。** 存在矩阵 $C_i$ 使
$$
L(ui)=-\ell A_u C_i
\tag{2}
$$
对任意前缀 $u$（可空）成立。只须检查当 $\sum_u c_u\ell A_u=0$ 在商中成立时，$\sum_u c_u L(ui)$ 仍为零。以末占据点充分远的任意后缀配对。整链 $(D-\mu)v$ 的作用中，前缀 $ui$ 内及其左外项恰给所求和。其它项包括穿过 $i$ 右边的键，它们不改 $u$，由原行关系为零。后缀末占据点至多挪一格。右端源虽可能含平移到极远处的短字，但若输出中固定的 $u i$ 全为 $I$，右端可以不为零。为处理这个例外，须在调用原方程前消去所有纯 $I$ 的前缀关系。

具体地，$\mathcal B_1$ 不含 $\ell$，因为 $U^n$ 在其上趋零而 $\ell U=\xi\ell$，$\ell\ne0$。所以原行关系中纯 $I$ 前缀的带相位系数和为零。对纯 $I$ 前缀 $u=I^b$，任何输出源的取值亦恰乘 $\xi^b$，故这些项的源总和为零。其它前缀的输出源必因跨度太大而为零。这证明了 (2)，不需要把非齐次问题错当作全位置齐次方程。

把 $L(uij)$ 按末位展开，
$$
L(uij)= L(ui)A_j+\ell A_u(A_iH_j+F_iG_j+G_iF_j).
$$
代入 (2)，利用前缀行张成 $\mathcal V$，得
$$
C_i A_j-A_i E_j=F_iG_j+G_i F_j,\qquad E_j=C_j+H_j .
\tag{3}
$$
这说明 [简单块稿](simple.md) 的方程是当前有限表示所必需的，并非额外要求存在某种局部抵消。尤其 $L(i)=-\ell C_i$ 给
$$
\ell E_i=\mu\ell A_i-\xi^{-1}\ell V F_i .
\tag{4}
$$
$\mathcal B$ 对 $C_i$ 也不变。在 (2) 中取任意长的非空首字母前缀，改动每个物理项至多删掉一个首字母，且不能删掉全部占据点。前缀若因最左键变化而开头变成 $I$，下一位必活动。左外项增加一个字母。这些行仍在稳定的前缀空间中。

## 选取可观测的简单商

在 $\mathcal B$ 上取 $A_i,C_i$ 共同作用的非零简单商 $\mathcal W$，即模去一个极大真共同不变行空间。仍有 $\sum_i\mathcal W A_i=\mathcal W$，并有 (3)。下面说明在 $\mathcal W$ 上单看 $A_i$ 也不可约。这样既能把实际的 $C_i$ 用于边界，也能调用简单块的矩阵约束。

令 $\mathcal A$ 是 $\mathcal W$ 上 $A_i$ 生成的含幺代数，$\mathfrak n$ 为根基，取 [角投影证明](simple.md#简单块上仍有方程) 中的 $p$ 和 $M_1$。有
$$
[M_1,p\mathcal A p]\subset p\mathfrak n p,\quad
M_1=p M_1 p,\quad C_i p-A_i p M_1\in\mathcal A .
$$
$\mathcal W=\mathcal W p\mathcal A$，因为 $\mathcal A_+\subset\mathcal A p\mathcal A+\mathfrak n$，右侧的商上所有正长度字的理想作用幂零（$p$ 在每个非零简单块上为一），但行空间由右乘字母生成。于是
$$
\mathcal W\mathfrak n p=\mathcal W p\mathfrak n p .
$$
$M_1$ 保持此行空间，因为它归一化 $p\mathfrak n p$。所以 $\mathcal W\mathfrak n C_i p\subset\mathcal W\mathfrak n$。又 $\mathcal W(1-p)\subset\mathcal W\mathfrak n$，由 $\mathcal W=\mathcal W p\mathcal A$ 及 $p$ 在半单商中为中心幂等元即知。故 $\mathcal W\mathfrak n$ 共同不变，且因幂零而为真子空间，只能是零。于是 $\mathcal A$ 半单，$p=1$。

现在 $M_1$ 与 $\mathcal A$ 对易，$C_i-A_i M_1\in\mathcal A$。任何等型分量都共同不变，故只有一个。在简单行模的重数空间内 $M_1$ 存在特征行，所给出的一份简单行模也共同不变。因此只有一份，$A_i$ 不可约。

由 [简单块定理](simple.md)，$\mathcal W$ 上要么只有 $U$ 非零且为标量，要么 $U,V,P,Q$ 全可逆。二者都有 $\rho(U)<1$。在第二种情形下 (3) 的实际 $C_i,E_i$ 满足该稿式 (2)，因为其推导直接从不可约方程出发。

## 边界方程

记 $a_n$ 为长 $n$ 的前缀系数张量，首位非 $I$ 时取 $\ell A_w$ 在 $\mathcal W$ 上的像，首位 $I$ 则补零。$n$ 充分大时它总有定义。若 $c$ 是系数张量，$c A$ 表示在末位追加张量，取值由行 $x$ 变为 $(xA_i)_i$。于是 $a_{n+1}=a_n A$，该追加为单射。所有充分大 $n$ 的 $a_n$ 都非零，否则由追加和稳定前缀空间的定义，$\mathcal W=0$。

对 $N$ 充分大的第一位非空输出，在 (2) 中把最后一位 $C$ 移回左边，得
$$
0=\mathsf P_1 D_N a_N
 +\xi Z\otimes F_1(a_{N-1})
 +\xi^{-1} B^- a_{N+1}
 +a_{N-1}C-\mu a_N .
\tag{5}
$$
这里 $D_N$ 是包含末位场的开链生成元（该末位场与追加的 $C$ 合为 $E$），$\mathsf P_1$ 去掉首位 $I$，$F_1$ 是首位的物理 $F$ 操作。$B^-$ 取首位 $Z$ 的系数，丢掉该位并在新的首位作 $F$。第二项补入首位输入为 $I$ 的外延，第三项为从左边收缩。其它内项保留首位非空，故 (5) 完整。

若 $\mathcal W$ 为标量块 $U=u\ne0$，此时 $E_Z=E_X=E_Y=0$（在 (3) 取 $i=I$），$E_I$ 为标量。取 $a_n\ne0$，以后只追加 $u I$。对首末非 $I$ 且长至多 $n$ 的短字 $P$ 定义 $v'_P=(a_n)_{P I^{n-|P|}}/u^n$，其余坐标取零。对长输出由 (5) 除以 $u^N$ 得
$$
D(S)v'=(\mu-E_I/u)v',\qquad S^{-1}=\xi/u .
$$
因为首位外延和收缩分别取长度 $N-1,N+1$ 的系数，末尾已远离任何非空字。由 $|\xi|=1$、$|u|<1$ 与 [有限跨度引理](packet.md)，只能有 $v'=0$，矛盾。

若 $\mathcal W$ 为全可逆块，[端点宽度证明](interface.md) 把 (5) 的解降到只需一个前缀字母。即有非零的行数组 $a_1=(0,v,p,q)$ 使 $a_N=a_1 A^{N-1}$ 对充分大 $N$ 成立，且 (5) 可在 $N=2$ 使用。这创造了从起始空白态到可逆块的直接连接。下面排除它。

## 一字连接

添一个初始行 $\ell_*=(1,0)$，取上三角矩阵
$$
\widetilde A_i=\begin{pmatrix}\xi\,\mathbf1_{i=I}&(a_1)_i\\0&A_i\end{pmatrix},
\quad
\ell_*\widetilde C_i=
\mu\ell_*\widetilde A_i-\ell_*\widetilde H_i-\xi^{-1}\ell_*\widetilde V\widetilde F_i ,
$$
$\widetilde C_i$ 的下块沿用 $C_i$，$\widetilde H,\widetilde F,\widetilde G$ 由 $\widetilde A$ 作同样的字母运算。此时 (3) 成立。对 $i=I$ 用 $\ell_*\widetilde U=\xi\ell_*$、$\ell_*\widetilde C_I=\mu\xi\ell_*$ 代入即得，$i\ne I$ 的右上块恰是 (5) 在 $N=2$ 的方程。左上块只有空白标量，亦满足 (3)。

暂略波浪号。$U$ 可逆，置 $z=U^{-1}V,w=VU^{-1}, M=U^{-1}C_I$。由 (3) 的 $I$ 行列，
$$
C_i=A_iM+F_i w,\qquad E_i=M A_i-zF_i,\qquad [M,U]=0 .
$$
$Z$ 行给 $(1-z^2)P=(1-z^2)Q=0$，两活动指标给 [简单块稿式 (10)](simple.md#剩下的块可逆)。令 $\mathcal K=\{a:aP=aQ=0\}$。对 $a\in\mathcal K$ 有
$$
aMP=azQ,\qquad aMQ=g aV-azP .
$$
将 $PwP-QzQ=0$ 及 $PwQ+QzP=0$ 左乘 $aM$，再用另两个活动等式消去含 $az$ 的项，得到 $g aVzQ=g aVzP=0$。因 $V=U z$ 且 $z^2P=P,z^2Q=Q$，有 $\mathcal K U\subset\mathcal K$。

取 $a=\ell_*(1-z^2)\in\mathcal K$。$z$ 的第一列为零，$a$ 的首坐标是一。$U$ 是对角分块 $\xi$ 及谱半径严格小于一的内部块，故 $\xi^{-n}aU^n\to\ell_*$。于是 $\ell_*P=\ell_*Q=0$。又 $\ell_*M=\mu\ell_*$，故 $0=\ell_*MP=\ell_*zQ=\xi^{-1}\ell_*V Q$。$\ell_*V$ 只有内部坐标，而内部 $Q$ 可逆，所以 $\ell_*V=0$。这与 $a_1\ne0$ 矛盾。两种简单商都已排除，定理成立。
