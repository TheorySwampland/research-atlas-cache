# 三个磁角与全图法向的逆二点配对

任意有限正键连通、耦合有限的零场自由二体铁磁 Ising 图。采用 01 端[逆二点法向 (1)–(4)](../../20261211-c4-01-dilation-order/walk/normal.md)与 t13s [固定前两标的四点半正定性](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)。后者只需 Ding–Song–Sun 任意实场下协方差逐项不超过零场。以下为条件推导。01 端[三站首根对偶](../../20261211-c4-01-dilation-order/polar/triple.md)也允许全图测试，该页控制单个法向与首根的配对。此处处理所有根导数的平方和。

## 结论

设 $S=\{1,2,3\}$ 是图上任意三站。$G$ 是全图零场二点矩阵。任意两个实角向量 $u,v$ 都只支在 $S$ 内，且 $M(u)=M(v)=0$，$M(w)=E\cos(\sigma(w))$。则在**全图**中，两个正取向法向在 $G^{-1}$ 下内积严格正。具体归一化见 (2)，有
$$
              \boxed{\quad x(u)^\top G^{-1} x(v)\ge1 .\quad}         \tag{1}
$$
因此对任意非负非零 $p$ 支在至多三站上、任何实窗 $h$ 可读全图，01 端[逐根收缩 (8)](../../20261211-c4-01-dilation-order/walk/ray.md)成立，除 $h$ 正比于 $p$（比例可任意实数）外不等式严格。这里只对两角的支撑之并至多三站使用 (1)。两站以下的图可直接用树图。一般大图上的任意两枚法向不一定满足正性，见 01 端[完全二分反例](../../20261211-c4-01-dilation-order/walk/normal.md#完全二分图上的失效)。

## 星与法向

按三个指标的各循环置换 $(i,j,k)$ 记
$$
 r_i=\sqrt{G_{ij}G_{ik}/G_{jk}}\in(0,1],\quad
 a_i=(1-r_i^2)/r_i^2,\quad R=r_1 r_2 r_3,\quad
           \delta=1+\sum_i a_i^{-1}.
$$
范围由 GKS，至多一枚 $r_i=1$，这时取 $\delta=\infty$。可见三站的零场边际就是星图三叶的边际，三条边的双曲正切为 $r_i$。这是因为两两二点和翻号对称确定三站律。$r_i=1$ 时认同该叶和星心。给定角 $u$，写
$$
   \cos u_i+i r_i\sin u_i=D_i e^{i\phi_i},\qquad
       s_i=\sin\phi_i,\quad \Phi=\sum_i\phi_i,\quad D_i>0 .
$$
$M(u)=(\prod_i D_i)\cos\Phi$，故在根上 $\cos\Phi=0$。定义
$$
         d(u)=\sin\Phi\prod_i D_i,\qquad
         x(u)=\frac{E[\sigma\sin(\sigma(u))]}{d(u)},\qquad
         z=\frac{s_1s_2s_3}{\sin\Phi}.                               \tag{2}
$$
$d(u)$ 是辅助星心上的未归一法向分量，可以为负。可见三站上
$$
     x_i(u)=r_i/D_i^2=r_i+\frac{1-r_i^2}{r_i}s_i^2,\qquad
                 \sum_i s_i^2=1-2z .                                \tag{3}
$$
第一式对星图余弦取导。第二式由 $\Phi=\pi/2\bmod\pi$ 的三角恒等式，也可将 $s_3$ 换成 $\sin\Phi\cos(\phi_1+\phi_2)$ 后展开。法向在三站上皆正，故按[环面法向](../../20261211-ising-c4-09/deform/modulus.md#预备)在全图皆正。另有不通过星图求全图取值的恒等式
$$
       x(u)=\sum_{i=1}^3\frac{s_i^2}{r_i}G_{\cdot i}
                 +\frac zR U_{\cdot123},\qquad
       U_{j123}=-\kappa_4(\sigma_j,\sigma_1,\sigma_2,\sigma_3).      \tag{4}
$$
确实在 $\sin(\sigma(u))$ 中三自旋积的系数为 $-\prod_i\sin u_i$。按四点定义拆去三个二点乘积后，$G_{\cdot i}$ 的系数为 $s_i\cos(\Phi-\phi_i)/(r_i\sin\Phi)=s_i^2/r_i$。这里 $z$ 可正可负，不能从 (4) 略去相反号的项。

## 可见与隐藏方向

在 $L^2$ 中记 $\mathcal H$ 为全图一次自旋张成，$\mathcal V$ 为可见三站一次张成，$\mathcal W=\mathcal H\ominus\mathcal V$。置
$$
                  T=\sigma_1\sigma_2\sigma_3,\qquad
                  b=\|\operatorname{proj}_{\mathcal W} T\|_2 .
$$
对第二个角 $v$ 用 $t_i,z'$ 替换 $s_i,z$。则
$$
 \boxed{\quad x(u)^\top G^{-1}x(v)=
    1+\sum_i a_i s_i^2 t_i^2+
                      \left(\frac{b^2}{R^2}-\frac4\delta\right)zz'.\quad} \tag{5}
$$
事实上左边就是两个归一正弦在 $\mathcal H$ 上投影的内积。隐藏方向只剩投影后的 $T$，贡献为 $b^2zz'/R^2$。可见部分在星图中计算。加上星心一坐标，按[树上逆二点 (4)](../../20261211-c4-01-dilation-order/walk/normal.md)，给两枚星心分量均置一时内积为
$$
           1+\sum_i\frac{(x_i(u)-r_i)(x_i(v)-r_i)}{1-r_i^2}
                       =1+\sum_i a_i s_i^2t_i^2 .
$$
当 $r_i<1$ 全部成立，消去星心只需对这份逆矩阵作一次 Schur 补。星心对角元为 $\delta$，星心行作用于第一向量得 $1-\sum_i s_i^2=2z$，第二向量同理。故减去 $4zz'/\delta$。有一枚 $r_i=1$ 时星心已是可见站，略去对应边且无需减项。

## 由两站 Schur 补控制同一隐藏方向

对任一对 $i\ne j$ 有
$$
                   \boxed{\quad b^2/R^2\le2\sqrt{a_i a_j}.\quad}    \tag{6}
$$
只证 $i=1,j=2$。设 $g=G_{12}$，$p=G_{13},q=G_{23}$。对 $A,B\in\mathcal H$，
$$
               L(A,B)=-\kappa_4(\sigma_1,\sigma_2,A,B)
$$
半正定，因为沿任意实场方向的两站截断二点在零场有全局最大值。取任一 $\mathcal W$ 中的单位向量 $Y$。若此空间为零则已足够。由正交性，
$$
   L(Y,\sigma_i)=0\quad(i=1,2),\qquad
   L(Y,\sigma_3)=-E[YT],\qquad
   L(Y,Y)=g-E[Y^2\sigma_1\sigma_2]\le1+g.
$$
在三个可见站上，$L_{\{1,2\},\{1,2\}}=2g G_{\{1,2\},\{1,2\}}$，第三列前两项是 $2g(p,q)^\top$，第三对角为 $2p q$。消去第一、二站后，第三对角为
$$
  2p q-2g\frac{p^2+q^2-2g p q}{1-g^2}
    =\frac{2(p-gq)(q-gp)}{1-g^2}.
$$
第三标与 $Y$ 的混合项不变。Cauchy 给
$$
  |E[YT]|^2\le \frac{2(p-gq)(q-gp)}{1-g}
       = 2r_1 r_2 r_3^2\,\frac{(1-r_1^2)(1-r_2^2)}{1-r_1r_2}.
$$
由 $(1-r_1r_2)^2\ge(1-r_1^2)(1-r_2^2)$，除以 $R^2$ 再取上确界即得 (6)。

## 完成配对

令 $w_i=|s_i t_i|$，故 $\prod_i w_i=|zz'|$，且 $w_i\le1$。若 $zz'<0$，(6) 和
$$
     \sum_i a_i w_i^2 \ge 2\sqrt{a_1 a_2}\,w_1 w_2
                           \ge 2\sqrt{a_1 a_2}\,|zz'|
$$
给 (5) 至少一。若 $zz'\ge0$ 且 $\delta<\infty$，Cauchy 和算术几何平均给
$$
     \sum_i a_i w_i^2\ge \frac{(\sum_i w_i)^2}{\delta-1}
                  \ge\frac{9|zz'|^{2/3}}{\delta-1}
                  \ge \frac{4|zz'|}{\delta}.
$$
$\delta=\infty$ 时该负项为零。这证明 (1)，进而由 01 端[充分符号](../../20261211-c4-01-dilation-order/walk/normal.md#充分的符号与树)得所述收缩。
