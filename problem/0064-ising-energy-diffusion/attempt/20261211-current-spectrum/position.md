# 逐位置秩的刚性

2026-12-12 UTC。纸面证明。取原题参数，或任意 $gh\ne0$、单位 $ZZ$ 耦合。沿用 [有限维刚性](finite-state.md) 与 [简单块](simple.md) 的记号。下面只固定从左端读到**每个给定位置**的秩。不同位置可以用不同的行空间和转移矩阵。

## 定理

给定锚定字系数 $v$，末尾用 $I$ 补齐，记 $x_u$ 为读完前缀 $u$ 后的行函数，
$$
x_u(t)=v_{ut}.
$$
这里 $u$ 非空且首位非 $I$，$t$ 为任意有限字，计算时去掉 $ut$ 末尾的全部 $I$。可取 $t$ 为空。假设存在一个固定的 $b<\infty$，对每个 $n\ge1$ 都有
$$
\dim\operatorname{span}\{x_u:|u|=n\}\le b .
\tag{1}
$$
这就是按左端锚定后切在第 $n$ 位的行秩上界。在 Hilbert 空间中它等于在该处切开的 Schmidt 秩上界。若定义行秩时省去空余段，补入也至多增加一维。

设 $D_k=\delta_k/2$，$\xi=e^{-ik}$，$\mu\in\mathbb C$。若逐字方程 $(D_k-\mu)v=f$ 的源 $f$ 有有限跨度，则所有 $x_u$ 合在一起也只张成有限维空间。这个结论不要求 $v$ 平方可和。

若 $v$ 在涨落 Hilbert 空间中，则由[有限维刚性定理](finite-state.md)得 $v$ 有有限跨度。因此，在 (1) 允许的整个类中，非零本征向量只能是零动量、零频率的能量倍数，零动量能流没有精确原像。平方可和只用于最后调用该定理。没有对近似秩或一般 Hilbert 空间的解作同样的断言。

## 前缀行与两个移位

先在行函数中模去有限尾，即在余段最后一个占据点超过某个有限位置时恒为零的行。令 $\mathcal M$ 为这些前缀行的代数线性包，沿用 $x_u$ 表示商中的行。固定下一位给出 $x_u A_i=x_{ui}$，其中
$$
A=(U,V,P,Q),\quad
H=(0,-gQ,hQ,gV-hP),\quad
F=(0,0,Q,-P),\quad
G=(V,U,0,0)
$$
依次按 $I,Z,X,Y$ 排列。所有线性映射都作用在行的右边。取
$$
W_n=\operatorname{span}\{x_u:|u|=n\},\qquad
\mathcal E_n=\sum_{m\ge n}W_m ,
$$
并记 $W_n^{\rm a}$ 为长度 $n$ 且第一位在 $\{X,Y\}$ 的行的线性包。$W_n$ 的维数至多 $b$，$\mathcal E_1=\mathcal M$，$\sum_i\mathcal E_n A_i=\mathcal E_{n+1}$。目前所有和均为代数和。

有作用在 $\mathcal M$ 上的线性映射 $C_i$ 满足
$$
\begin{aligned}
C_i A_j-A_i C_j
 &= A_iH_j+F_iG_j+G_iF_j=:\mathcal R_{ij}(A),\\
