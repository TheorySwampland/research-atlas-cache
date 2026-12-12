# 全线预解向量的形状与支撑

2026-12-12 UTC，atlas-64。纸面推导。沿用 [正交层](layer.md) 记号。以下分析三条半线首阶渐近所强制的**全部 Pauli 系数**，不限于能量配对。没有证明这些渐近，不将这里的结果当作扩散本身的必要条件。

## 陈述

取平移 $S$ 作用为 $z=e^{ik}$，绝对位置上的字按最左占据点 $n$ 分解，形状空间记为 $\mathcal K$。两份无迹空间仍用同一锚点。令
$$
\begin{aligned}
p&=\mathcal P D_0=(p^0,p^1),\qquad D_0=(q,0),\\
p^0&=\lambda^2(\lambda^2+L^2)^{-1}q,\qquad
p^1=\delta p^0/\lambda,\qquad L=-i\delta,\\
u&=U_*=(u^0,u^1),\qquad Y_\lambda=D_0+2u_0.
\end{aligned}
$$
$u_0$ 指锚点零的系数向量，$Y_\lambda$ 和 $D_0$ 视为 $\mathcal K\oplus\mathcal K$ 中的向量。记 $p(k)$ 为 $p$ 的 Fourier 变换，$p_n$ 为第 $n$ 个锚点的系数。$Y_\lambda$ 不是单站点 Pauli 字。由谱定理 $\|p(k)\|^2=P_\lambda(k)$。

