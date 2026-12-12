# 四次模型中低 Clifford 阶对易分量向高阶的传播

**状态。** 本文给出纸面证明，尚待独立复核。结论对真实独立高斯四次模型、每个样本中所有给定阶的系数方向、所有频率同时成立。除去显式的一个热趋势方向之后，精确能量对角投影在该阶的压缩范数为 $O_d(1/\log N)$。这给出 [rank.md](rank.md) 中矩阵的一项无条件估计，仍远高于其中足以证明强 ETH 的指数小尺度。另由此确定了[四次转移矩阵](compression.md)的全部固定序号慢模及其本征值的前两阶修正，见 (33)。

## 结论

令 $N=8k+2$，$H$ 为[题面](../../problem.md)的 Hamiltonian，$\tau$ 为全自旋空间归一化迹，内积 $\langle X,Y\rangle=\tau(X^\ast Y)$，$\|\cdot\|_2$ 为对应范数。记

$$
 \mathscr L X=\frac{\sqrt N}{4}[H,X].
$$

它在矩阵 Hilbert 空间上自伴。以正交基 $e_1,\ldots,e_N$ 定义实四形式

$$
 T=\binom{N-1}3^{-1/2}\sum_{|I|=4}J_I e_I,\qquad
 e_I=e_{i_1}\wedge\cdots\wedge e_{i_4},\quad i_1<\cdots<i_4 .
$$

把复外代数的标准正交基 $e_I$ 等距映成按升序排列、**不加相位**的 Clifford 乘积 $\gamma_I$。记 $V_d$ 为该对应下的 $d$ 阶子空间，$d$ 固定、正且偶。令

$$
 W_d=
 \begin{cases}
   V_d\ominus\mathbb C\,T^{\wedge(d/4)}, & 4\mid d,\\
   V_d, & 4\nmid d .
 \end{cases}
$$

排除的向量是 $H^{d/4}$ 的最高 Clifford 阶分量乘以非零标量。没有要求它本身与 $H$ 对易。

**定理。** 以趋一概率，对所有 $f\in W_d$、$\omega\in\mathbb R$ 和 $0\le\eta\le1$ 同时有

$$
 \boxed{\displaystyle
 \big\|\mathbf1_{[\omega-\eta,\omega+\eta]}(\mathscr L) f\big\|_2^2
 \le
 \frac{C_d}{1+\log\min(N,\eta^{-1})}\,\|f\|_2^2.}
 \tag{1}
$$

$\eta=0$ 时取 $\eta^{-1}=+\infty$。特别地对正宇称块中任意正交本征基 $\psi_j$，记 $D_+=2^{N/2-1}$，则对任意固定正偶数 $d$ 有

$$
 \sup_{\substack{f\in W_d\\\|f\|_2=1}}
 \frac1{D_+}\sum_j|\langle\psi_j,f\psi_j\rangle|^2
 \le \frac{2C_d}{1+\log N}.
 \tag{2}
$$

因为能量对角位于 $\mathscr L$ 的核中，且正宇称的归一化迹至多损失因子二。$N>2d$ 时，$V_d$ 到正宇称块的限制在相应的归一化内积下仍等距。因而 (2) 控制 [rank.md 的 $G_I$](rank.md) 对任意能量区间 $I$ 的第一大特征值（$4\nmid d$）或第二大特征值（$4\mid d$），上界为 $2C_d D_+/(1+\log N)$。相位选择对该结论没有影响。

证明分为三步。首先对三形式的产生、湮灭算符建立带两个自由 Majorana 指标的反对易估计。随后把外乘 $T$ 生成的方向分离出来，在其余方向上构造正交换子。最后在一系列尺度上求解带耗散项的截断方程。不同尺度的误差分别集中在不同的 Clifford 阶，因而能把它们的平方和控制住。

## 外代数表示

记 $\mathcal F_s=\Lambda^s\mathbb C^N$，$\mathcal F=\bigoplus_{s=0}^N\mathcal F_s$，$\mathcal N|_{\mathcal F_s}=s$。对外形式 $u$，$L_u$ 表示左外乘，$L_u^\ast$ 是其伴随。令

$$
 c_i=L_{e_i},\quad a_i=c_i^\ast,\qquad
 T_i=a_i T,\quad t_i^\ast=L_{T_i},\quad t_i=L_{T_i}^\ast,
 \qquad D=\sum_i t_i^\ast a_i .
$$

这些 $a_i,c_i$ 作用于矩阵所对应的外代数，满足 $\{a_i,c_j\}=\delta_{ij}$，两个产生或两个湮灭之间的反对易子为零。$D$ 把阶数提高二，且是保持奇偶性的导子。通过前述等距映射，

$$
 \mathscr L=D+D^\ast.
 \tag{3}
$$

事实上，四次项与 Clifford 单项式的交换子只在交集大小为一或三时有贡献，阶数变化为 $\pm2$。在单个 $\gamma_i$ 上四形式的交换子为 $-2T_i$ 对应的 Clifford 元。由于 $H$ 对应 $-2T/\sqrt N$，升阶部分在 $e_i$ 上为 $T_i$，在任意单项式上由导子规则得 $D$。降阶部分由自伴性确定。

下面常用两种由反对易关系得出的计算。第一，对映射 $B:\mathcal F_k\to\mathcal F_l$，按基矩阵元写出的正规序算符

$$
 \sum_{|I|=l,\ |J|=k} B_{IJ}L_{e_I}L_{e_J}^\ast
$$

在 $\mathcal F_s$ 上的范数至多

$$
 \sqrt{\binom sk\binom{s-k+l}l}\,\|B\|.
 \tag{4}
$$

这是因为先作 $x\mapsto(L_{e_J}^\ast x)_J$，其范数平方为 $\binom sk$，再使用 $B$ 和相应的产生行算符。带辅助 Hilbert 空间的算符值矩阵元也有同一估计。约定湮灭阶数超过输入阶数时算符为零。本文所有未标下标的算符范数均取相应 Hilbert 空间的诱导范数。

