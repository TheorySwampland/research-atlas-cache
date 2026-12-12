# 本征态指数衰减端点与真分拆阈值

这是把 [Froese–Herbst 的指数权思想](https://doi.org/10.1007/BF01206033) 用于本次[普通膨胀估计](threshold.md) 的推论。原论文对势的条件不能直接应用于 BFSS。这里以本次阈值推导中的 (10)–(12) 为输入，因而继承其中明示的论文依赖。**不依赖**旧稿中的远场五阶有效相互作用或排斥符号。

## 命题

在任一固定秩，取单位本征态 $\psi$，$h\psi=E\psi$，$E>0$。设 $\mathcal T$ 为真分拆的原子能量和集合，$r=|X|$，$\rho=\sqrt{1+r^2}$，定义
\[
 a_*=\sup\{a\ge0:e^{a\rho}\psi\in L^2\}.
\]
则
\[
 \boxed{\qquad a_*=\infty\quad\text{或}\quad
 E+\tfrac12 a_*^2\in\mathcal T.\qquad} \tag{1}
\]
特别地，若 $E$ 不是真分拆阈值，该本征态有正指数矩。若 $E=e_n$ 为[新低秩](threshold.md#跨秩选择) 的最小正点能量，任一这样的本征态均满足
\[
 a_*\ \ge\
 \sqrt{2E[(n/(n-1))^\kappa-1]}
 \ \ge\ \sqrt{2\kappa E/n} . \tag{2}
\]
最后一步用 $(1-z)^{-\kappa}\ge1+\kappa z$，$z=1/n$。这使同能和不同能量的四极矩公式在所有这些新低原子上自动适用。若 $ne_n$ 留在正紧区间，(2) 保证每个态都有速率为常数乘 $1/n$ 的指数矩。矩的数值没有秩一致上界。

## 径向微分与加权作用

令 $A=-i(X\cdot\nabla+\dim(X)/2)$，$D=r\partial_r$。按[阈值估计 (10)](threshold.md#弱形式) 对二进壳分割并平方求和，有
\[
 \|\rho^{-1}A u\|\le C_N(\|Qu\|+\|u\|),\qquad u\in D(Q). \tag{3}
\]
具体地，在半径 $R\ge1$ 的壳上用 (10) 第一式除以 $R$。$[A,\chi_R]$ 一致有界，$[Q,\chi_R]=O(1/R)$，重叠数有界，固定内球上用局部椭圆性。由图核逼近得一般向量的分布导数结论。记
\[
 \mathfrak d[u]=2\langle u,hu\rangle-6\mathfrak c[u]
\]
为普通膨胀交换子的延拓。它是 $D(h)$ 上的连续二次型，核心上等于 $i[h,A]$ 的期望。

设 $F$ 光滑、实、径向，作为 $\rho$ 的函数非减，导数有界且 $\rho|\partial_\rho^2F|+\rho^2|\partial_\rho^3 F|\le C$。若 $u=e^F\psi\in L^2$，则 $u\in D(Q)$。实际上先用截断的 $e^F$ 乘本征方程并分部积分，对任何实光滑紧支撑径向 $w$ 有
\[
 \|Q(w\psi)\|^2=E\|w\psi\|^2+\tfrac12\||\nabla w|\psi\|^2 .
\]
用半径截断并对差使用同式即得图收敛。因此 $\|Qu\|\le (E+\|\nabla F\|_\infty^2/2)^{1/2}\|u\|$。记
\[
 g=\frac{F'(r)}r=\frac{\partial_\rho F}\rho,\qquad
 B=E+\tfrac12|\nabla F|^2 .
\]
共轭动能，分布意义下
\[
 hu=Bu-\tfrac i2(gA+Ag)u . \tag{4}
\]
由于 $g,Dg=O(\rho^{-1})$，右边由 (3) 属于 $L^2$，本质自伴性给出 $u\in D(h)$。若上述导数常数一致，$\|hu\|/\|u\|$ 也一致有界。

## 加权膨胀恒等式

有
\[
 \mathfrak d[u]
 =-2\|\sqrt g\,Au\|^2+
   \big\langle u,(\tfrac12D^2g-DB)u\big\rangle. \tag{5}
\]
这里 $Au$ 不必预先属于 $L^2$。先取 $\chi_R=\chi(r/R)$，$0\le\chi\le1$ 是从一降至零的光滑截断，变化在 $R<r<2R$。由 (3)，$[h,\chi_R]u$ 的范数至多为
\[
 C_N R^{-1}\big(\|\mathbf1_{\rm shell}\rho^{-1}Au\|+
 \|\mathbf1_{\rm shell}u\|\big).
\]
故 $u_R=\chi_Ru\to u$ 于 $D(h)$，且 $\|Au_R\|=O(R)$。用 (4) 写 $hu_R=Bu_R-i(gA+Ag)u_R/2+e_R$，其中 $e_R=[h,\chi_R]u+i g[A,\chi_R]u=o(1/R)$。局部椭圆性给 $u_R$ 为核心向量。将此表达式代入 $i(\langle hu_R,Au_R\rangle-\langle Au_R,hu_R\rangle)$，内积对第二项线性。$B$ 项为 $-DB$，实部中
\[
 \operatorname{Re}\langle(gA+Ag)u_R,Au_R\rangle
 =2\langle Au_R,gAu_R\rangle-\tfrac12\langle u_R,(D^2g)u_R\rangle .
\]
余项趋零。$\sqrt g[A,\chi_R]u\to0$，且 $g\ge0$，故先由有界性及 Fatou 得 $\sqrt g Au\in L^2$，再取极限即得 (5)。

## 极限位置

假设 $a_*<\infty$。取 $a_j=\max(a_*-1/j,0)$，$\delta_j=a_*+1/j-a_j$。使用
\[
 F_j=a_j\rho+\delta_j\,\frac{\rho}{1+\epsilon_j\rho},
 \qquad
 u_j=\frac{e^{F_j}\psi}{\|e^{F_j}\psi\|}.
\]
对每个固定 $\epsilon_j>0$ 分母有限，包括 $a_*=0$ 的情况。令 $\epsilon_j\downarrow0$ 足够快，使分母至少为 $j$，这可由单调收敛和 $a_*+1/j>a_*$ 保证。于是 $u_j$ 在每个固定球上范数趋零，特别是弱收敛到零。导数常数一致，$D^\ell g_j=O(\rho^{-1})$（$\ell=0,1,2$），并且
\[
 B_j=x+O(\rho^{-2}+j^{-1}),\quad
 DB_j=O(\rho^{-2}+j^{-1}),\qquad x=E+\tfrac12a_*^2 .
\]
由 (3)–(4)，$u_j$ 的 $h$ 图范数有界，所以 $\mathfrak d[u_j]$ 有界。由 (5)，$\|\sqrt{g_j}Au_j\|$ 有界且 $\limsup \mathfrak d[u_j]\le0$。在任意固定球内，局部椭圆估计和局部范数趋零给出梯度趋零（先得较大球内二阶有界，再插值）。球外 $\sup\sqrt{g_j}\le C\rho^{-1/2}$，故 $\|g_j Au_j\|\to0$。用 (4) 得
\[
 \|(h-x)u_j\|\to0 .
\]
投影到以 $x$ 为中心、宽度比残差缓慢趋零的能量窗，不改变 $h$ 图范数意义下的极限，且仍为弱零列。[阈值估计 (12)](threshold.md#固定正能量的阈值公式) 因而给出
\[
 0\ge\limsup_j\mathfrak d[u_j]\ge
 2\big(x-\max(\mathcal T\cap[0,x])\big)\ge0 .
\]
闭性给 $x\in\mathcal T$。这证明 (1)；用新低秩的正阈值下界即得 (2)。

## 限度

(1) 允许超指数衰减，也允许以更高的内部阈值决定衰减率。它不能排除嵌入本征值。即使 (2) 的下界大于零，也不能在未估计 $\|e^{a\rho}\psi\|$ 时据此声称 $\langle r^4\rangle=O(a^{-4})$。
