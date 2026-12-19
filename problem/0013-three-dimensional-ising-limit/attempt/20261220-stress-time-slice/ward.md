# 从一槽弱作用到有限个局域插入

本页补充[一般 Ward 稿](../20261220-stress-local-ward/proof.md)中的定义域论证。沿用该稿的磁场、联合谱条件、原磁双锥从属和应力输入。下文第一部分只需其第 1–6 节及第 10.1 节的图对差商。中心谱有限性另外使用正径向时间的紧性。

## 两个闭图各自做什么

令 $G$ 为由纯磁场确定的一个实几何流的反自伴生成元。用 $D$ 表示相应的局部荷导子，内积对第二个变量线性。所有实时间涂抹都紧支，有限个支撑放进同一个较大的双锥。

[成对逼近](../20261220-stress-local-ward/proof.md#L72-L118)同时控制 $A\Omega$ 和 $A^\dagger\Omega$。在 Tomita 算子的图上，固定 $q=Q\Omega$ 的读数

$$
 (u,v)\longmapsto i\big(\langle q,u\rangle-\langle v,q\rangle\big)
$$

连续。它在磁词图对上为零，故也在可由这些图对逼近的词上为零。对 $P^\dagger A$ 使用该恒等式才得到

$$
 -\langle GP\Omega,A\Omega\rangle=\langle P\Omega,(DA)\Omega\rangle .
$$

这里 $P$ 遍历局部磁多项式。它们是 $G$ 的图核，故闭包和 $G^*=-G$ 给出 $A\Omega\in\operatorname{Dom}G$ 及 $GA\Omega=(DA)\Omega$。前一个图用于[传递真空恒等式](../20261220-stress-local-ward/proof.md#L209-L224)，后一个图用于识别生成元。无需控制逼近列经过无界荷以后的范数。

## 有导场作旁观者时

令 $F$ 表示带测试的一枚场。先取任意两侧磁词 $P,R$，要求 $PFR\Omega$ 与相应逆序星词构成上述图对。由[单槽图对的差商](../20261220-stress-local-ward/proof.md#L425-L432)，这个性质传给 $DF$ 和它的形式伴随。做法是把支撑放在稍小的双锥内，在大双锥的固定闭图中取实差商，再减去两侧磁词的已知导数。有限次迭代只需每次预留一个小的支撑余量。因此可先得到

$$
 G(F^\dagger P\Omega)=(DF^\dagger)P\Omega+F^\dagger GP\Omega,
 \qquad DF^\dagger=(DF)^\dagger .
$$

对任意有限旁观词 $A$，按词长归纳。归纳假设是 $GA\Omega=(DA)\Omega$，且右端为共同域中的有限词之和。对每个磁词 $P$，

$$
 \begin{aligned}
 -\langle GP\Omega,FA\Omega\rangle
 &=-\langle G(F^\dagger P\Omega),A\Omega\rangle
   +\langle(DF^\dagger)P\Omega,A\Omega\rangle\\
 &=\langle P\Omega,F(DA)\Omega+(DF)A\Omega\rangle .
 \end{aligned}
$$

再用 $G$ 的磁词图核，便得到整个 $FA\Omega$ 的定义域和乘积法则。这样可以同时有多枚导场。没有将导场的闭包从属或任意无界乘积的图逼近加进假设。若 $F$ 是已构造的应力，单槽式另由[混合磁字的变换](../20261220-stress-local-ward/proof.md#L483)取得。一次弱作用到此不依赖有限维中心场分解。

## 局部词在哪个域上构成图核

取自然的联合词域 $\mathcal P$，即所有联合涂抹场的有限真空词的线性张成。固定 $F(f)$ 及任意非空开集 $U$，用 $\mathcal P(U)$ 表示每个槽都由 $U$ 内紧支测试涂抹得到的词张成。则

$$
 \overline{F(f)|_{\mathcal P(U)}}=\overline{F(f)|_{\mathcal P}} .
$$

这里 $f$ 的支撑无须位于 $U$。对给定的槽序列，把下面这一对看成 $\mathcal H\oplus\mathcal H$ 值分布，第二行先在扩大的联合词中涂抹首槽：

$$
 x\longmapsto
 \left(
 A_1(x_1)\cdots A_n(x_n)\Omega,\quad
 F(f)A_1(x_1)\cdots A_n(x_n)\Omega
 \right).
$$

第二分量的原联合变量是 $y,x_1-y,x_2-x_1,\ldots$。换为 $y,x_1,x_2-x_1,\ldots$ 时，只有 $y$ 的对偶变量改变。涂抹 $y$ 后，$x_1$ 及后续相邻差的对偶变量仍各在闭未来锥内。于是这对向量具有相同的前向谱限制。

若一个向量对与左侧的图正交，则与上述分布配对所得的标量分布在 $U^n$ 为零。先对乘积测试，再由测试稠密性得到此点。取任一小实球与零函数比较，分布边值唯一性及管域连通性给出全局为零。空词已经在两边。故两图的正交补相同，闭包相同。可闭性来自共同稠密域上的形式伴随。

在[有限变换的多槽论证](../20261220-stress-local-ward/proof.md#L467-L481)中，先使用[单个磁涂抹闭包的交织](../20261220-stress-local-ward/proof.md#L64-L68)，再逐槽搬动磁词。若所取词族在局部变换及其逆变换下均封闭，上面的图核引理可将局部词域上的交织提升到自然联合词域的闭包。对一个另行指定的更大初始域，仍需比较其图闭包，不能只凭域稠密就断言相同。

## 有限变换额外用到什么

在[中心词估计](../20261220-stress-local-ward/proof.md#L375-L410)里，$q(w)$ 计数中心词 $w$ 中的特殊共形因子。若进一步取位置导数 $F=\partial^\alpha C_wO$，再在左边添加中心词 $v$，伸缩共轭给出

$$
 \|Y_{v,\alpha,w}(r)\|\le
 C_{v,\alpha,w}\,r^{q(v)+q(w)-|\alpha|-M},\qquad 0<r\le1 .
$$

每个平移因子只损失一次幂。对固定 $w,\alpha$，原下降归纳可用共同的 $M+|\alpha|$，与前缀 $v$ 的长度无关。下界 $L\ge0$ 来自[磁径向传递的酉识别](../20261220-stress-local-ward/proof.md#L359-L369)。正时间传递紧才使有限谱窗变成有限维空间。这个论证给出各给定场及其导场的有限分解，不包含为每个抽象径向态构造局域场的反向断言。
