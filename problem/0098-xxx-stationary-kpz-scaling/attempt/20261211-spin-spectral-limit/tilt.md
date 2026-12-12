# 辅助相位下的条件矩和快度符号

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。沿用 [快度过程](rapidity-process.md) 和 [时间极限](limit.md) 的联合律。这里保留辅助相位的虚部和不同标签间的交叉项，得到物理频率绝对一阶矩的加强下界及 $4/3$ 阶矩发散。最后给出正锥律对基本快度轨道变号的约束。未判定剖面等式。

## 条件矩

用 $A=(\alpha,\beta)$、$B=(\xi,\gamma)$，$\alpha,\xi>0$。记
\[
 \begin{gathered}
 V_A=4\alpha^2/3,\qquad D_A(y)=\alpha^2+(\beta-y)^2,\qquad
 D_A=D_A(0),\qquad X_A=1-Z_{\alpha,\beta},\\
 u_{AB}=\frac{\alpha^2+\xi^2+(\beta-\gamma)^2}{2\alpha\xi},\qquad
 H(u)=u-\frac{u^2-1}{2}\log\frac{u+1}{u-1},\quad H(1)=1,\\
 K_{AB}=\frac{4\alpha\xi}{3}H(u_{AB}) .
 \end{gathered}
 \tag{1}
\]
对 $B$ 的记号同理。$K_{AB}=\int\overline{X_A}X_B\,d\mathfrak m$。令 $p=p_0$，其边缘为 $dp/(2\pi p^2)$，$\mathbb E_p$ 为此边缘下的条件概率期望。以下每个等式对几乎所有 $p\ne0$ 成立，涉及可数多对标签时可选共同版本。

有如下条件均值和 Gram 矩阵，
\[
 \boxed{\begin{aligned}
 \mathbb E_p X_A&=\frac{-i V_A p}{1-iD_Ap},\\
 \mathbb E_p[\overline{X_A}X_B]&=
 p^2 K_{AB}\frac{D_A+D_B}{(1+iD_Ap)(1-iD_Bp)} .
 \end{aligned}}
 \tag{2}
\]
以 $\Omega$ 为 [极限时间频率](limit.md)，有
\[
 \boxed{\begin{aligned}
 \mathbb E_p[\Omega X_A]&=
 \frac{i V_A\beta\,p^2}{D_A(1-i D_Ap)},\\
 \mathbb E_p[\Omega\overline{X_A}X_B]&=
 -i p^2 K_{AB}\left[
  \frac{\beta}{D_A(1+iD_Ap)}
  -\frac{\gamma}{D_B(1-iD_Bp)}\right].
 \end{aligned}}
 \tag{3}
\]
特别地，$A=B$ 时第二行是 $-2 V_A\beta p^3/(1+D_A^2p^2)$，与 [时间极限](limit.md) 式 (7) 一致。按 $d\mathbb P_A=|X_A|^2 d\mathfrak m/V_A$ 换源后，给定 $p$ 的条件频率均值为 $-\beta p/D_A$。

## 同切口计算

