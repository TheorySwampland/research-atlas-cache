# 全快度积分的条件二阶矩和波形功率谱

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。这里把 [正权条件二阶矩](entropy.md) 延伸到整条快度轴上的常数权。它不再是有限正测度，且在 $\mathfrak m$ 下全快度积分本身没有局部有限的实边缘。得到的是以快度检验函数的平方作权后的局部有限测度。

## 结论

采用 [波形分解](wave.md) 式 (1)–(3)，记
\[
 I=\int_{\mathbb R} p_y\,dy,\qquad
 P_g=\int_{\mathbb R} g(y)p_y\,dy .
\]
前者几乎处处绝对收敛且非零。对任意紧支连续复函数 $g_1,g_2$ 和任意 $h\in L^1(\mathbb R)$，有
\[
 \boxed{\displaystyle
 \int \overline{P_{g_1}}P_{g_2}\,h(I)\,d\mathfrak m
 =\frac1{2\pi}\int_{\mathbb R}\overline{g_1(y)}g_2(y)\,dy
            \int_{\mathbb R} h(r)\,dr .}
 \tag{1}
\]
尤其对非负 $h$，线性映射 $g\mapsto P_g$ 乘固定常数即是等距映射，值域取在 $L^2(h(I)d\mathfrak m)$，此说法要求 $\int h>0$。这里的正交性不表示独立性或高斯性。

给出等价的频谱形式。取原始波形 $\phi$，总有符号面积 $s=\int\phi$，用另一概率律
\[
 d\Pi=2|s|\,dH,\qquad
 \varepsilon=\operatorname{sgn}s,\qquad
 \psi(x)=\frac{\varepsilon}{|s|^2}\,\phi(x/|s|) .
 \tag{2}
\]
由 $\int |s|dH=1/2$，$\Pi$ 确为概率。$\psi$ 的有符号面积为一，$\|\psi\|_1=1/|s|$。用 $\widehat\psi(k)=\int e^{-ikx}\psi(x)\,dx$，有
\[
 \boxed{\displaystyle
 \mathbb E_\Pi|\widehat\psi(k)|^2
 =2\int\frac{|\widehat\phi(k|s|)|^2}{|s|}\,dH
 =1\quad\text{对几乎所有 }k\in\mathbb R .}
 \tag{3}
\]
左边在每个 $k$ 处都不超过一，$k=0$ 时等于一。因此
\[
 \boxed{\begin{aligned}
 \mathbb E_\Pi\|\psi\|_1&=2,\qquad
 \mathbb E_\Pi\|\psi\|_1^2=2\,\mathbb E_H |s|^{-1}=\infty,\\
 \mathbb E_\Pi\|\psi\|_2^2&=\infty .
 \end{aligned}}
 \tag{4}
\]
这说明波形正负面积任意接近完全抵消的情形有正概率。对每条单独的波形，$\widehat\psi(k)$ 在无穷远趋零；平方平均却如 (3) 所示。

## 从紧支中心到常数中心

先设 $g$ 为非负实函数。取 $0\le f_n\le1$ 连续紧支，$f_n=1$ 于包含 $g$ 支撑且扩大到整线的区间上。对每个 $n$，用 [正权的熵恒等式](entropy.md) 中中心 $f_n(y)dy$、扰动 $g(y)dy$ 的条件二阶矩上界。若要求扰动由中心支配，可先将 $g$ 除以一个常数。对紧支连续 $h\ge0$，由 $P_{f_n}\to I$ 和 Fatou 引理，
\[
 \int P_g^2 h(I)d\mathfrak m
 \le\liminf_{n\to\infty}\int P_g^2 h(P_{f_n})d\mathfrak m
 \le\frac{\|g\|_2^2}{2\pi}\int h .
 \tag{5}
\]
故 $P_g^2 d\mathfrak m$ 经 $I$ 推前的密度 $G_g$ 几乎处处介于零和 $\|g\|_2^2/(2\pi)$ 之间。

说明如何取得等号，沿用紧支情形的正锥消去。给定 $t,\delta>0$，有
\[
 \int e^{it I}(1-e^{i\delta P_g})^2 d\mathfrak m=0 .
 \tag{6}
\]
先用 $P_{f_n}$ 取代 $I$。对 $j=0,1,2$，由 [正权精确边缘](wave.md) 式 (6)，
\[
 \int [1-\cos(tP_{f_n}+j\delta P_g)]d\mathfrak m
 =\tfrac12\left(t\int f_n+j\delta\int g\right).
\]
其二阶差分为零，给出 (6) 的实部。整个乘积可积，因为模为 $2(1-\cos(\delta P_g))$，虚部按共同反号为零。令 $n\to\infty$ 用这个可积上界。这里始终仅对有限的非负权使用边缘公式。

