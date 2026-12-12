# 多层平均中的低阶算子

2026-12-11，端名 `atlas-98`，Lacia。本次纸面证明，待独立复核。这里证明 [切口分段](split-current.md) 末节需要的较强点范数条件，并给出可反复使用的形式。只用零快度。术语“秩 $j$”在本文一律指共轭旋转作用下的不可约张量阶数，并非矩阵秩。

## 平方和尺度的估计

沿用单侧检验的偏移标签，记 $\theta_a=\theta_{(a,0)}$，实际自旋为 $a-1/2$，$P_{b,n}=n^{-1}\sum_{l=0}^{n-1}\theta_b^l$。$j_0=(\boldsymbol S_0\times\boldsymbol S_1)^z$。给定有限标签列表 $a_1,\dots,a_M$，每个 $a_i$ 为不小于一的半整数。可任取它的子列表 $W$，把对应变换的乘积也记为 $W$。若
\[
 X=\sum_W x_W W j_0,\qquad \sum_W|x_W|\le1,\qquad
 \epsilon=\frac{(2+\sum_i a_i^2)^{1/2}}{b},
\]
则对每个固定正整数 $p$，存在只依赖于 $p$ 的常数，使任意 $n\ge1$ 都有
\[
 \boxed{\displaystyle
 \|P_{b,n} X\|_2^2\le C_p\left(\frac{\|X\|_2^2}{n}+\epsilon^p\right).}
 \tag{1}
\]
下标 $2$ 表示单点全迹 Hilbert–Schmidt 范数。这里没有要求 $b$ 大于 $\left(\sum_i a_i\right)^2$，也不需要整个压缩通道有一致谱隙。只须在选定低阶向量上反复作用同一个偏离算子。

## 切口压缩

把列表加上两个基本标签 $1,1$。对这个增广列表 $D$，按 [单侧检验](one-sided-test.md) 式 (2)、(15) 逐次取得独立切口因子。任意两种次序给出同一物理子代数，相邻换序是两个因子内的酉共轭。把 $W$ 放在最前，后接两个基本标签，$Wj_0$ 便是这两因子的双线性多项式，因为基本变换为平移。次序可逐个 $W$ 选取，子代数固定。每个向量在共同旋转下都属于自旋一部分。

对一个固定次序记该子代数的矩阵空间为 $\mathcal H$。在右端添加一个自旋 $b-1/2$，把它依次换到左端，得到新因子与各保留因子的两体门之积 $V=R_{M+2,b}\cdots R_{1,b}$。这里 $R_{i,b}$ 作用于第 $i$ 个因子与新因子，在原始张量坐标中按换序先后从左至右相乘。由 [切口分段](split-current.md) 的点范数论证，对 $l\ge0$ 有
\[
 \langle X,\theta_b^l X\rangle=\langle X,\Phi^l X\rangle,
 \qquad
 \Phi Z=\operatorname{tr}_b[V(Z\otimes I)V^\dagger].
 \tag{2}
\]
这是同一物理条件期望在该次序下的坐标。为核实幂次，把新因子依次放在 $\theta_D\theta_b^j(\mathcal B_b)$，$j\ge0$，$\mathcal B_b$ 为切口 $b$ 因子，$\theta_D$ 为增广列表的变换乘积。这些因子与 $\mathcal H$ 独立且互相独立。$\theta_b$ 把第 $j$ 个新因子移到第 $j+1$ 个。其在 $\mathcal H$ 上的作用只引入首个新因子，故反复作用后由最后一个新因子开始取偏迹就得到 $\Phi^l$。由此 $\Phi$ 是收缩且与共同旋转交换。

记 $\mathcal R$ 为将所有保留自旋绕共同均匀随机单位轴旋转 $\pi$ 后取平均的通道，作用在秩一部分上为 $-1/3$。在保留矩阵空间中，每个因子的共轭作用分解为 $j_i=0,\dots,2a_i-1$，取总次数 $\sum_i j_i\le d$ 的子空间 $\mathcal H_{\le d}$，以下 $i$ 也包括两基本因子。$\mathcal R$ 保持此子空间。我们将证明
\[
 \boxed{\displaystyle
 \|(\Phi-\mathcal R)^p|_{\mathcal H_{\le d}}\|_{2\to2}
 \le C_{d,p}\epsilon^p .}
 \tag{3}
\]
不同次序的低次子空间可以不同。把 (3) 分别用于各自次序下的 $W j_0$，再用三角不等式，给出
\[
 \|(\Phi+\tfrac13 I)^p X\|_2\le C_p\epsilon^p .
 \tag{4}
\]
在这一行 $\Phi$ 已通过 (2) 认回同一个物理压缩。