W_n C_i &\subset W_n+W_{n+1}+W_{n+2}.
\end{aligned}
\tag{2}
$$
为核对这一点，令 $a_m$ 的字坐标为长 $m$ 的 $x_u$，首位 $I$ 的坐标补零。用 [边界方程](finite-state.md#边界方程) 的记号，取开链 $D_m=i[H_m,\cdot]/2$，首位物理操作 $F_1=\tfrac i2[Z_1,\cdot]$，并令 $B^-$ 读取首位 $Z$，去掉首位后在新首位作 $F_1$。对 $|u|=n\ge1$ 定义
$$
-x_u C_i=
\left(D_{n+1}a_{n+1}
  +\xi Z\otimes F_1a_n
  +\xi^{-1}B^-a_{n+2}
  -\mu a_{n+1}\right)_{ui}.
\tag{3}
$$
若 $\sum c_u x_u=0$ 在商中成立，把原方程用同样的系数在 $ui$ 后接任意末占据点充分远的余段。源项为零，因为前缀均从非 $I$ 开始。余段内部项及横跨 $i$ 和余段的键均不改 $u$，每个都由行关系消去，末占据点至多移一格。这证明 (3) 良定义，即使关系里有不同长度。再在末尾添 $j$，多出 $A_i H_j$ 和相邻键的两项，即得 (2)。$C_i$ 保持每个 $\mathcal E_n$。

## 抽象行引理

设 $\mathcal M$ 是任意复向量空间，由标记为首位非 $I$、长度至少一的所有有限字的行 $x_u$ 代数张成。给定作用在该空间上的线性映射 $A_i,C_i$，满足 $x_{ui}=x_u A_i$、(2)、(3)，各 $W_n$ 维数至多 $b$。式 (3) 中的 $a_m$ 只按标记行组成，允许任意 $\mu\in\mathbb C$、$\xi\in\mathbb C\setminus\{0\}$，并仍取 $gh\ne0$。则 $\mathcal M$ 有限维。无需这些行是任何标量系数的真实切片，也无需给定拓扑、尾条件或内积。

下面分两步证明 $\dim\mathcal M<\infty$。先只用 $U$ 和 $R=C_I$，特别地由 (2) 有 $RU=UR$。这一步得到每一行在反复补 $I$ 下都有有限维轨道。再用其余字母及完整的 (2)，证明若 $\mathcal M$ 无穷维，会出现一个商，在此商中这样的轨道不可能遍及所有深处的行。

## 每一行的空位轨道

令 $\mathcal N=\bigcup_{m\ge1}\ker U^m$。它对 $U,R$ 都不变。暂在 $\mathcal M/\mathcal N$ 中工作，以原符号记各空间的像。这里**只**把 $U,R$ 当作商上的算子，其它 $A_i,C_i$ 不必在此商上有定义。

$U$ 现在单射。因 $W_n U\subset W_{n+1}$ 且维数有界，最终 $W_n U=W_{n+1}$。同理最终 $W_n^{\rm a} U=W_{n+1}^{\rm a}$，也有 $\mathcal E_n U=\mathcal E_{n+1}$。引入两级空间
$$
\mathcal Z_n=\mathcal E_n/(W_n^{\rm a}+\mathcal E_{n+1}),\qquad
\mathcal L_n=(W_n^{\rm a}+\mathcal E_{n+1})/\mathcal E_{n+1}.
$$
充分大时 $U$ 分别给出到下一层的同构。记 $z_n(u)$ 为 $x_{Zu}$ 在 $\mathcal Z_n$ 的像，$p_n(u),q_n(u)$ 为 $x_{Xu},x_{Yu}$ 在 $\mathcal L_n$ 的像，$|u|=n-1$。

由 (3) 取 $i=I$，$R$ 给出 $\mathcal Z_n\to\mathcal L_n$ 和 $\mathcal L_n\to\mathcal Z_{n+1}$ 的映射。其作用为
$$
\begin{aligned}
 z_n(Xu')R&=-\xi q_n(u'I),&
 z_n(Yu')R&=\xi p_n(u'I),\\
 z_n(Iu')R&=z_n(Zu')R=0,\\
 p_n(u)R&=0,& q_n(u)R&=-g z_{n+1}(uI).
\end{aligned}
\tag{4}
$$
第一组公式取 $n\ge2$。确实，$W_n$ 中仅首位外延能留下长度 $n$ 的输入，输出首位必为 $Z$，外延后的第二位为活动字母。因此 $W_n^{\rm a}R\subset\mathcal E_{n+1}$，并给出第一组公式。对首位活动的输出，在长度 $n+1$ 且首位 $Z$ 的输入中只有首位横场 $Z\mapsto gY$ 能贡献，得最后一行。这也验证了换代表元无影响。尤其在 $\mathcal Z_n\to\mathcal Z_{n+1}$ 上，
$$
z_n(su')R^2=\xi g\,\mathbf1_{s=X}\,z_{n+1}(u'II).
\tag{5}
$$

若某个充分大的 $\mathcal Z_n$ 非零，可取一个非零字坐标，必要时用 $U$ 补一个 $I$，得到 $z_{|u|+1}(u)\ne0$ 且 $u$ 的第一处非 $X$ 字母在第 $k_0\ge1$ 位。以后再补多少 $I$ 都不为零。对任意正整数 $l$，取 $m\ge1+|u|+lk_0$。在同一个 $\mathcal Z_m$ 中取
$$
z_m(X^a u I^{m-1-a-|u|}),\qquad a=0,k_0,2k_0,\ldots,lk_0 .
$$
这些向量线性无关。对其中任意一项施加 $R^{2a}$，由 (5) 得 $(\xi g)^a$ 乘补过空位的非零坐标，所有较小 $a$ 的项则因第一个非 $X$ 被消去。从最大的 $a$ 开始逐个检验即得。取 $l\ge b$ 矛盾。

故 $\mathcal Z_n$ 最终为零。又 $W_n^{\rm a}=W_{n-1}^{\rm a}U$，在 $\mathcal L_n$ 中只需考虑末位为 $I$ 的活动首字母行，由 (4) 它们全部来自 $\mathcal Z_n$。所以 $\mathcal L_n$ 也最终为零，从而 $\mathcal E_n=\mathcal E_{n+1}$。

取足够大的 $n$。因 $W_{n+j}=W_n U^j$，此时 $\mathcal E_n$ 是以 $W_n$ 为有限生成集的 $\mathbb C[U]$ 模，且 $\mathcal E_n=\mathcal E_n U$。若以 $W_n$ 的基作生成元，可把每个生成元写成生成元的多项式组合再右乘 $U$。用伴随矩阵即得一个常数项为一的行列式多项式消去所有生成元。故 $\dim\mathcal E_n<\infty$，进而 $\dim(\mathcal M/\mathcal N)<\infty$。

回到原来的 $\mathcal M$。对任意 $x\in\mathcal M$，存在非零多项式 $p$ 使 $x p(U)\in\mathcal N$，再乘一个足够高的 $U$ 次幂便为零。即
$$
\dim\operatorname{span}\{xU^j:j\ge0\}<\infty\qquad (x\in\mathcal M).
\tag{6}
$$

## 线性增长的完备化

以下反设原 $\mathcal M$ 无穷维。则 $\mathcal E_n\supsetneq\mathcal E_{n+1}$ 对每个 $n$ 成立。否则某个 $W_n$ 包含于 $\sum_{j=1}^l W_{n+j}$，其中 $l$ 有限。追加任意字把这一包含关系传至所有更大的 $n$。逐步消去较小长度，任何有限组长度至少 $n$ 的行都可同时移入同一组相邻的 $l$ 层，维数至多 $lb$，矛盾。

令 $\widehat{\mathcal M}$ 为 $\mathcal M/\mathcal E_{n+1}$ 的逆极限。标量域取离散拓扑，逆极限只记录每个有限层是否最终相同。$\mathcal M$ 映到其中的像稠密，允许原映射有核。记
$$
\mathcal F_n=\overline{\mathcal E_{n+1}},\qquad
\mathcal F_0=\widehat{\mathcal M},\qquad
 n\le \dim(\widehat{\mathcal M}/\mathcal F_n)\le bn .
\tag{7}
$$
这里及下文的闭包均对上述线性拓扑取。所有 $A_i,C_i$ 连续延拓，(2) 保持，且
$$
\mathcal F_{n+1}=\sum_i\mathcal F_n A_i,\qquad
\mathcal F_n C_i\subset\mathcal F_n .
\tag{8}
$$

**拓扑事实。** 下面只用有限维空间的逆极限、闭子空间和连续线性映射。为便于核查，列出所用性质。这样的线性紧空间是一个离散向量空间的全部代数对偶，拓扑为逐点收敛。具体取所有有限层对偶的并，线性泛函在各层的相容限制恰是逆极限。连续泛函都来自某个有限层，连续线性映射因此都是离散向量空间线性映射的转置。闭子空间等于其零化子的零化子，因为不在闭子空间内的点可在某个有限层与其分离。由离散空间上的基延拓即得以下性质。

* 连续映射的像闭，有限个闭子空间的和也闭。闭子空间、商和像有同类的拓扑。连续线性单射在其像上的逆连续，连续满射有连续线性截面。
* 连续有限秩映射的核是开子空间，包含足够深的层。反过来，在某个深层为零的映射若连续，则秩有限。连续映射间以 $\doteq$ 表示相差连续有限秩映射。这一等价关系与加法、连续映射的复合相容。
* 对带诱导拓扑的闭子空间，以上的深层指与原层的交。对除以闭子空间的商，指原层的像。后文用到的有限和像闭，尤其保证 (8) 中的等式无需在右侧再取闭包。

### 两次取商

对所有 $A_i,C_i$ 共同不变的闭子空间取商，层取原层的像。若商无穷维，则每两层仍严格递降。否则由 (8) 从某层起相等，交为零给出有限维商。因此 (7) 也适用于任一这样的无穷维商。只要求 $A_i$ 不变时，除去 $C_i$ 的陈述，同一结论成立。

先取一个无穷维商 $M$，其每个非零闭的共同不变子空间都只有有限余维。确实，在商仍为无穷维的条件下，按包含关系取极大的闭共同不变子空间。对任意递增链，取并再闭包，每个有限层中的像已由链中某项达到，故 (7) 的下界仍成立，可用 Zorn 引理。再只对 $A_i$ 用同一方法，取 $M$ 的无穷维商 $Q_0$，其每个非零闭的 $A_i$ 不变子空间都只有有限余维。$M,Q_0$ 的层仍记作 $\mathcal F_n$，需要区分时加空间上标。以下称各 $A_i$ 不变为 $A$ 不变。

$C_i$ 不一定保持第二次取商的核。接下来专门处理这个问题，证明 $Q_0$ 上有一组满足 (2) 模有限秩的连续算子。用 $B_i^0$ 记 $A_i$ 在 $Q_0$ 的作用，$Q_0$ 本身的性质是
$$
\sum_i\mathcal F_n^{Q_0} B_i^0=\mathcal F_{n+1}^{Q_0},\qquad
 n\le h(n):=\dim Q_0/\mathcal F_n^{Q_0}\le bn .
\tag{9}
$$

### 递降层与相邻层的识别

令 $N_0=M$，$N_1=\ker(M\to Q_0)$，并定义
$$
N_{r+1}=\{x\in N_r:\ xC_i\in N_r\ \text{对每个 }i\},\qquad
Q_r=N_r/N_{r+1}\quad(r\ge1).
$$
各 $N_r$ 闭且 $A$ 不变，因为 $xA_i C_j=x C_i A_j-x\mathcal R_{ij}(A)$。在 $Q_r$ 上记字母为 $B_i^r$，$C_i$ 诱导的相邻层映射记作 $D_i^r:Q_r\to Q_{r-1}$，这里 $D_i^r$ 不是物理生成元。由定义和 (2)，
$$
\bigcap_i\ker D_i^r=0,\qquad
D_i^r B_j^{r-1}=B_i^r D_j^r .
\tag{10}
$$
$Q_0$ 没有非零的有限维 $A$ 不变子空间。此性质逐层传递。若 $T\subset Q_r$ 是这样的有限维空间，则 $\sum_i T D_i^r$ 是 $Q_{r-1}$ 中同类的空间，故为零，再用 (10) 得 $T=0$。特别地，每个非零层的 $B_i^r$ 无共同左核。

在 $S_r=\sum_i Q_r B_i^r$ 上定义
$$
\phi_r:\quad \sum_i x_i B_i^r\longmapsto\sum_i x_i D_i^r .
$$
(10) 给出
$$
\left(\sum_i x_i B_i^r\right)D_j^r
=\left(\sum_i x_i D_i^r\right)B_j^{r-1}.
$$
由两边的共同核为零，$\phi_r$ 良定义且单射。连续性由从 $Q_r^4$ 到 $S_r$ 的连续截面得到。它与 $A$ 作用相容，具体地
$$
B_i^r\phi_r=D_i^r,\qquad \phi_r B_i^{r-1}=D_i^r|_{S_r}.
\tag{11}
$$
**不需要** $S_r$ 在 $Q_r$ 中余维有限。

对每个非零层，可以在某个 $\mathcal F_m^{Q_0}$ 上定义连续单射 $I_r$ 到 $Q_r$，与 $A$ 作用相容。$I_0$ 取恒等。要求 $r\ge1$ 时像包含在 $S_r$ 中，且
$$
I_r\phi_r=I_{r-1},\qquad I_rD_i^r=B_i^0 I_{r-1}
\tag{12}
$$
在足够深的层成立。并且每个 $Q_r$ 的非零闭 $A$ 不变子空间都包含某个足够深的 $I_r(\mathcal F_l^{Q_0})$，这里用通常的像空间记法。

为证此事，在第零层用第二次取商的极大性。若在 $r-1$ 已证，对任意 $Q_r$ 的非零闭 $A$ 不变子空间 $T$，$\sum_i T B_i^r$ 是 $S_r$ 内的非零闭 $A$ 不变子空间，故其 $\phi_r$ 像包含某个 $I_{r-1}(\mathcal F_l^{Q_0})$。先取 $T=Q_r$，在这样的层上用 $\phi_r^{-1}$ 定义 $I_r$，然后对任意 $T$ 用同一逆映射。由 (11) 得 (12)。

### 层数有限

给 $Q_r$ 取由 $N_r\cap\mathcal F_n^M$ 的像组成的层。$D_i^r$ 保持层号，因为 $C_i$ 保持 $\mathcal F_n^M$。固定 $r$ 和适用于 (12) 整条链的 $m$。对 $n>m+r$，由 (9) 可选一条长 $n-1$ 的字母路径，始于 $Q_0$ 某行，终点在 $\mathcal F_{n-1}^{Q_0}$ 而不在 $\mathcal F_n^{Q_0}$。记它的前 $l$ 步后为 $v_l$。每个 $v_l$ 都有准确的层号 $l$，若提前落深一层则终点也会落深一层。

第 $r$ 层中 $v_l I_r$，$m\le l<n-r$，在模去层号 $n$ 后仍线性无关。若不然，在关系中取最小的 $l$，沿所选路径从该处再走 $r$ 步，但用 $D^{r},D^{r-1},\ldots,D^1$ 对应的字母。由 (12)，在 $Q_0$ 中该项变为 $v_{l+r}$，其它项至少深一层，不可能落在 $\mathcal F_n^{Q_0}$ 中。所以第 $r$ 层对 $\dim M/\mathcal F_n^M$ 至少贡献 $n-r-m$ 维。对任意固定的有限组非零层，维数贡献可以相加，这是在 $M/\mathcal F_n^M$ 上由 $N_r$ 的像作递降过滤。由 (7) 除以 $n$ 后令 $n\to\infty$，非零层数至多 $b$。

若某层 $Q_r=0$，则 $N_r=N_{r+1}$，从而 $N_r$ 也对各 $C_i$ 不变。$r\ge1$ 时它在 $M$ 中余维无穷，故由第一次取商的极大性，$N_r=0$。于是上述过滤在有限步到达零。

### 在第零层恢复矩阵等式

设非零层为 $0,\ldots,s$。按过滤作连续线性分裂 $M=\bigoplus_{r=0}^s Q_r$，以下只用有限个块。按行作用，$A_i$ 为上三角，对角为 $B_i^r$，从 $r$ 到 $r+1$ 的块记为 $X_i^r$。$C_i$ 从第 $r$ 层最多降到 $r-1$，所降一层的块为 $D_i^r$，对角块记 $Y_i^r$。记 $B_i=B_i^0$。每个 $I_r$ 从其定义域连续延拓到 $Q_0$，可以在有限维补空间上取零。因而 $I_rB_i^r\doteq B_i I_r$，(12) 也模有限秩成立。

令
$$
Z_i^r=I_r X_i^r,\qquad
T_i^r=I_rY_i^r-Z_i^{r-1},\qquad Z_i^{-1}=Z_i^s=0 .
$$
$Z_i^r$ 从 $Q_0$ 到 $Q_{r+1}$，$T_i^r$ 到 $Q_r$。读取 (2) 的第 $r$ 个对角块，其左端为
$$
Y_i^r B_j^r-B_i^rY_j^r+D_i^r X_j^{r-1}-X_i^r D_j^{r+1},
$$
不存在的块省去。左乘 $I_r$ 再用 (12) 得
$$
T_i^r B_j^r-B_i T_j^r+Z_i^{r-1} B_j^r-Z_i^r D_j^{r+1}
\doteq \mathcal R_{ij}(B)I_r .
\tag{13}
$$

从最高层 $s$ 向下求和。更明确地，在某一步有
$$
L_i^r B_j^r-B_i L_j^r+Z_i^{r-1} B_j^r
\doteq (s-r+1)\mathcal R_{ij}(B)I_r ,
\tag{14}
$$
初始 $L_i^s=T_i^s$。若 $r>0$，将 (14) 模掉 $S_r$。右侧落在 $S_r$，左侧只剩 $-B_i L_j^r$。因此 $L_j^r$ 在 $Q_r/S_r$ 中的像只有有限维，因为 $\sum_i Q_0 B_i=\mathcal F_1^{Q_0}$ 余维有限。将 $L_j^r$ 投到 $S_r$ 只改有限秩。于是可以在 (14) 右乘 $\phi_r$，使用 (11)、(12)。这一步的 $Z_i^{r-1}B_j^r\phi_r=Z_i^{r-1}D_j^r$ 恰与下一层 (13) 的负项相消。取
$$
L_i^{r-1}=T_i^{r-1}+L_i^r\phi_r
$$
即得下一步的 (14)。这里 $\phi_r$ 如有必要先经投影连续延拓，故有限秩误差仍为有限秩。

最终置 $C_i'=L_i^0/(s+1)$，则在 $Q_0$ 上
$$
C_i' B_j-B_i(C_j'+H_j(B))
\doteq F_i(B)G_j(B)+G_i(B)F_j(B).
\tag{15}
$$
这就恢复了所需等式。不是把 $C_i$ 直接当作 $Q_0$ 上的算子。

