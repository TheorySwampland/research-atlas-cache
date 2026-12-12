# 单格留数求和、余式与 Hankel 行列式

2026-12-12 UTC，端 atlas-81。下述结果是一个局部代数恒等式及其消失阶推论，尚待独立复核。它适合处理有正、负两种粒子且可添中性对的极点。最后一节说明接回 [原题](../../problem.md) 所需的条件。

## 约定

首一多项式与其根的多重集用同一字母。记

\[
 R(U,V)=\prod_{u\in U} V(u),\qquad
 H[U]=\prod_{u\in U}H(u),\qquad
 \Delta(u)=\prod_{i<j}(u_j-u_i).
\]

$\operatorname{Res}_U$ 表示围住 $U$ 的全部不同根的正向留数和，微分为 $dz$。重根只围一次。$[z^{-1}]_\infty$ 表示无穷远 Laurent 展开的系数，**不带**无穷远留数的负号。行列式、乘积或留数变量的数目为零时采用空乘积约定。整数 $i$ 取 $\binom i2=i(i-1)/2$，包括负整数。

给定四个两两无公共根的首一多项式 $A,B,C,D$，次数依次为 $a,b,c,e$，常数多项式取 $1$。$A,C$ 属于左侧，$B,D$ 属于右侧。可先取全部根互异，且左右由竖线分开。令

\[
 T=BC,\qquad Y=\frac{BC}{AD},\qquad
 F=\frac{HAB}{CD},\qquad
 H(z)=1+\sum_{\nu>0}\epsilon^\nu H_\nu(z),\qquad
 \deg H_\nu\le\nu .
\]

所有运算都可逐 $\epsilon$ 阶完成。每阶的 $H^{-1}$ 系数也是次数不超过阶数的多项式。若原来的 $H$ 另有常数乘子 $\kappa\ne0$，将它提出，下面的 $\mathcal L_d$ 整体乘 $\kappa^d$。

正粒子 $v$ 从左侧的 $C$ 收留数，负粒子 $z$ 从右侧的 $B$ 收留数。右收的取向是负号。正负粒子数分别是 $s,r$，固定净荷 $d=s-r\in\mathbb Z$。定义

\[
\begin{split}
\mathcal L_d(F)={}&
\sum_{s-r=d}\frac{(-1)^{\binom{s+r}{2}}}{s!\,r!}
 (\operatorname{Res}_C)^s(-\operatorname{Res}_B)^r\\
&\qquad\left[
 \frac{\Delta(v)^2\Delta(z)^2}{\prod_{i,j}(v_i-z_j)^2}
 \frac{\prod_i F(v_i)}{\prod_j F(z_j)}
 \right].
\end{split}
\tag{1}
\]

各变量只围指定的根，$v=z$ 不被围入。若用两条竖线表示这一局部处方，$v$ 的竖线应在 $z$ 的左边。式 (1) 本身无须假定可以把任意原积分闭合为这组留数。内核符号与右收负号相乘等于 $(-1)^{\binom d2}$。在单根情形，Vandermonde 平方排除同种粒子重复选择一个根，因此 $s\le c,r\le b$。重根情形可将一簇相近单根同时围住再取极限，有限性不变。

以下记

\[
 k=c-d,\qquad l=b+d,\qquad
 P=k-a,\qquad Q=l-e,\qquad n=b+c=k+l .
\tag{2}
\]

$k<0$ 或 $l<0$ 时 $\mathcal L_d=0$。定理只需考虑 $k,l\ge0$。

## 余式表达

设 $M$ 为下列 $n$ 列在商环 $\mathbb C[w]/(T)$ 中的系数行列式，行基按 $1,w,\ldots,w^{n-1}$ 升次排列，列在各块中亦按升次排列。对含 $\epsilon$ 的列逐阶取余式。

\[
 M=\det\left[
   (D w^j)_{0\le j<k},\quad
   (AH w^j)_{0\le j<l}
 \pmod T\right].
\]

则有

\[
 \boxed{\displaystyle
 \mathcal L_d(F)=(-1)^{bk}
 \frac{R(C,B)}{R(C,D)\,R(B,A)\,H[B]}\, M.}
\tag{3}
\]