第二，记 $a_I=L_{e_I}^\ast$。对实的 $p$ 形式 $u$ 和 $q$ 形式 $v$ 有

$$
 L_u^\ast L_v
 =\sum_{h=0}^{\min(p,q)}(-1)^{(p-h)(q-h)}
   \sum_{|I|=h} L_{a_I v} L_{a_I u}^\ast .
 \tag{5}
$$

可在两个坐标外积上逐项验证。将湮灭算符移过产生算符，每次选取反对易关系中的标量项就配掉一个共同指标。固定配掉的指标集合 $I$，先在两组外积中将 $I$ 移到最前给出 $a_I v,a_I u$ 的符号。余下 $p-h$ 和 $q-h$ 个因子互换次序给出显示的符号。按坐标外积展开即得 (5)。

## 三形式的反对易估计

记 $G_{ij}=\langle T_i,T_j\rangle$，$\mathsf F_{(i,j),(k,l)}=T_{ijkl}$，其中成对指标递增，$T_{ijkl}$ 为 $T$ 的反对称坐标。写 $\varepsilon_N=N^{-3/4}$。下文的随机矩阵范数估计在同一概率趋一的事件上成立，绝对常数可逐式变化。先建立

$$
 \|G-I\|\le C/N,\qquad
 \|\mathsf F\|\le C N^{-1/2},
 \tag{6}
$$

以及在 $\mathbb C^N\otimes\mathcal F_s$ 上的块矩阵恒等式和界

$$
 \boxed{\displaystyle
 \big(\{t_i,t_j^\ast\}\big)_{ij}
 = I+\frac3{N-1}(c_i a_j)_{ij}+E_s,
 \qquad \|E_s\|\le C(s+1)^2\varepsilon_N .}
 \tag{7}
$$

块指标 $i$ 是输出，$j$ 是输入。增强项 $(c_i a_j)_{ij}$ 的范数可达 $N$ 的量级，须保留。

### 两个底层矩阵

设 $F_{ik}=L_{a_kT_i}$ 和 $Y_{i;kl}=L_{a_l a_k T_i}$。令

$$
 A_{ij}=\sum_{k<l}Y_{j;kl}Y_{i;kl}^\ast,\qquad
 B_{ij}=\sum_k F_{jk}F_{ik}^\ast .
$$

由 (5)，

$$
 \{t_i,t_j^\ast\}=G_{ij}I-A_{ij}+B_{ij}.
 \tag{8}
$$

$A,B$ 分别从 $\mathcal F_1,\mathcal F_2$ 上的底层矩阵按 (4) 提升。底层矩阵的元素为

$$
 A^{(1)}_{ib,ja}=\sum_{k<l} T_{ikla}T_{jklb},\qquad
 B^{(2)}_{iB,jA}=\sum_k T_{ikA}T_{jkB},
 \tag{9}
$$

其中第二式中的 $A,B$ 作为下标各为递增二元组。注意 (9) 中自由指标在两个张量因子上的位置发生了交换。记 $v=\binom{N-1}3^{-1}$，则

$$
 \begin{aligned}
 \mathbb E A^{(1)}_{ib,ja}
 &=\frac3{N-1}(\delta_{ij}\delta_{ba}-\delta_{ib}\delta_{ja}),\\
 \mathbb E B^{(2)}_{iB,jA}
 &=\frac6{(N-1)(N-2)}
   \left(\delta_{ij}\delta_{BA}-\langle e_B,c_i a_j e_A\rangle\right).
 \end{aligned}
 \tag{10}
$$

第一式由 $\binom{N-2}2v=3/(N-1)$ 得到。第二式中对每组相同的非零三指标有 $N-3$ 个可能的 $k$，系数为 $(N-3)v$，符号由 $\langle e_j\wedge e_B,e_i\wedge e_A\rangle$ 确定。由于 $(c_i a_j)_{ij}$ 是行算符 $(a_j)_j$ 的 Gram 矩阵，其在 $\mathbb C^N\otimes\mathcal F_s$ 上范数至多 $N$。故 $\|\mathbb E B^{(2)}\|\le C/N$。而 $A^{(1)}$ 的期望提升到阶 $s$ 正是

$$
 \frac3{N-1}\left(s\,\delta_{ij}I-c_i a_j\right)_{ij}.
$$

### 集中与指标交换

先核对 (6)。对任意固定实单位向量 $u$，$\|\sum_i u_i T_i\|^2$ 服从 $v\chi^2_{1/v}$，因为高斯四形式在正交变换下不变。其离开一的尾在偏移 $x>0$ 时至多 $2\exp(-c\min(x^2,x)/v)$，由卡方矩母函数即得。取单位球面 $1/4$ 网，至多 $9^N$ 个点，用对称矩阵的二次型逼近范数，得 $\|G-I\|\le C/N$ 以概率 $1-e^{-cN}$ 成立，且 $\mathbb E\|G\|\le C$。对 $\mathsf F$，每个独立系数只出现在六个有符号位置，故任意两个实单位向量之间的矩阵元方差不超过 $6v$。双球面网给出 $\|\mathsf F\|\le C N^{-1/2}$ 的失败概率至多 $e^{-cN^2}$，且 $\mathbb E\|\mathsf F\|^2\le C/N$。所述矩界由相同尾界积分得到。

为控制 (9) 中交换指标后的范数，先记录一个高斯矩阵估计。若 $Y=\sum_a g_a R_a$，$g_a$ 独立标准实高斯，$R_a$ 的行列数之和是 $n$，则

$$
 \mathbb E\|Y\|\le C\sqrt{\log(2n)}
 \max\left\{\left\|\sum_a R_a R_a^\ast\right\|^{1/2},
            \left\|\sum_a R_a^\ast R_a\right\|^{1/2}\right\}.
 \tag{11}
$$

