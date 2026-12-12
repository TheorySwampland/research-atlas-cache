# 真实场、平方泡与四点上界

沿用[正场稿](positive-field.md)的记号。在临界全格取
$$
 S(h)=m(h)/h,\qquad I(h)=m(h)^3/h
$$
并用 $u_R\asymp S(h)$ 配准小正场 $h$ 与半径 $R$。以下的常数可依配准区间。先记录不需额外假设的方向，再说明[二次自旋观测稿](../quadratic/reduction.md)的一种应用。其一般图猜测还没有证明。

## 无条件的双侧预算

有
$$
             c J_R\le I(h)\le C B_R,\qquad
             c\le h/b_R\le C\sqrt{w_R}.                            \tag{1}
$$

先证 $S(h)\asymp u_R$ 下 $h\ge c b_R$。取充分大的固定 $A$，使 $u_{AR}\ge C_1 S(h)$，其中 $C_1$ 可任意预定。这用全尺度滑动下增益。由[正场稿 (1)](positive-field.md)，$S(b_{AR})\gtrsim u_{AR}$，故常数选好后有 $S(b_{AR})>S(h)$，而 $S$ 非增。于是 $h\ge b_{AR}\gtrsim_A b_R$。写 $t=h/b_R$，则 $m(h)/\sqrt{v_R}\asymp t$，同一个正场上界给 $t\lesssim w_R^{1/3}t^{1/3}+t^{1/5}$，这证最后一式。又 $I(h)=h^2 S(h)^3\asymp t^2 J_R$，得第一式。$S$ 连续且趋于无穷，所有足够大宽度均可按等式配准。

## 足够用的单个四点上界

固定一枚非负、非零 $f\in C_c^\infty(\mathbb R^3)$，$0\le f\le1$，以 $Y_R=\sum_i f(i/R)\sigma_i$ 作单个试验。考虑假设
$$
                     -\kappa_4(Y_R)\le C_f R^3 u_R^4/B_R            \tag{2}
$$
对所有充分大二幂半径成立。这与子列稿的[四点下界](../../20261211-critical-magnetic-path/paper/field.tex)同阶。在 (2) 下，对任一按上文配准的 $h,R$，
$$
                   I(h)\asymp B_R .                                \tag{3}
$$

确实，在源窗内部取足够大的固定比例小立方得 $V_R=\operatorname{Var}Y_R\gtrsim_f R^3u_R$。正源 Lee–Yang 乘积逐项使用 $1/(1+x)\ge 1-x$，再用 GKS 给
$$
 m(h)\sum f(i/R)\ \ge\ \partial_h\log E e^{hY_R}
 \ \ge\ hV_R + \frac{h^3}6\kappa_4(Y_R).
$$
可以先在有限自由图用正场方向的 [Lee–Yang 定理](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf)与偶整函数配对分解，再固定窗耗尽。于是 $S(h)\ge c u_R-C h^2 u_R^4/B_R$。为使左侧至多正项的一半，在该步改取大固定倍数后上调到最近二幂，选取方法与 (1) 同。此次数量都只变化常数倍，$B$ 的固定倍比较来自 $B_{2R}-B_R\lesssim J_R\lesssim B_R$。这给 $h^2 S(h)^3\gtrsim B_R$，即 (3)。

特别地，若 (2) 成立，$0<h\le H\le h_0$ 时
$$
                   m(H)/m(h)\le C(H/h)^{1/3}.                     \tag{4}
$$
按 $u_R\ge S(h)$ 首个二幂取宽度，$S$ 非增而 $B_R$ 非减，所以 $I(H)\lesssim I(h)$。(4) 与需要的[严格幂增益](../core/response.md)还差一个严格指数。由 (3) 和[双层压强的一致比较](../core/bilayer.md)，取 $\lambda=h/m(h)$ 亦有
$$
                 F(\lambda)\asymp P(h),\qquad
                 F'_\pm(\lambda)\asymp m(h)^2.                    \tag{5}
