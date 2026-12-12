# 空间正交层与边界误差

2026-12-12 UTC，atlas-64。纸面证明。下面把全线和半线变分的差写成一列向量的平方和。用它可以**排除** [半线稿式 (20) 后](half-line.md#另一组标量条件) 的一条充分条件。把全部字限制在右半线时，该处所需的绝对误差至少以对数除以双对数的速率发散。放宽到首阶等价仍有可能，末节给出用单个局域源的开半线谱检验额外尾部条件的办法。

## 正交分解

沿用 [有限区间稿](interval.md) 的普通迹 Hilbert 空间、右移 $S$、$\delta=i[H,\cdot]$ 与
$$
q=(ZZ+gX+hZ)/\sqrt\chi,\qquad J=-2gZ_0Y_1/\sqrt\chi,\qquad
\delta q=(S^{-1}-1)J .
$$
$D_0=(q,0)$。固定 $\lambda>0$，在两份迹空间之和中令
$$
\mathcal G=\{(f,\delta f/\lambda): f\in\operatorname{Dom}\delta\},\quad
\mathcal G_n=\{(f,\delta f/\lambda)\in\mathcal G:f\text{ 支撑在 }[n,\infty)\},\quad
\mathcal W_n=\mathcal G_n\ominus\mathcal G_{n+1}.
$$
记 $\mathcal P$ 为图投影，投到 $\mathcal W_0$ 的投影记为 $\mathcal D$。空间都闭。因第一分量无迹，$\bigcap_n\mathcal G_n=0$。局域量是图核域，故 $\bigcup_n\mathcal G_n$ 在 $\mathcal G$ 中稠密。因此
$$
\mathcal G=\bigoplus_{n\in\mathbb Z} S^n\mathcal W_0,\qquad \mathcal W_n=S^n\mathcal W_0 .
\tag{1}
$$

取 [半线极小元](half-line.md#定义) $F$ 和全线极小元 $F_*$，令
$$
U=(F,(\delta F-J)/\lambda),\qquad U_*=(F_*,(\delta F_*-J)/\lambda).
$$
有 $U_*\perp\mathcal G$，$U\perp\mathcal G_1$，$\mathcal P U=U-U_*$，$W=D_0+(1-S^{-1})U\in\mathcal W_0$。最后一点由连续性方程和前述正交性即得。由 [半线稿式 (12)](half-line.md#空间平移的正交性) 得 $\|W\|=1$。记
$$
a=\|\mathcal P D_0\|^2,\qquad b=\|U_*\|^2,\qquad m=\|U\|^2,\qquad
E(\lambda,\ell)=m-b-\ell+\ell(1+\ell)a .
$$
该 $E$ 是 [有限区间式 (9)](interval.md#与无限区间误差的关系) 的极限。

对 $n\ge0$ 定义 $\mathcal W_0$ 中的向量
$$
v_0=W,\qquad v_{n+1}=\mathcal D S^n U,\qquad e_n=\mathcal D S^n D_0 .
$$
符号 $e_n$ 在本篇仅指这一正交分解的系数。对 $W$ 的定义式施 $\mathcal D S^n$，留意 $\mathcal D S^{-1}U=0$，可得
$$
e_n=v_n-v_{n+1},\qquad
\sum_{n\ge0}\|e_n\|^2=a,\qquad
\sum_{n\ge0}\|v_{n+1}\|^2=m-b .
\tag{2}
$$
两项平方和使用 (1) 及 $D_0,U\perp\mathcal G_1$。若 $c_0=1$、$c_n=\langle S^nq,F\rangle$ 对 $n\ge1$，则 $\langle W,e_n\rangle=c_n-c_{n+1}$，因为各项自伴。故 $\langle W,v_n\rangle=c_n$。于是
$$
\begin{aligned}
m-b-\sum_{n\ge1}|c_n|^2&=\sum_{n\ge1}\|v_n-c_nW\|^2,\\
\boxed{\displaystyle E(\lambda,\ell)}&\boxed{\displaystyle
=\sum_{n\ge0}\|v_{n+1}-\ell e_n\|^2
=\|\mathcal P(U-\ell D_0)\|^2 .}
\end{aligned}
\tag{3}
$$
展开第二行时用 $2\operatorname{Re}\sum\langle v_{n+1},e_n\rangle=1-a$。

## 半线上的单源谱

取原链去掉负站点所得开链 $H_R$，$L_R=[H_R,\cdot]$，令 $K_R=L_R^2+[Z_0,\cdot]^2$，与半线稿的起点相差一格。置
$$
A_n=\lambda^2\langle S^n q,(\lambda^2+K_R)^{-1} S^n q\rangle,\qquad n\ge0,\qquad A_{-1}=0 .
$$
有
$$
\boxed{\displaystyle A_n=\sum_{j=0}^n\|e_j\|^2,\qquad A_n\uparrow a.}
\tag{4}
$$
事实上，$A_n$ 正是 $S^nD_0$ 投到 $\mathcal G_0$ 后的平方范数。对支撑在右半线的 $f$ 有 $\|\delta f\|^2=\|L_R f\|^2+\|[Z_0,f]\|^2$，因为接回左半链只多一个以 $Z_{-1}$ 开头的项。图投影的变分式就给出该预解式。再用 (1) 逐层相加即得。

对仅依赖于场的常数 $C$，
$$
A_n^{1/2}\le \lambda\big(C(n+2)\big)^{C(n+2)}.
\tag{5}
$$
确实，取任一 $\mathcal G_0$ 中的单位向量，则 $\|\delta_R f\|,\|[Z_0,f]\|\le\lambda$。如 [半线稿静态延拓](half-line.md#静态延拓下界) 的局域递推，这使 $f$ 在 $[0,n+1]$ 上的归一化偏迹范数至多为右边。为明确这次的齐次边界条件，递推从 $[Z_0,f]$ 出发，以 $[H_R,Z_j]$ 取出 $Y_j$，乘 $Z_j$ 得 $X_j$，以 $[H_R,Y_j]$ 再乘 $X_j$ 并减已知项取出 $Z_{j+1}$。对易子范数只在测试区间内取，以 Jacobi 恒等式把 $[H_R,\cdot]$ 送到测试量上，每次把区间扩一格、代价至多 $C(n+2)$，另有 $C\lambda$ 误差。递推至多 $C(n+2)$ 次，测试支撑始终在长 $O(n+2)$ 的区间。最后用三种单站点对易子逐个控制所有非空字的平方和。由 $S^n q$ 的支撑即得 (5)。

## 绝对误差发散

对 $\ell>0$，当 $y=\lambda(1+\ell)$ 充分小时，
$$
\boxed{\displaystyle E(\lambda,\ell)\ \ge\
c\,\frac{\log(1/y)}{\log\log(1/y)}.}
\tag{6}
$$
取 $N=\lfloor c_0\log(1/y)/\log\log(1/y)\rfloor$，$c_0$ 固定且充分小。由 (2)、(4)、(5)，对 $0\le n\le N$ 有
$$
\|W-v_{n+1}\|+\ell\|e_n\|
\le(\sqrt{N+1}+\ell)A_N^{1/2}=o(1).
$$
因此 (3) 中前 $N+1$ 项各自为 $1+o(1)$，即证。

特别地，若 $a\sim\sqrt\lambda/(2\sqrt D)$，$0<D<\infty$，取 $\ell=(1-a)/(2a)$，有
$$
m-b-\frac{(1-a)^2}{4a}
\ \gtrsim\ \frac{\log(1/\lambda)}{\log\log(1/\lambda)} .
\tag{7}
$$
这排除了用该差为 $o(1)$ 得到扩散。限制全部 Pauli 字在右半线时有此边界代价。[只约束能量](prediction.md) 的 $m_{\rm e}$ 没有用到 (5)，不能在 (7) 中如此替换 $m$。该结论也不排除 [半线式 (19)](half-line.md#几何剖面的误差)，后者是另一种误差。

## 首阶等价和逐点判据

令 $\ell\to\infty$、$r=\ell/(1+\ell)$。由 (3)，$d_n=v_{n+1}-\ell e_n$ 满足
$$
v_{n+1}=r v_n+(1-r)d_n .
$$
迭代所得卷积核绝对和为一，故
$$
\sum_{n\ge0}\|v_n-r^nW\|^2\le E,\qquad
\sum_{n\ge0}\|e_n-(1-r)r^nW\|^2\le 4(1-r)^2 E .
\tag{8}
$$
第二式用 $e_n=(1-r)(v_n-d_n)$。因此下列两项等价。
$$
\begin{gathered}
E(\lambda,\ell)=o(\ell),\\
a\sim1/(2\ell),\qquad b\sim\ell/2,\qquad m\sim\ell .
\end{gathered}
\tag{9}
$$
由第二行推出第一行是直接代入。反过来 (8) 先给出 $a\sim1/(2\ell)$ 与 $m-b\sim\ell/2$。由 $m\ge2b-1/(2\chi)$ 得 $\limsup b/\ell\le1/2$。另一方面，若 $z=e^{ik}$、$\int_k$ 表示归一化圆周积分，则
$$
P_\lambda(k)=\left\|\sum_{n\ge0}\bar z^n e_n\right\|^2,\qquad
\int_k\left|\sqrt{P_\lambda(k)}-\frac{1-r}{|1-r z|}\right|^2
\le 4(1-r)^2 E .
\tag{10}
$$
第一式几乎处处成立，因为 (1) 下 $\mathcal P D_0$ 的平移相关就是 $e_n$ 的移位相关，按谱定理在原字空间同一相关的密度为 $P_\lambda(k)$。第二式用 (8)。在 $k=x/\ell$ 换元后得局部 $L^2$ 收敛。对 $b=\int_k(1-P_\lambda)/|1-z|^2$ 在任一取得下极限的子列上再选几乎处处收敛子列，应用 Fatou 得
$$
\liminf b/\ell\ \ge\ \int_\mathbb R(1+x^2)^{-1}\,dx/(2\pi)=1/2.
$$
这就证明 (9)。由 (4)、(8) 还可知，首阶等价成立时有
$$
\sup_{n\ge0}\big|A_n/a-(1-r^{2(n+1)})\big|\to0 .
\tag{11}
$$
这是因为两个向量序列的平方范数差的绝对和至多为它们的 $\ell^2$ 距离乘范数和。

**充分条件。** 设 $\ell\sqrt\lambda\to\sqrt D\in(0,\infty)$，且 (9) 成立。如果对某个 $\beta>0$ 还有
$$
\boxed{\displaystyle
\sum_{n\ge0}(1+n)^\beta (a-A_n)=O(\ell^\beta),}
\tag{12}
$$
则原题成立。更一般地，只需对 $N=\lceil R\ell\rceil$ 有
$$
\liminf_{R\to\infty}\ \limsup_{\lambda\downarrow0}
\sum_{j\ge0}\sqrt{2^j N(a-A_{2^j N})}=0 .
\tag{13}
$$

为证，对 (10) 中的向量级数分段估计。(4) 保证超过 $N$ 的部分的范数至多为 (13) 中的和，因为每段 $2^j N<n\le2^{j+1}N$ 用 Cauchy–Schwarz 即可。前 $N+1$ 项由 (8) 比较，几何级数余项至多为 $r^{N+1}$。于是
$$
\sup_k\left|\sqrt{P_\lambda(k)}-\frac{1-r}{|1-rz|}\right|
\le 2(1-r)\sqrt{(N+1)E}+r^{N+1}
+\sum_{j\ge0}\sqrt{2^j N(a-A_{2^j N})}.
\tag{14}
$$
有限右端下级数一致收敛，且 $P_\lambda$ 连续，所以是不带例外点的上界。首项在固定 $R$ 时趋零。由 (13) 取 $R$ 的子列即可。而 (12) 借单调性给 $a-A_n\le C\ell^\beta n^{-1-\beta}$，直接推出 (13)。在 $k=x\sqrt\lambda$ 应用 [半线式 (2)](half-line.md#定义) 完成证明。

这里的空间尾条件只用开半链的一个局域输入在不同站点的对角谱测度，不要求截断 Pauli 字的右端。首阶等价 (9) 和尾条件均未在题定链上证明。
