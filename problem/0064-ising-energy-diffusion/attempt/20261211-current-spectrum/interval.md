# 两个有限区间变分量的扩散判据

2026-12-12 UTC。纸面充分条件，未证明其假设。下面的误差不等式无条件成立。它用一个区间长度和一个正频率，同时控制整条 Brillouin 区的能量响应。无需假定实空间能量关联非负。两个变分问题在绝对位置上，无动量参数。区间外的输出均计入范数。

## 定义与结果

沿用 [半线稿](half-line.md) 的普通乘积迹 Hilbert 空间、右移 $S$、$\delta=i[H,\cdot]$，取
$$
q=(ZZ+gX+hZ)/\sqrt\chi,\qquad J=-2gZ_0Y_1/\sqrt\chi,\qquad
\delta q=(S^{-1}-1)J .
$$
$X,Z$ 单字在零点，$ZZ=Z_0Z_1$。写 $z=e^{ik}$，$t=1-\bar z$，$u=|t|^2$。内积对第二变量线性，动量 Fourier 变换用 $\sum z^n f_n$，其中 $n$ 为首个占据点。记
$$
P_\lambda(k)=\lambda^2\langle q,(\lambda^2+L_k^2)^{-1}q\rangle,\qquad L_k=-i\delta_k.
$$

取 $\lambda,\ell>0$，整数 $n\ge2$。设 $\mathcal V_I$ 表示支撑于 $I$ 的无迹观测量，定义
$$
\begin{aligned}
m_n&=\min_{F\in\mathcal V_{[1,n]}}
\big(\|F\|^2+\lambda^{-2}\|\delta F-J\|^2\big),\\
b_n(h)&=\sup_{0\ne v\in\mathcal V_{[-n,n]}}
\frac{|\langle h,v\rangle|^2}{\lambda^2\|v\|^2+\|\delta v\|^2},\\
E_n(\lambda,\ell)&=m_n+\ell^2-b_n(J-\ell\delta q).
\end{aligned}
\tag{1}
$$
所有范数都是绝对位置的归一化 Hilbert–Schmidt 范数。有限区间只限制输入，计算 $\delta$ 时两端各再多一格。下述估计中的 $C$ 是绝对常数。
$$
E_n\ge0,\qquad
\boxed{\displaystyle
\sup_k\left|\sqrt{P_\lambda(k)}-
\frac{1}{\sqrt{1+\ell(1+\ell)u}}\right|
\le C\,\frac{\sqrt{(n+2)E_n}+E_n}{\ell}.}
\tag{2}
$$