取 $c=-1/3$。对每个 $l$，把 $\Phi^l$ 在 $c$ 处作至 $p-1$ 次的多项式展开。第 $j$ 项作用在 $X$ 上时，范数至多 $\binom lj |c|^{l-j}(1+|c|)^j\|X\|_2$。$l\ge p$ 时余项为
\[
 \sum_{r=p-1}^{l-1}\binom r{p-1}c^{r-p+1}
 \Phi^{l-1-r}(\Phi-cI)^p X ,
\]
可由逐次消去 $\Phi-cI$ 验证。其范数至多 $(1-|c|)^{-p}\|(\Phi-cI)^pX\|_2$。前 $p$ 项的界对 $l$ 可和。把 (2)、(4) 代入
\[
 n^2\|P_{b,n}X\|_2^2=n\|X\|_2^2+
 2\operatorname{Re}\sum_{l=1}^{n-1}(n-l)\langle X,\Phi^lX\rangle
\]
即得 (1)，用了 $\|X\|_2\le\|j_0\|_2$。余项没有 $n^p$ 的损失。

## 单门在低次多项式上的作用

以 $a$ 表示任一保留标签，$\eta=a/b$。令 $\boldsymbol A,\boldsymbol B$ 为自旋 $a-1/2,b-1/2$，$c_a=a^2-1/4$，$c_b=b^2-1/4$。只需考虑充分小的 $\epsilon$，故 $b>a$。写
\[
 \boldsymbol J=\boldsymbol A+\boldsymbol B,\qquad
 R=\sum_F(-1)^{a+b-1-F}P_F ,
\]
$P_F$ 是 $\boldsymbol J$ 的自旋 $F$ 投影。此为零快度的换序矩阵。因为 $\boldsymbol A$ 只连接相同和相邻的 $F$，而在每个 $F$ 内向量算子的重数为一，
\[
 \begin{aligned}
 R\boldsymbol A R
 &=2\sum_F P_F\boldsymbol A P_F-\boldsymbol A\\
 &=\left(1+\frac{c_a-c_b}{\boldsymbol J^2}\right)\boldsymbol J-\boldsymbol A .
 \end{aligned}
 \tag{5}
\]
第二步取与 $\boldsymbol J$ 的点积，$\boldsymbol J^2$ 可逆。置 $\boldsymbol x=\boldsymbol A/a$，$\boldsymbol y=\boldsymbol B/b$，
$E=(a^2-1/2+2\boldsymbol A\cdot\boldsymbol B)/b^2$。于是
\[
 \begin{aligned}
 R\boldsymbol x R
 &=2(1+E)^{-1}\left(\frac{c_a}{ab}+\boldsymbol x\cdot\boldsymbol y\right)
       (\boldsymbol y+\eta\boldsymbol x)-\boldsymbol x,\\
 R\boldsymbol y R&=\boldsymbol y+\eta(\boldsymbol x-R\boldsymbol x R).
 \end{aligned}
 \tag{6}
\]
$\|E\|_\infty\le C\eta$，所有归一自旋分量算子范数至多一。因而在任意固定次数上，(6) 可用有限几何展开截到任意固定次数 $P$，得到有界次数的多项式，算子范数误差 $O_{d,P}(\eta^P)$。这一步从精确的向量公式出发，不对维数随 $a$ 增长的门作算子范数的相干态逼近。

