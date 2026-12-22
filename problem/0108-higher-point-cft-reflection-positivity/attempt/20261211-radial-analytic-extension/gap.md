# 四维标量交叉方程的高间隙齐次解

2026-12-11，Lacia。下述推导给出一族四维相同标量的完整正块展开，尚待独立复核。它限制了从单一外场四点方程推导能量界的路线。[Atlas #108](../../problem.md) 要求共同的全点系统，本文的齐次解没有提供这样的系统。

## 结论

令 \(u=z\bar z,\ v=(1-z)(1-\bar z)\)。用 \((x_{12}^2x_{34}^2)^{-h}\) 提出四个维数为 \(h\) 的相同实标量的运动学因子。取两两不同的正整数 \(a,b,c\)，满足

\[
|i-j|\ge 16\sqrt{i+j}
\qquad(i,j\in\{a,b,c\},\ i\ne j).
\tag{1}
\]

令 \(h=a+b+c\)，并定义

\[
R_{a,b,c}(u,v)=
\sum_{(i,j,k)\in\operatorname{Perm}(a,b,c)}
u^{j+k}v^{-j}.
\tag{2}
\]

每项在恢复运动学因子后为

\[
(x_{12}^2x_{34}^2)^{-i}
(x_{14}^2x_{23}^2)^{-j}
(x_{13}^2x_{24}^2)^{-k}.
\]

四点置换只置换三个完全匹配，故 (2) 满足全部相同标量交叉对称性。本文证明其四维标量共形块系数非负，均为偶自旋，首个交换维数恰为

\[
\Delta_{\rm first}=2(h-\max\{a,b,c\}).
\tag{3}
\]

特别地，取整数 \(N\ge 200\)，令

\[
a=N^2+32N,\quad b=N^2,\quad c=N^2-32N .
\]

三数都为正，最小差为 \(32N\)，最大两数和为 \(2N^2+32N\le 4N^2\)，故满足 (1)。此时 \(h=3N^2\)，\(\Delta_{\rm first}=4N^2-64N>h\)，且 \(\Delta_{\rm first}/h\to 4/3\)。

于是对任意 \(\lambda\ge 0\)，

\[
1+u^h+(u/v)^h+\lambda R_{a,b,c}(u,v)
\tag{4}
\]

满足四维相同标量四点交叉，单位系数为一，所有交换块的系数非负。前三项是广义自由场解。对于任意固定 \(\alpha<4/3\)，取足够大的 \(N\)，改变 \(\lambda\) 保持 \(\Delta\le\alpha h\) 的全部系数不变，在任一非重合实欧氏构型上的四点值却可以任意大。由此，即使知道全部维数不超过外维的交换系数，也不能仅用这一个四点自相关方程递降控制其范数。

## 块系数的行列式

采用与[旧稿的四维交叉解](https://github.com/TheorySwampland/euclidean-cft-axiom/blob/b323f9187bb702b390f8b5c112c6f950adf42139/research/higher-point-cft-reflection-positivity/work/crossing-realization.md)一致的 [Dolan–Osborn 块](https://arxiv.org/abs/hep-th/0011040) 归一化。写

\[
K_q(z)=z^q\,{}_2F_1(q,q;2q;z),\qquad
g_{q+p+1,q-p-1}(z,\bar z)=
\frac{z\bar z}{z-\bar z}
\bigl[K_q(z)K_p(\bar z)-K_p(z)K_q(\bar z)\bigr],
\quad q>p\ge1 .
\tag{5}
\]

先固定 \(b>c\) 并设 \(t=b+c,\ \eta=b-c\)。取

\[
f(z)=z^t(1-z)^{-b},\qquad g(z)=f(z)/z,\qquad x=2/z-1 .
\]

则

\[
\frac{z-\bar z}{z\bar z}u^t v^{-b}
=f(z)g(\bar z)-g(z)f(\bar z).
\tag{6}
\]

用正比例基 \(Q_{q-1}(x)\) 代替 \(K_q\)，这里 \(Q_l\) 是在 \(x>1\) 取实值且在无穷远衰减的第二类 Legendre 函数。具体地，

\[
K_q(z)=\frac{2(2q-1)!}{(q-1)!^2}Q_{q-1}(x).
\]

此式可由两侧的 Legendre 方程与 \(x\to\infty\) 首项直接核对。写

\[
f=\sum_{q\ge t}F_q Q_{q-1},\qquad
g=\sum_{q\ge t-1}G_q Q_{q-1},\qquad F_{t-1}=0 .
\tag{7}
\]

按无穷远的 Laurent 级数可逐阶唯一解出这些系数，且 \(F_t,G_{t-1}>0\)。收敛性在末节证明。由 (5)–(6)，单项的块系数与

\[
F_qG_p-G_qF_p,\qquad q>p\ge t-1
\tag{8}
\]

同号。下面证明 \(F_q>0\) 对 \(q\ge t\) 成立，同时 \(G_q/F_q\) 在此范围单调不增。

## 比值递推

在 \(x\) 坐标，

\[
f=2^t(x-1)^{-b}(x+1)^{-c},\quad
(x^2-1)f'=-(tx+\eta)f,\quad g=(x+1)f/2.
\]

利用

\[
xQ_{q-1}=\frac{qQ_q+(q-1)Q_{q-2}}{2q-1},\qquad
(x^2-1)Q'_{q-1}=(q-1)(xQ_{q-1}-Q_{q-2}),
\]

对 \(q\ge t\) 取 \(Q_{q-1}\) 系数得到

\[
\eta F_q
=(q+1-t)\frac{q}{2q+1}F_{q+1}
-(q+t-2)\frac{q-1}{2q-3}F_{q-1}.
\tag{9}
\]

由 \(\eta>0\) 及首项正性归纳得所有 \(F_q>0\)。记 \(n=q-t\)，

\[
U_q=\frac{q F_{q+1}}{(2q+1)F_q},\qquad
V_q=\frac{(q-1)F_{q-1}}{(2q-3)F_q},\qquad
D_n=\frac{2G_q}{F_q}-1=U_q+V_q .
\]

由 (9)，

\[
(2q-1)U_q=\eta+(q+t-2)D_n,\qquad
(n+1)D_n=\eta+(2q-1)V_q.
\]

代入 \(U_qV_{q+1}=q^2/[(2q-1)(2q+1)]\)，设 \(A=t-2,\ y=n+2\)，得到

\[
D_0=\eta,\qquad D_{n+1}=H_y(D_n),\qquad
H_y(w)=\frac{1}{y}\left(\eta+
\frac{(y+A)^2}{(y+2A)w+\eta}\right).
\tag{10}
\]

## 递推的单调性

对实数 \(y\ge1\) 置

\[
k(y)=y(y+2A),\quad Z(y)=\sqrt{k(y)+\eta^2},\quad
d(y)=\frac{A\eta+(y+A)Z(y)}{k(y)} .
\]

则 \(d(y)\) 为 \(H_y\) 的唯一正不动点。以下简写 \(k=k(y), Z=Z(y)\)。直接代入和求导得

\[
d^2-1=\frac{[AZ+(y+A)\eta]^2}{k^2},\qquad
d'=-\frac{d^2-1}{Z}<0,\qquad
|H_y'(d(y))|=\frac{Z-\eta}{Z+\eta}.
\tag{11}
\]

由此 \(|d'|\) 递减。因 \(AZ+(y+A)\eta\) 递增且 \(Z/\sqrt k\) 递减，\(y\ge2\) 时有

\[
\frac{|d'(y+1)|}{|d'(y-1)|}
\ge \left(\frac{k(y-1)}{k(y+1)}\right)^{5/2}
\ge \left(\frac{y-1}{y+1}\right)^5.
\tag{12}
\]

还需证明 \(|H'_y(d(y))|\le ((y-1)/(y+1))^5\)。由 (11) 这等价于

\[
\eta\ge\sqrt{k(y)}\sinh\!\bigl(5\operatorname{arctanh}(1/y)\bigr).
\tag{13}
\]

右端随 \(y\) 递减，因 \(\sqrt{k(y)}/y\) 递减，而 \(\sinh(5\operatorname{arctanh} x)/x\) 在 \(0<x<1\) 有非负系数幂级数。取 \(y=2\) 时，右端为

\[
2\sqrt{t-1}\,\frac{3^{5/2}-3^{-5/2}}{2}<16\sqrt t ,
\]

故 (1) 足够。

结合 (12)–(13)，用 \(|d'|\) 在两个相邻单位区间的积分比较可得

\[
|H'_y(d(y))|\,[d(y-1)-d(y)]\le d(y)-d(y+1).
\]

因 \(H_y\) 在正半轴凸且递减，在不动点处取切线即得

\[
H_y(d(y-1))\ge d(y+1).
\tag{14}
\]

起始区间 \(d(2)\le D_0=\eta\le d(1)\) 成立。右侧由 \(Z(1)\ge\eta\) 得到，左侧等价于 \(H_2(\eta)\le\eta\)，即 \(\eta^2\ge t^2/(2t-1)\)，由 (1) 保证。若 \(d(y)\le D_n\le d(y-1)\)，则

\[
d(y+1)\le H_y(d(y-1))\le D_{n+1}
\le H_y(d(y))=d(y)\le D_n .
\]

这就证明了比值单调性和 (8) 的非负性，最小一项 \(q=t,\ p=t-1\) 严格为正。

## 交换、幺正性与收敛

交换 \(b,c\) 等于把 \(z,\bar z\) 同时变为 \(z/(z-1),\bar z/(\bar z-1)\)。Pfaff 变换给出 \(K_q(z/(z-1))=(-1)^qK_q(z)\)，(5) 的前因子变号，故交换后每块乘 \((-1)^{q-p-1}\)。两项之和恰好消去奇自旋并加倍偶自旋。每个剩余块的维数与自旋为

\[
\Delta=q+p+1,\quad \ell=q-p-1,\quad
\Delta-\ell=2p+2\ge 2t .
\]

这些块满足四维幺正界，最小维数为 \(2t\) 的标量块系数严格为正。对三个互换对分别应用此论证便得到 (3)。任意有限维数区间只含有限多个指标对。

最后验证展开在通常欧氏 OPE 域内收敛。置 \(B_q=(q-1)!^2/(2q-2)!\)。有

\[
\frac z{1-z}=\sum_{q\ge1}B_q K_q(z),\qquad
z=\sum_{q\ge1}(-1)^{q-1}B_q K_q(z).
\tag{15}
\]

第一式的 \(z^r\) 系数为

\[
(r-1)!^2\sum_{q=1}^r
\frac{2q-1}{(r+q-1)!(r-q)!}=1 .
\]

求和项正好是 \(1/[(r+q-2)!(r-q)!]\) 减去它在 \(q+1\) 的值，末项后的值取零。第二式由 Pfaff 变换得到。令 \(\mathcal D=z^2[(1-z)\partial_z^2-\partial_z]\)。它与上述 Pfaff 自变量替换对易，且

\[
\mathcal D K_q=q(q-1)K_q,\qquad
\mathcal D z^m=m(m-1)z^m-m^2z^{m+1}.
\]

整数幂有理函数 \(f,g\) 都只在 \(1,\infty\) 有极点且在零点消失，故可写成 \(z\) 与 \(z/(1-z)\) 的无常数多项式之和。由 (15) 及有限次 \(\mathcal D\) 作用可知两者的 \(K_q\) 展开系数均为 \(O(q^M B_q)\)，其中 \(M\) 依赖固定的 \(b,c\)。

取 \(\rho=z/(1+\sqrt{1-z})^2\)。超几何二次变换给出

\[
K_q(z)=(4\rho)^q\,{}_2F_1(1/2,q;q+1/2;\rho^2),
\quad |K_q(z)|\le(4|\rho|)^q(1-|\rho|^2)^{-1/2}.
\]

最后一步逐系数使用 \((q)_j/(q+1/2)_j\le1\)。因 \(B_q=O(\sqrt q\,4^{-q})\)，所有上述展开在 \(|\rho|<1\) 内绝对局部一致收敛，乘积给出同样收敛的双级数。\(z=\bar z\) 时 (5) 为可去奇点，在稍大的紧邻域使用 Cauchy 导数估计即控制每个差商。由此证明 (2) 在该通道内的完整正块展开，其他通道由交叉得到。

本结论控制的是相同外场四点交叉方程给出的约束强度。若引入共同的轻场或全部交换场，还须用同一组三点系数实现混合四点方程及全点单对 OPE。这里没有从 (4) 得出任何固定完整理论中的无界场插入。
