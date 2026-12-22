# 双标量面上的比较核与主相位

本稿核对 [第一单元的双标量优化](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/double-scalar-geometry.md) 以及 [Bernoulli 相位不等式](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/cardy-phase.md) 在本次证明中的用法。几何部分只涉及 [题面](../../problem.md) 的指定代数约束。

## 比较核

记角势模长 $|p|=e^{-a}, |q|=e^{-b}$，$a,b>0$，$\beta=(a+b)/2$。在 $|t|=|u|=1$，$t=x_1,u=x_2$，令 $w=x_3=pq/(tu)$。在物理势 $(t,u,p,q)$ 的基下，四荷为 $(a_1-a_3,a_2-a_3,a_3+a_4,a_3)$，四荷衰减成本正是 $a X+b Y$，其中 $X=q_3+j_1,\ Y=q_3+j_2$。非负着装只有在前两标量方向才可能不增加成本。

设 $a b<\pi^2$。以下给出
\[
 P(a,b)=\max_{\overline B}(2\pi\sqrt A-aX-bY)
\]
的唯一极大核。用 $T=q_1+q_2,\ z=q_3,\ D_0=2T+1$。正面积点严格满足两两和为正。电荷对和为零会使面积非正，双角动量和为零时电荷全非负且 $q_1q_2q_3\ge P_{\rm cubic}=(\sum_i q_i+1/2)A$ 与 $A=\sum_{i<j}q_iq_j>0$ 矛盾。混合对由下式及其置换排除。展开约束面正好得到
\[
 D_0(A+z^2)=XY,\qquad q_1 q_2=A-(T+1)z+(X+Y)/2.                \tag{1}
\]
特别地 $X,Y>0$。令 $s=X+Y$，则
$A\le s^2/(4D_0)$ 且 $A\le T^2/4+(T+1)s/(2\sqrt{D_0})$。
在 $T=s^{2/3}$ 两侧分别用这两个界得 $A\le C(1+s)^{4/3}$。所以压力的严格正超水平集紧（$A$ 有正下界时 (1) 还控制 $T$）。正值由取 $q_1=q_2=T/2,z=0,j_1=r\sqrt{b/a},j_2=r\sqrt{a/b}$ 实现，$r>0$ 由 (1) 唯一解出，压力 $2r(\pi/\sqrt{D_0}-\sqrt{ab})$ 对小 $T>0$ 为正。

固定 $X,Y,z$ 略减 $T$ 会增加 $A$，除非 $q_1=q_2$ 使 (1) 二次根相撞。因此最优时二者为 $T/2$。把 $A=T^2/4+(T+1)z-(X+Y)/2$ 代入 (1)，约束对 $z$ 的偏导含非零因子 $L_0=T+1+2z$。令 $k=\pi/\sqrt A$。对 $X,Y,T,z$ 作乘子法，所得关系为
\[
 A=\frac{Tz(D_0+2z)}{2(T+1)},\qquad
 X=\frac{D_0}{T+1}\left(z+\frac{b L_0}{k}\right),\quad
 Y=\frac{D_0}{T+1}\left(z+\frac{a L_0}{k}\right).
\]
由此 $z>0$。代回有 $(a+b)/k=T(T-2z)/(2D_0)$ 及 $ab/k^2=Tz/(2D_0)$。记 $U=T-2z\in(0,T)$，整理为
\[
 \frac{(a+b)^2}{ab}=\frac{TU^2}{(2T+1)(T-U)},\qquad
 \frac{ab}{\pi^2}=\frac{T+1}{(2T+1)(3T-U+1)}.                  \tag{2}
\]
给定 $T$，第一式右边由零严格增至无穷，且
$U'=U(2T^2+U)/(T(2T+1)(2T-U))\in(0,1)$。
故第二式右边随 $T$ 由一严格降至零。极大核存在，以上必要条件只给出一个候选点，因而确定了全局极大核，且解析依赖于 $a,b$。

