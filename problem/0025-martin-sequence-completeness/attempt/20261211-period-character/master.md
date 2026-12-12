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

## 两组各四个变量的同一取系数问题

设 $t^{(-i)}$ 为把 $t_i$ 改为零所得的向量。定义

$$
 \begin{aligned}
 U &= q_{aw}q_{bw}t_a t_b t_w/t_z,\qquad
 V = q_{az}q_{bz}t_a t_b t_z/t_w,\\
 T &= q_{zw}Q(t)+(q_{az}q_{bw}+q_{aw}q_{bz}-q_{ab}q_{zw})t_a t_b,\\
 D_*(t)&=J_r\left(U,V,\frac{Q(t^{(-b)})Q(t^{(-a)})}{t_z t_w}\right)
        =J_r(U,V,U+V+T).
 \end{aligned}
$$

设 $\mathcal B(P,R)=[x^rt^r]P(x)R(t)Q(x+t)^{2r}$，两组变量各四个，允许负指数。则 (1) 的两个右端分别是

$$
 \mathcal B(D_{ab,zw},D_*),\qquad
 q_{zw}^r \mathcal B(D_{az,bw},D_{bz,aw}). \tag{3}
$$

**第一式的证明。** 对 $i=z,w$ 把 $y_i,v_i$ 合并成 $t_i=y_i+v_i$，另保留 $p=y_z/v_z,\ q=y_w/v_w$。令 $t_a=y_a,t_b=v_b$。在常数项中有

$$
 \frac{Q(y)}{y_z y_w}=A+B/p+C/q,\qquad
 \frac{Q(v)}{v_z v_w}=D+Ep+Fq ,
$$

这里 $B=q_{aw}t_a/t_z,C=q_{az}t_a/t_w,A=q_{zw}+B+C$，以及 $E=q_{bw}t_b/t_z,F=q_{bz}t_b/t_w,D=q_{zw}+E+F$。提取 $y_z^r v_z^r y_w^r v_w^r$ 时这两个分母已经用掉。两个新比值的常数项正是

$$
 \operatorname{CT}_{p,q}(A+B/p+C/q)^r(D+Ep+Fq)^r
 =J_r(AD,BE,CF).
$$

为取 $t_z^r t_w^r$ 而在被提取式中补进 $(t_z t_w)^r$，就得到 $D_*$。此换元仅涉及有限常数项。对原单项式 $y_i^c v_i^d$，先取 $t_i$ 的常数项要求 $c+d=0$，此时 $(1+y_i/v_i)^{-c-d}=1$，再对比值取常数项恰要求 $c=d=0$。第二式沿用 (1)。

还可统一展开两个式子中出现的全部 $J_r$。有

$$
 J_r(U,V,U+V+T)
 =
 \sum_{2p+d\le r}
 \frac{r!}{p!^2 d!(r-2p-d)!}
 \binom{2r-2p-d}{r-2p}
 (UV)^p (U+V)^{r-2p-d}T^d. \tag{4}
$$

事实上在 $J_r$ 中固定前两个参数的总次数 $i$，对应的二项方和为
$\sum_p\binom i{2p}\binom{2p}p(UV)^p(U+V)^{i-2p}$，这由 $(1+x)^i(U+V/x)^i$ 取常数项即得。再取 $T^d$，对剩余的 $i$ 用
$\sum_i \binom ri\binom{r-2p-d}{i-2p}=\binom{2r-2p-d}{r-2p}$ 即得 (4)。

式 (3) 只是同一双线性型下的两个表达式。$D_*$ 中出现负幂，故不能把它当作另一个普通两点块直接交换。