采用微观标签 $A_N=(\lceil\alpha\sqrt N\rceil,\sqrt N\beta)$ 和 $B_N=(\lceil\xi\sqrt N\rceil,\sqrt N\gamma)$，切口自旋的二倍 $z$ 分量为 $Q_{A_N},Q_{B_N}$。为区别于 (1)，用
\[
 D_{A,N}=\lceil\alpha\sqrt N\rceil^2+N\beta^2,\qquad
 v_{A,N}=(4\lceil\alpha\sqrt N\rceil^2-1)/3,\qquad
 r_{A,N}=1-D_{A,N}^{-1}.
\]
先算 $N^{-1}\langle Q_{A_N},Q_{B_N}\rangle$。按 [球面换序](rapidity-process.md) 式 (6)–(8)，固定两个标签即可取极限。初始为相互独立的均匀球面向量 $x,z$，半径 $\alpha,\xi$，从 $(A,B)$ 换至 $(B,A)$ 后沿原标签记作 $x',z'$。由共同旋转和 $x'+z'=x+z$，极限为
\[
 \frac43\,\mathbb E[x\cdot z']
 =\frac43\,\mathbb E[x\cdot(x-x')]
 =\frac43\,\mathbb E\frac{2|x\times z|^2}{(\beta-\gamma)^2+|x+z|^2}
 =K_{AB}.
\]
最后一步用 $x\cdot z/(\alpha\xi)$ 在 $[-1,1]$ 上均匀，$\frac12\int_{-1}^1(1-s^2)/(u+s)\,ds=H(u)$。相同标签时也可直接用 $v_{A,N}/N\to V_A$。由 [联合局部化](rapidity-process.md) 式 (2)，$\int |X_A|^2d\mathfrak m=V_A$。对 $\overline{X_A}X_B$ 先截去 $p$ 的零点邻域和远尾，再用两个换源概率的 Cauchy 边缘及 Cauchy–Schwarz 复原积分，故此极限确系所述的 $K_{AB}$。

取物理动量 $T=e^{ik}$，$q=2S_0^z$，纤维内积为
\[
 (Y_1,Y_2)_k=\sum_{n\in\mathbb Z}e^{ikn}\langle T^nY_1,Y_2\rangle .
\]
由 [单门压缩](cayley.md) 式 (3)，$Q_{A_N}$ 投到右半链 $[n,\infty)$，$n\ge0$，得到 $r_{A,N}^nT^nQ_{A_N}$。同切口的 $\langle q,Q_{A_N}\rangle=v_{A,N}/D_{A,N}$，可在上面的两个载体中取一个为基本自旋，用总自旋守恒及其对另一自旋的压缩系数 $r_{A,N}$。故
\[
 \begin{aligned}
 (q,Q_{A_N})_k
 &=\frac{v_{A,N}}{D_{A,N}(1-r_{A,N}e^{ik})},\\
 (Q_{A_N},Q_{B_N})_k
 &=\langle Q_{A_N},Q_{B_N}\rangle
 \frac{1-r_{A,N}r_{B,N}}{(1-r_{A,N}e^{-ik})(1-r_{B,N}e^{ik})}.
 \end{aligned}
\]
第二式的 $n\ge0$ 项带 $r_{B,N}^n$，负项带 $r_{A,N}^{-n}$。由 $(1-U_{A_N})q=(1-T)Q_{A_N}$，在 $q$ 的微观联合谱上，给定 $k$ 的 $\mathbb E[1-U_{A_N}\mid k]$ 是第一式乘 $1-e^{ik}$，而 $\mathbb E[(1-\overline{U_{A_N}})(1-U_{B_N})\mid k]$ 是第二式乘 $|1-e^{ik}|^2$。代入 $k=p/N$，两式在 $p$ 的紧集上一致趋于 (2)。对任意紧支连续权用 [快度过程](rapidity-process.md) 式 (3) 的动量包收敛，即得 (2)。这里紧支连续权可由光滑权一致逼近，动量边缘为常数倍 Lebesgue 测度。

## 频率的插入

令 $Y=X_A$ 或 $\overline{X_A}X_B$，写 $G_y(p)=\mathbb E[Y\mid p_y=p]$。由共同快度平移不变性，$G_y$ 由 (2) 中的 $D_A,D_B$ 换为 $D_A(y),D_B(y)$ 得到，$K_{AB}$ 不变。对任意 $f\in C_c^\infty(\mathbb R\setminus\{0\})$，由 [轨道导数](path.md) 式 (1)，
\[
 \left.\frac d{dy}\int f(p_y)Y\,d\mathfrak m\right|_{y=0}
 =-2\int f'(p)\Omega Y\,d\mathfrak m .
\]
确实，先用轨道绝对连续在有限快度区间积分。$f'(p)\Omega\in L^1(\mathfrak m)$ 由 [时间极限](limit.md) 的一次矩和支撑保证。被积相关关于快度连续，因为平移后只需移动有界的 $Y$，其正标签增量在 $L^2(\mathfrak m)$ 趋零，故在有限测度 $|f'(p)\Omega|\,d\mathfrak m$ 下依概率趋零。这样可在固定点求导。

令 $M_Y(p)=\mathbb E_p[\Omega Y]$。按 $dp/(2\pi p^2)$ 积分得到分布恒等式
\[
 2\partial_p \frac{M_Y(p)}{p^2}
 =\left.\partial_y\frac{G_y(p)}{p^2}\right|_{y=0}.
 \tag{4}
\]
右侧对第一个 $Y$ 为 $-2V_A\beta/(1-iD_Ap)^2$。第二个 $Y$ 用
\[
 \frac{G_y(p)}{p^2}=K_{AB}\left[
 \frac{D_A(y)}{1+ipD_A(y)}+\frac{D_B(y)}{1-ipD_B(y)}\right]
\]
微分，得到 $-2 K_{AB}[\beta/(1+iD_Ap)^2+\gamma/(1-iD_Bp)^2]$。分别在两条半轴积分。因 $|M_Y(p)|/p^2\le C |p|^{-1/2}\int |v|d\mathcal L_*(v)$，两端无穷远的积分常数均被确定，得到 (3)。此处不需要 $\Omega$ 有二阶矩。

## 绝对矩和一项临界下界

令 $V$ 的概率律为 $\mathcal L_*$。由其对称性、$Z_A=1-X_A$ 的模为一，以及 (3)，有
\[
 \boxed{\displaystyle \mathbb E |V|\ge \frac{8}{9\sqrt6}.}
 \tag{5}
\]
事实上，对 $p>0$，$\Omega$ 的条件律为 $p^{3/2}V$。令
$d=D_Ap$，$b=\beta\sqrt p$，$v=V_A p=4(d-b^2)/3$。在共同满测集上，先对可数稠密的标签使用 (2)–(3)，再对下列显式下界用连续性，即可任取 $d>b^2$。对 $R\ge0$，
\[
 \begin{aligned}
 \mathbb E\sqrt{R^2+V^2}
 &\ge \left|\mathbb E_p\left[
        (\Omega/p^{3/2}-iR) Z_A\right]\right|\\
 &=\left|R+\frac{v(iR+b/d)}{1-id}\right|
 =\sqrt{\frac{(R+vb/d)^2+R^2(d-v)^2}{1+d^2}} .
 \end{aligned}
 \tag{6}
\]
取 $R=0$、$d=1$、$b=1/\sqrt3$ 即得 (5)。

对大 $R$ 取 $d=R^{-2/3}/3$、$b=\sqrt{d/3}$，于是 $v=8d/9$。代入 (6) 得
\[
 \boxed{\displaystyle
 \liminf_{R\to\infty}R^{1/3}
    \big(\mathbb E\sqrt{R^2+V^2}-R\big)
 \ge\frac{176}{729}.}
 \tag{7}
\]
其中 $vb/d=(8/27)R^{-1/3}$，平方根展开的另一项为 $-40R^{-1/3}/729$。因为
$R^{1/3}(\sqrt{R^2+x^2}-R)\le |x|^{4/3}$ 且左边逐点趋零，(7) 蕴含
\[
 \mathbb E|V|^{4/3}=\infty .
\]
还有
\[
 \limsup_{R\to\infty}R^{4/3}\Pr\{|V|>R\}
 \ \ge\ \frac{176}{729}
       \left(\int_0^\infty\frac{x^{-1/3}}{\sqrt{1+x^2}}dx\right)^{-1}.
 \tag{8}
\]
确实 (7) 左端括号内等于 $\int_0^\infty x\,\Pr\{|V|>x\}\,dx/\sqrt{R^2+x^2}$。固定紧区间只给 $O(R^{-1})$，余下部分用尾概率上极限及 $x\mapsto Rx$ 估计。这没有证明 $R^{4/3}\Pr\{|V|>R\}$ 收敛或一致有界。

若原题成立，(7) 还限制其尺度，
\[
 a^2\ge\frac{176}{729}\,
       \frac{2^{2/3}\pi}{\Gamma(7/6)\Gamma(1/6)} .
 \tag{9}
\]
只需用目标的方差一。此时 $1-\mathbb E\cos(u V)\sim a^2|u|^{4/3}/2$，且由连续有界性可在全线用 $C|u|^{4/3}$ 控制。取独立标准正态 $G$，对 $u=\sqrt{2t}\,G$ 平均，
\[
 1-\mathbb E e^{-tV^2}\sim
 \frac{a^2}2\frac{2^{4/3}\Gamma(7/6)}{\sqrt\pi}\,t^{2/3}.
\]
再用
\[
 \mathbb E\sqrt{R^2+V^2}-R=
 \frac{1}{2\sqrt\pi}\int_0^\infty
     e^{-R^2 t}(1-\mathbb E e^{-tV^2})\frac{dt}{t^{3/2}}
\]
及 $t\mapsto t/R^2$，由支配收敛比较 (7) 即得 (9)。这些绝对矩条件并不排除题定剖面。

## 正锥的对数形式

在概率 $\mathbb P_A$ 下令
\[
 W_y=D_A(y)\,p_y,\qquad
 \ell_y=\log|W_y|,\qquad \sigma_y=\operatorname{sgn}(p_y).
\]
每个 $W_y$ 均为标准中心 Cauchy 变量，固定坐标取零的概率为零。对任意有限个快度和任意实数 $t_j$，有
\[
 \boxed{\displaystyle
 \mathbb E_A\left[
 e^{i\sum_j t_j\ell_{y_j}}
 \cosh\!\left(\frac\pi2\sum_j t_j\sigma_{y_j}\right)\right]=1 .}
 \tag{10}
\]
这里 $t_j$ 可以有不同符号，必须保留双曲余弦。

证明时，先由 [正锥特征函数](rapidity-process.md) 式 (4)，对每个坐标上半平面的有界全纯函数乘积求平均。本文仅需边界除零及无穷远外连续的情形，结果是各自在 $i$ 处取值后相乘。为说明这一步，取圆盘坐标 $z=(W-i)/(W+i)$。任一非负整数次幂是常数及 $(W+i)^{-j}$ 的线性组合，后者可用 $t^{j-1}e^{-t}e^{itW}$ 在 $t\ge0$ 上的积分乘常数表示。故乘积求平均对多项式成立。对一般所需函数先以 $rz$ 代 $z$，$0<r<1$，一致多项式逼近后令 $r\uparrow1$，边界例外点零测且有统一界。

将此事实用于 $\exp(i t_j\log W)$，其中 $\log$ 取上半平面的支，边界辐角在正半轴为零，负半轴为 $\pi$。这些函数在上半平面有界，即使 $t_j<0$ 也是如此。在 $i$ 处取值为 $e^{-\pi t_j/2}$。除以这些值的乘积，得到 (10) 中将双曲余弦换成正指数的等式。共同共轭保 $\mathbb P_A$，它保持 $\ell$，翻转全部 $\sigma$，两式平均即得 (10)。

例如，对两个快度 $x,y$，记 $\Delta=\ell_y-\ell_x$，$\eta_+$ 和 $\eta_-$ 分别为 $\Delta$ 在同号和异号事件上的分布，均不另行归一化。于是
\[
 \boxed{\begin{aligned}
 \mathbb E_A \Delta^2 &=\pi^2\,\mathbb P_A(p_xp_y<0),\\
 d\eta_-(z)&=\left[J(z)-\int J(z-u)\,d\eta_+(u)\right]dz,\qquad
 J(z)=\frac{1}{2\pi\cosh(z/2)} .
 \end{aligned}}
 \tag{11}
\]
确实 (10) 给出 $\widehat\eta_+(t)+\cosh(\pi t)\widehat\eta_-(t)=1$。对数的二阶矩有限，在零点微分两次得到第一式。用 $\widehat J(t)=1/\cosh(\pi t)$ 即得第二式，这一 Fourier 对也可用 $u=e^z$ 后的 Euler 积分直接验证。

因此在每个 $\mathbb P_A$ 下，若某两个快度几乎必然同号，则归一化后的 $W_x=W_y$ 几乎处处。不能仅由 (11) 求出同号事件上的全部律，亦未从这些约束识别时间特征函数。