记 $C=T/2-z=U/2$，$\kappa=\sqrt A$。有
\[
 P=\pi\kappa\,\frac{2T-U}{3T-U+1},\qquad
 \alpha_0=(Y+C,Y+C,Y,X-Y),\qquad
 S(\alpha_0+A_1 e_1+A_2 e_2)=2\pi\kappa=P+aX+bY               \tag{3}
\]
对所有 $A_i\ge0$ 成立。下界用此核及指定着装，上界用整个闭面的压力比较。严格正 $A_i$ 需要两个着装方向。所得点在比较域内部，例如把极大核替换为各个混合和均严格更小的充分小的等电荷正则核，然后用非负着装。这里 $\pi(r)=\gamma$ 对某个 $r\ge0$ 等价于 $\gamma_i,\gamma_i+\gamma_4\ge0$，直接选两角动量为 $\gamma_4$ 的正、负部分即可。

## 相位

用 [紧核心](compact.md) 的加性势。置
\[
 v=\frac{2T-U}{2(3T-U+1)},\quad M=v(T/2-i\kappa),\quad
 \Delta_1=\Delta_2=v,\quad \Delta_3=\frac{M}{z-i\kappa},\qquad
 \sigma=\frac{-M}{j_1+i\kappa},\quad \tau=\frac{-M}{j_2+i\kappa}.
                                                               \tag{4}
\]
由 (1)–(2) 代入得 $\Delta_3=1+\sigma+\tau-2v$，
$2\pi\Im\sigma=a,\ 2\pi\Im\tau=b$。还可由
$\prod_i(q_i-i\kappa)=-\tfrac12(j_1+i\kappa)(j_2+i\kappa)$
直接核对 $\mathcal F=2\pi i M$，故 $\Re\mathcal F=P$。
对独立的 $\Delta_1,\Delta_2,\sigma,\tau$ 求导时 $\Delta_3$ 随动，结果为
\[
                  \nabla\mathcal F=2\pi i(C,C,X,Y).            \tag{5}
\]
这里乘法势的相角用弧度时右侧应去掉 $2\pi$。式 (5) 也规定了向外改变 $|t|,|u|$ 时作用量的一阶变化。

取 $a,b$ 接近且 $\beta\downarrow0$。由 (2) 可得 $T\sim\pi^2/(6ab)$、$U=O(\sqrt T)$，$v\to1/3$。对角参数用唯一 $r>1$ 写为
\[
 a=b=\frac\pi r\sqrt{\frac{r+1}{3r-1}},\quad
 v=\frac{r-1}{3r-1},\quad X=Y=\frac{r^2(r-1)^2}{2(r+1)},\quad
 C=\frac{r(r-1)}{r+1}.
\]
直接代入 (2) 的 $T=(r^2-1)/2,\ z=(r-1)^3/[4(r+1)]$ 即可验证。此时 $2\pi\Re\sigma/a=2\pi\Re\tau/b\to-1/\sqrt3$。两个周期的比接近一。$v$ 沿对角线的导数非零，故在对角线附近存在两个参数的开邻域，其内 $v$ 为有理数的点稠密。$-\nabla P=(X,Y)$。$D^2 P$ 沿对角的特征值 $-dX/d\beta$ 为正，反对称特征值由 $X-Y=D_0 L_0(b-a)/(k(T+1))$ 也为正。故 $(a,b,A_1,A_2)\mapsto\alpha_0+A_1e_1+A_2e_2$ 局部可逆。

在 (4) 附近取相位坐标为两个标量的实部以及两个周期实部分别除以 $a/(2\pi),b/(2\pi)$。在此坐标中 $ab\,\Re\mathcal F$ 的首项为
\[
    4\pi^3 d_1 d_2(1-d_1-d_2)
          \frac{-(l_1+l_2)}{(1+l_1^2)(1+l_2^2)},               \tag{6}
\]
其中 $d_i=\Re\Delta_i,\ l_1=2\pi\Re\sigma/a,\ l_2=2\pi\Re\tau/b$。误差含任意固定阶导数皆 $O(\beta)$。两部分在 $(1/3,1/3)$ 与 $(-1/\sqrt3,-1/\sqrt3)$ 各有严格非退化极大值。后一项可令 $l_i=\tan\theta_i$，用 $\cos\theta_1\cos\theta_2\le\cos^2((\theta_1+\theta_2)/2)$ 及一维求导，最大值 $3\sqrt3/8$。因此小的固定缩放盒内实相位 Hessian 负定，(5) 的点为唯一极大值。按相同缩放，双周期方向的负复 Hessian 与 $\beta$ 独立的公共正倍数归一化后趋向正实定阵乘一个非零复常数，其实部为正。事实上在对角极限二阶导数来自 $-i/((l_1+i)(l_2+i))$，矩阵为同一复数乘 $\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$。因此 Gaussian 积分模长与绝对值积分之比有固定正下界。以上性质在充分小的各对角点的开邻域内成立，所有必要的小邻域可以相交。共轭盒以共轭作用及反射的实相角表示。

