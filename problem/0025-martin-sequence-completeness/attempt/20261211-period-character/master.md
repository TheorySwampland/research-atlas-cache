# 四端恒等式的两个正 Laurent 表达式

设 $x$ 为四端 $a,b,z,w$ 上的一组变量，$x_{ij}=x_i x_j$。记

$$
 Q(x)=\sum_{i<j}q_{ij}x_i x_j,\qquad
 J_r(A,B,C)=\sum_{i+j+k=r}\left(\frac{r!}{i!j!k!}\right)^2 A^i B^j C^k,
 \qquad
 D_{ij,kl}(x)=J_r(q_{ij}x_{ij},q_{kl}x_{kl},Q(x)).
$$

以下各组变量独立。用 $[x^r]$ 表示取每个实际存在的变量各 $r$ 次。组内未给出的坐标一律置零。为免与[原两点核](wick.md)混淆，这里的 $D$ 只以一组形式变量 $x$ 为输入。

[八圈候选](wick.md)两边的响应分别满足

$$
\begin{aligned}
 \frac{(2r)!}{(r!)^{12}} R_{31}
 &= [x^r y^r v^r]\,
   D_{ab,zw}(x) Q(y)^r Q(v)^r Q(x+y+v)^{2r},\\
 \frac{(2r)!}{(r!)^{12}} R_{35}
 &= q_{zw}^r [x^r t^r]\,
   D_{az,bw}(x)D_{bz,aw}(t)Q(x+t)^{2r}.
\end{aligned} \tag{1}
$$

其中 $x,t$ 各有四个变量，$y$ 仅有 $a,z,w$，$v$ 仅有 $b,z,w$。每个 $J_r$ 还能换成

$$
 \operatorname{CT}_{u,v_0}
 \big[(1+u+v_0)(C+A/u+B/v_0)\big]^r .
$$

故 (1) 均为十二变量的单个 Laurent 多项式幂的常数项，各有一个冗余的共同放缩。这个表达式把十二条独立边对应的森林多项式换成小因子乘积。

## 推导

以 $E$ 为公共内点，记 $x\cdot E=\sum_i x_i q_{iE}$。一个单星接 $E$ 和另外三个端点，其配对多项式为

$$
 (r!)^2[y^r]Q(y)^r(y\cdot E)^r .
$$

这由两个多项式定理立即给出。连接 $E$ 和四端的两点块相应为

$$
 \frac{(r!)^6}{(2r)!}[x^r] D_{ij,kl}(x)(x\cdot E)^{2r}.
$$

事实上 $D$ 中固定边向量 $n$、$|n|=r$ 的系数，在保留 $q^n$ 后恰为 $(r!)/n!$ 乘 $S_r(n_{ij},n_{kl})$。将某些 $ij,kl$ 边选入 $J_r$ 的前两项，其余选入 $Q$，按选出的数量分组即得。另一个幂贡献 $(2r)!/\prod_i(r-d_i(n))!$，恢复[两点公式](wick.md)。

对 $E$ 作最后的配对，有

$$
 \mathcal W_E \prod_\nu(x_\nu\cdot E)^{s_\nu}
 =
 \frac{\prod_\nu s_\nu!}{(2r)!}
 [\prod_\nu \lambda_\nu^{s_\nu}]
 Q\left(\sum_\nu\lambda_\nu x_\nu\right)^{2r},
 \qquad \sum_\nu s_\nu=4r .
$$

这是极化的无自环配对公式。乘上前两类因子后，各组总次数已被外部的 $[x_\nu^r]$ 固定，故可去掉 $\lambda$ 并置一。阶乘相乘即得 (1)。

## 仅保留第三条边

若 $q_{ab}=0$，第二图去掉直接 $zw$ 束之后，按端点度数，内部再出现 $zw$ 的次数也为零。可把其中的 $q_{zw}$ 置零。取 $q_{az}=X$，其余非零权置一。定义

$$
 B(P)=\begin{pmatrix}1&0\\P&1\\0&1\end{pmatrix},\qquad
 \mathcal H_X(P,Q_0)=
 f_r\left(B(P)\begin{pmatrix}X&1\\1&1\end{pmatrix} B(Q_0)^{\mathsf T}\right).
$$

则用[三角消元](face.md)的另一种分组，

$$
 \frac{R_{35}}{(r!)^{10}}
 =[P^r Q_0^r]\,
 \mathcal H_X(P,Q_0)\,
 J_r(P,Q_0,1+P+Q_0+X P Q_0). \tag{2}
$$

这里将 $a,b$ 列成左端，$z,w$ 列成右端。先消去 $bz,aw$ 两点块。其内部边数向量对应 $r$ 条左至右的边，其中 $aw,bz$ 为 $S_r$ 的两个参数。用 $P,Q_0$ 记录 $a,z$ 的已用端口，剩下对 $E$ 的端口由 $[P^r Q_0^r]$ 补足。两点块给出 $(r!)^4$ 倍的 $J_r$ 及 $(q_{bE}+Pq_{aE})^r(q_{wE}+Q_0 q_{zE})^r$。余下三角各接一组左端和一组右端，用[三点公式](triangle.md)即得 $(r!)^6\mathcal H_X$。

式 (2) 把[交换定理](gate-proof.md)式 (3) 中的单个四项式幂换成带额外两层选择的 $J_r$。已有定理不能直接给出这个新增权重下的比较。
