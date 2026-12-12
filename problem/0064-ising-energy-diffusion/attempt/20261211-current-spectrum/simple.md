# Sutherland 方程的简单块

2026-12-12 UTC。纸面证明。设 $g,h\ne0$，$ZZ$ 耦合为一，$D=i[H,\cdot]/2$。在本篇只假定有限维辅助矩阵满足下列 Sutherland 方程。由整链等式构造这种表示和检验边界条件是另外的步骤。

## 方程与结论

按 $I,Z,X,Y$ 的次序，用复方阵定义
$$
\begin{aligned}
A&=(U,V,P,Q),\\
H&=(0,-gQ,hQ,gV-hP),\\
F&=(0,0,Q,-P),\qquad G=(V,U,0,0).
\end{aligned}
$$
这里 $H_i$ 是场项作用后的第 $i$ 个系数。在物理字母上 $F$ 对应 $\tfrac i2[Z,\cdot]$，$G$ 对应 $\tfrac12\{Z,\cdot\}$，键作用正好是 $F\otimes G+G\otimes F$。给定四元组 $C,E$，要求
$$
E_i=C_i+H_i,\qquad C_i A_j-A_i E_j=F_iG_j+G_iF_j .
\tag{1}
$$
$A_i$ 表示四元组第 $i$ 项，$C_X$ 等下标用物理字母。另记 $R=C_I=E_I$。

**定理。** 在 $A_i$ 生成的含幺代数的任意简单组成因子上，可以另选 $C,E$ 使 (1) 成立。在每个简单块上恰有以下三种情形之一。

* 四个 $A_i$ 全为零，块为一维。
* $U$ 是非零标量，$V=P=Q=0$，块为一维。
* $U,V,P,Q$ 全可逆。并且有矩阵 $M$ 以及对合 $z=U^{-1}V,\ w=VU^{-1}$ 使
$$
C_i=A_iM+F_i w,\qquad E_i=M A_i-zF_i
\tag{2}
$$
在这个简单块上成立。

特别地，奇异的 $U$ 可以出现在表示的非简单结构中。定理没有断言原始 $C_i$ 保持任意给定的 $A_i$ 组成列，也没有消去简单块之间的连接。

## 简单块上仍有方程

在有限维含幺复代数 $\mathcal A=\operatorname{alg}(1,A_i)$ 中记 Jacobson 根基为 $\mathfrak n$，正长度字的线性包为 $\mathcal A_+$，它是双边理想。用有限维代数的标准结构定理，$\mathfrak n$ 幂零，$\mathcal A/\mathfrak n$ 是满矩阵代数的有限直积。以下利用幂等元取角，允许有全零的简单组成因子。

在半单商里，$\mathcal A_+$ 的像在每个非全零块上是整个块，在全零块上为零。取其单位元在 $\mathcal A_+$ 中的幂等提升 $p$。具体地，取任一提升 $a\in\mathcal A_+$，则 $(a^2-a)^m=0$ 对充分大的 $m$ 成立。取多项式 $f$ 模 $t^m$ 为零、模 $(t-1)^m$ 为一，$p=f(a)$ 即可。若只有全零块，简单块的结论直接成立。

下文的 $\equiv$ 只表示两矩阵之差在 $\mathcal A$ 中，左右只可乘 $\mathcal A$ 的元素。对正字 $X=A_{i_1}\cdots A_{i_l}$，用 $C(X)$ 表示把第一个矩阵换成 $C_{i_1}$。对正字线性组合按给定表示延拓，不预设 $C(X)$ 与表示无关。因
$$
C_i A_j-A_i C_j=A_i H_j+F_iG_j+G_iF_j\in\mathcal A,
$$
沿连乘逐步移动这个插入，得到
$$
C(X)Y\equiv X C(Y),\qquad X,Y\in\mathcal A_+ .
\tag{3}
$$
取 $M_0=p C(p)p$。由 $C(p)p\equiv pC(p)$、$p^2=p$ 可知 $M_0\equiv pC(p)\equiv C(p)p$。又由 (3)，
$$
pC(X)\equiv M_0 pX,\qquad C(X)p\equiv Xp M_0 .
$$
故 $[M_0,pXp]\in p\mathcal A p$。单位元对易子为零，所以这给出了角代数 $\mathcal B=p\mathcal A p$ 上的导子。

