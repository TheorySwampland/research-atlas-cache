# 半线变分与空间预测误差

2026-12-12 UTC，atlas-64。纸面推导。下述半线变分只用指定无限链及其开半链，没有向原动力学加噪声。主要无条件结果是 [Euler 极限](#半线代价的-euler-极限) 与 [半线恒等式](#空间平移的正交性)。最后给出无需逐个动量检验的 [充分条件](#几何剖面的误差)，所需的小频率估计仍待证。

## 定义

取单位范数的非对称密度和边界流

$$
q_n=\frac{Z_nZ_{n+1}+gX_n+hZ_n}{\sqrt\chi},\qquad
J=-\frac{2g}{\sqrt\chi}Z_0Y_1,\qquad
\delta q_0=(S^{-1}-1)J .
$$

这里 $S$ 为向右平移，$L=[H,\cdot]$，$\delta=iL$。本篇未标动量的范数是绝对位置上的无迹算子迹 Hilbert 范数，内积对第二项线性。以每个 Pauli 字的最左非单位点为锚点，写成 $\ell^2(\mathbb Z;\mathcal K)$，$\mathcal K$ 为锚点零的字空间。记 $q=q_0$，有时也把 $q$ 看成 $\mathcal K$ 中的向量。令 $z=e^{ik}$，$u=|1-z|^2$，Fourier 变换取 $\sum_n z^n x_n$，本文 $\int_k$ 记 $[-\pi,\pi]$ 上的 $dk/(2\pi)$。沿用 [谱归约](source.md) 的锚定公式

$$
L_k=L_0+(\bar z-1)B+(z-1)B^*,\qquad
L_k q=(\bar z-1)j,\qquad j=Bq=-iJ .
\tag{1}
$$

$L_0$ 表示零动量生成元。$B$ 是左端延伸，$BXv=2iZYv$，$BYv=-2iZXv$，$BZv=0$，有 $\|B\|=2$ 及 $B^2=0$。于是定义域是共同的，$L_k-L_s$ 的范数至多 $4|k-s|$。这些公式在有限字上直接成立，局域字为生成元核域，平移 Fourier 变换后闭包由零动量直和加有界扰动给出。以下可在完整定义域取变分。

令 $\lambda>0$，记

$$
A=\lambda^2+L^2,\quad A_k=\lambda^2+L_k^2,\quad
P_\lambda(k)=\lambda^2\langle q,A_k^{-1}q\rangle .
$$

这也是非对称密度归一化相关的 $\lambda e^{-\lambda t}dt$ 平均。实矩阵共轭与迹使相关实且时间偶，故 $P_\lambda$ 空间偶。由非对称与题定密度在小动量纤维相差 $O(|k|)$ 以及谱测度的对称性，[原题](../../problem.md) 等价于存在同一 $D\in(0,\infty)$ 使

$$
P_\lambda(\sqrt\lambda\,x)\longrightarrow (1+D x^2)^{-1}\quad (x\in\mathbb R).
\tag{2}
$$

确实，取 $\lambda=k^2s$，$x=\pm 1/\sqrt{s}$ 即得对每个 $s>0$ 的时间 Laplace 变换。反向用 [出处所列旧谱证明](source.md) 的对称谱紧性和唯一性，恢复所有缩放时间。

定义三个标量

$$
\begin{aligned}
a&=\lambda^2\langle q,A^{-1}q\rangle=\int_k P_\lambda(k),\\
b&=\langle j,A^{-1}j\rangle=\int_k\frac{1-P_\lambda(k)}{u},\\
\lambda^2 m=d(\lambda)&=\min_{F\ \text{锚点}\ \ge1}\bigl(\lambda^2\|F\|^2+\|L F-j\|^2\bigr).
\end{aligned}
\tag{3}
$$

第二式由 (1) 和 $L_k A_k^{-1}L_k=I-\lambda^2 A_k^{-1}$ 得到。取极小元时总要求 $F\in\operatorname{Dom}L$。正锚点约束是闭子空间，$\lambda>0$ 给出完备图范数，故有唯一极小元，以下仍记为 $F$。它是自伴的，因为等价代价 $\lambda^2\|F\|^2+\|\delta F-J\|^2$ 在取伴随后不变。全线无约束极小元为 $F_*=A^{-1}Lj$，最小代价为 $\lambda^2 b$。

若 $H_R$ 表示从站点 $1$ 开始的开半链相互作用，$\delta_R=i[H_R,\cdot]$，则 (3) 的受限代价也可写成

$$
\lambda^2\|F\|^2+\|\delta_R F\|^2+
\big\|[Z_1,F-H_R/\sqrt\chi]\big\|^2 .
\tag{4}
$$

因为 $\delta F-J=\delta_R F+i Z_0[Z_1,F-H_R/\sqrt\chi]$ 的两项在站点 $0$ 正交。这里 $H_R$ 只在局域对易或逐字配对中出现。

## 半线代价的 Euler 极限

**无条件定理。** 设 $\Pi$ 是 $\ker L_0$ 的正交投影，$V=\Pi L'_0\Pi$ 作用在该核上。设 $\mu$ 为 $V$ 在 $q$ 的概率谱测度。则

$$
\lim_{\lambda\downarrow0}\frac{d(\lambda)}{\lambda}
=\lim_{\lambda\downarrow0}2\lambda b
=\langle q,|V|q\rangle
=\int |v|\,\mu(dv).
\tag{5}
$$

因此 $d=o(\lambda)$ 当且仅当零动量不变流投影为零，这个零投影尚未证明。若把半线试探限为权重至多 $N\ge2$，保留向 $N+1$ 层的输出，记代价 $d_N$，则

$$
\lim_{\lambda\downarrow0}d_N(\lambda)/\lambda
=\frac{r_N(0)}{\sqrt\chi}>0,\qquad
\lim_{N\to\infty}\lim_{\lambda\downarrow0}d_N(\lambda)/\lambda
=\left(\int v^2\,\mu(dv)\right)^{1/2}.
\tag{6}
$$

式 (6) 用到 [局域对偶](duality.md) 的 $r_N$。先固定 $\lambda$ 再放开权重，所得极限是 (5) 的绝对值均值，两种次序不预设相等。

### 变分下界

给出全空间与固定权重版本的共同证明。设 $\mathcal X$ 为整个 $\mathcal K$ 或权重 $\le N$ 的子空间，$L_k$ 从 $\mathcal X$ 输出到完整 $\mathcal K$。记 $K=\ker(L_0|_{\mathcal X})$，$\mathsf P$ 投到 $\overline{L_0(\mathcal X\cap\operatorname{Dom}L_0)}^\perp$，定义

$$
C=\mathsf P L'_0|_K,\qquad M=(C^* C)^{1/2}\ \text{作用于 } K.
$$

按 (1)，$\mathsf P j=iCq$。将证代价除以 $\lambda$ 的极限为 $\langle q,Mq\rangle$。

取代价 $O(\lambda)$ 的正锚点试探 $F$，这样的试探可由 $\sum_{n\ge1}e^{-\lambda n}q_n$ 得到。在 $|x|\le\pi/\lambda$ 上记

$$
f_\lambda(x)=\lambda F(\lambda x),\qquad
y_\lambda(x)= L_{\lambda x}F(\lambda x)-j ,
$$

其中 $F(k)$ 是锚点系数的 Fourier 变换。区间外延零。两者在 $L^2(dx/(2\pi))$ 的平方范数和恰是代价除以 $\lambda$。取弱极限 $f,y$。在任意紧 $x$ 区间，

$$
L_0 f_\lambda=\lambda(y_\lambda+j)-(L_{\lambda x}-L_0)f_\lambda\to0
$$

强成立。图空间弱闭给出 $f(x)\in K$。再投到 $\mathsf P$，以 $L_{\lambda x}-L_0=\lambda xL'_0+O(\lambda^2x^2)$ 得

$$
\mathsf P y=x C f-i Cq=-i C(q+i x f).
$$

正半线条件在极限中保留。把锚点系数 $F_n$ 放到 $[\lambda n,\lambda(n+1))$ 上作为阶梯函数 $U_\lambda$，负半线为零。其 $L^2(ds)$ 范数等于 $\|f_\lambda\|$，在主区间上的 Fourier 变换是 $f_\lambda(x)(e^{i\lambda x}-1)/(i\lambda x)$，乘子在紧集上一致趋于一。故 $f=\widehat U$，$U$ 为 $U_\lambda$ 的弱极限，支撑在非负半线。

弱下半连续性给下界

$$
\int_{\mathbb R}\Big(\|f(x)\|^2+\|M(q+i x f(x))\|^2\Big)\,\frac{dx}{2\pi}
\ \ge\ \langle q,Mq\rangle .
\tag{7}
$$

为证最后一步，$M(q+i x f)$ 的逆变换是 $Mq\,\delta_0-\partial_s(MU)$。其平方可积，故 $MU$ 在正半线上属于 $H^1$，零点右迹为 $Mq$。投到 $M\ge\epsilon>0$ 的谱区后，$U$ 也属于 $H^1$，右迹为相应的 $q$。在此谱区用

$$
\int_0^\infty(\|U\|^2+\|M U'\|^2)\,ds
=\int_0^\infty\|U+M U'\|^2\,ds+\langle q,Mq\rangle .
$$

放开谱截断得 (7)，核上的最优函数为零。等号对应的唯一极限为 $U(s)=e^{-s/M}q$，在 $M=0$ 处约定为零，$s>0$。

### 变分上界

把 $M$ 的有界谱分成有限个区间，$q_i$ 为 $q$ 在各区间的投影。各取正数 $v_i$，令

$$
r_i=e^{-\lambda/v_i},\qquad p_i(z)=\frac{1-r_i}{1-r_i z},\qquad
D_i(k)=Bq_i-z B^*q_i.
$$

有 $L_k q_i=(\bar z-1)D_i(k)$，$D_i(0)=iL'_0q_i$，且 $\sum_i D_i(k)=j$。取 $a_i\in\mathcal X\cap\operatorname{Dom}L_0$ 使 $D_i(0)-L_0a_i$ 任意逼近 $i Cq_i$，这是 $\mathsf P$ 的定义。试探取

$$
F(k)=\sum_i\left(\frac{r_i z}{1-r_i z}q_i+z p_i(z)a_i\right),\qquad
L_k F(k)-j=\sum_i p_i(z)\bigl(z L_k a_i-D_i(k)\bigr).
$$

所有锚点严格为正。每个固定分割和校正下，$\lambda\|F\|^2\to\sum_i v_i\|q_i\|^2/2$。而 $\int_k |p_i|^2/\lambda\to 1/(2v_i)$，相应测度在零点集中，括号可换成零点值，误差在重标 $L^2$ 中趋零。让校正误差再趋零，利用 $Cq_i$ 两两正交，得到上极限至多

$$
\frac12\sum_i \bigl(v_i\|q_i\|^2+\|M q_i\|^2/v_i\bigr).
$$

在包含谱的 $[0,1+\|M\|]$ 上分割，把 $v_i$ 取区间右端。分割宽度趋零时，被积函数 $(v_i+s^2/v_i)/2$ 与 $s$ 在该区间之差至多区间宽度。由此完成上界。对极小元，上下界相等，弱极限的平方范数和达到下界，故 $U_\lambda\to U$ 在 $L^2$ 中强成立。

### 识别速度

全空间时 $\mathsf P=\Pi$，$M=|V|$，且 $Vq=-i\Pi j$。绝对速度均值为零等价于不变流为零。固定权重时由 [守恒分类](weight.md)，$K$ 只有 $q$ 一维，$\|M q\|$ 是 $j$ 离 $L_0(\mathcal X)$ 的距离。$i j$ 与旧稿对称电流除以 $\sqrt\chi$ 只相差零动量下一个在位场的 $\delta$ 像，去掉原像中的能量分量不改此距离。于是 [对偶式 (6)](duality.md#零动量不变流) 给出 (6)。对每个固定 $\lambda$，正锚点局域字是受限图核域，因为截取正锚点的正交投影与 $L$ 的对易子有界，且该投影保持有限字。这说明 $d_N\downarrow d$。

还需识别 $b$。在 $k=\lambda x$ 下，$(1-i L_k/\lambda)^{-1}$ 强趋于 $(1-i x V)^{-1}\Pi$。零阶预解式按谱定理强趋于 $\Pi$，再用预解恒等式，将有界扰动 $x L'_0+O(\lambda x^2)$ 传入。具体地，对给定右端 $v$ 和零阶预解式 $R_\lambda^0$，极限解 $w=(1-i xV)^{-1}\Pi v$ 满足 $w=\Pi(v+i x L'_0 w)$。以 $R_\lambda^0(v+i x L'_0 w)$ 作试探，残差强趋零且完整预解式范数不超过一。取实部得 $P_\lambda(\lambda x)\to\int(1+x^2v^2)^{-1}\mu(dv)$。式 (3) 中 $1-P_\lambda(k)\le\min(1,u\|j\|^2/\lambda^2)$，换元后由 $C\min(1,x^{-2})$ 支配，故 $\lambda b\to\frac12\int |v|\,\mu(dv)$。

### 局域流与开半链的零频谱

令 $L_R=[H_R,\cdot]$，$D_1=[Z_1,\cdot]$，$K_R=L_R^2+D_1^2$，在开半链的迹 Hilbert 空间上取 $h_1=4g X_1/\sqrt\chi$。直接对 (4) 配方有

$$
F=(K_R+\lambda^2)^{-1}h_1,\qquad
d(\lambda)=4g^2/\chi-\langle h_1,(K_R+\lambda^2)^{-1}h_1\rangle .
$$

设 $\mu_1$ 为 $h_1$ 对 $K_R$ 的谱测度，$\mu_j$ 为全线局域 $j$ 对 $L$ 的谱测度，均不另行归一。因 $d\to0$，$\int t^{-1}\mu_1(dt)=4g^2/\chi$。定义 $\rho_R(dt)=t^{-1}\mu_1(dt)$、$\rho_J$ 为 $\mu_j$ 经 $\omega\mapsto\omega^2$ 的像，则

$$
m=\int\frac{\rho_R(dt)}{t+\lambda^2},\qquad
b=\int\frac{\rho_J(dt)}{t+\lambda^2}.
$$

式 (5) 给出实际频率窗的无条件极限

$$
\lim_{s\downarrow0}\frac{\rho_R([0,s^2])}{s}
=\frac2\pi\langle q,|V|q\rangle,\qquad
\lim_{s\downarrow0}\frac{\mu_j([-s,s])}{s}
=\frac1\pi\langle q,|V|q\rangle .
$$

为说明常数，若正测度 $\rho$ 满足 $s\int(t+s^2)^{-1}\rho(dt)\to c$，把 $\rho/s$ 经 $t\mapsto t/s^2=y$ 推前，再乘 $(1+y)^{-1}$，得 $[0,\infty]$ 上有界质量的测度。对任意 $a_0>0$，其对 $(1+y)/(a_0^2+y)$ 的积分趋于 $c/a_0$。这些连续函数的线性包稠密，因为经 $y\mapsto v=(1+y)^{-1}$ 后，函数变为 $(1+(a_0^2-1)v)^{-1}$，在 $a_0^2=1$ 处取各阶差商可一致逼近全部单项式。极限测度故唯一，直接积分可见是 $c\,dy/(\pi\sqrt y(1+y))$。在 $[0,1]$ 去掉权重即得所需极限。这里没有假定微观谱存在连续密度，且 $\mu_j$ 定义在绝对位置空间。题定对称流 $j_0^{\rm sym}/\sqrt\chi$ 与 $i j$ 只差一次平移及局域 $\delta$ 像。在 $[-s,s]$ 频窗中后者的范数为 $O(s)$，主项的范数为 $O(\sqrt s)$，故对称流以同一归一化也有相同的谱窗斜率。

## 有限频率的双侧估计

下式均为无条件结论。

$$
m\ge b+\frac{(1-a)^2}{4a},\qquad
m\ge 2b-\frac1{2\chi},\qquad
\frac1a\le1+\frac1\chi+2m .
\tag{8}
$$

第一式由 (3) 的全线极小元给出。写 $\|G\|_A^2=\lambda^2\|G\|^2+\|LG\|^2$，有 $\|F-F_*\|_A^2=\lambda^2(m-b)$。用 (1) 得 $\langle q,F_*(k)\rangle=(1-P_\lambda(k))/(\bar z-1)$，积分为 $-(1-a)/2$。$F$ 的零锚点为零。因此任意实数 $\ell$ 满足

$$
\lambda^{-2}\|F-F_*-\ell\lambda^2 A^{-1}q\|_A^2=m-b-\ell+\ell(1+\ell)a .
\tag{9}
$$

取 $\ell=(1-a)/(2a)$。

第二式用键反射 $\mathcal R$ 交换站点 $0$ 与 $1$。置 $E=Z_0 Z_1/\sqrt\chi$，$F_-=-\mathcal R F-E$。由 $\delta E=2g(Y_0Z_1+Z_0Y_1)/\sqrt\chi$，得 $\delta F_- -J=-\mathcal R(\delta F-J)$。$F$ 与 $F_-$ 正交，两个流残差也正交。确实，(4) 中的跨界项只在站点 $0$ 有 $Z$，在站点 $1$ 必为 $X,Y$，故与反射跨界项正交。纯右、纯左项及异侧交叉项同样正交。取 $(F+F_-)/2$ 作全线试探得

$$
m/2+1/(4\chi)-b
=\lambda^{-2}\|(F+F_-)/2-F_*\|_A^2.
$$

第三式用站点零反射 $\mathcal R_0$。取

$$
\psi=\frac{gX_0+hZ_0+Z_{-1}Z_0+Z_0Z_1}{\sqrt\chi}
+F+\mathcal R_0F .
$$

有 $\langle q,\psi\rangle=1$。中心三站点部分的 $\delta$ 像为 $-J-\mathcal R_0 J$，两侧残差正交，故 $\|\psi\|_A^2=\lambda^2(1+1/\chi+2m)$。应用 Cauchy–Schwarz 即得。

### 静态延拓下界

对本题 $g\ne0$，有仅依赖耦合的 $c,C>0$，充分小 $\lambda$ 下

$$
c\lambda^2\frac{\log(1/\lambda)}{\log\log(1/\lambda)}
\le d(\lambda)\le C\lambda .
\tag{10}
$$

上界在 (5) 的证明中已有。下界还排除了任何平方可和、恰好修复右半链边界流的 $F$。

令 $\eta$ 为 (4) 的平方根，$G=F-H_R/\sqrt\chi$ 为局域测试上的泛函。逐字意义下 $\|\delta_R G\|\le\eta$，$\|[Z_1,G]\|\le\eta$。以 $b_p(A)$ 表示 $[A,G]$ 在 $[1,p]$ 内的 Pauli 系数的 $\ell^2$ 范数，也即用支撑在该区间、归一化 Hilbert–Schmidt 范数为一的测试量对它配对所得绝对值的上确界。Leibniz 与 Jacobi 恒等式给出

$$
\begin{aligned}
b_p(AB)&\le \|A\|_{\rm op} b_p(B)+\|B\|_{\rm op} b_p(A),\\
b_p([H_R,A])&\le C(p+1)b_{p+1}(A)+2\|A\|_{\rm op}\eta .
\end{aligned}
$$

第一式要求 $A,B$ 都在该区间内。第二式把 $[H_R,\cdot]$ 移到测试量上，至多扩一格且作用范数为 $O(p+1)$，允许被测对易子本身伸出区间。

从 $[H_R,Z_j]=-2igY_j$ 得 $Y_j$，乘 $Z_j$ 得 $X_j$。再由

$$
[H_R,Y_j]=2ig Z_j-2i(h+Z_{j-1}+Z_{j+1})X_j
$$

取出 $Z_{j+1}$，$j=1$ 时略去 $Z_0$。由 $b_p(Z_1)\le\eta$ 逐步代入，得对所有 $j\le n$ 及 $A=X_j,Y_j,Z_j$ 有 $b_n(A)\le (C n)^{C n}\eta$。具体地，每推进一站只用两次第二式及有界数目的第一式，允许的测试区间从 $[1,3n+2]$ 逐步缩至 $[1,n]$，每步的乘数至多 $C(n+1)^2$。由 $[Y_j,Z_j]$ 的配对得到

$$
|\langle X_j,F\rangle-g/\sqrt\chi|\le(C n)^{C n}\eta,\qquad j\le n.
$$

若 $\eta\ge\sqrt\lambda$ 已足够。否则取 $n=\lfloor c_0\log(1/\lambda)/\log\log(1/\lambda)\rfloor$，$c_0$ 足够小，右边趋零。$X_j$ 正交，故 $\eta^2\ge\lambda^2\|F\|^2\ge c n\lambda^2$。

因此即便 (5) 的主项为零，开半链也有

$$
\limsup_{t\downarrow0}\frac{\log\log(1/t)}{t}\rho_R((0,t])>0 .
$$

若此上极限为零，利用 $\rho_R(\{0\})=0$，把 $m$ 写成 $\int_0^\infty \rho_R([0,t])(t+\lambda^2)^{-2}\,dt$。在 $0<t<\lambda^2$ 用端点质量，在 $\lambda^2<t<t_0$ 用假设和 $\int_{\lambda^2}^{t_0}dt/(t\log\log(1/t))=O(\log(1/\lambda)/\log\log(1/\lambda))$，其余为 $O_{t_0}(1)$。先令 $\lambda$ 趋零再缩小 $t_0$，就与 (10) 矛盾。此处是半链 $K_R$ 的谱结论，不能代替全线 $L$ 的结论。

## 空间平移的正交性

这里 $F$ 始终是 (3) 的半线极小元。把极小延拓向右平移一格，补上新站点 $q_1$，再和原极小元作差。将此差向左移回，定义

$$
W=q+F-S^{-1}F,\qquad
W(k)=q+(1-\bar z)F(k).
\tag{11}
$$

**无条件恒等式。** 该向量的所有空间平移在图内积中正交，每个平方范数为 $\lambda^2$。事实上，把 $F$ 换为 $\sum_{n=1}^p q_n+S^p F$ 时，流残差变为 $S^p(LF-j)$，普通范数平方增加 $p$。由极小元与一切正锚点变分的正交性，得

$$
\left\|\sum_{n=1}^p S^n W\right\|_A^2=p\lambda^2.
$$

对 $p$ 作二阶差分即得各不同平移的图内积实部为零。所有向量自伴，图内积用 $\delta$ 计算时为实。故 Fourier 变换后

$$
\lambda^2\|W(k)\|^2+\|L_k W(k)\|^2=\lambda^2\qquad\text{几乎处处}.
\tag{12}
$$

有一个只用锚点的定量推论。写 $R=\delta F-J$，其锚点非负。由 $\delta(SW)=S R-R$，移位求和再截取锚点 $\le n$，得到

$$
\|\mathbf 1_{\mathrm{anchor}\le n}R\|
\le\left\|\delta\sum_{j'=1}^{n+1}S^{j'} W\right\|
\le\lambda\sqrt{n+1}.
$$

特别地 $\|[Z_1,F-H_R/\sqrt\chi]\|\le\lambda$。在 (10) 证明的有限区间递推中，只用到 $\delta_R G$ 在 $[1,3n+3]$ 内的配对，所以可用 $\lambda\sqrt{3n+4}$ 代替 $\eta$。由此对极小元有

$$
\big\|\mathbb E_{[1,n]}F-H_{[1,n]}/\sqrt\chi\big\|
\le \lambda(Cn)^{Cn}.
$$

此处 $\mathbb E$ 是归一偏迹，$H_{[1,n]}$ 取开边界。确实，递推已控制每个 $[A_j,\mathbb E_{[1,n]}G]$ 的平方范数，$A_j=X_j,Y_j,Z_j$。每个非单位 Pauli 字至少与其中两项反对易，逐项平方求和即可。若另外有 $d\sim c\lambda^{3/2}$ 且 $c>0$，则 $\|R\|^2\sim d/4$，锚点 $\le o(\lambda^{-1/2})$ 部分只占消失的比例。因为 $d$ 视为 $\lambda^2$ 的函数凹，导数为 $\|F\|^2$，以 $(1\pm\epsilon)\lambda^2$ 的割线夹住导数再令 $\epsilon\downarrow0$ 可得 $\lambda^2\|F\|^2/d\to3/4$。此比例结论是有条件的。

设 $c_n=\langle q_n,F\rangle$，$w(z)=\langle q,W(k)\rangle$。$W$ 的锚点非负，故 $w$ 是圆盘内解析函数的边界值，且

$$
\begin{aligned}
w(z)&=1+(1-\bar z)\sum_{n\ge1} c_n z^n,\\
|w(z)|^2&\le P_\lambda(k)\le1,\\
m&=\int_k\frac{2(1-\operatorname{Re} w(z))}{u}.
\end{aligned}
\tag{13}
$$

第二行用 (12) 和 $A_k$ 下的 Cauchy–Schwarz。第三行来自 $L_k W(k)=(1-\bar z)(L_kF(k)-j)$ 及 (12)，先在 $\lambda^2\|W-q\|^2+\|L_kW\|^2$ 中展开再积分。

### 对数下界

$w$ 的模在单位圆盘内不超过一。由 (13) 和 Poisson 公式，$r\uparrow1$ 时

$$
\frac{1-\operatorname{Re} w(r)}{1-r}
=\int_k \frac{(1+r)(1-\operatorname{Re} w(z))}{(1-r)^2+ru}\to m .
$$

在 $r\ge1/2$ 时被积函数由 (13) 的可积函数乘固定常数控制。于是 $\limsup_{r\uparrow1}(-\log|w(r)|)/(1-r)\le m$。将 $\log |w|$ 的次调和不等式与 $|w|^2\le P_\lambda$ 合并，再用 Fatou 得

$$
m\ge\int_k\frac{-\log P_\lambda(k)}{u}.
\tag{14}
$$

如果 (2) 成立，换元 $k=\sqrt\lambda\,x$ 并用 Fatou 得

$$
\liminf_{\lambda\downarrow0}\frac{d(\lambda)}{\lambda^{3/2}}
\ge \int_{\mathbb R}\frac{\log(1+D x^2)}{x^2}\frac{dx}{2\pi}=\sqrt D .
\tag{15}
$$

最后可作一次分部积分。同样由 (3) 得 $\liminf a/\sqrt\lambda\ge1/(2\sqrt D)$，$\liminf\sqrt\lambda\,b\ge\sqrt D/2$。这些是必要条件。未假定或推出三个极限取等，因固定 $x$ 的收敛未给出所需尾部估计。

## 几何剖面的误差

**无条件分解。** 从 (13) 和 (3) 得

$$
\Delta_\lambda:=m-b-\sum_{n\ge1}|c_n|^2
=\int_k\frac{P_\lambda(k)-|w(z)|^2}{u}\ \ge0 .
\tag{16}
$$

这也把 (5) 的绝对速度分布读入误差。设 $\nu$ 为 $\mu$ 经 $v\mapsto |v|$ 的像，由 (7) 的强收敛及 $\lambda b$ 极限，

$$
\lim_{\lambda\downarrow0}\lambda\Delta_\lambda
=\frac14\iint\frac{(s-t)^2}{s+t}\,\nu(ds)\nu(dt),
\tag{17}
$$

在原点取零。事实上，$\lambda\sum |c_n|^2$ 的极限是 $\int_0^\infty|\int e^{-x/s}\nu(ds)|^2dx$，等于 $\iint st/(s+t)\,\nu(ds)\nu(dt)$。

对任意 $0<r<1$，令 $f_r(z)=(1-r)/(1-r z)$。由 (16) 和 Parseval 有

$$
\begin{aligned}
\mathcal E_\lambda(r)
&=\Delta_\lambda+\sum_{n\ge1}|c_n-r^n|^2\\
&=m-b+\frac{r^2}{1-r^2}-2\operatorname{Re}\sum_{n\ge1} c_n r^n\\
&=\int_k\frac{|w(z)-f_r(z)|^2+P_\lambda(k)-|w(z)|^2}{u}.
\end{aligned}
\tag{18}
$$

**充分条件，仍待证。** 若存在 $r=r(\lambda)\in(0,1)$ 与 $D>0$ 使

$$
\frac{1-r}{\sqrt\lambda}\to\frac1{\sqrt D},\qquad
\mathcal E_\lambda(r)\to0 ,
\tag{19}
$$

则 (2) 成立。式 (18) 第二行只需一次半线极小化、全线单一局域流的 $b$ 和一个半线指数加权配对。

证明如下。由 $|w|,|f_r|,P_\lambda\le1$，有

$$
\int_k\frac{|P_\lambda(k)-|f_r(z)|^2|^2}{u}\le 8\mathcal E_\lambda(r).
$$

$P_\lambda$ 对 $k$ 的 Lipschitz 常数至多 $4/\lambda$，因为它是 $\langle q,\lambda(\lambda-iL_k)^{-1}q\rangle$ 的实部。$|f_r|^2=(1+r u/(1-r)^2)^{-1}$ 的 Lipschitz 常数为 $O(1/\sqrt\lambda)$。若在某个 $k=\sqrt\lambda\,x$ 处两者沿子列差至少固定的 $\epsilon>0$，则在其周围长度 $c_\epsilon\lambda$ 的区间上差至少 $\epsilon/2$，且 $u\le C_{x,\epsilon}\lambda$。这与积分趋零矛盾。于是得到 (2)。

### 通量与严格误差

令 $T=AF-Lj$，$F$ 为 (3) 的最优延拓。这个向量确实在迹 Hilbert 空间内。由 $K_R$ 的公式，$F\in\operatorname{Dom}L_R^2$，而接回键 $Z_0 Z_1$ 给出的有界对易子保持开链生成元的定义域，因为它与两条断开半链的生成元的对易子仍是有界局域作用。这也可先在局域核域上检查再闭包。

最优性给出 $T$ 与所有正锚点向量正交，而 $L F-j$ 支撑于锚点 $\ge0$，其锚点零项必以 $Z$ 开头，$L$ 不能再向左延长它。故 $T$ 支撑于锚点零，且

$$
\langle q,T\rangle=d(\lambda),\qquad
\langle X_0,T\rangle=0,\qquad
A_k W(k)=\lambda^2 q+(1-\bar z)T .
$$

第一式由 $\langle q,T\rangle=-\langle j,L F-j\rangle$ 与最优性得到。第二式因为 $LX_0=2i(Z_{-1}Y_0+Y_0Z_1+hY_0)$ 与 $L F-j$ 正交。第三式用 (1) 和 (11)。

记 $\ell=r/(1-r)$，则 $\overline{f_r(z)}^{-1}=1+\ell(1-\bar z)$。所以

$$
\begin{aligned}
\mathcal E_\lambda(r)
&=\frac{(1-r)^2}{\lambda^2}
\big\|A^{-1/2}(I-r S)^{-1}(T-\ell\lambda^2 q)\big\|^2\\
&\ge \frac{\lambda^2 g^2}{\chi(\lambda^2+8+4h^2)}
\frac{r^2}{1-r^2}>0 .
\end{aligned}
$$

确实，将 $\overline{f_r}A_k W-\lambda^2 q=(1-\bar z)\overline{f_r}(T-\ell\lambda^2 q)$ 放入 $\lambda^{-2}\|A_k^{-1/2}\cdot\|^2$，左边给出 (18) 最后一行的分子。右边除以 $u$ 再积分给出等式。对每个 $k$ 以 $X_0$ 测试 $T-\ell\lambda^2q$，用 $\|A_k^{1/2} X_0\|^2=\lambda^2+8+4h^2$ 和 $\int_k|f_r|^2=(1-r)/(1+r)$ 得到下界。这排除了 (18) 中两个非负误差在任意固定正频率同时为零。按 (19) 的尺度，下界为 $O(\lambda^{3/2})$，与所需的趋零相容。

### 另一组标量条件

**后续核查。** [空间层式 (7)](layer.md#绝对误差发散) 已证明，下文把 (8) 第一式的差控制为 $o(1)$ 的前提在所述 $a$ 的渐近下不可能成立。保留下列误差不等式和首阶条件以便区分。该障碍没有排除式 (19)。

令 $\ell>0$，$P_*=(1+\ell(1+\ell)u)^{-1}$，$x_\lambda=P_\lambda/P_*$。用 $\int_k(-\log P_*)/u=\ell$ 和 (14) 得

$$
0\le\int_k \frac{x_\lambda-1-\log x_\lambda}{u}
\le m-b-\ell+\ell(1+\ell)a .
\tag{20}
$$

所用积分恒等式可对 $\ell$ 求导，右导数为 $(1+2\ell)\int_k P_*=1$，再取 $\ell=0$。若 $a\sim\sqrt\lambda/(2\sqrt D)$ 且 (8) 第一式的差为 $o(1)$，取 $\ell=(1-a)/(2a)$，以 (20) 和 (19) 的同样区间论证得到原题。在每个 $|k|\le K\sqrt\lambda$ 中，$x_\lambda$ 有一致上界，故 $x_\lambda-1-\log x_\lambda$ 控制 $|P_\lambda-P_*|^2$。

若只知道三条首阶等价

$$
a\sim\frac{\sqrt\lambda}{2\sqrt D},\qquad
b\sim\frac{\sqrt D}{2\sqrt\lambda},\qquad
m\sim\frac{\sqrt D}{\sqrt\lambda},
\tag{21}
$$

则上述差仅为 $o(\lambda^{-1/2})$，(20) 给出 $P_\lambda(\sqrt\lambda\,x)$ 对 $x$ 的局部 $L^2$ 收敛。若再有 $P_\lambda$ 的空间 Fourier 系数的负部总和趋零，则仍能推出 (2)。确实，固定 $\lambda$ 时有界扰动保证 $P_\lambda$ 光滑，实 Fourier 系数绝对可和，总和为一。把第 $n$ 个系数放到 $\sqrt\lambda\, n$ 上。由局部 $L^2$ 收敛与 $|P_\lambda|\le1$，对 Schwartz 测试的 Fourier 反演给出这些测度向密度 $e^{-|s|/\sqrt D}/(2\sqrt D)$ 的分布收敛。负部消失则正部总质量趋一，极限是概率测度，故紧且弱收敛，推出逐点 Fourier 收敛。这里没有预设空间系数的符号。

另一个可以代替负部条件的估计是 $\sum_n n^2|\gamma_n|^2=O(\lambda^{-1/2})$，其中 $\gamma_n$ 为 $P_\lambda$ 的空间 Fourier 系数。由 Parseval，重标函数 $P_\lambda(\sqrt\lambda\,x)$ 在每个固定区间上的一阶导数 $L^2$ 范数有界。这给出一致的 $1/2$ 阶 Hölder 界，使 (21) 所得局部 $L^2$ 极限提升到逐点极限。此估计也仍待证。

### 空间正性假设的边界

不能在每个 $\lambda>0$ 把 $P_\lambda$ 视为 $u$ 的正 Stieltjes 混合，甚至不能一概延拓为 $[0,\infty)$ 上的正 Laplace 混合。由 (1) 逐次展开

$$
P_\lambda=1-\frac{u\|j\|^2}{\lambda^2}
+\frac{u\|L_k j\|^2}{\lambda^4}
-\frac{u}{\lambda^4}\langle L_k^2j,A_k^{-1}L_k^2 j\rangle .
$$

$j$ 正比于 $ZY$，$L_k j$ 只含 $YY,ZZ,ZX,ZXZ$ 及移位的 $X$，所以 $\|L_k j\|$ 与 $k$ 无关。最后一项的 $C^4(k)$ 范数在 $\lambda\to\infty$ 是 $O(\lambda^{-6})$，因为 $L_k^2 j$ 是有限向量三角多项式，而 $\lambda^2 A_k^{-1}$ 是有界动量扰动下两个归一预解式的平均，$\lambda\ge1$ 时前四阶导数一致有界。由偶性换成 $u$ 在零点求导，得到

$$
P_\lambda'(0)=-\frac{\|j\|^2}{\lambda^2}+O(\lambda^{-4}),\qquad
P_\lambda''(0)=O(\lambda^{-6}).
$$

于是大 $\lambda$ 时 $P_\lambda(0)P_\lambda''(0)<(P_\lambda'(0))^2$，与正 Laplace 混合必有的对数凸性矛盾。此反例不排除低频极限中的正性，也不排除有限区间 $0\le u\le4$ 上仅有各阶导数交错符号。

### 缺口

现有 (5) 精确确定 $\lambda$ 阶项，(10) 保证半线修复的代价比 $\lambda^2$ 大一个发散因子。目前排除了依赖 (20) 右端绝对误差趋零的路线。尚无对指定链的 (19) 所需误差率或 (21) 及负部控制。即使先证明无流原子，仍需确定 $\lambda^{3/2}$ 尺度的响应，不能由 (5) 读出扩散常数。