特别地，若 $\ell\sqrt{\lambda}\to\sqrt D\in(0,\infty)$，且对 $n=\lceil R\ell\rceil$ 有
$$
\liminf_{R\to\infty}\ R\,\limsup_{\lambda\downarrow0}
\frac{E_{\lceil R\ell\rceil}(\lambda,\ell)}{\ell}=0 ,
\tag{3}
$$
则原题成立。先固定足够大的 $R$，区间长度是扩散长度的固定倍数，允许误差随 $\ell$ 增长。例如若内层上极限为 $O(R^{-1-\epsilon})$，就满足 (3)。也可选单一路径 $n\ge\ell$ 要求 $nE_n=o(\ell^2)$。由 (2) 在 $k=\sqrt\lambda\,x$ 得 $(1+D x^2)^{-1}$，再用 [半线稿式 (2)](half-line.md#定义) 的时间谱论证。$\ell$ 是待确定的长度标度，未把文献的扩散常数拟合值带入。

## 图空间分解

在两份普通迹 Hilbert 空间的直和上，令
$$
D_0=(q,0),\qquad
U=(F,(\delta F-J)/\lambda),\qquad
Y=(\delta v/\lambda,v),\qquad
E=U-\ell D_0-Y .
$$
这里 $D_0$ 是向量。$\delta$ 反自伴，所以 $Y$ 垂直于闭图 $\mathcal G=\{(a,\delta a/\lambda)\}$，在每个动量上同样成立。记 $\mathcal P_k$ 为对应图投影，有 $\|\mathcal P_k D_0\|^2=P_\lambda(k)$，由谱定理逐个频率可见。因 $F$ 不含零锚点，$\langle D_0,U\rangle=0$。并且
$$
\langle U-\ell D_0,Y\rangle=-\lambda^{-1}\langle J-\ell\delta q,v\rangle .
$$
先对 $v$ 优化平方范数，再对 $F$ 优化即得
$$
E_n=\min_{F,v}\|E\|^2 .
\tag{4}
$$
以下取极小元，写 $\epsilon=\|E\|$。对任意试探对以下推导也成立，只需将 $\sqrt{E_n}$ 换为其误差 $\epsilon$。

定义
$$
W=D_0+(1-S^{-1})U,\qquad
W(k)=(1+\ell t)D_0+tY(k)+tE(k).
\tag{5}
$$
由连续性方程，$W$ 恰是 $q+(1-S^{-1})F$ 的图向量。故
$$
\big|\,\|W(k)\|-|1+\ell t|\sqrt{P_\lambda(k)}\,\big|
\le |t|\,\|E(k)\| .
\tag{6}
$$
$E$ 的两个分量首点均在 $[-n-1,n+1]$，由 Fourier 求和的 Cauchy–Schwarz 界，$\|E(k)\|\le\sqrt{2n+3}\epsilon$。难点是有限区间的 $W$ 不再有严格的平移正交性。下一步说明它的范数仍受同一个误差控制。

## 近似正交性

令 $h_s=\langle W,S^sW\rangle$，$d_s=\langle E,S^sW\rangle$。对 $s\ge1$，$S^sW$ 的第一分量锚点至少为 $s$，故正交于 $D_0$。它还属于图空间，正交于 $Y$。因此
$$
h_s=d_s-d_{s+1},\qquad s\ge1 .
\tag{7}
$$
这一步用了 $F$ 的单边支撑。第二分量可比第一分量向左多一格，所以 $d_s=0$ 对 $s>m:=n+2$ 成立。又因 $W(0)=D_0$，$h_0+2\operatorname{Re}d_1=1$。令 $\zeta=\bar z$，则
$$
\|W(k)\|^2-1
=2\operatorname{Re}\left[(\zeta-1)\sum_{s=1}^m\zeta^{s-1}d_s\right].
\tag{8}
$$

对 $1\le j\le m$，记 $V_j=\sum_{s=1}^j\zeta^{s-1}S^sW$，$B=\max_{j\le m}\|V_j\|$。再用 (7) 和 $h_0=1-2\operatorname{Re}d_1$，
$$
\begin{aligned}
\|V_j\|^2
&= jh_0+2\operatorname{Re}\sum_{s=1}^{j-1}(j-s)\zeta^s h_s\\
&= j+2\operatorname{Re}\left\langle E,
 -V_j+(\zeta-1)\sum_{i=1}^{j-1}V_i\right\rangle .
\end{aligned}
$$
故 $B^2\le m+2\epsilon(1+m|t|)B$，从而 $B\le\sqrt m+2\epsilon(1+m|t|)$。代回 (8) 给
$$
\big|\|W(k)\|^2-1\big|\le 2|t|\sqrt m\,\epsilon+4|t|\epsilon^2+4m|t|^2\epsilon^2 .
$$
令 $a=|t|(\sqrt m\,\epsilon+\epsilon^2)$，右端至多 $4a+4a^2$。若 $a\le1$，将平方差除以 $\|W(k)\|+1$，否则用平方根，均得 $|\|W(k)\|-1|\le8a$。由 $|1+\ell t|^2=1+\ell(1+\ell)u$ 及 $|t|/|1+\ell t|\le1/\ell$，(6) 即给 (2)。

## 与无限区间误差的关系

固定 $\lambda,\ell$ 时，正半线与全线的局域字分别是相应图范数的核域，故
$$
E_n\downarrow m-b-\ell+\ell(1+\ell)a .
\tag{9}
$$
这里 $a,b,m$ 如 [半线稿式 (3)](half-line.md#定义)。全线的 $b_\infty(J-\ell\delta q)$ 由 $J-\ell\delta q=(1+\ell(1-S^{-1}))J$ 算出，等于 $b+\ell(1+\ell)(1-a)$。特别地 (3) 只需 (9) 右端为 $o(\ell)$，另需控制区间逼近代价。它不要求该右端趋于零。相反，[半线稿式 (20)](half-line.md#另一组标量条件) 的充分条件要求更强的绝对误差。[后续核查](layer.md#绝对误差发散) 证明，在上述扩散长度上该绝对误差必发散。这不排除本篇的 (3)。

(2) 给一个从有限区间到逐点 Fourier 结果的上界。尚未证明给定链能取得 (3)，或原题成立就必须满足该有限区间假设。