角代数的根基为 $p\mathfrak n p$，因为该理想幂零、商为上述非全零矩阵块的直积。共轭 $\exp(tM_0)$ 保持 $\mathcal B$，从而保持其根基，求导得到商上的导子。有限个复满矩阵代数直积上的导子都是内导子。事实上由中心幂等元的导数为零可逐块处理，满矩阵代数上若导子为 $\partial$，取 $B=\sum_j\partial(e_{j1})e_{1j}$，对矩阵单位直接有 $[B,e_{ab}]=\partial(e_{ab})$。从 $M_0$ 减去这个内导子实现元在 $\mathcal B$ 的提升，记结果为 $M_1$，则
$$
[M_1,p\mathcal A p]\subset p\mathfrak n p .
$$
前述模 $\mathcal A$ 的等式仍成立。

现在取
$$
L_i=p C_i-M_1 p A_i,\qquad T_i=C_i p-A_i p M_1 .
$$
二者都在 $\mathcal A$ 中，且 $L_i p-pT_i=-[M_1,pA_i p]\in\mathfrak n$。有精确恒等式
$$
p(C_i A_j-A_i C_j)p
=[M_1,pA_iA_jp]+L_i A_j p-p A_i T_j .
$$
投到任意非全零简单块，$p$ 为一，右侧对易子为零，$L_i,T_i$ 有同一像。以该像为新的 $C_i$ 即得 (1)。全零简单块取 $C=E=0$。至此只需研究本身不可约且 $A_i$ 不全为零的方程。

## 行空间中的两个子空间

记行空间为 $\mathcal V$。不可约性给出下列两个事实。

* 若 $xA_i=0$ 对所有 $i$ 成立，则 $x=0$。
* 每个 $x$ 都可写成 $x=\sum_i t_i A_i$，各 $t_i$ 为行向量。

第一条由共同左核为不变子空间得到，第二条由所有行像之和为非零不变子空间得到。在这样的表示下，定义
$$
\begin{aligned}
J&=\{x\in\mathcal V:\ \exists y,\ y A_i=xF_i\ \text{对所有 }i\},\\
K&=\{x\in\mathcal V:\ \exists y,\ y A_i=xG_i\ \text{对所有 }i\}.
\end{aligned}
\tag{4}
$$
实现行 $y$ 唯一，分别记为 $j(x),k(x)$。例如 $x\in J$ 时有 $yU=yV=0$、$yP=xQ$、$yQ=-xP$。凡满足 $yU=yV=0$ 的行都在 $K$，凡满足 $yP=yQ=0$ 的行都在 $J$，相应实现行为零。

目标是证明如下传递表。
$$
\begin{array}{c|cccc}
      &U&V&P&Q\\ \hline
J&J&K&J&K\\
K&K&J&K&J
\end{array}
\tag{5}
$$
表内一项表示左侧空间右乘相应矩阵，所得包含于表内空间。证明中不预设任何单个矩阵可逆。

对每个 $x=\sum_i t_i A_i$ 取
$$
a_x=\sum_i t_i C_i,\qquad b_x=\sum_i t_i F_i,\qquad c_x=\sum_i t_i G_i .
$$
由 (1) 得
$$
\begin{aligned}
a_x U&=xR+b_xV,& a_x V&=xE_Z+b_xU,\\
a_x P&=xE_X+c_xQ,& a_x Q&=xE_Y-c_xP.
\end{aligned}
\tag{6}
$$
每次取任一这样的表示即可。

### 从 $J$ 出发

令 $x\in J$，$y=j(x)$。将 $y C_X$ 和 $x C_Y$ 分别右乘 $A_i$，由 (1) 及 $yP=xQ,\ yQ=-xP$ 得到相同的行。同理 $y C_Y=-x C_X$。因此
$$
y E_X=x E_Y-gxV,\qquad y E_Y=-x E_X .
$$
令 $a=a_x+c_y,\ b=c_x-a_y$。代入 (6) 得
$$
aP=bQ,\qquad aQ=g xV-bP .
$$
于是对所有 $i$，
$$
\begin{aligned}
(a C_X-b C_Y)A_i&=g xV G_i,\\
(a C_Y+b C_X)A_i&=g xV E_i .
\end{aligned}
$$
第一式给 $xV\in K$。第二式和 $x C_Z A_i=xV E_i+xU F_i$ 给 $xU\in J$。又若 $x\in K$，则 $y=k(x)$ 满足 $yP=yQ=0$，故 $y\in J$。用刚证的两项即得 $xV=yU\in J$、$xU=yV\in K$。

### 从 $K$ 出发

