# 磁矩速度的阶数

本端 ising-c4-01。候选。沿用[平衡稿 (P)、(3)–(6)][balance]、[整函数稿 (2)][root]及各自上游。在碰撞积分中将最近邻图按连通分量计数，把磁阶常数收紧到与原格磁矩同一上盖。

## 结论

用[整函数稿][root]的 $M_{\mathbf f},H,N,\beta$，特别是 $1/2<\beta<3/4$，$n\ge2$。有
$$
    \boxed{\quad
         |M_{\mathbf f}|\le C^n n^{\beta n/3}\prod_i N(f_i),\qquad
         |\dot M_{\mathbf f}|\le H(X) C^n n^{\beta n/3}\prod_i N(f_i).
      \quad}                                                        \tag{1}
$$
第一式对三维原格本身也成立，使用高斯参考窗的标准差为单位、$R\ge1$，中心采样时将 $N$ 换为 $\sup_x(1+|x|)^6|f(x)|$ 即可。第二式在实际切线上使用。原格第一式只需[滑动幂][power]和[全正臂][arm]。

## 计数

按[整函数稿 (2)][root]，在 $\prod_i w_i(x_i)d^3x_i$ 下估计
$$
             d^{-\beta-\rho}\prod_i d_i^{-\beta},\qquad
       w_i(x)=(1+|x|)^\rho|f_i(x)|,\quad
       d_i=1\wedge\min_{j\ne i}|x_i-x_j|,\quad d=\min_i d_i .
$$
$0<\rho<3-3\beta$。取 $r=n^{-1/3}$，先付 $r^{-n\beta-\beta-\rho}$。只须对 $d_i<r$ 的顶点保留 $(r/d_i)^\beta$，另有至多一枚顶点多付 $(r/d_i)^{\beta+\rho}$，指定它至多 $n+1$ 种选择。

每枚保留顶点都指向一枚保留顶点。距离平局是零测集，所以每个大小 $m\ge2$ 的连通分量删除互指重复边后是树，可能的有向图至多 $m^m$ 种。对一张这样的图，只保留树边长小于 $r$ 的限制。边上总幂不超过 $3\beta+\rho<3$，故从叶起每条边积分至多付 $C r^3$ 乘被积顶点 $\|w_i\|_\infty$。最后的根及未保留顶点各付 $\|w_i\|_1$。

令每种大小的分量数为 $c_m$，$k=\sum m c_m\le n$。顶点分块有 $n!/((n-k)!\prod_m (m!)^{c_m}c_m!)$ 种选择。因此除去 $\prod_i N(f_i)$ 后，该项的积分至多
$$
       \frac{n!}{(n-k)!}\prod_{m\ge2}
         \frac{1}{c_m!}\left(\frac{m^m}{m!}(Cr^3)^{m-1}\right)^{c_m}
          \ \le\ C_1^n \prod_{m\ge2}\frac{n^{c_m}}{c_m!}.
$$
对所有分量表求和，末项中的乘积之和至多
$$
          2^n \exp\left(n\sum_{m\ge2}2^{-m}\right)=2^n e^{n/2}.
$$
把额外的固定多项式费用吸收到 $C^n$，这给出 (1) 第二式。不含迹时去掉 $d^{-\beta-\rho}$ 即给第一式。

## 原格和实际读数

设 $a_i\in\mathbb Z^3$，令 $D_i=1\wedge R^{-1}\max(1,\min_{j\ne i}|a_i-a_j|)$。各个 $R D_i$ 大于固定常数的站投到半径为 $R D_i$ 的小固定倍数的盒边，盒子可取两两不相邻，给定外自旋后各自独立。按全正臂和滑动幂，归一为 $\sigma_{a_i}/g(R)$ 后条件均值至多 $C D_i^{-\beta}$。其余站含重合站直接用 $1/g(R)\le C R^\beta$。于是任一原格磁矩的绝对值由 $C^n\prod D_i^{-\beta}$ 上盖。把每个 $a_i/R$ 独立均匀摊到边长 $1/R$ 的格胞，所得 $d_i\le C D_i$。用上面的积分界，再以 $R^3g(R)$ 与原格参考标准差的可比性即得所述版本。中心采样的权可由对应上确界乘 $C(1+|x|)^{-6}$ 支付。

因此对整函数 $B$，若 $|B(z)|\le C_B\exp(C_B |z|^p)$，$0<p<3/\beta$，包括任意有限型的四阶整函数，则 $E B(X(f)/\sqrt{V_X(f)})$ 的数值及其沿流微分都可由 Taylor 多项式逼近，$V_X(f)=E X(f)^2>0$。速度误差由 $o(1)H(X)$ 上盖，$f$ 在任意固定非负非零实窗的小复邻域时一致成立。的确 Cauchy 估计给 $|[z^n]B|\le C^n n^{-n/p}$，分母复化使用双线性方差在该邻域的解析平方根。由 (1) 的偶阶界与 Cauchy–Schwarz 也有绝对矩上盖，保证函数期望与展开一致。在[整函数稿 (1)][root]中，允许把这样的读数纳入任意有限 $C^1$ 组合。原格固定窗也有一致可积性。

## 用途

本估计直接处理 $\cos(t x)$、$\cosh(t x)$、$e^{-a x^2}$、$e^{-a x^4}$ 等检测函数。对 $t$ 的高频衰减另需利用条件独立，单由 (1) 逐项求绝对值不能得到。本文不主张 (1) 的磁阶指数在实际切线上最优。

[balance]: balance.md
[root]: root.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[arm]: ../../20261211-tangent-uniqueness/core/wired.md