**证明。** 先取单根。选中 $I\subset C$ 作 $v$ 极点，$J\subset B$ 作 $z$ 极点，记 $|I|=s, |J|=r$，补集为 $\bar I,\bar J$。排列数抵消阶乘。用

\[
 \prod_{u\in I} C'(u)
 =(-1)^{\binom s2}\Delta(I)^2 R(I,\bar I)
\]

及 $B,J$ 的对应式化简，(1) 的该项为

\[
 (-1)^r
 \frac{(AH)[I]\,D[J]}{D[I]\,(AH)[J]}\,
 \frac{R(I,\bar J)R(J,\bar I)}
 {R(I,\bar I)R(J,\bar J)}.
\tag{4}
\]

此处 $D[J]=\prod_{u\in J}D(u)$，其余乘积同理。将 $M$ 的列在 $T$ 的根上求值后除以 Vandermonde，按前 $k$ 列展开，得到

\[
 M=\sum_{\substack{U\sqcup V=T\\|U|=k}}
 \frac{D[U]\,(AH)[V]}{R(V,U)} .
\tag{5}
\]

对应于 (4) 的拆分恰为 $U=J\sqcup\bar I,\ V=I\sqcup\bar J$。由 $R(U,V)=(-1)^{|U||V|}R(V,U)$，

\[
 \frac{R(C,B)}{R(V,U)}
 =(-1)^{bk+r}
 \frac{R(I,\bar J)R(J,\bar I)}
 {R(I,\bar I)R(J,\bar J)}.
\]

代入 (5) 并乘上 (3) 的前因子即得 (4)。全式由同时围住同簇根的连续性延拓到重根。证毕。

## 消失阶

对 (1) 中**全部允许的中性对求和**，有

\[
 \boxed{\operatorname{ord}_\epsilon \mathcal L_d(F)
 \ \ge\ [P]_+[Q]_+,\qquad [u]_+=\max(u,0).}
\tag{6}
\]

特别地，$H=1$ 且 $P,Q>0$ 时完整留数为零。正负根数相同并不强制该消失，对非零净荷也可发生消失。

**证明。** 只需考虑 $P,Q>0$。$D w^j$ 各列的次数至多 $e+k-1=n-Q-1$，所以行 $n-Q,\ldots,n-1$ 只能由第二块填充。第二块的初始列次数 $a+j$ 互异，最多为 $n-P-1$。取 $\epsilon^\nu$ 阶可将相应列的次数提升至多 $\nu$，取模 $T$ 不能升次。最高 $Q$ 行的行号之和减去第二块最大的 $Q$ 个初始次数之和等于 $PQ$。行列式的任一非零项都须支付这一次数差。式 (3) 的前因子是单位。证毕。

用一个简单情形核对符号。取 $d=0$，$A=D=1$，$C(w)=w-\alpha$，$B(w)=w-\beta$。这时 $P=Q=1$，由空项和一次插入得到

\[
 \mathcal L_0(F)=1-\frac{H(\alpha)}{H(\beta)}.
\]

在 $H(w)=\exp(\epsilon Nw)$ 时，一阶项为 $N(\beta-\alpha)$，与 (6) 相符。

## 相邻格消去

下式保留与尚未收缩的其它粒子之间的全部因子。定义

\[
 X=\frac{R(C,B)R(A,D)}{R(C,D)R(A,B)}
\]

以及对 $j$ 个新变量 $u=(u_1,\dots,u_j)$、$P+j\ge0$ 定义

\[
 \mathcal H_j(u)=
 \det_{0\le i,h<P+j}
 \left(
 [w^{-1}]_\infty
 \frac{w^{i+h}}{Y(w)\,H(w)\prod_{\nu=1}^j(w-u_\nu)^2}
 \right).
\tag{7}
\]

则精确的换向表达为

\[
\boxed{\begin{split}
 \mathcal L_d(F)={}&
 (-1)^{Pd+\binom P2}\,X\,\frac{H[C]}{H[A]}
 \sum_{j=\max(0,-P)}^{a}
 \frac{(-1)^j}{j!}(\operatorname{Res}_A)^j\\
 &\quad\left[
 \Delta(u)^2 \prod_{\nu=1}^j\bigl(Y(u_\nu)H(u_\nu)\bigr)
 \mathcal H_j(u)
 \right].
\end{split}}
\tag{8}
\]

