# 四端系数与全指标角点

在[开边界公式](wick.md)的式 (5) 中，记两边的响应分别为 $R_{31},R_{35}$。两图已经去掉共同的 $ab$ 边，各原边复制 $r\ge1$ 次。这里证明

$$
 \boxed{\displaystyle
 [q_{ab}^{2r}q_{zw}^{3r}]R_{31}
 =[q_{ab}^{2r}q_{zw}^{3r}]R_{35}
 =(r!)^6 M(K_5^{[r]}).}
\tag{1}
$$

这个角点计数要求最终每条路径都连接 $a,b$ 或连接 $z,w$，禁止其余四种端点对。下文还证明另外两个角点的全指标相等性，并给出一般系数的有限和。[有向根引理](root.md)另给出第一指标为零的整条边的系数和。两条边 $m=0$ 或 $l=0$ 上的逐项相等性随后已[证明](face.md)。其余一般系数的相等性仍待证。

## 一般系数

取 $k+l+m=2r$，各指标非负。在四个点的六条无向边上记

$$
 N_{ab}=N_{zw}=k,\qquad N_{az}=N_{bw}=l,\qquad N_{aw}=N_{bz}=m .
$$

用 $e_{ij}$ 表示边 $ij$ 的单位向量。两响应都有边界度 $(2r,2r,3r,3r)$，故所有可能的输出重数恰在 $N+re_{zw}$ 这族向量中。记 $n!=\prod_e n_e!$，$d_i(n)=\sum_{j\ne i}n_{ij}$，$|n|=\sum_e n_e$，并约定

$$
 C(b;c_1,\ldots,c_j)=\frac{b!}{(b-\sum_s c_s)!\prod_s c_s!},
 \qquad
 T(c_1,\ldots,c_j)=\frac{(\sum_s c_s)!}{\prod_s c_s!}.
$$

超出范围的选择数为零。沿用[两点块闭式](wick.md)的 $S_r$。定义

$$
\begin{aligned}
 \mathcal R(k,l,m)
  =\sum_{|n|=|p|=r}
  & S_r(n_{az},n_{bw}) S_r(p_{bz},p_{aw})\\
  &\cdot\prod_e C(N_e;n_e,p_e)
  \prod_i T(d_i(n),d_i(p)).
\end{aligned}
\tag{2}
$$

另一边令 $N'=N+re_{ab}$，只允许 $y$ 支持在以 $b$ 为心的星上，$v$ 支持在以 $a$ 为心的星上，取 $y_{bb}=v_{aa}=0$。定义