令 $x\in K$，$y=k(x)$。由 $yU=xV,\ yV=xU$，按 (1) 右乘每个 $A_i$ 验证 $xR=y C_Z,\ x C_Z=yR$。又 $yQ=0$，故
$$
xR=y E_Z,\qquad x E_Z=yR-g xQ .
$$
现在取 $a=a_x+b_y,\ b=b_x+a_y$。由 (6)，
$$
aU=bV,\qquad aV=bU-g xQ .
$$
因此
$$
\begin{aligned}
(aR-b C_Z)A_i&=-g xQ F_i,\\
(a C_Z-bR)A_i&=-g xQ E_i .
\end{aligned}
$$
第一式给 $xQ\in J$。由第二式和 $x C_Y A_i=xQ E_i-xP G_i$ 得 $xP\in K$。最后 $x\in J$ 时，$y=j(x)$ 满足 $yU=yV=0$，故 $y\in K$，于是 $xQ=yP\in K$、$xP=-yQ\in J$，证明 (5)。

## 不可约情形的分支

由 (5)，$J+K$ 和 $J\cap K$ 都对四个 $A_i$ 不变。若 $J+K\ne0$，不可约性只留下 $\mathcal V=J\oplus K$ 和 $J=K=\mathcal V$。以下先解决这两种情形。

### 直和分次

设 $\mathcal V=J\oplus K$，允许其中一个空间为零。令 $\Gamma$ 在 $J$ 上为 $+1$，在 $K$ 上为 $-1$。写
$$
\eta=(1,-1,1,-1)
$$
仍按 $I,Z,X,Y$ 排列。(5) 给 $\Gamma A_i\Gamma=\eta_i A_i$。同时 $F_i,G_i$ 的符号为 $-\eta_i$，$H_i$ 的 $g$ 部分为 $\eta_i$ 而 $h$ 部分为 $-\eta_i$。在 (1) 中取不匹配该分次的部分，具体令
$$
C'_i=(C_i-\eta_i\Gamma C_i\Gamma)/2,\qquad
E'_i=(E_i-\eta_i\Gamma E_i\Gamma)/2 .
$$
则
$$
C'_i A_j=A_i E'_j,\qquad E'-C'=(0,0,hQ,-hP) .
\tag{7}
$$
若一组矩阵 $B_i$ 无共同左核且行像之和为全空间，$L_i B_j=B_i T_j$ 必有 $L_i=B_i M,\ T_j=M B_j$。确实，令 $(\sum t_i B_i)M=\sum t_i L_i$，右乘所有 $B_j$ 检查良定义性即可。对 (7) 应用此事实，得到
$$
[M,U]=[M,V]=0,\qquad [M,P]=hQ,\qquad [M,Q]=-hP .
$$

共轭 $e^{tM}$ 使 $P,Q$ 在其指标上旋转，同时固定 $U,V$。$F$ 在 $X,Y$ 指标上的变换与这旋转对易，$G$ 也满足相同协变性。因此 (4) 的两个行空间分别在右乘 $e^{tM}$ 下不变。具体地，将 $yA_i=xF_i$ 的四行按该旋转线性组合，得到 $y(e^{tM}A_i e^{-tM})=x(e^{tM}F_i e^{-tM})$，对 $G$ 同理。微分可知 $JM\subset J,\ KM\subset K$。因 $P$ 保分次，$[M,P]=hQ$ 也保分次，但 $Q$ 交换两个空间。$h\ne0$ 且两空间交为零，故 $Q=0$，再由 $[M,Q]$ 得 $P=0$。

这时 (1) 的 $Y$ 行和列分别给出 $C_Y=0$ 和 $E_Y=0$，故 $gV=0$。只剩 $U$ 一个生成元，不可约性使块为一维，且当前排除了全零情形。这就是定理中的标量块。

### 两空间都为全空间

若 $J=K=\mathcal V$，把 $j,k$ 视为在右侧作用于行向量的矩阵 $J_0,K_0$，则 $F_i=J_0A_i,\ G_i=K_0A_i$。由 (6) 的统一形式
$$
a_x A_i=xE_i+b_xG_i+c_xF_i
$$
可知有矩阵 $M$ 使 $E_i=M A_i$，只需取 $xM=a_x-b_xK_0-c_xJ_0$。无共同左核保证良定义。

对每个 $n\ge1$，取单射
$$
\iota_n:\mathcal V\longrightarrow M_2(\mathbb C)^{\otimes n}\otimes\mathcal V,\qquad
x\longmapsto\sum_{s_1,\ldots,s_n}
  (s_1\otimes\cdots\otimes s_n)\otimes xA_{s_1}\cdots A_{s_n}.