把各矩阵换为以它和其伴随为两个非对角块的 Hermitian 矩阵即可只证自伴情形。此时高斯分部积分将 $\mathbb E\operatorname{Tr}Y^{2h}$ 写成 $\sum_a\sum_{l=0}^{2h-2}\mathbb E\operatorname{Tr}(R_a Y^l R_a Y^{2h-2-l})$。在 $Y$ 本征基中对两个本征值绝对值的幂用加权算术几何均值，单个迹的绝对值至多 $\operatorname{Tr}(R_a^2|Y|^{2h-2})$。$h=1$ 直接成立。迭代得 $n(2h-1)!!\|\sum_a R_a^2\|^h$，取 $h=\lceil\log(2n)\rceil$ 即得 (11)。

对 (9) 中任一二次矩阵 $K(T,T)$，以独立副本 $T'$ 代替第二个因子。由 Jensen 和 $(T\pm T')/\sqrt2$ 独立同分布，

$$
 \mathbb E\|K(T,T)-\mathbb EK(T,T)\|
 \le\mathbb E\|K(T,T)-K(T',T')\|
 \le2\,\mathbb E\|K(T,T')\|.
 \tag{12}
$$

固定 $T$，定义矩阵 $U_{kl}(i,a)=T_{ikla}$，$V_k(i,A)=T_{ikA}$。把 (9) 的两个输入指标交换次序，只对输入端作一个酉置换，则解耦后的两个矩阵分别成为

$$
 \sum_{j,b,k<l} T'_{jklb}\,U_{kl}\otimes |b\rangle\langle j|,
 \qquad
 \sum_{j,B,k} T'_{jkB}\,V_k\otimes |B\rangle\langle j|.
 \tag{13}
$$

同一独立高斯变量在每个和里出现至多 $24$ 次。合并重复项时，由 $\left(\sum R_i\right)\left(\sum R_i\right)^\ast\preceq 24\sum R_iR_i^\ast$ 和反向的同类式子，(11) 的两个方差上界都只损失常数。直接计数给出

$$
 \sum_{k<l} U_{kl}U_{kl}^\ast
 =\sum_{k<l}U_{kl}^\ast U_{kl}=3G,\qquad
 \sum_k V_k V_k^\ast=3G,\qquad
 \sum_k V_k^\ast V_k=2\mathsf F^\ast\mathsf F .
$$

所以 (13) 第一式的两个方差范数至多 $CvN\|G\|$，第二式的两个方差范数分别至多 $CvN\|G\|$ 和 $Cv\binom N2\|\mathsf F\|^2$。例如第二式左方差中 $\sum_{j,B}|B\rangle\langle B|=N I$，右方差中 $\sum_{j,B}|j\rangle\langle j|=\binom N2 I$，丢掉禁止指标只减小正矩阵和。三类上界的期望均为 $O(N^{-2})$。由 (11)–(12)，两种底层中心矩阵的期望范数均为 $O(\sqrt{\log N}/N)$。Markov 不等式给出同时至多 $\varepsilon_N$ 的高概率界。再用 (4)、(8)、(10) 就得到 (7)，适用于同一样本的所有阶 $s$。

后面还需要块算符 $Q=(Q_{ji})$，其第 $j$ 行第 $i$ 列是 $Q_{ji}=\{a_j,t_i^\ast\}=F_{ij}$。由 (5) 的二形式情形，

$$
 (Q^\ast Q)_{ih}=\sum_j F_{ij}^\ast F_{hj}
   =3 G_{ih}I-2 A_{ih}+B_{ih}.
 \tag{14}
$$

这里完整收缩的每个三元组有三种选法，二重收缩的每对指标有两个次序。故同一事件上，只要 $(s+1)^2\varepsilon_N\le1$，就有 $\|Q\|_{\mathbb C^N\otimes\mathcal F_s\to\mathbb C^N\otimes\mathcal F_{s+2}}\le C$。

## 去除外乘四形式产生的方向

以下固定

$$
 R=2\left\lfloor\frac{N^{1/(100(d+1))}}2\right\rfloor .
$$

阶数 $R$ 随 $N$ 增长，且 $\log R$ 与 $\log N$ 的比值趋于 $1/(100(d+1))$。所有局部阶数估计只需用于 $s\le 2R$，中间有限次运算可扩大到 $s\le 3R$。取 $N$ 充分大使涉及的这些阶都在外代数范围内。

记

$$
 b^\ast=\frac{2}{\sqrt N}L_T,\qquad b=(b^\ast)^\ast,\qquad
 \mathcal P_s=\mathcal F_s\cap\ker b,\qquad P_s=\operatorname{proj}_{\mathcal P_s},
 \qquad P=\bigoplus_s P_s.
$$

由 (4) 和 (6) 有 $\|b^\ast|_{\mathcal F_s}\|\le C(s+4)^2$。另有

$$
 \begin{aligned}
 \|([b,b^\ast]-I)|_{\mathcal F_s}\|
   &\le C(s+4)^3/N,\\
 [D,b^\ast]&=0,\qquad [b,D^\ast]=0,\\
 \|[D^\ast,b^\ast]|_{\mathcal F_s}\|
   +\|[b,D]|_{\mathcal F_s}\|&\le C(s+4)^3/N .
 \end{aligned}
 \tag{15}
$$

第一行由 (5) 对四形式应用得到。标量项是 $4\|T\|^2/N=\operatorname{Tr}G/N$。其余正规序项的底层矩阵为四形式的一对三、二对二、三对一展平所对应的 Gram 矩阵乘 $4/N$，符号交替。其范数分别至多 $4\|G\|/N,4\|\mathsf F\|^2/N,4\|G\|/N$，提升时分别乘 $\binom s1,\binom s2,\binom s3$。第二行来自 $D$ 的导子性质和 $DT=\sum_i T_i\wedge T_i=0$。

为证第三行，使用 $[D^\ast,b^\ast]=2N^{-1/2}\sum_i c_i[t_i,L_T]$。由 (5)，除次数为零的收缩在交换子中消去外，只剩一、二、三重收缩。最后一项系数正比于 $\sum_{i,j}G_{ij}c_i c_j=0$。一重收缩在乘 $2/\sqrt N$ 前的底层映射从二形式到四形式，作用为

$$
 u\longmapsto\sum_{i,k}\langle a_k T_i,u\rangle\,e_i\wedge T_k .
$$

这里和下一式均可忽略一个总符号。其范数至多 $C\|\mathsf F\|\|G\|^{1/2}$，因为 $u\mapsto(\langle a_k T_i,u\rangle)_{ik}$ 的范数为 $\sqrt2\|\mathsf F\|$，$\{T_k\}$ 的合成映射范数为 $\|G\|^{1/2}$，最后楔乘 $e_i$ 并求和的行范数为二。二重收缩的底层映射从一形式到三形式，作用为

$$
 u\longmapsto
 \sum_{i,k<l}\langle a_l a_k T_i,u\rangle\,e_i\wedge a_l a_k T .
$$

其范数亦至多 $C\|\mathsf F\|\|G\|^{1/2}$。这次第一步的范数平方是 $3\|G\|$，再使用 $\mathsf F$ 和楔乘行算符。用 (4) 提升，再乘 $2/\sqrt N$，即得所需估计。

### 三形式占据

令 $\mathcal B_s x=(t_i x)_i$，$Z_s=\mathcal B_s^\ast\mathcal B_s$，以下可省去阶下标。由 (7) 得

$$
 \|Z_s\|\le C s,\qquad
 \langle x,Z_s x\rangle\le
   \left\lfloor\frac{s}{3}\right\rfloor
     \left(1+C(s+1)^2\varepsilon_N\right)\|x\|^2
 \quad (x\in\mathcal P_s).
 \tag{16}
$$

为看出区别，对 $y=(y_i)_i$，$y_i\in\mathcal F_{s-3}$，写

$$
 \|\mathcal B_s^\ast y\|^2
  =\sum_{ij}\langle y_i,\{t_i,t_j^\ast\}y_j\rangle
     -\sum_{ij}\langle t_j y_i,t_i y_j\rangle .
 \tag{17}
$$

第二项绝对值至多 $\sum_i\|\mathcal B_{s-3} y_i\|^2$。由 (7)，第一项至多 $C\|y\|^2$，从 $s<3$ 的零算符起归纳即证 $\|Z_s\|\le C s$。若 $x\in\mathcal P_s$ 且 $y=\mathcal B_s x$，则每个 $t_i x\in\ker b$，因为四重湮灭与三重湮灭对易。又 $\sum_i a_i t_i=-4 L_T^\ast$，所以 $\sum_i a_i y_i=0$。这恰好使 (7) 中的增强项在 (17) 内消失，第一项至多 $(1+C(s+1)^2\varepsilon_N)\|y\|^2$。对于单位 $x$，

$$
 \|\mathcal B_s x\|^4\le\|Z_s x\|^2
     =\|\mathcal B_s^\ast y\|^2.
$$

因此可在 (17) 第二项使用 $\mathcal P_{s-3}$ 上已有的界，除以 $\|y\|^2$ 再归纳，给出 (16) 的第二式。$y=0$ 时自动成立。这里未假设 $Z_s$ 保持 $\ker b$。

### 正交换子及其一次导数

在 $\mathcal P=\bigoplus_s\mathcal P_s$ 上令

$$
 D_0=PDP|_{\mathcal P},\qquad
 C_0=[D_0^\ast,D_0],\qquad
 A_0=\frac{\mathrm i}2(D_0-D_0^\ast),\qquad
 L_0=D_0+D_0^\ast .
$$

下标 $0$ 指在 $\ker b$ 上的压缩，并非单指第零阶。对 $1\le s\le 2R$，有绝对常数 $c,C>0$ 使

$$
 \|D|_{\mathcal F_s}\|+\|D^\ast|_{\mathcal F_s}\|\le C s,\qquad
 c s I_{\mathcal P_s}\preceq C_0|_{\mathcal P_s}
   \preceq C s I_{\mathcal P_s},\qquad
 \|[C_0,D_0]|_{\mathcal P_s}\|\le C s .
 \tag{18}
$$

以下说明这些界中的消去。第一项用 $D|_{\mathcal F_s}=\mathcal B_{s+2}^\ast(a_i)_i$ 和 (16)，其中列 $(a_i)_i$ 的范数为 $\sqrt s$，$\mathcal F_0$ 上 $D=0$。在所用阶数范围内，对未压缩的全外代数算符，由 $\{a_j,c_i\}=\delta_{ij}$ 和 (7)，

$$
 C_{\mathrm{full}}=[D^\ast,D]
 =\sum_{ij}c_i\{t_i,t_j^\ast\}a_j-Z
 =\mathcal N-Z+E',
 \qquad \|E'|_{\mathcal F_s}\|\le C s(s+1)^2\varepsilon_N .
 \tag{19}
$$

具体地，$D^\ast D$ 和 $D D^\ast$ 中未收缩的四算符项相消，且 (7) 中的增强项因 $c_i^2=0$ 消失。

接着控制泄漏 $U=(1-P)DP$。由 (15)，$D^\ast$ 保持 $\mathcal P$，而在所用各阶上 $bb^\ast\succeq I/2$。所以在 $(\ker b)^\perp$ 上 $b$ 的最小奇异值至少 $1/\sqrt2$。于是

$$
 \|U|_{\mathcal F_s}\|
 \le \sqrt2\|[b,D]|_{\mathcal F_s}\|
 \le C (s+4)^3/N,\qquad
 C_0=P C_{\mathrm{full}} P|_{\mathcal P}-U^\ast U|_{\mathcal P}.
 \tag{20}
$$

由 (16)、(19)、(20)，$C_0$ 的下界可取 $s/2$，上界为 $C s$。

最后，由算符乘法直接展开

$$
 [Z,D]=
 \sum_{ij}t_i^\ast\{t_i,t_j^\ast\}a_j
   -\sum_{ij}t_j^\ast\{a_j,t_i^\ast\}t_i.
 \tag{21}
$$

第一项由 (7)、(16) 和 $\|(a_j)_j\|_{\mathcal F_s}=\sqrt s$ 控制为 $O(s)$。第二项是 $\mathcal B_{s+2}^\ast Q\mathcal B_s$，由 (14)、(16) 控制为 $O(s)$。所以 (19) 给出 $\|[C_{\mathrm{full}},D]|_{\mathcal F_s}\|\le C(s+(s+4)^4\varepsilon_N)\le C' s$。因 $P D(1-P)=0$，压缩 $[C_{\mathrm{full}},D]$ 时，$[P C_{\mathrm{full}} P,D_0]$ 与 $P[C_{\mathrm{full}},D]P$ 的差仅为 $-P C_{\mathrm{full}} U$。该项及 $[U^\ast U,D_0]$ 由 (19)、(20) 也都至多为 $C s$。这证明 (18)。

### 有限次外乘

需要把以上估计用于固定次数的 $b^\ast$。对所有 $0\le j\le d+1$ 及 $s\le 2R$ 有

$$
 \|(b^\ast)^j P_s\|\le C_d,\qquad
 \left\|[\mathscr L,(b^\ast)^j]|_{\mathcal F_s}\right\|
 \le C_d N^{-1/2}.
 \tag{22}
$$

具体地，取 $x\in\mathcal P_s$，由 $bx=0$ 和 (15) 逐个交换，

$$
 b(b^\ast)^j x
   =j(b^\ast)^{j-1}x+O_d(N^{-1/2})\|x\|\qquad(j\ge1),
 \tag{23}
$$

这里及下文向量误差用范数表示。因为 $\|b^\ast\|\le C(R+1)^2$ 在所用各阶成立，交换子误差总计至多 $C_d(R+1)^{2j+1}/N=O_d(N^{-1/2})$。与 $(b^\ast)^{j-1}x$ 作内积，归纳得 (22) 的第一式及 $\|(b^\ast)^j x\|^2=j!\|x\|^2+O_d(N^{-1/2})\|x\|^2$。当 $s,j$ 都固定时，同一计算中的 $(R+1)$ 可改为 $s+4j+4$，所以 (22) 第二式、(23) 和范数平方公式中的误差均可取 $O_{s,j}(N^{-1})$。第二式由 (15) 的最后一行并用同一粗范数界逐个交换得到，误差至多 $C_d(R+1)^{2j+1}/N$。这里 $R$ 取小的幂次正是为控制有限多个因子的这些误差。

在固定的 $\mathcal F_d$ 中有直和分解

$$
 \mathcal F_d=\bigoplus_{0\le j\le \lfloor d/4\rfloor}
      (b^\ast)^j\mathcal P_{d-4j}.
 \tag{24}
$$

事实上 $\mathcal F_s=\mathcal P_s\oplus b^\ast\mathcal F_{s-4}$ 为正交直和，相关各阶上 $b^\ast$ 单射，可递归分解。不同 $j$ 的子空间之间未必严格正交，但 (23) 给出一致的 $O_d(N^{-1})$ 交叉内积界。即若 $j<k$，先把 $j$ 个 $b^\ast$ 移到另一边，再用 (23) 共 $j$ 次，主项仍含正次数的 $b^\ast$，与 $\ker b$ 正交。所涉均为固定低阶。故任意单位 $f\in W_d$ 可写为有限个 $(b^\ast)^j f_j$ 的和，其中 $f_j\in\mathcal P_{d-4j}$ 且 $\sum_j\|f_j\|^2\le C_d$。若有 $d-4j=0$ 的一项，由 $f\perp T^{\wedge(d/4)}$ 和上述交叉界，该项范数至多 $C_d/N$。

## 在许多阶数上检验近似本征向量

这里给出将 (18) 转为定量投影估计的有限维论证。只取正偶阶，排除 $\mathcal P_0$。因为 $D$ 湮灭零阶，$L_0$ 与 $A_0$ 都不使正偶阶与零阶耦合。记

$$
 \mathcal K_R=\bigoplus_{\substack{2\le s\le R\\s\ {\rm even}}}\mathcal P_s,
 \qquad P_R^{\mathrm{cut}}=\operatorname{proj}_{\mathcal K_R}.
$$

把 $L_0,A_0,C_0,D_0$ 压到 $\mathcal K_R$，分别记为 $L,A,C_R,D_R$。此处 $C_R$ 是先取交换子再压缩，不能将这两步颠倒。由 (18) 和截断端点的升阶项，

$$
 [L,A]=\mathrm i(C_R-B),\qquad
 B=P_R D_0^\ast D_0 P_R,\qquad
 \|B\|\le C' R^2 .
 \tag{25}
$$

这里 $P_R$ 仍指单个 $\mathcal P_R$ 的投影。由 (18) 及相邻偶阶权重可比，有常数 $c_1,C_1>0$ 使

$$
 c_1 \mathcal N\preceq C_R\preceq C_1\mathcal N,\qquad
 |\langle v,[C_R,A]w\rangle|
 \le C_1\|\mathcal N^{1/2}v\|\,\|\mathcal N^{1/2}w\|.
 \tag{26}
$$

具体地，按 $s$ 求和时每项至多为常数乘 $s\|v_{s+2}\|\,\|w_s\|$ 或其反向项，故由 Cauchy–Schwarz 得 (26)。$C_R$ 保持每个阶，$[C_R,A]$ 正是未截断交换子的压缩。

### 带耗散项的方程

取 $f\in\mathcal P_{s_0}$ 为单位向量，$2\le s_0\le d$ 为偶数。给定任意 $\omega\in\mathbb R$，对 $0<\epsilon\le1$ 令

$$
 G_\epsilon=(L-\omega I-\mathrm i\epsilon C_R)^{-1},\qquad
 g=G_\epsilon f,\qquad h=G_\epsilon^\ast f,\qquad
 F(\epsilon)=\langle f,G_\epsilon f\rangle .
$$

因 (26)，逆矩阵存在。存在绝对常数 $\rho>0$ 使

$$
 \epsilon\sum_{s\le R} s\,e^{2\rho\epsilon s}
       (\|g_s\|^2+\|h_s\|^2)
 \le C_d |F(\epsilon)|.
 \tag{27}
$$

为证此式，令 $W=\exp(\rho\epsilon\mathcal N)$，有 $WLW^{-1}=e^{2\rho\epsilon}D_R+e^{-2\rho\epsilon}D_R^\ast$。由于 $\|D_R|_{\mathcal P_s}\|\le C' s$，任意 $y$ 满足 $|\langle y,D_R y\rangle|\le C'\langle y,\mathcal N y\rangle$。因此对 $0<\rho\le1$，加权后 $L$ 的二次型虚部绝对值至多为 $C'\rho\epsilon\langle y,\mathcal N y\rangle$。在加权方程中取 $y=Wg$，取与 $y$ 的内积的虚部。$\omega$ 不贡献虚部，$C_R$ 与 $W$ 对易，可取足够小的 $\rho$ 用 (26) 吸收前项。右侧绝对值至多 $|\langle Wg,Wf\rangle|=e^{2\rho\epsilon s_0}|F(\epsilon)|$。对 $h$ 换虚部符号即可。

对 $\epsilon$ 求导，用 (25) 得到

$$
 G_\epsilon'
   =\mathrm i G_\epsilon C_R G_\epsilon
   =[A,G_\epsilon]+\mathrm i G_\epsilon B G_\epsilon
       +\mathrm i\epsilon G_\epsilon[C_R,A]G_\epsilon .
 \tag{28}
$$

将三项与 $f$ 配对。第一项由 $\|Af\|\le C_d$ 和 (27) 控制，第二项只用到 $g_R,h_R$，第三项用 (26) 和 (27)。得到

$$
 |F'(\epsilon)|\le
 C_d\epsilon^{-1/2}\sqrt{|F(\epsilon)|}
 + C_d\left(1+\frac{R}{\epsilon}e^{-2\rho\epsilon R}\right)
           |F(\epsilon)|.
$$

在 $R^{-1/2}\le\epsilon\le1$ 上括号一致有界。又 $\|G_1\|\le1/(2c_1)$。用 $\sqrt x\le 1+x$ 并从 $1$ 向下积分 Grönwall 不等式，得到

$$
 \sup_{\omega\in\mathbb R,\ R^{-1/2}\le\epsilon\le1}
       |F(\epsilon)|\le C_d.
 \tag{29}
$$

### 不同尺度的误差

写 $y_\epsilon=\mathrm i\epsilon C_R G_\epsilon f$，于是 $(L-\omega I)g=f+y_\epsilon$。由 (26)、(27)、(29)，

$$
 \sum_{s\le R}
 \frac{\|(y_\epsilon)_s\|^2}{(\epsilon s)e^{-2\rho\epsilon s}}
 \le C_d
 \qquad(R^{-1/2}\le\epsilon\le1).
$$

对任意满足下式的二进尺度集合 $\mathcal T\subseteq\{2^{-n}:n\ge0,\ 2^{-n}\ge R^{-1/2}\}$，有

$$
 \sum_{\epsilon\in\mathcal T}|\langle y_\epsilon,z\rangle|^2
 \le C_d\|z\|^2
 \quad(z\in\mathcal K_R).
 \tag{30}
$$

事实上加权 Cauchy–Schwarz 给每项上界 $C_d\sum_s \epsilon s e^{-2\rho\epsilon s}\|z_s\|^2$。对固定 $s$，$\epsilon s\le1$ 的部分可由几何级数求和，$\epsilon s>1$ 的部分指数衰减，故总和一致有界。

## 回到未截断的对易代数

取全外代数中任意单位向量 $x$ 满足 $\|(\mathscr L-\omega I)x\|\le\eta$。对 $j\le\lfloor d/4\rfloor$ 令

$$
 z=P_R^{\mathrm{cut}} b^j x .
$$

由 (22) 的第一式取伴随，每个输出阶只用到 $x$ 的一个阶，不同阶正交，故 $\|z\|\le C_d$。有分解

$$
 (L-\omega I)z=e+e_{\mathrm{top}},\qquad
 \|e\|\le C_d(\eta+N^{-1/2}),\quad
 e_{\mathrm{top}}\in\mathcal P_R,\quad
 \|e_{\mathrm{top}}\|\le C_d R .
 \tag{31}
$$

为避免对高阶部分的范数或对 $\omega$ 施加假设，直接与任意 $w\in\mathcal K_R$ 作内积。使用 $(b^\ast)^j w$ 测试 $(\mathscr L-\omega I)x$，由 (22) 得 $C_d\eta\|w\|$。把 $\mathscr L$ 移过 $(b^\ast)^j$，由 (22) 第二式付出 $C_d N^{-1/2}\|w\|$，因为该交换子的各输入阶对应固定的输出阶位移。接着

$$
 \mathscr L w=Lw+Uw+D_0 P_R w .
$$

这里 $Uw$ 是 (20) 的泄漏，外乘后由 (15)、(20) 给出的粗界至多 $C_d(R+1)^{2j+3}\|w\|/N\le C_d N^{-1/2}\|w\|$。末项在外乘前属于 $\mathcal P_{R+2}$，由 (18)、(22) 控制为 $C_d R\|P_R w\|$。这就证明 (31)。

取

$$
 \mathcal T=\{2^{-n}:n\ge0,\ 2^{-n}\ge\max(R^{-1/2},\eta)\}.
$$

由 (27)、(29)、(31)，对每个 $\epsilon\in\mathcal T$ 有

$$
 \begin{aligned}
 |\langle f,z\rangle|
 &\le|\langle y_\epsilon,z\rangle|
       +|\langle g,e\rangle|+|\langle g_R,e_{\mathrm{top}}\rangle|\\
 &\le|\langle y_\epsilon,z\rangle|
       +C_d\left(\frac{\eta+N^{-1/2}}{\sqrt\epsilon}
               +\sqrt{\frac R\epsilon}\,e^{-\rho\epsilon R}\right).
 \end{aligned}
$$

右端平方后关于这些尺度的和有统一上界。第一项用 (30)。其余项用 $\sum_{\epsilon\in\mathcal T}1/\epsilon\le2/\max(R^{-1/2},\eta)$ 和 $\epsilon R\ge\sqrt R$。具体地，其平方和至多为 $C_d(\eta+N^{-1}\sqrt R+R^{3/2}e^{-2\rho\sqrt R})$。由于 $|\mathcal T|\ge c_d(1+\log\min(N,\eta^{-1}))$，得到

$$
 |\langle (b^\ast)^j f,x\rangle|^2=|\langle f,z\rangle|^2
 \le \frac{C_d}{1+\log\min(N,\eta^{-1})}.
 \tag{32}
$$

该式对每个固定的正偶数 $s_0\le d$ 中的单位 $f\in\mathcal P_{s_0}$ 一致成立。用 (24) 将任意 $W_d$ 中的单位向量分解，再用 (32) 和零阶项的误差估计即可得到相同的上界，常数只依赖 $d$。取 $x$ 遍历 $\mathscr L$ 在 $[\omega-\eta,\omega+\eta]$ 上的谱子空间中的单位向量，就得到 (1)。

## 热方向和全谱通道的低谱

取 [compression.md](compression.md) 中的完整四次通道 $\Phi$ 及其在正宇称能量对角上的压缩矩阵。为区别于本文的四形式 $T$，把该矩阵记为 $\mathsf T$，

$$
 \Phi(X)=\binom N4^{-1}\sum_{|I|=4}\gamma_I X\gamma_I,\qquad
 \mathsf T_{ij}=\binom N4^{-1}\sum_{|I|=4}
                |\langle\psi_i,\gamma_I\psi_j\rangle|^2.
$$

以下都在正宇称块，使用归一化迹内积，记 $\mathcal D$ 为给定本征基的对角投影。将实或复向量 $(x_j)_j$ 与相应对角矩阵等同，向量范数为 $(D_+^{-1}\sum_j|x_j|^2)^{1/2}$。于是 $\mathsf T=\mathcal D\Phi\mathcal D$ 在对角子空间上的限制。记本征值 $\lambda_1(\mathsf T)\ge\lambda_2(\mathsf T)\ge\cdots$。对每个固定整数 $k\ge0$，以趋一概率有

$$
 \boxed{\displaystyle
 N\big(1-\lambda_{k+1}(\mathsf T)\big)
          =32k-\frac{96k(4k-1)}{N-1}+O_k(N^{-2}).}
 \tag{33}
$$

对应的特征值简单，单位特征向量可取与 $(h_k(E_j)/\sqrt{k!})_j$ 的距离为 $O_k(N^{-1})$。这里 $E_j$ 是 $H$ 的本征值，$h_0=1,\ h_1(x)=x,\ h_{j+1}(x)=xh_j(x)-j h_{j-1}(x)$。概率和误差对任意固定的有限多个 $k$ 可同时成立。没有在式 (33) 中主张 $k$ 随 $N$ 增长时的误差。

### 识别热方向

先在全空间算符外代数中考虑**左乘** $H$。对每个固定的阶数上限 $s$，在 $\bigoplus_{l\le s}\mathcal F_l$ 上有

$$
 H\cdot=-(b+b^\ast)+O_s(N^{-1/2})
 \tag{34}
$$

作为进入全外代数的算符范数估计。事实上左乘 $\gamma_i$ 是 $c_i+a_i$。对一组四个不同指标作乘积展开，将产生算符移到前面时只需反号。纯产生与纯湮灭项给出 $-(b^\ast+b)$，四个湮灭反序的符号为正。恰有 $l=1,2,3$ 个湮灭时，正规序的底层矩阵为 $T$ 的 $l$ 对 $4-l$ 展平乘以 $\pm2/\sqrt N$。因为所取的两组指标各自递增，移位符号已包含在反对称坐标中，反转湮灭指标还给出只依赖 $l$ 的总符号。由 (6)、(4)，这三项总范数为 $O_s(N^{-1/2})$。

令 $\mathbf1$ 表示零阶单位向量，定义

$$
 v_k=\frac{(-1)^k}{\sqrt{k!}}(b^\ast)^k\mathbf1,\qquad
 p_k=\frac{h_k(H)}{\sqrt{k!}} .
$$

则对每个固定 $k$，

$$
 p_k\in\bigoplus_{\substack{0\le l\le4k\\l\ {\rm even}}}\mathcal F_l,
 \qquad
 \|p_k-v_k\|_2=O_k(N^{-1}),\qquad
 \|v_k\|_2^2=1+O_k(N^{-1}).
 \tag{35}
$$

这里要用 (34) 在 $v_k$ 上更小的误差。恰有一个湮灭的项是 $D$ 乘以 $\pm2/\sqrt N$，恰有三个湮灭的项是其伴随。由 (15) 有 $D v_k=0$，由 $[D^\ast,b^\ast]$ 的固定阶估计逐个交换得 $\|D^\ast v_k\|=O_k(N^{-1})$。恰有两个湮灭的项由 (6) 满足 $O_k(N^{-1})$ 的范数界。所以用 (23) 的固定阶误差，$Hv_k$ 等于 $\sqrt{k+1}v_{k+1}+\sqrt k v_{k-1}$ 加 $O_k(N^{-1})$ 误差，其中 $v_{-1}=0$。由此按 Hermite 递推归纳即得 (35)。递推中左乘 $H$ 作用于已知误差时只用 (34) 在固定低阶上的范数界。最高阶恰为 $v_k$。因所有涉及的阶数固定，充分大 $N$ 时 (35) 在正宇称块上完全保留。

### 能量对角压缩的算符范数

令 $\mathcal J_d$ 为第 $d$ 阶到正宇称块的等距映射，令 $\Pi_d^{\rm th}$ 在 $4\mid d$ 时为到 $\mathbb C v_{d/4}$ 的正交投影，其余偶数 $d$ 时为零。对每个固定正偶数 $d$，

$$
 \left\|\mathcal J_d^\ast\mathcal D\mathcal J_d-\Pi_d^{\rm th}\right\|
       \le \frac{C_d}{1+\log N}.
 \tag{36}
$$

由 (2)，在 $W_d$ 上的双侧压缩已满足此界。若 $d=4k$，令 $u=v_k/\|v_k\|_2$，由 $\mathcal D p_k=p_k$ 及 (35) 有 $\|(I-\mathcal D)\mathcal J_d u\|_2=O_k(N^{-1})$。因此在 $u$ 方向的标量误差为 $O_k(N^{-2})$，两个交叉块范数为 $O_k(N^{-1})$，后者用 $u\perp W_d$。这给出 (36)。按 [rank.md 的 (5)](rank.md)，左侧的第一个算符正是全谱 $G/D_+$，各基元一致改为 Hermitian 相位不改变此结论。

### 通道的低谱

因 $n=N/2$ 为奇数，正宇称块的矩阵空间可正交等距地表示为 $\bigoplus_{l<n,\ l\ {\rm even}} \mathcal F_l$。事实上不同坐标单项式的内积只可能在两指标集相同或互补时非零，这一选取恰取了每对互补指标之一。通道 $\Phi$ 在第 $l$ 阶的乘数为 [compression.md 的多项式](compression.md)

$$
 \kappa_l=P_4(N-2l),\qquad
 P_4(x)=\frac{x^4-(6N-8)x^2+3N(N-2)}{N(N-1)(N-2)(N-3)} .
$$

直接计数即为四元组与给定 $l$ 元组交集奇偶所给的平均符号。对固定 $l$ 展开上式得 $N(1-\kappa_l)=8l-24l(l-1)/(N-1)+O_l(N^{-2})$。对 $4k\le l<n$，由 $P_4$ 作为 $x^2$ 的二次凸函数，在 $[0,(N-8k)^2]$ 上取最大值只需比较两端。故对固定 $k$ 和充分大的 $N$，

$$
 \inf_{4k\le l<n} N(1-\kappa_l)
     \ge 32k-O_k(N^{-1}).
 \tag{37}
$$

先得到近似特征向量。由 (35)，$p_k-v_k$ 仅有有限多个固定低阶分量，在这些阶上 $N(I-\Phi)$ 算符范数为 $O_k(1)$。而 $v_k$ 恰处在第 $4k$ 阶。记 $E=N(I-\mathsf T)$，$\mu_k=N(1-\kappa_{4k})$。因此

$$
 \|(E-\mu_k)p_k\|_2\le C_k N^{-1},\qquad
 |\langle p_k,(E-\mu_k)p_k\rangle|\le C_k N^{-2}.
 \tag{38}
$$

第一式由 $\mathcal D p_k=p_k$ 及 $\|(N(I-\Phi)-\mu_k)(p_k-v_k)\|_2=O_k(N^{-1})$ 得到。第二式是因为取内积时左侧的 $p_k$ 也可换成 $p_k-v_k$，其范数为 $O_k(N^{-1})$。因 $\|p_k\|_2=1+O_k(N^{-1})$，第一式在每个固定的 $32k$ 附近给出一个特征值。

还要排除其间多出的特征值。取能量对角子空间中任意单位 $Y$ 正交于 $p_0,\ldots,p_{k-1}$，$k\ge1$ 固定。对每个正偶数 $l<4k$，把 (2) 中的映射 $W_l\to\operatorname{ran}\mathcal D$ 取伴随，得 $Y$ 在 $W_l$ 上的投影平方范数至多 $C_l/(1+\log N)$。其余 $v_j$ 分量由 (35) 与所设正交性控制，零阶分量为零。于是

$$
 \sum_{\substack{l<4k\\ l\ {\rm even}}}
   \|\mathcal J_l^\ast Y\|_2^2\le C_k/(1+\log N).
$$

$N(I-\Phi)$ 为半正定，结合 (37) 就有

$$
 \langle Y,N(I-\mathsf T)Y\rangle
 =\langle Y,N(I-\Phi)Y\rangle
 \ge 32k-O_k(1/\log N).
 \tag{39}
$$

由 (35) 固定数目的这些 Hermite 向量线性无关。极小极大原理和 (39) 表明，在 $32k-1$ 以下至多有 $k$ 个特征值，按重数计。将这一结论用于 $k+1$，再用 (38) 对 $0,\ldots,k$ 给出的互不相交的小区间，可知每个区间恰有一个简单特征值，其余谱与 $32k$ 保持固定正距离。记 $E$ 在第 $k$ 个目标区间内的简单特征值为 $\nu_k$，投影为 $P_k^E$。由 (38) 第一式和谱间隔，$\|(I-P_k^E)p_k\|_2=O_k(N^{-1})$，给出所述特征向量误差，实特征向量的符号取与 $p_k$ 同向。再由 (38) 两式，

$$
 |\nu_k-\mu_k|\,\|P_k^E p_k\|_2^2
 \le |\langle p_k,(E-\mu_k)p_k\rangle|
    +\|(I-P_k^E)p_k\|_2\,\|(E-\mu_k)p_k\|_2
 =O_k(N^{-2}).
$$

这就得到 $\lambda_{k+1}(\mathsf T)=\kappa_{4k}+O_k(N^{-3})$ 及 (33)。

## 分辨率的限制

(1) 即便在 $\eta=0$ 也只有 $O_d(1/\log N)$。对每个固定阶，这排除了精确能量对角代数在去除上述方向之后保留固定比例的低阶 Hilbert–Schmidt 质量。它也适用于随样本选择的单位系数组合。证明只在一个随 $N$ 增大的有限阶范围内建立了正交换子，误差求和提供的尺度个数为对数级。要将 (2) 直接接入 [rank.md 的充分条件](rank.md)，仍需从归一化的对数衰减推进到 $\exp(o(N))/D_+$ 的谱界，或找到不需要该分辨率的另一项估计。
