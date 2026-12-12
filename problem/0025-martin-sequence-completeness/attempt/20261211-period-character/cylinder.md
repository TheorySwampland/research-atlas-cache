# 四端配对的柱面展开

本节给出一般四端配对多项式的可逆三角变换，将[八圈恒等式](wick.md)改写成两个有限核的比较。一些核在相邻点相乘，另一些是卷积。这个区别对归一化很重要。以下均为代数推导，负维数只表示有限阶矩公式中的参数。

## 形式平均

固定 $r\ge1$。对每个方向变量 $u$ 使用单位球面概率平均的形式版本，参数 $\delta=-4r$。定义 $\Omega$ 对奇次单项式为零，对次数 $2j\le 4r$ 的幂为

$$
 \Omega_u[(g\cdot u)^{2j}]=
 \frac{(2j)!}{2^{2j}j!(\delta/2)_j}(g\cdot g)^j .
$$

$(a)_j$ 为上升阶乘。按极化对一般单项式定义。分母不为零。该规则可先在充分大整数维上取球平均，再把逐项有理式特化。它保持 $u^2=1$ 的关系，且不同方向变量的平均可交换。柱面坐标为 $X=(t,u)$，记 $\int dX=\operatorname{CT}_t\Omega_u$。

取零模向量 $z,w$ 满足 $z\cdot w=1$，同方向空间正交。用

$$
 \widehat X=t z+t^{-1}w+\sqrt{-2}\,u,\qquad
 \widehat X^2=0,\quad
 q_{Xz}=t^{-1},\quad q_{Xw}=t,\quad
 q_{XY}=t/s+s/t-2u\cdot v\quad(Y=(s,v)).
$$

对于每个度数 $4r$ 的待消内点，原配对算子恰等于 $(2r)!\int dX$。确实，写 $b\cdot\widehat X=\alpha t+\beta/t+\sqrt{-2}\,g\cdot u$，可直接得到

$$
 (2r)!\int (b\cdot\widehat X)^{4r}dX
 =\sum_{j=0}^{2r}\frac{(4r)!(\alpha\beta)^{2r-j}(g^2)^j}
 {2^j j!(2r-j)!}
 =(4r-1)!!(b^2)^{2r}.
$$

再按邻点极化即可。两个通向同一邻点的半边若相配即产生零模平方，所以舍弃自环的规则也精确保留。可先在两对角为零的形式 Gram 变量上计算，无需赋予真实的负维几何意义。

## 单边的特征值

令 $K_n(X,Y)=q_{XY}^n$，$0\le n\le2r$。对次数 $\ell$ 的齐次调和多项式 $H_\ell$，输入 $s^m H_\ell(v)$，积分变量为 $Y$。当 $\ell\le2r$ 时，输出为 $\lambda_n(\ell,m)t^m H_\ell(u)$。若

$$
 i=(n-\ell+m)/2,\qquad j=(n-\ell-m)/2
$$

不是两个非负整数，则特征值为零。其它情形为

$$
 \lambda_n(\ell,m)=
 \frac{n!(2r-\ell-i)!(2r-\ell-j)!}
 {i!j!(2r)!(2r-n)!}. \tag{1}
$$

证明时只需取 $H_\ell(v)=(a\cdot v)^\ell$，其中 $a$ 为形式零模向量，或使用调和张量的无迹性。对 $(u\cdot v)^{\ell+2k}$ 与 $H_\ell(v)$ 的乘积作平均，所有与后者相连的半边必须选在前者中，得到

$$
 \frac{(\ell+2k)!}{2^{\ell+2k}k!(-2r)_{\ell+k}} H_\ell(u).
$$

展开 $K_n$ 并取常数项，所求系数为

$$
 (-1)^\ell n! \sum_{0\le k\le \min(i,j)}
 \frac{1}{(i-k)!(j-k)!k!(-2r)_{\ell+k}} .
$$

有限 Vandermonde 恒等式
$\sum_k(-i)_k(-j)_k/((\ell-2r)_k k!)=(\ell-2r+j)_i/(\ell-2r)_i$
给出 (1)。若 $n=2r$，所有容许的特征值都为一。若 $n=r$，则有乘积形式

$$
 \lambda_r(\ell,m)=
 \frac{\binom{r+i}i\binom{r+j}j}{\binom{2r}r}. \tag{2}
$$

## 两个有限核

设 $K=K_r$，$H(X,Y)=\int K(X,Z)K(Z,Y)dZ$，并定义

$$
 J_E(a,b)=\int K(a,X)K(b,Y)K(E,X)K(E,Y)K(X,Y)
 \left(\frac{t_Y}{t_X}\right)^r dX\,dY .
$$

这里 $t_X$ 是点 $X$ 的柱面变量。由[邻接表](flag.md)直接得

$$
\begin{aligned}
 \frac{R_{31}(a,b)}{((2r)!)^5}
 &=\int K(a,X)K(b,X)K(X,E)H(X,E)H(a,E)H(b,E)dX\,dE,\\
 \frac{R_{35}(a,b)}{((2r)!)^5}
 &=\int J_E(a,b)J_E(b,a)dE .
\end{aligned} \tag{3}
$$

第一图先消去各自同时接 $z,w$ 的三个点，锚点的两幂相消，恰好产生三次卷积 $H$。第二图中两个三角的外侧各有一点接 $z$、另一点接 $w$，故留下互反的两种时间权。额外 $zw$ 边贡献一。各积分变量中总方向次数至多 $4r$。

以 $(k,l,m')$ 标记[四端系数](corner.md)，记 $R_{klm'}$ 为对应原始响应系数。对 $i,j\ge0,i+j\le2r$，取 $\ell=2r-i-j$、时间次数 $j-i$。因 $q_{az}q_{bw}=t_b/t_a$，$q_{aw}q_{bz}=t_a/t_b$，在 $b$ 点作用于此模式时，(1) 给出

$$
 \mu_{ij}=
 \sum_{l=0}^i\sum_{m'=0}^j
 \frac{\binom{j+l}{l+m'}\binom{i+m'}{l+m'}}{\binom{2r}{l+m'}}
 R_{2r-l-m',\,l,\,m'} . \tag{4}
$$

这里 (4) 作用于未除阶乘的 $R$。交换时间方向会同时交换 $i,j$。该变换以 $i+j$ 排序为三角形，对角项非零，故可逆。由[两条边的定理](face.md)，两图的 $\mu_{i0},\mu_{0j}$ 已经相同。其余 $i,j\ge1$ 尚待证明。只看最高角次数不足以推出 (3) 两边相等。