**条件定理。** 设 $\ell=\ell_\lambda\to\infty$，且
$$
a\sim1/(2\ell),\quad b\sim\ell/2,\quad m\sim\ell .
\tag{1}
$$
这三式等价于 [正交层式 (9)](layer.md#首阶等价和逐点判据) 的单个误差条件。则有
$$
\boxed{\displaystyle
\int_\mathbb R
\left\|\mathbf1_{\{|x|\le\pi\ell\}}\,p(x/\ell)
-\frac{D_0+i xY_\lambda}{1+x^2}\right\|^2\frac{dx}{2\pi}\ \longrightarrow\ 0 .}
\tag{2}
$$
并有 $\|Y_\lambda\|\to1$，$\langle D_0,Y_\lambda\rangle=a$。若 $P_{>R}$ 是跨度大于 $R$ 的投影，$\epsilon>0$ 固定，则
$$
\|P_{>\epsilon\ell}Y_\lambda\|=o(1),\qquad
\|P_{>\epsilon\ell}p\|^2=o(a),\qquad
\|P_{>\epsilon\ell}u\|^2=o(b).
\tag{3}
$$
这里跨度为最右与最左非空站点之差加一。式 (3) 不限制整个向量的锚点分布宽度，该宽度仍为 $\ell$ 量级。

若另有 $\ell\sqrt\lambda\to\sqrt D\in(0,\infty)$，则 $Y_\lambda$ 的两个分量满足，对所有固定 $\rho>0$、
$j=0,1$，
$$
\boxed{\displaystyle
\langle Y_\lambda^j,Y_{\rho\lambda}^j\rangle\to\frac{\sqrt\rho}{1+\rho}.}
\tag{4}
$$
故两个分量各分得一半平方范数。即使 (1) 成立，方向向量也不会有强极限。第一分量的字有偶数个 $Y$，第二分量有奇数个 $Y$。

## 右左变分与一阶递推

下记
$$
E=m-b-\ell+\ell(1+\ell)a,\qquad H=m/2+1/(4\chi)-b,\qquad B=1+E+H .
$$
两个差都非负，且 (1) 给 $B=o(\ell)$。取 $U_+=U$，$U_-=-\mathcal R U_+-(Z_0 Z_1/\sqrt\chi,0)$，$\mathcal R$ 是交换 $0,1$ 的反射。由 [半线稿式 (8) 的证明](half-line.md#有限频率的双侧估计)，
$$
\|U_++U_--2u\|^2=4H .
$$
注意 $U_+$ 的两个分量均支撑在 $[0,\infty)$ 内的字上，$U_-$ 均支撑在 $(-\infty,1]$ 内的字上。$U_-$ 的锚点至多为零，因为跨键项总占据 $0$，纯左半链只有非正站点。又 $U_+$ 在锚点零的范数至多一，由 [半线稿在式 (12) 后的锚点界](half-line.md#空间平移的正交性) 即得。

由 [正交层式 (3)](layer.md#正交分解)，有
$$
d^+=U_+-u-\ell p,\quad d^-=U_--u+\ell p,\qquad
\|d^+\|^2=E,\quad \|d^-\|^2\le 8H+2E .
\tag{5}
$$
这里使用 $\mathcal P U_+=U_+-u$。还有精确关系
$$
p=D_0+(1-S^{-1})u,\qquad
p_n=\mathbf1_{\{n=0\}}D_0+u_n-u_{n+1}.
\tag{6}
$$
因为等式右侧是图向量，且 $u\perp\mathcal G$，所以它等于图投影。

置 $r=\ell/(1+\ell)$，$s=1-1/\ell$，只考虑 $\ell\ge2$。按 $n$ 的符号，(5)–(6) 化为
$$
u_n=r u_{n+1}-(1-r)d_n^+\quad(n<0),\qquad
u_{n+1}=s u_n-(1-s)d_n^-\quad(n\ge1).
\tag{7}
$$
因此
$$
\sum_{j\ge0}\|u_{-j}-r^j u_0\|^2+
\sum_{j\ge0}\|u_{1+j}-s^j u_1\|^2\le C B .
\tag{8}
$$
两边各自是绝对和为一的几何核卷积。结合 $\|u\|^2=b$ 得 $\|u_0\|+\|u_1\|=O(1)$。锚点零处 (5) 给 $\|p_0\|\le C\sqrt B/\ell$，于是按 (6) 可以把 (8) 中的 $u_1$ 换成 $D_0+u_0$，保持右边 $C B$ 的形式。此时比较平方和与 $b\sim\ell/2$ 得
$$
\|u_0\|^2+\|D_0+u_0\|^2\to1,\qquad \|D_0+2u_0\|^2\to1.
$$
[半线稿式 (9)](half-line.md#有限频率的双侧估计) 的零锚点配对给 $\langle D_0,u_0\rangle=-(1-a)/2$。于是两个端值的平方范数分别趋于 $1/2$，$\langle D_0,Y_\lambda\rangle=a$。

在 $n<0$ 用 $p_n=-(u_n+d_n^+)/\ell$，在 $n\ge1$ 用 $p_n=(u_n+d_n^-)/\ell$，由 (8) 得
$$
\sum_n\|p_n-\widetilde p_n\|^2\le C B/\ell^2,\qquad
\widetilde p_n=\begin{cases}
-\ell^{-1}r^{-n}u_0 & n<0,\\
0& n=0,\\
\ell^{-1}s^{n-1}(D_0+u_0)& n\ge1 .
\end{cases}
\tag{9}
$$
在 $k=x/\ell$ 下对 $\widetilde p_n$ 求 Fourier 和，两个标量系数分别趋于 $-1/(1+i x)$ 和 $1/(1-i x)$，在主区间上一致受 $C/(1+|x|)$ 控制。两端向量有界，故所得近似在重标 $L^2$ 中成立。再用 (9)、Parseval 和 $B=o(\ell)$，即得 (2)。

## 支撑跨度

写 $P_d$ 为跨度恰好 $d$ 的投影。对 $j\ge1$，锚点 $-j$ 且 $d\ge j+3$ 的字一定同时伸至零点左边与站点一右边，$U_+,U_-$ 在那里均为零。因此
$$
\sum_{j\ge1}\sum_{d\ge j+3}\|P_d u_{-j}\|^2\le H .
$$
代入 (8)，并只取 $1\le j\le\lfloor\ell\rfloor$，该范围内 $r^{2j}$ 一致离零。于是
$$
\boxed{\displaystyle
\sum_{d\ge1}\min(d,\ell)\|P_d Y_\lambda\|^2\le C B .}
\tag{10}
$$
有界的前几层用 $\|u_0\|=O(1)$，$D_0$ 本身跨度最多二。配合 (8)、(9)，这证明 (3)。

另有零动量下的定量残差。令 $\delta_0$ 表示零动量纤维生成元，对 $Y_\lambda$ 两分量分别作用。则
$$
\|\delta_0 Y_\lambda\|\le C(\lambda+\sqrt B/\ell),\qquad
\langle J,Y_\lambda^1\rangle=-2\lambda b .
\tag{11}
$$
确实，$u\perp\mathcal G$ 且其定义给 $\delta u^1=\lambda u^0$，$\delta u^0=J+\lambda u^1$。写 $\delta_k=\delta_0+(\bar z-1)A+(z-1)C_1$，其中 $A,C_1$ 是 [半线式 (1)](half-line.md#定义) 的有界块乘 $i$，$Aq=J$。在锚点零有
$$
(\delta u)_0=\delta_0 u_0 + A(D_0-p_0)+C_1 p_{-1}.
$$
根据 (5) 和 (7)，$\|p_{-1}\|=O(\sqrt B/\ell)$。又 $\delta_0 q=0$，所以 (11) 的第一项成立。第二项由 $u^1=-\lambda(\lambda^2+L^2)^{-1}J$ 与 $J$ 仅有零锚点得到。以上对定义域向量适用，因为分离锚点只出现有界对易子。

## 不同频率的配对

假设 $\ell\sqrt\lambda\to\sqrt D$。固定 $\rho>0$、$\rho\ne1$，两个结果在相同 $k$ 比较。对 $j=0,1$ 在动量纤维上用谱定理得
$$
\begin{aligned}
\langle p_\lambda^0(k),p_{\rho\lambda}^0(k)\rangle
&=\frac{\rho^2 P_\lambda(k)-P_{\rho\lambda}(k)}{\rho^2-1},\\
\langle p_\lambda^1(k),p_{\rho\lambda}^1(k)\rangle
&=\frac{\rho(P_{\rho\lambda}(k)-P_\lambda(k))}{\rho^2-1}.
\end{aligned}
\tag{12}
$$
取 $k=x/\ell_\lambda$，$\ell_{\rho\lambda}/\ell_\lambda\to1/\sqrt\rho$。由 (2)，两个频率的 $p$ 在每个固定区间都可作向量 $L^2$ 替换，配对在 $L^1$ 替换。相应的 $P$ 可换为 $(1+x^2)^{-1}$ 和 $(1+x^2/\rho)^{-1}$。左边第一行与 $D_0$ 的交叉项趋零，因为 $\langle D_0,Y_\lambda\rangle=a\to0$。把 (12) 乘 $(1+x^2)(1+x^2/\rho)$，两行分别在左边出现
$$
1+\frac{x^2}{\sqrt\rho}\langle Y_\lambda^0,Y_{\rho\lambda}^0\rangle,\qquad
\frac{x^2}{\sqrt\rho}\langle Y_\lambda^1,Y_{\rho\lambda}^1\rangle.
$$
右边则趋于 $1+x^2/(1+\rho)$ 和 $x^2/(1+\rho)$。在 $1\le x\le2$ 积分即得 (4)。$\rho=1$ 的情形用 Cauchy–Schwarz 对两个分量之和，或直接由
$$
\|Y_\lambda-Y_{\rho\lambda}\|^2\to2-4\sqrt\rho/(1+\rho)
$$
在已证明的 $\rho\ne1$ 上令 $\rho\to1$，结合范数一致有界即可。

## 缺口

这里的 $Y_\lambda$ 只由全线局域流的预解式在一个锚点上的分量确定。半线约束如果只付出 (1) 所允许的代价，则整个全线预解向量在空间和内部跨度上都必须满足上述结构。当前没有对指定链证明 (1)。即使有 (2)，它的误差仍是 $L^2$ 型，不能直接在给定的 $x$ 上取值。