$$
单射性由长度一逐次推出。$F_i=J_0 A_i$ 与 $G_i=K_0 A_i$ 表明像空间对第一位的 $Z$ 左乘和右乘都不变，因为这两个操作是 $G-iF$ 与 $G+iF$ 对应的物理变换。在最后一个物理位与辅助行空间的张量积上取线性算子 $B$，由
$$
B\iota_1(x)=\sum_s s\otimes x C_s
$$
在像上定义，再任意延拓。记 $D_n$ 为 $n$ 点开链的 $i[H_n,\cdot]/2$。由 (1) 把键项求和并加上场项，首位保留 $E_{s_1}$ 插入，末位保留负的 $C_{s_n}$ 插入，其余相消。即
$$
(D_n+B_{\rm end})\iota_n(x)=\iota_n(xM).
\tag{8}
$$

下面取 $n\ge2$，只用像空间在这些操作下的不变性。写 $L(A),R(A)$ 为物理左乘和右乘，$[D_n,L(A)]=L(D_n A)$、$[D_n,R(A)]=R(D_n A)$。对支撑在前 $n-1$ 位的 $A$，(8) 左侧的 $B_{\rm end}$ 与两种乘法都对易。由 $D_n Z_1=gY_1$ 得第一位 $Y$ 左右乘，再由局域乘法得 $X$。若已生成到 $j<n-1$，由
$$
D_n Y_j=hX_j-gZ_j+\mathbf1_{j>1}Z_{j-1}X_j+X_j Z_{j+1}
$$
的左右乘减去已知项，再乘 $X_j$ 得 $Z_{j+1}$，重复即可。故像空间对前 $n-1$ 位的所有左、右乘法不变。这些乘法的线性组合生成该物理向量空间的全部矩阵代数，任一非零不变空间维数至少为 $4^{n-1}$。而 $\iota_n$ 的像维数恒为 $\dim\mathcal V$，取大 $n$ 矛盾。

## 剩下的块可逆

现在设简单块非全零，也非上述标量块。已经证明 $J=K=0$。于是 $U,V$ 没有共同左核，$P,Q$ 也没有共同左核。在转置表示中取
$$
\widetilde A_i=A_i^{\mathsf T},\qquad
\widetilde C_i=-E_i^{\mathsf T},\qquad
\widetilde E_i=-C_i^{\mathsf T}.
$$
交换 $i,j$ 后转置可见它仍满足 (1)，且不可约。因此 $U,V$ 没有共同右核，$P,Q$ 也没有共同右核。这里左、右核指对应的共同零空间。

对 (1) 只取 $i,j\in\{I,Z\}$。右端消失，对 $U,V$ 用 (7) 后的因子分解，得
$$
C_I=U M,\quad C_Z=V M,\qquad
E_I=M U,\quad E_Z=M V .
$$
再以 $i=I,Z$ 和 $j=X,Y$ 取行，有
$$
U(M A_j-E_j)=V F_j,\qquad
V(M A_j-E_j)=U F_j .
\tag{9}
$$
$F_X=Q,\ F_Y=-P$ 的列像之和是整个列空间。由 (9) 定义 $z F_j=M A_j-E_j$。若 $\sum_{j=X,Y}F_j v_j=0$，则 $\sum_j(M A_j-E_j)v_j$ 同时被 $U,V$ 消去，故为零，定义一致。于是
$$
U z=V,\qquad V z=U .
$$
因此 $z^2=1$，且 $\operatorname{im}V\subset\operatorname{im}U$。由于 $U,V$ 的列像之和为全空间，$U$ 可逆，$V$ 也可逆。此处没有预设矩阵铅笔 $U+tV$ 中存在可逆成员。

由 (1) 的 $j=I$ 列得 $C_i=A_i M+F_i V U^{-1}$，从而有 (2)。写 $w=VU^{-1}=U z U^{-1}$，也有 $w^2=1$。把 (2) 代入两个活动指标的方程，得到
$$
\begin{aligned}
Q w P+P z Q&=0,& Q w Q-P z P&=0,\\
P w P-Q z Q&=0,& P w Q+Q z P&=0.
\end{aligned}
\tag{10}
$$
若行 $aP=0$，后两式给 $aQ z Q=aQ z P=0$，故 $aQ z=0$，再由 $z$ 可逆得 $aQ=0$，因此 $a=0$。若 $aQ=0$，前两式同理给 $aP=0$。这证明 $P,Q$ 都可逆。

上述结论是局部方程的代数约束。它没有直接给出任意简单块的完整分类，也没有证明一般无限权重守恒向量或电流原像必须具有有限维表示。
