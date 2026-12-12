# 长列投影的多项式展开

端名 `atlas-98`，Lacia，2026-12-11。纸面推导。本文为[跨尺度比较](bridge.md)提供右半链误差估计。关键是保留目标自旋的有序词，直到最后才在其真实维数上取迹。因而同一个多项式同时适用于自旋半和很大的自旋。

## 投影公式

用 [单侧检验](one-sided-test.md) 中经过吸收的保迹自同构 $U_A=\theta_{(a,\lambda)}$，$A=(a,\lambda)$，$a=1,3/2,\ldots$，$Q_A=2B_{A,0}^z$，$Q_A^-=U_A^{-1}Q_A$。由该文的正反有限列抵消，$Q_A^-$ 在物理左半链 $(-\infty,-1]$ 上。$E_+$ 是到 $[0,\infty)$ 的迹条件期望。另取一列零快度探针，偏移标签 $c_1,\ldots,c_n$，令 $U_I=\prod_{j=1}^n U_{(c_j,0)}$，允许重复。记
\[
 r_I(a,\lambda)=E_+ U_I Q_A^- .
\]
按顺序取探针在切口零的独立因子坐标。则
\[
 \boxed{\quad
 r_I(a,\lambda)=
 \iota_I\operatorname{tr}_{A}
 \left[V(2A^z\otimes I)V^\dagger\right],
 \qquad V=R_{A,1}\cdots R_{A,n} .\quad}
 \tag{1}
\]
$\boldsymbol A$ 是自旋 $a-1/2$ 的生成元，$\iota_I$ 是整个探针列表的切口嵌入，$R$ 为[单侧检验](one-sided-test.md)式 (15)。为证 (1)，先在列表 $(A,I)$ 中表示 $U_IQ_A$，把 $A$ 移到最后，用相邻换序恰得右式中取迹前的矩阵。在此坐标下各探针因子的像是 $U_A\iota_I$。施以 $U_A^{-1}$ 后，第一因子移到物理左侧，探针落在右侧。偏迹给出 (1)。说明第一因子移到左侧也可直接用其与 $U_A$ 的右半链像交换，施以逆变换后只能在左半链上。这个取迹公式的右侧没有依赖 $A$ 的其他坐标变换。

## 展开定理

固定整数 $D\ge2$ 和常数 $K_0\ge2$。取实数 $b\ge1$，$1\le a\le K_0 b$，$|\lambda|\le K_0 b$。写
\[
 \eta_i=b/c_i,\qquad \epsilon^2=\sum_i\eta_i^2,\qquad u_a=a^2-\tfrac14 .
\]
当 $\epsilon$ 足够小（只依赖 $D,K_0$）时，存在右半链向量系数多项式 $L_I(u,\lambda)$，使
\[
 \boxed{\begin{aligned}
 \sup_{a,\lambda}\left\|\frac{r_I(a,\lambda)}{b}
                -L_I(u_a,\lambda)\right\|_2
 &\le C (1+n)\epsilon^D,\\
 L_I(0,\lambda)&=0,\qquad
 \deg_{(2,1)} L_I\le D .
 \end{aligned}}
 \tag{2}
\]
次数给 $u$ 权二，$\lambda$ 权一。系数可依赖 $b,I,D$。$C$ 只依赖固定的 $D,K_0$。在 $a=1$ 则有
\[
 \left\|\partial_\lambda\left[
 r_I(1,\lambda)/b-L_I(3/4,\lambda)\right]_{\lambda=0}\right\|_2
 \le C (1+n)^2\epsilon^{D/2}.
 \tag{3}
\]
空列时各项为零。容许损失 $n$ 的固定幂，后文 $n$ 仅为 $\epsilon^{-1}$ 的一个固定多项式量级或更小。证明并不把 $\sum_i\eta_i$ 当成小量。

## 一个新因子