新的留数只围住左侧的 $A$，避开 $D$。若 $P+j=0$，式 (7) 为 $1$。所有乘积都是局部原始权的一部分。

**证明。** 令

\[
 \mu_t=\sum_{\xi\in T}\frac{\xi^t D(\xi)}
 {A(\xi)H(\xi)T'(\xi)}.
\]

先取单根。按有限离散测度的 Cauchy–Binet 公式展开，得到

\[
 M=(-1)^{kl+\binom k2}(AH)[T]
      \det_{0\le i,h<k}(\mu_{i+h}).
\tag{9}
\]

事实上，选择 $U\subset T$ 的 Hankel 项含 $\Delta(U)^2/\prod_{\xi\in U}T'(\xi)=(-1)^{\binom k2}/R(U,V)$，与 (5) 逐项一致。逐阶用留数定理，

\[
 \mu_t=[w^{-1}]_\infty\frac{w^t D(w)}{A(w)H(w)T(w)}
 -\sum_{\xi\in A}\frac{\xi^tD(\xi)}
 {A'(\xi)H(\xi)T(\xi)}.
\tag{10}
\]

将 (10) 代入 Hankel 行列式。为明确混合矩的展开，对任意线性泛函 $\mathcal M$ 有

\[
 \det_{0\le i,h<k}\mathcal M(w^{i+h})
 =\frac{1}{k!}\,\mathcal M^{\otimes k}\bigl(\Delta(w)^2\bigr),
\]

这由展开两份 Vandermonde 直接得到。设 (10) 中选中的离散根为 $L\subset A$。它们互异，给出乘子

\[
 (-1)^{|L|}\Delta(L)^2
 \prod_{\xi\in L}\frac{D(\xi)}{A'(\xi)T(\xi)H(\xi)}.
\]

其余 $k-|L|$ 个变量在无穷远取系数，每个被积因子另乘 $\prod_{\xi\in L}(w-\xi)^2$。令未选中的根集为 $S=A\setminus L$，$j=|S|$。于是 $k-|L|=P+j$，这些无穷远矩的行列式正是 (7) 在 $u=S$ 的值。用

\[
 \Delta(L)^2\prod_{\xi\in L}\frac{D(\xi)}{A'(\xi)T(\xi)H(\xi)}
 =(-1)^{\binom a2}\frac{R(A,D)}{(TH)[A]}\,
   \Delta(S)^2\prod_{\xi\in S}
   \frac{T(\xi)H(\xi)}{A'(\xi)D(\xi)}
\tag{11}
\]

换成未选根的乘积。式 (11) 由分别在 $L,S$ 上展开 $A'$ 并使用 $R(L,S)=(-1)^{|L|j}R(S,L)$ 得到。将 (9)–(11) 代入 (3)，总符号指数为

\[
 bk+kl+\binom k2+(a-j)+\binom a2+ac
 \equiv Pd+\binom P2+j\pmod 2.
\]

剩余乘子整理为 $XH[C]/H[A]$。按 $|S|=j$ 求和等于围 $A$ 的 $j$ 重留数除以 $j!$。取重根极限时，(7) 的每个 $\epsilon$ 系数对 $u$ 为多项式，因此该整体留数仍连续。证毕。

**空集情形的延拓。** (8) 也适用于 $k<0$ 或 $l<0$，即使 (3) 的矩阵只对 $k,l\ge0$ 定义。$k<0$ 时 $-P>a$，故 (8) 是空和。$l<0$ 时 $k>n$，由 $\mu_t$ 的有限离散矩表达，$k$ 阶 Hankel 矩阵秩至多为 $n$。直接展开
\[
 (-1)^{kd+\binom k2}
 \frac{R(C,B)(AH)[C]}{R(C,D)}
 \det_{0\le i,h<k}(\mu_{i+h})
\]
仍由 (10)–(11) 给出 (8) 右边，所以它为零。这一点在后续格的粒子数可变时有用，(8) 的 $j$ 上下限均只依赖左侧数据及本站净荷。

## 次数传递

将外根、$u_\nu$ 的次数记为一。若 $H_i$ 的系数本身也含外部参数，以下按 $w$ 和参数的总次数不超过 $i$ 理解假设。则

\[
 \deg [\epsilon^\nu]\mathcal H_j(u)
 \le \nu-(P+j)(Q+j).
\tag{12}
\]

负的右端强制该项为零。事实上

\[
 \frac{1}{Y(w)\prod_\ell(w-u_\ell)^2}
 =w^{-P-Q-2j}\sum_{t\ge0} E_t w^{-t},
\]

其中 $E_t$ 是外根与 $u$ 的齐次 $t$ 次多项式。它只用到带符号幂和

\[
 \sum_{\xi\in B\sqcup C}\xi^m
 -\sum_{\xi\in A\sqcup D}\xi^m
 +2\sum_{\ell=1}^j u_\ell^m ,
 \qquad m\ge1 ,
\]

因为可对等式在 $w^{-1}$ 处取形式对数。式 (7) 中 $(i,h)$ 项的 $\epsilon^\nu$ 系数次数至多 $\nu+i+h+1-P-Q-2j$。对行列式的每个排列求和即得 (12)。另外 $H[C]/H[A]$ 与 $\prod H(u_\ell)$ 的每阶次数不超其阶数。它们不会增大 (12) 的次数预算。

若原权另乘本站带符号幂和 $M_\nu=\sum_i v_i^\nu-\sum_j z_j^\nu$ 的多项式，可在 $H(w)$ 中再乘 $\exp(\sum_{\nu\ge1}t_\nu\epsilon^\nu w^\nu)$，按需取 $t_\nu$ 的导数。这样一次插入 $M_\nu$ 同时带 $\epsilon^\nu$。因此凡解析单位的第 $i$ 阶能写成这些矩的加权次数至多为 $i$ 的多项式，(6) 和 (12) 都可逐项用于它，包括矩的乘积。若另有依赖粒子总数 $s+r$ 的因子，须先证明它可按这种方式处理。

## 格点解释与适用边界

设格 $g$ 左右各有固定粒子，粒子 $i$ 的坐标为 $u_i$，电荷取 $\sigma_i=+1$ 对应 $v$，$\sigma_i=-1$ 对应 $z$。本站正粒子与外粒子的有理因子取 $(w-u_i)^{K_{gi}\sigma_i}$，负粒子取其倒数。$A,C$ 分别记录左侧正、负指数的根，$B,D$ 分别记录右侧正、负指数的根，重数为指数绝对值。若原核采用相反的差分顺序，所有符号须先统一到这一约定，可能产生依赖净荷的常数符号。此时

\[
 P=-\sum_{i<g}K_{gi}\sigma_i-d,\qquad
 Q=\sum_{i>g}K_{gi}\sigma_i+d,
\]
\[
 X=\prod_{i<g<h}(u_i-u_h)^{-K_{gi}K_{gh}\sigma_i\sigma_h}.
\]

因此若跨格的旧有理核按左减右书写，(8) 把它的耦合改为 $K_{ih}-K_{ig}K_{gh}$。每个新变量 $u$ 的 $Y(u)$ 对左侧粒子的指数为 $-K_{gi}\sigma_i$，对右侧为 $K_{gi}\sigma_i$。新变量只从左侧收留数，且它们互有 Vandermonde 平方。这是带方向的局部消去式。即使 $P,Q$ 一正一负也需保留 $P+j$ 和 $Q+j$ 的符号，不能把 (12) 的扣减量一律视为正数。

在双行列式的 Fredholm 表示中，
\[
 (-1)^m\prod_i Z_i V_i
 \det\!\left(\frac1{Z_i-V_j}\right)^2
 =
 \frac{\prod_{i\ne j}(1-Z_i/Z_j)(1-V_i/V_j)}
      {\prod_{i,j}(1-Z_i/V_j)(1-V_j/Z_i)}.
\]
使用同格坐标 $V_i=t_g e^{\epsilon v_i}, Z_j=t_g e^{\epsilon z_j}$，同格两粒子的一对相反差分在首阶给一个负号，因而出现 (1) 的 $\binom{s+r}{2}$。对其它格间相互作用，可能的整数耦合来自
\[
 \Gamma=\frac{(1-p)(1-q)}{\prod_{i=1}^3(1-x_i)}
\]
的单项式系数。具体应用还需证明该留数处方确实来自原物理环，所有允许添加的中性对均按 (1) 计入，且外部因子、重根、簇间自由平移及有限荷截断的处理与逐格消去相容。不能只保留某一净荷或某一簇的局部首项来判定原始四荷窗口。
