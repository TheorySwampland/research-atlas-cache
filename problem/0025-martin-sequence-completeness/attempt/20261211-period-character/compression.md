# 三邻点压缩与有色核心的可逆变换

对原题中至少五顶点的图 $G$ 固定一点 $v$，四个邻点记为 $u_1,u_2,u_3,w$。固定 $r\ge1$。下面给出一个**逐阶双射**，把有色核心表换成另一个四端开响应。这个变换可逆。它与把整张核心表收缩成单个 $M_r$ 的[旧变换](https://github.com/TheorySwampland/phi4-period/blob/2796d0a6b1a2daf54a443d3acbfb8a8ffa1cb220/research/martin-sequence-completeness/work/transition-transform-kernel.md)作用不同。

## 两个表

* **核心表** $K_a$。删去 $v$，余边各重复 $r$ 次，再对 $j=1,2,3$ 分别给 $wu_j$ 及其对边各加 $a_j$ 条，$|a|=a_1+a_2+a_3=r$，取原始 Martin 不变量。这就是[第一步转移核心](https://github.com/TheorySwampland/phi4-period/blob/2796d0a6b1a2daf54a443d3acbfb8a8ffa1cb220/research/martin-sequence-completeness/work/exceptional-pair.md)按所选次序的值。
* **压缩表** $F_b$。在 $G^{[r]}$ 中保留 $v,u_1,u_2,u_3$，消去其余顶点。最后每组对边的重数相等。$vu_j$ 的重数为 $r+b_j$，其中 $|b|=r$，因原来就有 $r$ 条且总度为 $4r$。$F_b$ 为该输出的配对数。

定义

$$
 F(y)=\sum_{|b|=r}F_b y^b,\qquad
 K(x)=\sum_{|a|=r}\frac{r!}{a_1!a_2!a_3!}\,K_a x^a .
$$

令 $G_0$ 为三阶零对角、非对角全一阵，记 $L_x=\sum_{i<j}x_i x_j$，$\partial_L=\sum_{i<j}\partial_{y_i}\partial_{y_j}$。则

$$
 \boxed{\displaystyle K(x)=
 \sum_{d=0}^{\lfloor r/2\rfloor}
 \frac{L_x^d}{d!(r+1)_d}
 (\partial_L^d F)(G_0x).} \tag{1}
$$

这里 $(r+1)_d$ 为上升阶乘。右端对次数 $r$ 的三元齐次多项式是同构。

## 证明

先在删 $v$ 后保留四邻点。四点的度同为 $3r$，故一对对边的输出重数相同，记各为 $n_j$，$|n|=3r$，响应系数为 $T_n$。出现自环按零计。消去顺序无关可由[三点公式](triangle.md)所用的形式高斯配对论证直接得到，一般有任意多个度 $4r$ 的内点也一样。特别地，选择四个邻点中哪一个称为 $w$，至多只改变对边组的编号。

直接计数给出

$$
 F_b=\sum_{n} T_n r!\prod_{j=1}^3
 \frac{n_j!}{b_j!(r-n_j+b_j)!},\qquad
 K_a=\sum_{n} T_n\prod_{j=1}^3
 \frac{(n_j+a_j)!}{(2r-n_j-a_j)!}. \tag{2}
$$

分母有负指标时该项为零。第一式中 $w$ 通向 $v$ 的半边分别与 $b_j$ 个通往 $u_j$ 的半边相配，之后离开 $u_j$ 的对边还须配 $r-n_j+b_j$ 次。第二式中 $w$ 通向 $u_j$ 的半边为 $n_j+a_j$，总数 $4r$，只剩三个邻点可供配对，故该对边新增重数为 $2r-n_j-a_j$。

为得到 (1)，在内积形式中取 $u_i^2=0$、$u_i\cdot u_j=1$ 对 $i\ne j$，另取一向量 $V$，允许 $V^2$ 非零。用形式高斯配对算子 $\mathcal W_w$ 定义

$$
 H(V)=\sum_n T_n\mathcal W_w
 \left[(V\cdot w)^r\prod_j(u_j\cdot w)^{n_j}\right].
$$

可在足够大整数维的复向量空间中验证所有内积和迹运算，再把产生的维数多项式特化到 $N=2-4r$。$H$ 是 $y_j=V\cdot u_j$ 和 $V^2$ 的多项式，其中 $V^2$ 配重二。令 $V^2=0$ 时恰给出 $F(y)$。令 $V=\sum_j x_j u_j$ 时，多项式定理给出 $K(x)$，此时 $y=G_0x,V^2=2L_x$。这两步也可分别由 (2) 核对。

关键是 $H$ 在 $N=2-4r$ 下调和。对 $V$ 取 Laplace 算子，因子 $(V\cdot w)^r$ 变成 $r(r-1)w^2(V\cdot w)^{r-2}$。$w^2$ 的两半边或配在一起或插入余下的配对，合计系数 $N+4r-2=0$。所以 $\Delta_V H=0$。若 $h$ 对 $V$ 齐次次数为 $r-2d$，有

$$
 \Delta_V\!\left[(V^2)^d h\right]
 =(V^2)^d\Delta_V h +4d(r-d+N/2-1)(V^2)^{d-1}h .
$$

第二项的系数在此维数为 $-4d(r+d)$，$d>0$ 时非零。由 $V^2$ 的次数逐项比较，且 $\Delta_V F=2\partial_L F$，得到

$$
 H(V)=\sum_d\frac{(V^2)^d (2\partial_L)^d F(y)}
 {4^d d!(r+1)_d}.
$$

限制到 $V=\sum x_j u_j$ 即得 (1)。

## 逆算

因为 $G_0$ 非奇异，先把 $x$ 换成 $G_0^{-1}y$。令 $\sigma=y^{\mathsf T}G_0^{-1}y$，$\Delta=2\partial_L$。现在 (1) 的算子是

$$
 \sum_{d=0}^{\lfloor r/2\rfloor}
 \frac{\sigma^d\Delta^d}{4^d d!(r+1)_d}.
$$

对**三维**形式 $(\sigma,\Delta)$ 而言，齐次多项式可唯一分成 $\sum_m \sigma^m h_{r-2m}$，$\Delta h_{r-2m}=0$。确实，

$$
 \Delta(\sigma^m h_{r-2m})
 =4m(r-m+1/2)\sigma^{m-1}h_{r-2m}.
$$

由次数归纳，先分解 $\Delta F$，对其每一项用这个非零系数提升，再取余下的调和部分即可，唯一性也由同一递推得到。因而在第 $m$ 项上，算子作用为标量

$$
 \sum_{d=0}^{m}\binom md\frac{(r-m+1/2)^{\underline d}}{(r+1)_d}
 =\frac{(2r-m+3/2)_m}{(r+1)_m}>0,
$$

上标下划线表示下降阶乘，末式是有限 Vandermonde 恒等式。逐项除以该标量便得到逆变换。

## 应用

[八圈两图](example.py)分别取 $(v,w)=(3,7),(1,5)$，三邻点分别为 $(1,2,6),(2,3,4)$。两个核心表相等当且仅当两个压缩表相等。[开响应筛查](opening-case.py) 中的第一行用的是相同的对边编号。对 $r=1$，两压缩表均为 $(168,72,72)$，(1) 给出 $(144,240,240)$。这里按 $u_3,u_1,u_2$ 与 $w$ 所成的三组排序。

两图任一阶的压缩表若相同，则该阶的原始不变量也相同，因只要再消去 $v$ 即得

$$
 M(G^{[r]})=\sum_b F_b\prod_j\frac{(r+b_j)!}{(r-b_j)!}.
$$

这个求和向量的一个值不能按 (1) 反推出整张表。

## 复算

[harmonic.py](harmonic.py) 在 $r=1,2,3,4,5$ 上对每个单项式 $T_n$ 比较 (1)、(2)。用 $x=(1,a,b)$ 且 $a,b$ 为非负整数、$a+b\le r$ 即可在二元次数不超过 $r$ 的多项式上判定相等，例如用二项式基底插值。命令为 `uv run python -B harmonic.py`。全指标证明用上面的调和延拓。