## 第零层的空位矩阵只有有限维核

下面证明 (9)、(15) 和 $Q_0$ 上非零闭 $A$ 不变子空间均余维有限，迫使 $B_I$ 的核有限维。为少换字母，本节暂把 (15) 的 $B_i,C'_i$ 重记为 $A_i,C_i$，仍用 $U,V,P,Q$、$E_i=C_i+H_i$、$R=C_I$。这一段不使用 $C_i$ 保持层号。

### 空间与对偶的共同论证

取 $\mathcal V=Q_0$ 或其连续对偶 $Q_0^\vee$。后者是离散空间，在后者上用转置的 $A_i$、负转置的 $E_i,C_i$ 分别作为 $A_i,C_i,E_i$。交换两个指标后转置即得 (15)。离散侧的映射都是线性的，转回线性紧空间时自动连续。以下“有限”指有限维，“余有限”指余维有限。对这两种 $\mathcal V$ 有如下共同性质。

* $\iota(x)=(xA_i)_i$ 的核有限，且 $\sum_i\mathcal V A_i$ 余有限。在 $Q_0$ 上已知共同核为零，行像之和是第一层。对偶侧由这两条的转置得到。
* 若闭子空间 $S$ 满足 $SA_i$ 在 $\mathcal V/S$ 中的像对每个 $i$ 都有限，称此处的包含关系为 $SA_i\subset_{\rm f}S$，则 $S$ 只可能有限或余有限。在 $Q_0$ 上，因为连续有限秩映射在深层为零，存在一个 $m$ 使 $S\cap\mathcal F_m^{Q_0}$ 真正 $A$ 不变。若 $S$ 无穷维，此交非零，故余有限。在对偶侧，将上述关系转置到零化子 $S^\perp\subset Q_0$ 即可。具体地，$S^\perp\to Q_0/S^\perp$ 的相应映射与 $S\to Q_0^\vee/S$ 的映射互为转置。
* 一般地，$T\subset_{\rm f}S$ 表示 $T$ 模 $S$ 的像有限。若从某个空间取行 $x$，有随 $x$ 线性连续变化的 $y$，使 $y A_i=x F_i$ 对所有 $i$ 模有限秩成立，则在该空间某个余有限子空间上等式精确成立。其它有限组等式同理。若某行值映射右乘每个 $A_i$ 后都只有有限秩，则它本身亦只有有限秩，因为 $\ker\iota$ 有限。

