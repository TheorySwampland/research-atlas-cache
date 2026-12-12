# 离得很远的各圈之间，二点沿半径的乘法估计

ising-max-04（t180），Lacia。候选。接[分段 (1)–(3)](product.md)（1821504f）、[局部比 (3)](harnack.md)（6fa2cc58）、01 [跨壳 (1)](../../20261211-c4-01-dilation-order/rank/decay.md)（be4ad611）。09 [标尺 (4)](../../20261211-ising-c4-09/projection/scale.md)（ce6d9a5b）用了下文的衰减估计，这里对任意有余量的表书写。本组要证明两个内标传到两枚外标时，即使源充满所有中间层，二点比的影响也趋于一致。

## 标的单位

取题定三维最近邻单位耦合、精确临界、零场无限体积自由态的实际磁切线任意正倍数，$v\ge0$ 为任意有界紧支体窗，$F(v)\le1-d$，$0<d<1$。记 $g(r)$ 为二点根，$h_i=D_i J$，$\Gamma_{ij}=-D_iD_j\log M$。除特别注明外，常数允许读 $d$。最大范数下定中心 $o$，设
$$
 \begin{aligned}
 b_i(r)&=h_i(v|_{Q_r(i)}),\qquad H(r)=b_o(r),\\
 e(r,s)&=\frac{g(s)H(s)}{g(r)H(r)}\qquad (s\ge r).
 \end{aligned}
$$
给位于 $Q_{2r}(o)\setminus Q_r(o)$ 的点 $i$ 赋半径 $r_i=r$ 和因子 $m_i=g(r)b_i(r)$。最内点 $x\in Q_{r_0}(o)$ 可直接取 $r_x=r_0$。每个外点 $z$ 用自己的半径 $r_z=|z-o|$。一组标均按半径排列时，写 $\widetilde\Gamma_{ij}=\Gamma_{ij}/(m_i m_j)$，亦可给高阶导数按每一标除相应的 $m$。有某个 $\rho>0$ 使
$$
 \boxed{\begin{aligned}
      &e(r,s)\le C(r/s)^\rho,\qquad e(r,t)=e(r,s)e(s,t)
                                                       &&(r\le s\le t),\\
      &\widetilde\Gamma_{ij}\asymp e(r_i,r_j)
                                                       &&(r_j\ge8r_i).
 \end{aligned}}                                                     \tag{1}
$$
后一式在 $r_i,r_j$ 可比时，只要两点距离也与它们可比就成立。记号 $b_i(r)$ 与 $g(r)$ 在预置倍率下都只变有界因子。

分段 (3) 给 $H(s)/H(r)\asymp h_o(B)$，$B=v|_{Q_s(o)\setminus Q_r(o)}$。取 $Q_{r/4}(o)$ 一枚均匀体概率除以 $g(r)$，半径 $3s$ 处半宽 $s/4$ 的一枚均匀体概率除以 $g(s)$，两份 $F$ 都有共同上盖。按分段 (1)，在 $B$ 上二者的 $\Gamma$ 至少为 $c g(s) h_o(B)/g(r)$，用的是空内盒中心响应的互比及外点的响应至少一。01 跨壳 (1) 给衰减；近倍率用一层比较即可。第二行用分段 (1) 后，只须 $b_i(r_j)/b_i(r_i)\asymp H(r_j)/H(r_i)$。在 $v|_{Q_{5r_j}(o)}$ 上对 $i,o$ 用局部比 (3) 第二行，分别用 $r_i$ 截断。若 $i$ 是最内点而实际距离较短，可经同一枚半径 $3r_i$ 的辅助点比较。用一层比较换固定倍半径即得。

## 中间标的两份比值

最内点 $x$ 和远标 $z$ 之间插入间隔至少八倍的中间标 $i,j$，同样离开两端。定义
$$
       A^{xz}_i=\frac{\Gamma_{xi}\Gamma_{iz}}{\Gamma_{xz}},
           \qquad K^{xz}_{ij}
                   =\frac{\Gamma_{xz}\Gamma_{ij}}
                           {\Gamma_{xj}\Gamma_{iz}}
                                      \quad(r_i<r_j).
$$
有
$$
       A^{xz}_i\asymp m_i^2,\qquad c\le K^{xz}_{ij}\le C,\qquad
                   0\le D_i\log\Gamma_{xz}\le2\sqrt{A^{xz}_i}.     \tag{2}
$$
这是 (1) 和 01 [删根 (3)–(4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。同一公式也给任意三点在 $|x-i|\asymp r$、$|x-z|,|z-i|\ge c_0 r$ 时
$$
         D_i\log\Gamma_{xz}\le C_{c_0} g(r)b_i(r).                 \tag{3}
$$
用分段 (1) 付 $\Gamma_{xi}$，局部比 (3) 付 $\Gamma_{iz}/\Gamma_{xz}$。

## 一张质量很小的环带

设中心任意，$0<r<L$，$r/L$ 充分小，$x,y\in Q_{r/4}$，$z,w$ 均在 $Q_{2L}$ 外。令 $\mathcal I$ 为覆盖 $Q_L\setminus Q_r$ 的同心二幂圈，以 $r$ 起步，最末圈截短到 $L$。有 $\gamma,\theta>0$，
$$
    \boxed{\quad
       \left|\log\frac{\Gamma_{xz}\Gamma_{yw}}
                         {\Gamma_{xw}\Gamma_{yz}}\right|
          \le C (r/L)^\gamma+C\sum_{E\in\mathcal I}
                                      [g(r_E)v(E)]^\theta .
    \quad}                                                         \tag{4}
$$
$r_E$ 为该圈内半径。沿直线删去该带。按 (3) 和 09 [边层 (3)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0），各圈代价至多
$$
          C g(r_E)D_{v|_E} J(v|_{Q_{8r_E}})
                                \le C'[g(r_E)v(E)]^\theta .
$$
删后按 09 [小球 (2)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）第二行，把内窗称 $b$，外窗称 $A$，有
$$
         \frac{\Gamma_{xz}(A+b)}{h_x(A+b)}
             =\frac{\Gamma_{oz}(A)}{h_o(A)}
                          \left[1+O\big((r/L)^\gamma\big)\right] .
$$
取点方向由固定小体标缩到点，空内窗可用从零开始的版本。四式相消即得 (4)。这里的一张带可以是任意两半径间的子段。