对 Fourier 支撑紧含于 $(0,\infty)$ 的 Schwartz 测试 $h$，将 (6) 按 $\widehat h(t)dt/(2\pi)$ 积分，再除以 $-\delta^2$。由 (5)，$P_g^2 |h(I)|$ 可积且控制差商，故
$\int G_g(r) h(r)\,dr=0$。实值性给出另一半轴。于是有界函数 $G_g$ 的分布 Fourier 变换支撑于原点，故它是多项式，因有界而为常数，记为 $c_g$。

## 用大面积确定常数

由 [波形分解](wave.md) 式 (1)，在 (2) 的坐标中令 $r=R|s|$，则
\[
 p_y=\varepsilon r^2\psi(r(y-u)),\qquad
 I=\varepsilon r,\qquad
 d\mathfrak m=\frac{du\,dr}{\pi r^2}d\Pi,\qquad r>0 .
 \tag{7}
\]
$\varepsilon$ 是等概率符号且与 $\psi$ 独立，因为原始联合律在整条轨道反号下不变，波形中位点和绝对面积也不变。写
\[
 C_{r,\psi}g(u)=\int\psi(x)g(u+x/r)dx,\qquad
 P_g=\varepsilon r C_{r,\psi}g(u).
\]
由 (7)，对几乎所有 $r>0$ 有
\[
 2\pi c_g=\mathbb E_\Pi\|C_{r,\psi}g\|_2^2 .
 \tag{8}
\]
沿上述满测集令 $r\to\infty$。对每个可积的 $\psi$，因为 $\int\psi=1$ 及平移的 $L^2$ 连续性，$C_{r,\psi}g\to g$ 于 $L^2(du)$。具体地，对 $\|g(\cdot+x/r)-g\|_2$ 按 $|\psi(x)|dx$ 用支配收敛即可。再对 $\Pi$ 用 Fatou 引理，得 $2\pi c_g\ge\|g\|_2^2$。结合 (5) 得等号。

将非负 $g$ 分别取为 $g_1,g_2,g_1+g_2$ 得到非负实函数的交叉公式，正负部分与实虚部分分解给出 (1)。所有交叉项的绝对可积性由平方项的等式和 Cauchy–Schwarz 得到。特别地，$L^1$ 权可以任意选取代表。

## 频谱

令 $J(k)=\mathbb E_\Pi|\widehat\psi(k)|^2$，允许暂取无穷大。对复紧支连续 $g$，结合 (1)、(7) 及 Plancherel 定理，对几乎所有 $r>0$ 有
\[
 \int_{\mathbb R}|\widehat g(k)|^2 J(k/r)\,dk
 =\int_{\mathbb R}|\widehat g(k)|^2\,dk.
 \tag{9}
\]
这里 $\psi$ 实值，故其 Fourier 模在 $k/r$ 与 $-k/r$ 相同。可以先对一个可数族的 $g$ 取共同的 $r$。为清楚起见，取每个 $[-n,n]$ 内紧支连续函数空间的一致范数可数稠密族，固定属于共同满测集的一个 $r$。这些函数在 $L^2$ 中稠密，在固定紧支上也可一致逼近。对任一紧支连续 $g$ 以同一紧支内的族逼近，(9) 使其 Fourier 变换在 $J(k/r)dk$ 下也是 Cauchy 族，且逐点一致收敛到 $\widehat g$。因此 (9) 对此固定 $r$ 和所有紧支连续 $g$ 成立。

还可直接将 (9) 用在任意 Schwartz 函数上，先用递增紧支截断在 $L^1\cap L^2$ 中逼近，取极限的理由相同。特别地，它适用于 Fourier 变换任意光滑紧支的测试。由极化得 $J(k/r)=1$ 几乎处处，这就证明 (3)。关于可能无穷密度的技术点，已知 (9) 的一个非零紧支连续 $g$ 的 Fourier 变换在实轴上仅有孤立零点，故 $J(k/r)$ 先就几乎处处有限，所用加权 $L^2$ 极限无障碍。

每个 $\psi$ 的 Fourier 变换连续，Fatou 引理给 $J$ 下半连续，故 $J(k)\le1$ 对所有 $k$ 成立。若 $\mathbb E_\Pi\|\psi\|_1^2<\infty$，Riemann–Lebesgue 引理和支配收敛给 $J(k)\to0$，与 (3) 矛盾。这就给出 (4) 第一行，其第二行由 Plancherel 与 Tonelli 直接得到。

式 (3) 控制按有符号面积归一后的波形本身。题定函数涉及的是 [波形分解](wave.md) 式 (2) 中的非线性导数比值。两者尚无足以识别该函数的等式。