从 $\boldsymbol x=\boldsymbol A/b$ 的有序词出发。对新自旋 $\boldsymbol C$，偏移标签 $c$，记 $\boldsymbol y=\boldsymbol C/c$，$\eta=b/c$，$w=\lambda/b$，$u=u_a/b^2$。由 [快度过程](rapidity-process.md) 式 (8) 得
\[
 \begin{split}
 R\boldsymbol xR^\dagger
 &=(\eta^2 w^2+\mathcal M)^{-1}\Big[
   (\eta^2 w^2-\mathcal M)\boldsymbol x
   +2(\boldsymbol x\cdot\boldsymbol y+\eta u)(\boldsymbol y+\eta\boldsymbol x)
   +2\eta w\,\boldsymbol x\times\boldsymbol y\Big],\\
 \mathcal M X&=(1+\eta^2(u-1/(4b^2)))X+
                 \eta\{\boldsymbol x\cdot\boldsymbol y,X\}.
 \end{split}
 \tag{4}
\]
$\{L,X\}=LX+XL$。事实上 $\mathcal M$ 是 $(\boldsymbol A+\boldsymbol C)^2/c^2$ 的左、右乘平均。$\boldsymbol x$ 及 $w$ 有一致范数界。对小 $\eta$ 在 (4) 用有限几何展开，代回任一固定长度的有序词。截到 $\eta^{D-1}$ 的误差在算子范数中为 $O_{D,K_0}(\eta^D)$，这里初始词长至多 $D$。

把新因子上的每个 $y$ 词化成对称无迹张量。给出这一步的具体计次规则。交换两个相邻分量时
$[y^\alpha,y^\beta]=(i\eta/b)\sum_\gamma\varepsilon_{\alpha\beta\gamma} y^\gamma$。故可用全对称词及多一个 $\eta$、少一个 $y$ 的词表示。对称张量的迹部分把一对相同指标收缩。移到相邻处，主项用 $\sum_\alpha(y^\alpha)^2=1-\eta^2/(4b^2)$，其余交换子仍按刚才的规则降长度。递归终止，所有系数只涉及固定次数与 $b^{-1}$ 的有界幂。剩余无迹张量即球谐的完全对称代入 $\mathcal Q_c$，见 [低阶压缩](low-rank.md) 式 (7) 前。按 [显式误差](rate.md) 式 (5)，这一映射在第 $l$ 阶的范数为 $\prod_{j=1}^l(1-j^2/(4c^2))^{1/2}\le1$，不同阶正交。$c$ 可以假设大于本步骤中出现的全部固定阶。

在目标因子上始终保留自由有序词，长度零也包括在内，**不**取逆量化或使用其可能线性相关的矩阵元作基。令
\[
 \mathcal F_d=\bigoplus_{r=0}^{d}(\mathbb C^3)^{\otimes r}
\]
赋标准 Hilbert 范数，用词指标作正交基。映射 $\mathrm{ev}_a$ 将词代入 $x^\alpha=A^\alpha/b$，从 $\mathcal F_d$ 到归一迹 $L^2$ 的范数至多 $(\sum_{r=0}^d3^r K_0^{2r})^{1/2}$，对任何额外 Hilbert 因子也成立。

这样每步在 $\mathcal F_D$ 输入上给出
\[
 M_i(z)=\sum_{h=0}^{D-1} z^h \eta_i^h M_{i,h}
 \quad \text{到}\quad
 \mathcal F_{2D}\otimes L^2(C_i) .
 \tag{5}
\]
$z$ 是计总阶用的复参数。对 $z=1$，先用 (5) 再作 $\mathrm{ev}_a$，与先代入再精确共轭之差的算子范数至多 $C\eta_i^D$，这里范数为自由词空间到矩阵 $L^2$。这由逐词余项及输入维数固定得到。每个 $M_{i,h}$ 的范数至多 $C$。具体还有如下三个性质。