这里具体说明如何将多项式界转成与维数无关的 Hilbert–Schmidt 界。用球面上的齐次调和多项式，把变量代入归一自旋并完全对称化，记此映射为 $\mathcal Q_a$。对每阶 $j\le 2a-1$，它是非零旋转等变映射，因为最高权单项式给出 $A_+^j/a^j\ne0$。对任何固定 $d$，从球面 $L^2$ 到归一矩阵 $L^2$，在所有 $j\le\min(d,2a-1)$ 上此映射与逆的范数都有只依赖于 $d$ 的界。事实上当 $a\to\infty$ 时固定阶归一 Gram 矩阵趋于球面 Gram 矩阵。交换相邻因子由对易关系只需 $O_d(1/a)$，完全对称矩由一个分量的迹
$(2a)^{-1}\sum_{m=-a+1/2}^{a-1/2}(m/a)^j$
通过旋转和极化给出，它趋于球面相应矩。余下的有限个 $a$ 用非零性。相同交换估计和 $\sum (B^\gamma/b)^2=1-1/(4b^2)$ 说明在有界次数上
\[
 \mathcal Q_b(f)\mathcal Q_b(g)
 =\mathcal Q_b(fg)+O_{d}(1/b)\|f\|_{L^2}\|g\|_{L^2}.
 \tag{7}
\]
右端的乘积按球面限制后分解为调和多项式。上式误差甚至可取算子范数，因固定多项式空间有限维。$\operatorname{tr}_b\mathcal Q_b(f)$ 精确等于球面平均。以下新因子的 $b$ 足够大，能容纳出现的一切固定阶。

定义单门的主部 $L_i$，在第 $i$ 个保留因子 $X$ 与新因子 $\mathcal Q_b(f)$ 上取
\[
 L_i[X\otimes\mathcal Q_b(f)]
 =\mathcal Q_b\big(f(n)\mathcal O_i(n)X\big),
 \tag{8}
\]
其中 $\mathcal O_i(n)$ 是绕 $n$ 旋转 $\pi$ 的共轭，$\mathcal Q_b$ 仅作用在变量 $n$。主部保持第 $i$ 个因子的秩，若该因子是标量则恰为恒等。新因子次数至多增加 $2j_i$。由 (6) 的零阶项 $2(\boldsymbol x\cdot n)n-\boldsymbol x$ 和 (7)，精确单门共轭 $\mathcal U_i$ 与 $L_i$ 在任意给定低阶输入子空间上的范数差至多 $C_d\eta_i$，$\eta_i=a_i/b$。这里取的是 $2\to2$ 范数，因单对因子的低阶基底数和逆基底界一致，此界也适用于任意旁观因子。

有一项需要比一次小量更强的界。若输入输出在保留因子 $i$ 上都是标量，则 $\mathcal U_i-L_i$ 的这个矩阵块为 $O_d(\eta_i^2)$。确实由 (6)，$R\boldsymbol y R-\boldsymbol y$ 至一次只含 $\eta$ 乘上对 $\boldsymbol x$ 一次齐次的多项式。代入 $\mathcal Q_b(f)$ 的每个单项式时，保留因子取迹使恰一次的修正消失。该论证保留了 $\boldsymbol y$ 的原始乘法次序，没有在此处付 $O(1/b)$ 的交换误差。

## 大量因子的统一求和