$$
\begin{aligned}
 \mathcal L(k,l,m)
  =\sum_{|n|=|y|=|v|=r}
  & S_r(n_{ab},n_{zw})\\
  &\cdot\prod_e C(N'_e;n_e,y_e,v_e)
  \prod_i T(d_i(n),y_{bi},v_{ai}).
\end{aligned}
\tag{3}
$$

则有

$$
\begin{aligned}
 [q^N q_{zw}^r]R_{35}&=\frac{(r!)^{14}}{N!}\mathcal R(k,l,m),\\
 [q^N q_{zw}^r]R_{31}&=\frac{(r!)^{15}}{N'!}\mathcal L(k,l,m).
\end{aligned}
\tag{4}
$$

因此完整响应恒等式等价于逐项证明

$$
 \mathcal L(k,l,m)=\binom{k+r}{r}\mathcal R(k,l,m).
\tag{5}
$$

**证明。** 对已经消去的块，将产生的六种四端边分别换成它在四面体上的对边。若原向量为 $n^*$，换后为 $n$，则 $d_i(n)=|n^*|-d_i(n^*)$。在双点块中这正是通向最后内点 $u$ 的重数。$S_r$ 对称且两参数对应一对对边，所以换边保持其值。单星 $B(a,u,z,w)$ 的输出在 $a,z,w$ 内部共 $r$ 条，换成对边后为以 $b$ 为心的 $y$。从 $i$ 通往 $u$ 的重数为 $y_{bi}$，在 $i=b$ 时为零。同理得到 $v$。

最后消去 $u$ 的配对数为 $\prod_i b_i!/\delta!$，其中 $b_i$ 是各块通向 $u$ 的合计重数，$\delta$ 为这次产生的边向量。以右边为例，目标为 $N$，故 $\delta=N-n^*-p^*$，其度自动是 $b_i$。对边变换保持阶乘乘积，且 $N$ 不变。于是 $N!/(n!p!\delta!)$ 给出 (2) 的边因子，$\prod_i b_i!$ 除以各块通往 $u$ 的重数阶乘给出点因子。左边的目标 $N+re_{zw}$ 经对边变换变成 $N'$，其余相同。两个双点块提供 $(r!)^{14}$，一个双点块和两个单星提供 $(r!)^{15}$。由此得 (4)。

## 第一角点

以下取 $(k,l,m)=(2r,0,0)$。写

$$
 D_i=\binom ri,\quad H_i=\binom ri\binom{r+i}i,\quad G_i=H_{r-i},
 \quad f(s)=\sum_i D_i^2 s^i,\quad H(z)=\sum_i H_i z^i.
$$

Vandermonde 求和给出

$$
 [z^m]f(1+z)=\sum_i D_i^2\binom im
 =\binom rm\binom{2r-m}r=G_m,
 \qquad f(1+z)=z^r H(1/z).
\tag{6}
$$

在 (2) 中只需取 $n_{ab}=i,p_{ab}=j$，两向量其余重数都在 $zw$ 上。在 (3) 中必有 $y_{ab}=v_{ab}=r$，只需取 $n_{ab}=i$。将选择数写成阶乘并约去公因子，得到

$$
\begin{aligned}
 A&=\frac{(r!)^4}{((2r)!)^2}\mathcal R(2r,0,0)
 =\sum_{i,j}D_i^2D_j^2\binom{i+j}i\binom{2r-i-j}{r-i},\\
 B&=\frac{(r!)^4}{((2r)!)^2\binom{3r}r}\mathcal L(2r,0,0)
 =\sum_i D_i^2\binom{r+i}i S_r(i,r-i).
\end{aligned}
\tag{7}
$$

### 右边

分别将 $A$ 中最后两个二项式展开为 $\sum_s\binom is\binom js$ 和 $\sum_t\binom{r-i}t\binom{r-j}t$。对 $i$ 和 $j$ 的求和相同，且

$$
 \sum_i D_i^2\binom is\binom{r-i}t
 = C(r;s,t)\binom{2r-s-t}{r-s}
 =D_s D_t\binom{2r-s-t}r .
$$

平方求和后换成 $i=r-s,j=r-t$，再将两个 $r$ 元子集按并集大小 $r+h$ 分组，得到

$$
\begin{aligned}
 A &=\sum_{i,j} D_i^2D_j^2\binom{i+j}r^2
 =\sum_h H_h [z^{r+h}] f(1+z)^2\\
 &= [z^r] H(z)^3
 =\frac{M(K_5^{[r]})}{(r!)^4}.
\end{aligned}
\tag{8}
$$

最后等号直接来自 Martin 递推。消去 $K_5^{[r]}$ 的一点后，三个对边组的重数为 $r+i,r+j,r+k$，其中 $i+j+k=r$，权为 $(r!)^4/(i!j!k!)^2$。再消一点，配对数为 $(r+i)!(r+j)!(r+k)!/((r-i)!(r-j)!(r-k)!)$。余下三点取值一。

### 左边

用 $\operatorname{CT}$ 记所列变量的常数项。由 $S_r$ 的定义，

$$
 S_r(i,r-i)=\operatorname{CT}_{x,y}
 (1+x+y)^r(1+1/x)^i(1+1/y)^{r-i}.
$$

另有 $\binom{r+i}i=\operatorname{CT}_u(1+1/u)^r(1+u)^i$。代入 (7)，以 $t$ 产生 $D_i^2$，得到

$$
 B=\operatorname{CT}_{x,y,u,t}
 \left[(1+x+y)(1+1/u)(1+t)
 \left(1+1/y+\frac{(1+u)(1+1/x)}{t}\right)\right]^r.
$$

令 $t=(1+u)v$，对 $t$ 取常数项等于换元后对 $v$ 取常数项。这只用到 Laurent 多项式在系数域上的伸缩不变性。重组因子得到

$$
 B=\operatorname{CT}_{x,y,u,v}
 \left[(1+1/u)(1+u+1/v)(1+x+y)
 \big(1+1/x+v(1+1/y)\big)\right]^r.
$$

先取 $u,x$ 的常数项，分别得到 $f(1+1/v)$ 和 $f((1+y)(1+v(1+1/y)))$。用 (6) 展开第一个因子，再取 $v,y$ 的常数项，得到

$$
 B=\sum_m G_m W_m,\qquad
 W_m=\sum_i D_i^2\binom im\binom{i+m}m
 =\binom{2m}m[z^{r-m}](1+z)^m H(z).
\tag{9}
$$

末式用了 $\binom im\binom{i+m}m=\binom{2m}m\binom{i+m}{2m}$，再对 $(1+z)^m f(1+z)$ 的 $2m$ 次系数用 (6)。

### 回文性和乘积公式

首先 $W_m=W_{r-m}$。事实上

$$
\begin{aligned}
 \sum_m W_m z^m
 &=\operatorname{CT}_{x,t}
 \left[(1+1/x)\left(x+1+t+z(1+t)^2/t\right)\right]^r\\
 &=\operatorname{CT}_{a,b}
 \left[(1+a+b)\left(1+\frac{1+z}{b}+\frac za\right)\right]^r\\
 &=\sum_{i+j+k=r}\left(\frac{r!}{i!j!k!}\right)^2(1+z)^j z^k .
\end{aligned}
\tag{10}
$$

首式先取 $x$ 的常数项，再用 $[t^m](1+t)^{i+m}=\binom{i+m}m$。第二行先令 $x=(1+t)b$，再令 $a=tb$。第三行在倒序时只交换 $i,k$。

还需以下 Legendre 乘积公式

$$
 H(z)^2=\sum_m H_m\binom{2m}m z^m(1+z)^m .
\tag{11}
$$

为自足起见，令 $P(X)=H((X-1)/2)$。由 $H_m$ 的相邻项比值可知 $((X^2-1)P')'=r(r+1)P$，且 $P(1)=1$。取 $X,Y>1$，记

$$
 U=XY+\sqrt{X^2-1}\sqrt{Y^2-1}\cos\theta,\qquad
 L=\partial_X((X^2-1)\partial_X)+(X^2-1)^{-1}\partial_\theta^2 .
$$

直接求导得 $LU=2U$ 以及 $(X^2-1)U_X^2+(X^2-1)^{-1}U_\theta^2=U^2-1$，故 $L P(U)=r(r+1)P(U)$。在 $0\le\theta\le2\pi$ 取平均后，奇数次余弦项消失，得到关于 $X$ 的多项式，满足与 $P(X)$ 相同的方程且在 $X=1$ 取值 $P(Y)$。按 $X-1$ 的幂次递推，唯一解为 $P(X)P(Y)$。取 $X=Y=1+2z$，此时 $(U-1)/2=z(1+z)(2+2\cos\theta)$，而 $(2+2\cos\theta)^m$ 的平均值为 $\binom{2m}m$。这就证明了 (11)。

最后，(8)、(11)、(9) 和 (10) 依次给出

$$
 A=[z^r]H(z)^3=\sum_m H_m W_m
 =\sum_m G_m W_m=B .
$$

代回 (7) 和 (4) 得 (1)。

## 其余角点

这里证明

$$
 [q_{az}^{2r}q_{bw}^{2r}q_{zw}^r] R_{31}
 =[q_{az}^{2r}q_{bw}^{2r}q_{zw}^r] R_{35} .
\tag{12}
$$

交换 $a,b$ 保持两响应，故第三个角点也成立。证明只用 Vandermonde 求和。为方便起见，允许 $S_n$ 的两个参数为任意非负整数，仍按原来的有限和定义。

### 取样引理

设 $a,b$ 为非负整数，$N=a+b\ge r$。有

$$
 \sum_{i+j=r}\binom ai\binom bj S_r(i,j)
 =\sum_s\binom rs\binom{N-r}s S_{r-s}(a,b).
\tag{13}
$$

事实上，将 $S$ 展开，两边固定 $p,q$ 所得贡献都为

$$
 C(r;p,q)\binom ap\binom bq\binom{N-p-q}{r-p-q}.
$$

左边先指定 $i,j$ 中分别选中的 $p,q$ 个元素。右边先用 $\binom rs C(r-s;p,q)=C(r;p,q)\binom{r-p-q}s$，再对 $s$ 求和。

### 两个有限和

将 $\mathcal R(0,2r,0)$ 与 $\mathcal L(0,2r,0)$ 同乘 $(r!)^4/((2r)!)^2$，分别记为 $R_*,L_*$。由 (2) 得

$$
 R_*=\sum_{i+j=r} D_iD_j S_r(i,j)
 \sum_{h+k=r}D_h D_k
 \binom{r+i-h}i\binom{r+j-k}j .
\tag{14}
$$

这里 $n_{az}=i,n_{bw}=j,p_{bw}=h,p_{az}=k$。在 (3) 中令

$$
 n_{az}=i,\quad n_{bw}=j,\quad n_{ab}=s,\qquad
 v_{ab}=h,\quad y_{ab}=k,\quad v_{az}=r-h,\quad y_{bw}=r-k .
$$

边因子依次为 $C(r;s,h,k), C(2r;i,r-h), C(2r;j,r-k)$。点因子为 $\binom{r-j+k}k,\binom{r-i+h}h,\binom{r+i-h}i,\binom{r+j-k}j$。由于 $S_r(s,0)=\binom{r+s}s$，约去阶乘后得到

$$
 L_*=\sum_{i+j+s=r} H_s D_iD_j
 \sum_{h,k} C(r-s;h,k) D_hD_k
 \binom{r+i-h}i\binom{r+j-k}j .
\tag{15}
$$

### 共同展开

在 (14)、(15) 中同作展开

$$
 \binom{r+i-h}i=\sum_d\binom id\binom{r-h}d,\qquad
 \binom{r+j-k}j=\sum_e\binom je\binom{r-k}e .
$$

固定 $d,e$，写 $a=r-d,b=r-e,N=a+b$。只有 $d+e\le r$ 的项可能非零，故 $N\ge r$。利用 $D_h\binom{r-h}d=D_d\binom ah$，(14) 对 $h,k$ 的求和给出 $D_dD_e\binom Nr$，(15) 给出 $D_dD_e S_{r-s}(a,b)$。

再用 $D_i\binom id=D_d\binom a{r-i}$ 及 $j,e$ 的同类式。(14) 中 $r-i=j,r-j=i$，(15) 中 $(r-i)+(r-j)=r+s$。所以去掉共同因子 $D_d^2D_e^2$ 后，这两项依次为

$$
\begin{aligned}
 &\binom Nr\sum_{i+j=r}\binom aj\binom bi S_r(i,j),\\
 &\sum_s H_s\binom N{r+s} S_{r-s}(a,b).
\end{aligned}
$$

由 $S_r$ 对称和 $H_s\binom N{r+s}=\binom Nr\binom rs\binom{N-r}s$，(13) 说明每对 $d,e$ 的贡献都相等。故 $L_*=R_*$，由 (4) 得 (12)。