1. 对词长 $l$，第 $h$ 阶输出中以 $\boldsymbol x,w$ 各计一次、$u$ 计两次，总次数至多 $l+h$。若 $l>0$，每项仍有 $\boldsymbol x$ 或因子 $u$。由 (4) 的分子逐项检查即可，逆分母每多一次 $\eta$ 至多加一次目标次数。新因子上的重排不增加目标次数。
2. 第 $h$ 阶在新因子上只含与 $h$ 同奇偶的秩。(4) 中每项的 $\eta$ 次数加 $y$ 次数为偶，重排时保留这个奇偶。尤其 $M_{i,0}$ 和 $M_{i,1}$ 的像正交。
3. $M_{i,0}$ 的范数至多一。其球面原像恰是对每个自由词指标施以同一个 $O(n)=2nn^{\mathsf T}-I_3$，$n$ 是单位向量。因 $O(n)^{\otimes l}$ 为酉，按球面积分是等距映射，随后 $\mathcal Q_c$ 为收缩。这里只需要零阶的球面代入，非交换引起的一阶奇项已经保留。

特别地当 $|z|\eta_i\le1$ 时，
\[
 \|M_i(z)\|^2\le1+C|z|^2\eta_i^2 .
 \tag{6}
\]
此步若直接对所有阶取范数再相加，会错误地失去平方和尺度。

## 多个新因子和取迹

按 (1) 的共轭作用顺序扫描，以下把这个顺序作为步数次序。每步应用 (5)，把上一步已有的新因子作为旁观者。在下一步开始前把自由词投回 $\mathcal F_D$。从单个词 $2x^z$ 出发，记前 $j$ 步得到的多项式为 $F_j(z)$。由性质 1，总阶 $h<D$ 时目标词长至多 $1+h\le D$，因此这些系数从未被投影丢弃。

取 $|z|=1/\epsilon$。由 (6) 在此圆周上 $\|F_j(z)\|\le 2 e^{C/2}$，各前缀一致。在第 $j$ 步完成后、投影前也有同一界。令 $G_j$ 为 $F_j$ 在总阶 $<D$ 的系数之和，即截断后取 $z=1$。向量值 Cauchy 估计给出第 $h$ 阶系数的范数至多 $C\epsilon^h$。所以
\[
 \|G_j\|\le C,\qquad
 \|M_j(1)G_{j-1}-G_j\|\le C\epsilon^D .
 \tag{7}
\]
第二式在投影前的空间估计。其差恰为 $h+l\ge D$ 的项，$h,l<D$，用 $C\eta_j^h\epsilon^l$ 求和即可。由每步的求值误差和 (7)，真实共轭一步施于 $\mathrm{ev}_aG_{j-1}$ 与 $\mathrm{ev}_aG_j$ 相差至多 $C\epsilon^D$。余下精确共轭保持物理 $L^2$ 范数，故总误差至多 $Cn\epsilon^D$。这个论证允许小目标自旋有矩阵恒等关系，未将这些关系带入中间步骤的形式系数。

最后在 $G_n$ 中求值并取目标归一迹。任何非空 $A$ 有序词的归一迹都是 $u_a$ 的多项式，次数至多词长的一半且常数项为零。确实相邻交换用 $[A^\alpha,A^\beta]=i\varepsilon_{\alpha\beta\gamma}A^\gamma$ 可化为正长度的对称词。各对称词由
\[
 \operatorname{tr}_A e^{t A^z}=\frac{\sinh(at)}{2a\sinh(t/2)}
\]
的系数、旋转和极化给出。正阶系数在 $a=1/2$ 消失。结合性质 1，即知求值得到的向量多项式满足 (2) 的次数和消去要求。这里 $b$ 固定，$u=u_a/b^2$ 只改动系数。

对 $a=1$，相邻两通道的换序矩阵只相差一个相位比 $(\lambda+ic_i)/(\lambda-ic_i)$，故各精确共轭的前两阶实导数在 $|\lambda|\le1$ 上有一致范数界。乘积求导使 $r_I(1,\lambda)/b$ 的二阶导数范数至多 $C(1+n)^2$。由 (7) 和固定次数多项式的插值，$L_I(3/4,\lambda)$ 的二阶导数在同一区间有一致界。对差取步长 $\epsilon^{D/2}$ 的一阶差商，用 (2) 和这两个导数界即证 (3)。
