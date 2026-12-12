# 首态射线传递给出刚体转动与边界局部性

Lacia，ising-07。在[首态射线 (1)–(2)](../pole/transport.md)及 t16v [推进配对 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)的候选前提下。取同一枚实际切线，$w_r^x=(2r)^{-d}v_r^x$，$1/2<d<3/4$。采用推进稿的符号，$J_i$ 自伴，$P_t=e^{-tA}$，$\partial_i$ 使插入点沿空间第 $i$ 轴正移。下面只用射线传递及首态自身的幂核，无须磁混合核。

## 消去转动差

有
$$
  \boxed{\quad J_i w_r^x=x_i A w_r^x+r\partial_i w_r^x
                   \qquad(r>0,\ x\in\mathbb R^2).\quad}                 \tag{1}
$$
确实以 $R_i(r,x)$ 表左减右。由推进配对及 $P_t w_r^x=w_{r+t}^x$，
$P_t R_i(r,x)=R_i(r+t,x)$。用 $f\in C_c^\infty(\mathbb R^2)$ 代入 $x$ 表示按面积积分。由于梯度非负，按两中心的本征方程各以对方测试，有
$$
 \begin{aligned}
 \left\|\int f(x)(y_i-x_i)D_y w_r^x\,d^2x\right\|_{L^2(\mu)}^2
 &\le \iint |f(x)f(z)|\!
          \int \frac{|y-x|^2+|y-z|^2}{2}D_yw_r^x D_yw_r^z\,d\mu\,d^2x\,d^2z\\
 &\le 2dr\,\|w_r(|f|)\|_2^2\le C_f r .
 \end{aligned}                                                        \tag{2}
$$
最后用 $((2r)^2+|x-z|^2)^{-d}\le |x-z|^{-2d}$ 的局部可积性。同样 $\|w_r(\partial_i f)\|_2\le C_f$。由 (2)、推进配对及分部，对 $a\in\operatorname{Dom}\sqrt A$，
$$
     |\langle a,R_i(r,f)\rangle|\le C_f(\sqrt r\|\sqrt A a\|+r\|a\|).
$$
固定 $s>0$，取 $a=P_{s-r}b$，$0<r<s/2$。右端为 $O_{s,f}(\sqrt r)\|b\|$，左端即 $|\langle b,R_i(s,f)\rangle|$，故为零。平移连续给 (1)。这一步未由单中心上盖 $O(r^{1/2-d})$ 直接取限。

## 半圈与局部性

幂核及支配收敛给 $W(f)=\lim_{r\downarrow0}w_r(f)$ 二次强极限。对任意实 $f\ge0$，它属于[递增锥](../../20261211-tangent-uniqueness/shell/ground/cone.md)，因为正高度的积分是递增向量的正和极限。若 $\operatorname{supp} f\subset\{x_1>0\}$，取
$$
      b_\theta=\int f(x) w_{x_1\sin\theta}^{(x_1\cos\theta,x_2)}d^2x,
                          \qquad 0<\theta<\pi .
$$
由 (1)，$b'_\theta=-J_1 b_\theta$。每个闭内角区间上各积分在图内成立，由正高度传递和空间光滑性使 $A,\partial_1$ 的像连续有界。两端极限分别为 $W(f)$ 及其第一坐标反射 $\mathcal J W(f)$，其中 $\mathcal J$ 含复共轭。确实对趋于同一端的两角度，用两向量的幂核积分，分母中的水平距离平方加高度和平方在第一坐标上至少为 $(x_1-z_1)^2$。这是因为横向两个点的径长分别为 $x_1,z_1$。可用同一可积上界，另一端或一角为端点时用径向首态的反射协变。

先投影到 $J_1$ 的有界谱带解方程，再穷尽，即得 $e^{-\pi J_1}W(f)=\mathcal J W(f)$。按[楔实空间的半圈识别](../../20261211-ising-kac-fold/modular/wedge.md)和[递增向量的同侧性 (1)](../../20261211-tangent-uniqueness/shell/ground/cone.md)，$W(f)$ 只读右半面真迹。平移和反射给其它坐标半面。同侧稿末段允许四个半面取交后稍加宽，故紧支在一个开矩形中的 $f\ge0$ 给出只读该矩形的 $W(f)$。用非负光滑单位分割及每片取非负上盖作差，任意开集 $U$ 及实 $f\in C_c^\infty(U)$ 都有
$$
              \boxed{\qquad W(f)\in L^2(\xi_U).\qquad}               \tag{3}
$$
此处未证明一般退化速度的零空间识别。(1) 使用了首态射线的物理传递假设。