## 其余相位的统一损失

只需在初始内圈 $|t|=|u|=e^{-\delta_0}$ 证明此步。假定 $\delta_0=o(\beta)$ 且 $\beta^2\log(1/\delta_0)\to0$。用正则实环概率 Haar 和归一化经验测度 $\mu$。以下控制
$\Re\sum_m f_m|\widehat\mu(m)|^2/m$，平凡表示扣除的对数对固定模长为 $O_\beta(1)$。任一相位序列有子列使各相位及经验测度收敛。将上述和乘 $ab$，其 $m>M$ 的绝对尾在 $\beta\downarrow0$ 后为 $O(M^{-2})$，由字母分解
\[
 f=\frac{\sum x_i-\sum_{i<j}x_i x_j}{(1-p)(1-q)}
       -\frac{p}{1-p}-\frac{q}{1-q}
\]
和 $(1-e^{-x})^{-1}\le1+1/x$ 可得，余项为 $O(\beta+\beta^2\log(1/\delta_0))$。

只有 $p,q$ 极限相位有公共有限阶 $k$ 时 $k$ 的倍数频率可留存。若以两衰减为单位的相位偏移任一发散，则极限为零。否则记其极限为 $l_1,l_2$，$x_i^k$ 的极限相位（圈数）为 $\delta_i$，$k$ 倍角推前的极限测度为 $\mu_k$。对逐项极限用三次 Bernoulli 级数得
\[
 \frac{4\pi^3}{3k^3}\frac{-(l_1+l_2)}{(1+l_1^2)(1+l_2^2)}
       \iint K_\delta(x-y)\,d\mu_k(x)d\mu_k(y).
\]
$\sum\delta_i$ 为整数。和为一时核平均在 $[-3/32,1/9]$，和为二时反号，和为零时平凡。给出所用代数检验。对和为一和 $0\le x\le1/2$，
\[
 K_\delta(x)=3\delta_1\delta_2\delta_3-\tfrac32 x^2+
       \tfrac32\sum_i[(x-\delta_i)_+^2-(x-1+\delta_i)_+^2].
\]
分段求导可见不增，故不超过 $1/9$。另有 $K_\delta(x)\ge-3x^2/4$。若无分量小于 $x$，用乘积最小值 $x^2(1-2x)$。只有一个分量小于 $x$ 时，固定该分量，另二者的乘积在其中之一等于 $x$ 时最小。两个分量小于等于 $x$ 时记其和为 $z$，积至多 $z^2/4$。若 $z\le x$ 用 $-3z^3/4$，否则用 $3(x-z)^2/2-3z^3/4$，其中 $x\le z\le\min(2x,1-x)$。后一界加 $3x^2/4$ 非负，因 $r=z/x\in[1,2]$ 时 $2(r-1)^2+1-r^3/(r+1)>0$。三者都小于等于 $x$ 时用 $\prod(1-\delta_i)\le8/27$ 得加 $3x^2/4$ 后至少 $15x^2/4-3x+11/18>0$。最后圆周距离平方的 Fourier 级数给 $\iint |x-y|_{\mathbb T}^2\le 1/12+\pi^{-2}\sum_{j\ge1}(2j)^{-2}=1/8$。这证明下界。

综上，最大极限为 $\pi^3/(6\sqrt3)$，取等必须 $k=1$ 且正是 (6) 的极大参数或共轭，经验测度为一点。另一方面 $ab P$ 趋于该常数。于是离开两个小固定缩放相位盒，或没有任一固定小球包含至少 $1-\kappa/4$ 的质量时，一致损失 $c/\beta^2$。其证明是上述紧性反证，常数可依赖固定盒、球和 $\kappa$。在靠近对角线上逐点选的邻域中，可要求实际极大点留在这些盒的内部固定距离处。
