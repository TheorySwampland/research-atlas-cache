# 两站虚源在任意图上的全阶曲率与任意实背景

**续接说明**　[c4-09 的正虚窗 (1)–(4)](../../20261211-ising-c4-09/tube.md)已给一般非负方向的无零管及 Hessian 比较，另有[有号管](../../20261211-ising-c4-09/signed.md)。此处的逐阶式 (1) 保留两站前提。

固定任意有限铁磁 Ising 图，零场自旋期望 $E$，允许隐藏站。$a,b$ 为两站，$\rho=E\sigma_a\sigma_b$，$v=p{\bf1}_a+q{\bf1}_b$，$p,q\ge0$。其余实方向 $u$ 可以在**全图有任意符号**。写
$$
     M(w)=E e^{i\sigma(w)},\qquad
     C(t)=-D^2\log M(tv) ,
$$
Hessian 在全部站场中取，$G=C(0)$。仅用 [Ding–Song–Sun 推论 1.3][dss]，适用性同[实场稿 (1)](../response/neutral.md)。以下为本端有限图推导，未作独立复核。

## 结论

对所有 $k\ge1$，
$$
    [t^{2k}]C(t)\succeq0,\quad\text{即}\quad
    (-1)^k\kappa_{2k+2}\big(\sigma(v)^{[2k]},\sigma(u),\sigma(u)\big)
                                                                \ge0 . \tag{1}
$$
因此沿首根之前整个实区间 $C(t)\succeq G$。这给[六阶混合反例](curvature.md)后半的重复方向问题一个非平凡特例。同一窗 $v$ 限于两站，但探测 Hessian 的 $u$ 没有支撑限制。

另设 $0\le x,y<\pi/2$，$\rho\tan x\tan y<1$。对任意实背景 $h$，
$$
 \boxed{\quad
  \left|E_h e^{i(x\sigma_a+y\sigma_b)}\right|
                             \ge M(x{\bf1}_a+y{\bf1}_b)>0 .\quad}   \tag{2}
$$
左边的角也可分别改号。特别是相同两站正窗在有号实背景下的整函数，距实磁轴的无零带宽度至少是零场首根。没有通过 (2) 直接比较任意多站虚源。

## 实背景

记 $A=E_h\sigma_a$，$B=E_h\sigma_b$，$r=\operatorname{Cov}_h(\sigma_a,\sigma_b)$，则 $0\le r\le\rho$ 由 FKG 和上述实场定理。除以 $\cos x\cos y$ 后，左边为
$$
 \left|(1+i A X)(1+i B Y)-r XY\right|,
 \qquad X=\pm\tan x,\quad Y=\pm\tan y .
$$
乘积模至少一，三角不等式给出 (2)。无零带结论将一般单变量复参数的实磁场部分并入 $h$，纯虚部分取 $\pm(x,y)$。$M(tv)=\cos(tp)\cos(tq)(1-\rho\tan(tp)\tan(tq))$，连续到余弦的首个零点，由此读出首根前的确切范围。

## 全图矩阵的分解

置 $A=\tan(tp),B=\tan(tq)$，$\delta=1-\rho AB$，$g_i=G{\bf1}_i$。令 $H$ 的矩阵元为 $-\kappa_4(\sigma_a,\sigma_b,\sigma_i,\sigma_j)$，则 $H\succeq0$。这是[固定一对标记][pair]使用的论证，对任意实方向，背景下的两站协方差在零处极大。用
$$
      E_{itv}\sigma_j=i(A g_a+B g_b)_j/\delta,\qquad
      E_{itv}\sigma_i\sigma_j=G_{ij}
                -\frac{AB}{\delta}\operatorname{Cov}_0(\sigma_i\sigma_j,
                                                          \sigma_a\sigma_b)
$$
得精确恒等式
$$
 C(t)-G=\frac{AB}{\delta}H+
  (g_a,g_b)\frac1{\delta^2}
       \begin{pmatrix} A^2&\rho A^2B^2\\ \rho A^2B^2&B^2\end{pmatrix}
                           (g_a,g_b)^{\mathsf T}.                  \tag{3}
$$
第一项的每个偶阶系数半正定。第二项对固定 $t$ 在首根之前显然半正定，但逐阶还须证明。展开 $(1-\rho AB)^{-2}$，对每个 $n\ge1$ 取出 $\rho^n$ 得
$$
 \begin{pmatrix}
     (n+1)A^{n+2}B^n & n A^{n+1}B^{n+1}\\
     n A^{n+1}B^{n+1} & (n+1)A^n B^{n+2}
 \end{pmatrix}.                                                     \tag{4}
$$
$n=0$ 是非负系数的对角项。

## 正切幂的系数不等式

对 $T(z)=\tan(\sqrt z)/\sqrt z$ 写 $c_{n,j}=[z^j]T(z)^n$。有
$$
             c_{n+1,j}^2\le \frac{n+1}{n} c_{n,j}c_{n+2,j}
                          \qquad (n\ge1,\ j\ge0).                  \tag{5}
$$
事实上 $R=1-1/T$ 的常数项为零、其余项非负。可由 $\cot$ 的部分分式，也可直接由 $2zR'=z-R+R^2$ 归纳。故
$$
      c_{n,j}=\sum_{l=0}^j [z^j]R^l\,\binom{n+l-1}{l}.
$$
每个二项式的相邻三项中，中间项平方与两端积之比为 $(n+1)(n+l)/(n(n+l+1))$，应用 Cauchy–Schwarz 即得 (5)。

在 (4) 中分别固定 $A$ 与 $B$ 去掉最低幂后的多余次数为 $2j,2l$。它们的总最低次都是 $2n+2$。矩阵两条对角线的相应项各有 $n+1$ 因子，非对角项带 $n$。按 (5) 各用一次，$n^2 c_{n+1,j}^2 c_{n+1,l}^2$ 不超过 $(n+1)^2 c_{n,j}c_{n+2,j} c_{n,l}c_{n+2,l}$，而 $p,q$ 的幂次在行列式两项完全一致。因此每个这样的矩阵都半正定。在固定总次求和即证 (1)。$p q=0$ 可用连续性，$a=b$ 只读单站。

## 适用边界

有限支撑的实背景与两站虚源可随自由耗尽传到无限格。两站在连续场上没有非退化的磁窗意义。尝试把 (3) 中的 $g_a,g_b$ 换成两个延展窗响应，分子会多出这些窗内的高阶自相关，本页没有作这种替换。

[dss]: https://arxiv.org/pdf/2107.09243#page=2
[pair]: ../../20261211-tangent-uniqueness/rigidity/pair.md