在 $\mathcal V$ 上定义
$$
J=\{x:\exists y,\ yA_i=xF_i\ \forall i\},\qquad
K=\{x:\exists y,\ yA_i=xG_i\ \forall i\}.
$$
它们是闭子空间，因 $\operatorname{im}\iota$ 闭。实现行 $y$ 不必唯一，取连续线性选择 $j(x),k(x)$。则有下表，每个包含均按 $\subset_{\rm f}$ 理解。
$$
\begin{array}{c|cccc}
 & U&V&P&Q\\ \hline
J&J&K&J&K\\
K&K&J&K&J
\end{array}
\tag{16}
$$

说明 [简单块稿式 (5)](simple.md#行空间中的两个子空间) 的论证在此处的修改。取 $\sum_i t_i(x) A_i\doteq x$，其中 $t_i$ 为连续线性映射，由余有限行像的线性截面取得。令 $a_x,b_x,c_x$ 分别为 $\sum_i t_i(x)$ 与 $C_i,F_i,G_i$ 的逐项乘积之和。于是
$$
a_x A_i\doteq x E_i+b_x G_i+c_x F_i .
$$
当 $x\in J$、$y=j(x)$，右乘每个 $A_i$ 检查 $y C_X\doteq x C_Y,\ y C_Y\doteq-x C_X$，这里正是用共同核有限。故取 $a=a_x+c_y,\ b'=c_x-a_y$，有 $aP\doteq b'Q,\ aQ\doteq gxV-b'P$，继而
$$
(a C_X-b'C_Y)A_i\doteq g xV G_i,\qquad
(a C_Y+b'C_X)A_i\doteq g xV E_i .
$$
所以 $JV\subset_{\rm f}K,\ JU\subset_{\rm f}J$。当 $x\in K$、$y=k(x)$，同理 $y C_Z\doteq xR,\ yR\doteq x C_Z$。取 $a=a_x+b_y,\ b'=b_x+a_y$ 得 $aU\doteq b'V,\ aV\doteq b'U-gxQ$，因此
$$
(aR-b'C_Z)A_i\doteq-g xQ F_i,\qquad
(a C_Z-b'R)A_i\doteq-g xQ E_i .
$$
所以 $KQ\subset_{\rm f}J,\ KP\subset_{\rm f}K$。用 $j(J)\subset K,\ k(K)\subset J$ 得其余格。由 (16)，$J+K$ 和 $J\cap K$ 各自均有限或余有限。

### 模有限秩的两项工具

若一组连续算子 $T_i$ 的共同核有限、行像之和余有限，且 $L_i T_j\doteq T_i N_j$ 对所有指标成立，则有连续 $M'$ 使
$$
L_i\doteq T_i M',\qquad N_j\doteq M'T_j .
\tag{17}
$$
取 $\sum_i t_i(x)T_i\doteq x$，置 $xM'=\sum_i t_i(x)L_i$。先右乘 $T_j$ 得第二式，再代回由共同核有限得第一式。

另一项是 $J,K$ 不可能同时余有限。反设如此，则有连续 $J_0,K_0$ 使 $F_i\doteq J_0 A_i,\ G_i\doteq K_0 A_i$。把实现行选取在补空间上置零即可。由 $a_x A_i$ 的等式，取 $xM'=a_x-b_xK_0-c_xJ_0$，得 $E_i\doteq M'A_i$。

将 $\iota$ 的四个坐标视作一个物理 Pauli 位。取 $\iota_2(x)=(x A_i A_j)_{ij}$，即对 $\iota(x)$ 的每个坐标再施加 $\iota$。记其像为 $S_2$。只在第一物理位左、右乘 $Z$，对应 $G-iF,G+iF$，故 $S_2$ 在这些操作下模有限维不变。第二位与末端行空间上有连续算子 $B_{\rm end}$ 使
$$
 B_{\rm end}\iota(x)\doteq (x C_i)_i .
$$
这是因为 $\ker\iota$ 有限，且像有连续补空间。这里物理空间的算子按通常左作用记，$\doteq$ 是对变量 $x$ 的等式。由 (15)，两点开链作用满足
$$
(D_2+B_{\rm end})\iota_2(x)\doteq\iota_2(xM') ,
$$
末端算子只作用在第二位和行空间。故 $S_2$ 在 $D_2+B_{\rm end}$ 下也模有限维不变。保持这种不变性的算子对加法、复合和对易封闭。与第一位左右乘 $Z$ 对易，因 $D_2 Z_1=gY_1$，得到第一位左右乘 $Y$，再由乘法得到 $X$。这就生成第一物理位的全矩阵代数。

从 $S_2$ 退回 $S_1=\operatorname{im}\iota$，这一不变性仍成立。确实，从第一位四元组到两位的逐坐标 $\iota$ 有有限维核，并与第一位的矩阵作用对易。若其像模 $S_2$ 有限，则原集合的线性包模 $S_1$ 也有限。对 $S_1$ 用第一位的矩阵单位，可将每个 $\mathcal V A_i$ 单独放入任一坐标，模 $S_1$ 的像都有限。因行像之和余有限，$S_1$ 在 $\mathcal V^4$ 中余有限。

若 $\mathcal V=Q_0$，记此余维为 $c$。因 $\iota$ 把 $\mathcal F_n^{Q_0}$ 送入 $(\mathcal F_{n+1}^{Q_0})^4$，得到 $4h(n+1)\le h(n)+c$，与 (9) 矛盾。若 $\mathcal V=Q_0^\vee$，转置可知 $Q_0^4\to Q_0,\ (x_i)\mapsto\sum_i x_i B_i$ 仅有有限维核，记其维数为 $c$。它把 $(\mathcal F_n^{Q_0})^4$ 映满 $\mathcal F_{n+1}^{Q_0}$，故
$$
h(n+1)-h(1)\ge4h(n)-c .
$$
由 $h(n)\ge n$ 起于足够大的 $n$ 迭代，违反线性上界。两侧都得矛盾。

### 直和分次或两个小核

现在 $J\cap K$ 必有限。若在某一侧 $J+K$ 余有限，则可选连续对合 $\Gamma$，正、负空间分别与 $J,K$ 只差有限维。取掉交的有限维部分，再给总和补上有限维即可。用 (16) 得
$$
\Gamma A_i\Gamma\doteq\eta_i A_i,\qquad
\eta=(1,-1,1,-1).
$$
由 [简单块的分次计算](simple.md#直和分次)，$C'_i=(C_i-\eta_i\Gamma C_i\Gamma)/2$ 和同样定义的 $E'_i$ 满足 $C'_i A_j\doteq A_i E'_j$，而 $E'_i-C'_i$ 模有限秩等于 $H_i$ 中的 $h$ 项。由 (17) 有连续 $M'$ 满足
$$
[M',U]\doteq[M',V]\doteq0,\qquad
[M',P]\doteq hQ,\qquad [M',Q]\doteq-hP .
$$
这里不需要对无穷维算子取指数。例如 $x\in J,\ y=j(x)$，则
$$
(yM')A_i-(xM')F_i
=y[M',A_i]-x[M',F_i]\doteq0
$$
因为 $h$ 给出的旋转与 $F$ 的字母变换对易。$K$ 同理。故 $M'$ 模有限秩保持这个分次，$[M',P]$ 也如此，而 $Q$ 交换分次。于是 $h\ne0$ 给出 $Q\doteq0$，进而 $P\doteq0$。由 (15) 的 $Y$ 行和列，$C_Y\doteq E_Y\doteq0$，从而 $V\doteq0$。若是在对偶侧得到此结论，将它转回 $Q_0$ 即可。由 $\ker\iota$ 有限，$Q_0$ 上的 $U$ 必只有有限维核。

剩下的情形为在两侧 $J,K$ 都有限。于是 $Q_0$ 上 $U,V$ 的共同核有限，$P,Q$ 的共同核也有限。由对偶侧同样的结论，各对的行像之和余有限。对 (15) 的 $I,Z$ 两指标用 (17)，有
$$
C_I\doteq U M',\qquad C_Z\doteq V M' .
$$
再取 $i=I,Z$ 和 $j=X,Y$，得到
$$
U(M'A_j-E_j)\doteq V F_j,\qquad
V(M'A_j-E_j)\doteq U F_j .
$$
取连续选择 $a(x),b'(x)$ 使 $x\doteq a(x)U+b'(x)V$，置 $xz=a(x)V+b'(x)U$。则 $M'A_j-E_j\doteq zF_j$。代回得 $(Uz-V)F_j\doteq0$，而 $F_X,F_Y$ 的共同核有限，故 $Uz\doteq V$。这样 $\ker U$ 的行经 $V$ 只有有限维像，因 $U,V$ 的共同核有限，$\ker U$ 自身有限。至此在全部情形下均有
$$
\dim\ker B_I^0<\infty .
\tag{18}
$$

## 矛盾与原行空间

$Q_0$ 上取足够深的 $\mathcal F_l^{Q_0}$，它与 (18) 的有限维核交为零，因为这些层递降且交为零。因 (9)，这一层非零，并被 $B_I^0$ 保持。原始行的像在 $Q_0$ 中稠密，因此开子空间 $\mathcal F_l^{Q_0}$ 内有一个来自原始行空间的非零向量 $x$。由 (6)，它的 $B_I^0$ 轨道只张成有限维空间。有限维空间与 $\mathcal F_n^{Q_0}$ 的交最终为零，而右乘 $B_I^0$ 每次至少向深层推进一格。因此 $x$ 被某个 $B_I^0$ 的正次幂消去。这与在 $\mathcal F_l^{Q_0}$ 上的单射性矛盾，证明 $\mathcal M$ 有限维。

最后从模去有限尾的行回到真实行。取商中有限个基向量的真实代表。每个代表追加一个字母后，与相应基组合只差一条有限尾行。同样，长度一各行与基组合相差有限尾。这里只出现有限多个差值，因此它们的余段末占据点有共同上限。继续追加均不增加该上限。所有真实行及其差仍满足 $x(tI)=x(t)$，因而只需保留到此上限的有限个坐标，纯空位后缀也只占一个坐标。于是全部真实前缀行的线性包有限维。取此空间的公共追加矩阵，以首字母选初始行，空余段取值作输出，必要时加一个开始状态即得 [有限维表示](finite-state.md#首尾补齐与有限状态)。

这项结论要求每个给定位置的秩有同一有限上界。它排除了这一范围内精确的额外守恒密度和能流原像，尚未给出对增长的秩或联合低频极限的控制。