$$
在这里 $P(h)\asymp h m(h)$ 用了磁化的凹性。反过来，(5) 中任何一条比较的上界均足以给出 (3)。这些是关于真实压力的有条件结论。

## 二次观测猜测如何推出 (2)

为方便核验，只假设比[二次观测猜测](../quadratic/reduction.md)弱的一个方向。$\Lambda$ 为自由耗尽盒，$G_\Lambda$ 为零场二点，$B^\Lambda_{ij}=G_\Lambda(i,j)^2$。设 $f_R(i)=f(i/R)$，$p_\Lambda=(G_\Lambda f_R)^2$ 逐点平方。所需假设为
$$
 -\kappa_{4,\Lambda}(Y_R)\le C\langle p_\Lambda,(B^\Lambda)^{-1}p_\Lambda\rangle.
                                                                    \tag{6}
$$
全矩阵猜测对 $f_R\otimes f_R$ 使用时常数为 2，若指标只含不同点，则补回对角时左右两边加入的项相同。这里也可仅要求在每个固定 $R$ 任意大的盒上成立。

先将 $B^\Lambda$ 以恒等阵延拓到余集。其谱下界一致为某个 $c>0$，因为 $G_\Lambda\succeq c I$ 由一奇一偶的条件独立单站方差给出，且 $(G_\Lambda-cI)\circ G_\Lambda\succeq0$。写 $g$ 为全格 $G$ 的 Fourier 密度，$b=g*g$，卷积及下文积分取归一 Haar 测度。$G^2\in\ell^2$ 由 $G(z)\lesssim (1+|z|)^{-1}$ 得到，故 $b\in L^2$ 且 $b\gtrsim1$。全格取正自伴 Fourier 乘子 $B$，符号为 $b$。在每个有限支撑向量 $v$ 上，$B^\Lambda v\to Bv$ 于 $\ell^2$，只需逐列用 $G^2$ 支配。因三角多项式在 $L^2(b^2\,dk)$ 稠密，$Bv$ 的这批值在 $\ell^2$ 稠密。于是 $(B^\Lambda)^{-1}Bv\to v$ 及逆的一致有界性给出逆的强收敛。固定 $R$ 时 $p_\Lambda$ 也由 $p=(G f_R)^2\in\ell^2$ 支配而强收敛。故 (6) 传到全格。

在 $|k|\le1/s$、$s\ge1$ 有 $b(k)\gtrsim B_s$。确实，按[子列稿的谱界](../../20261211-critical-magnetic-path/paper/scale.tex)，在 $1/r\le|l|<2/r$ 上只要 $r\le s/2$，$g(l)g(k-l)\gtrsim u_r^2$ 几乎处处。对二幂 $1\le r\le s/2$ 求和，补上常数，得到 $b(k)\gtrsim 1+\sum J_r\gtrsim B_s$。任意 $r\le R$ 时 $B_R\lesssim B_r (R/r)$ 由滑动红外界及壳分解得到，故
$$
                          b(k)^{-1}\lesssim (1+R|k|)/B_R .
$$
另一方面，$U=G f_R$ 满足
$$
 |U(x)|+R\sum_{e}|U(x+e)-U(x)|
              \le C_f u_R (1+|x|/R)^{-1},
$$
其中 $e$ 遍历三个坐标单位向量。差分移至光滑权上，近场用盒质量，远处用 $G(x)\lesssim v_R R/|x|$。于是
$$
 \langle p,B^{-1}p\rangle
 \lesssim B_R^{-1}\int (1+R^2 |k|^2)|\widehat p(k)|^2\,dk
 \lesssim_f R^3 u_R^4/B_R.
$$
第二步对 $p=U^2$ 作一次格差分，用 $(1+|x|/R)^{-4}$ 的可和性和 Parseval 等式。这证明了 (6) 到 (2) 的蕴涵。该段并未将一般的 Schur 补上盖当成已知结论。