以下证明对任意固定 $d,P\ge1$，
\[
 (\Phi-\mathcal R)|_{\mathcal H_{\le d}}=B+E_*,
 \qquad
 \|B\|\le C_{d,P}\epsilon,\quad
 B\mathcal H_{\le d}\subseteq\mathcal H_{\le d'},\qquad
 \|E_*\|\le C_{d,P}\epsilon^P ,
 \tag{9}
\]
其中 $d'$ 只依赖于 $d,P$。可在足够小的 $\epsilon$ 下证明，其余用收缩性。把 (9) 以 $P=p$ 应用 $p$ 次，逐次提高允许的固定阶。遇到一次 $E_*$ 后用 $\|\Phi-\mathcal R\|\le2$，每次均用 $B$ 的分支付出 $p$ 个 $\epsilon$。这就给出 (3)。

为证 (9)，从新因子恒等矩阵出发，按 $V$ 的作用顺序逐个扫描保留因子。每个位置使用主部 $L_i$ 或余项 $\mathcal U_i-L_i$。全主部在新因子取迹后恰为 $\mathcal R$，因为 (8) 逐次实施同一个 $n$ 的旋转。扫描碰到第 $P$ 个余项就停止展开，余下的精确共轭按等距映射处理。每次出现余项时，按该步允许的输入阶数，把输出先正交投到足够大的有限阶内。由 (6) 展开到 $P+2$ 阶，丢弃块的范数至多 $C_{d,P}\eta_i^{P+2}$。有至多 $d$ 个起初非标量的保留因子，新因子仅在这些位置的主部和至多 $P$ 个余项处提高阶数。故所有截断阶数可以先按 $d,P$ 确定，无须依赖总长度或 $b$。截断只涉及该步的两因子，可同时按两者的秩作投影。具体地，若已有 $r$ 个余项，把第 $r$ 个余项后新因子的截断阶数记为 $D_r$，$D_0=0$。在下一余项之前，全部主部至多再加 $2d$。故用输入总阶上界 $D_r+3d$ 在 (6) 展开到 $P+2$ 阶，取能容纳全部输出的两因子阶数上限 $D_{r+1}$。这些上限仅按发生次数选择。

给出所需的正交计数，以说明为何只需 $\epsilon^2=\sum_i\eta_i^2$。在精确尾部开始以前，把每个余项再分为四个矩阵块，按被扫描因子是否为标量区分。

* $C$ 记标量变为非标量的位置。
* $A$ 记非标量变为标量的位置。
* $B_1$ 记非标量仍为非标量的位置。
* $D_0$ 记标量仍为标量的位置。

四个集合互不相交，按既定顺序逐步作用。记 $\eta_I=\prod_{i\in I}\eta_i$，$\Pi_I$ 为要求输入在集合 $I$ 这些位置上非标量的投影。给定四集合的一项对向量 $Z$ 的输出范数至多
\[
 C_{d,P}\eta_C\eta_A\eta_{B_1}\eta_{D_0}^2
   \|\Pi_{A\cup B_1} Z\|_2 .
 \tag{10}
\]
其中在原本为标量的位置，主部恒等，故没有逐站常数相乘的损失。更具体地，对一个不含余项的连续段，按段内输入秩的正交分解，乘积是 (8) 中同时旋转该段全部因子的单次映射，主部保持该段各因子的秩。其范数由新因子 $\mathcal Q_b$ 以及逆的有限阶界控制。精确尾部即使产生很高阶，仍然等距。

先固定四集合的大小。对每个给定的 $(C,B_1)$，把 $(A,D_0)$ 项相加。若按输出非标量位置集合分解，$C\cup B_1$ 一定包含在按扫描顺序的前 $d+P$ 个非标量位置中。确实，扫描终止前只在初始非标量位置及至多 $P$ 个新位置能出现非标量，终止后的门不再接触它们。因此在每个输出正交分量上至多有 $3^{d+P}$ 种 $(C,B_1)$ 选择，总平方范数至多是各组平方范数之和乘此常数。

每组先用 (10) 和三角不等式，再对 $A,D_0$ 用 Cauchy–Schwarz。写 $a=|A|$、$d_0=|D_0|$。有
\[
 \begin{aligned}
 &\left(\sum_{A,D_0}\eta_A\eta_{D_0}^2\|\Pi_{A\cup B_1} Z\|_2\right)^2\\
 &\quad\le \left(\sum_{A,D_0}\eta_A^2\eta_{D_0}^2\right)
             \left(\sum_{A,D_0}\eta_{D_0}^2\|\Pi_{A\cup B_1} Z\|_2^2\right)
 \le C_d\epsilon^{2a+4d_0}\|Z\|_2^2 .
 \end{aligned}
 \tag{11}
\]
最后一步用 $\sum_{|I|=l}\eta_I^2\le\epsilon^{2l}$ 和 $\sum_{|A|=a}\|\Pi_A Z\|_2^2\le 2^d\|Z\|_2^2$，后者逐个输入支撑成立。再对 $C,B_1$ 求平方和得到范数界
\[
 C_{d,P}\epsilon^{|C|+|A|+|B_1|+2|D_0|}\|Z\|_2 .
\]
特别地，停在第 $P$ 个余项的全部分支为 $O_{d,P}(\epsilon^P)$。更少余项而不全是主部的分支为 $O_{d,P}(\epsilon)$，输出阶数有固定上界。对于扫描遇到第一次高阶丢弃块的分支，先固定丢弃位置和此前的余项次数 $r<P$，因而该步的丢弃投影统一。该位置之前用同一计数（只扫到该位置前一站），范数一致有界。在该位置后保留精确门，按丢弃位置求和只需 $\sum_i\eta_i^{P+2}\le\epsilon^{P+2}$。这覆盖所有展开项。新因子取迹为收缩，(9) 得证。

## 含义

对固定有限层的载体平均，只要下一层自旋比已经保留的自旋平方和的平方根大一个任意小的固定正幂，式 (1) 的误差即可取成任意多项式小量。该结论不含全空间一致谱隙的断言。若层数或 $p$ 随尺度增长，本文没有提供相应的常数控制。
