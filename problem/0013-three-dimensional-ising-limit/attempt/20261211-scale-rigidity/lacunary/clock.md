# 把一条空间坐标当时间的有号窗估计

对[本分支](README.md)的任意固定实际切线 $X$，使用[正转移半群与单面分隔][plane]、[面迹的均方近似][trace]及[二点幂和任意阶矩的统一上盖][basis]。这些输入保留候选状态。在本页，零点变量是**几何长度**，与[复强度根](../zero/gap.md)不同。虚磁窗本身可逐点改号，强度不限，不要求位于任何首根以前。

## 一枚窗及一条直线

取 $d=3$ 的体窗或 $d=2$ 的面窗。记其坐标为 $(t,x)\in\mathbb R\times\mathbb R^{d-1}$，面窗时第一轴在面内。取 $f$ 为实紧支光滑函数，置
$$
       f_\lambda(t,x)=\lambda^{-1} f(t/\lambda,x),\qquad
       M_f(\lambda)=E e^{i X(f_\lambda)} \qquad(\lambda>0).
$$
记 $K(r)=K_X(r)$，定义
$$
       J(v)=\int_{\mathbb R} K\left(\sqrt{u^2+|v|^2}\right)du,
       \qquad
       I(f)=\int dt\,dx\,dy\, f(t,x) f(t,y) J(x-y).
$$
该积分绝对收敛。本页采用 $\alpha>1/2,\ \beta<3/4$，其中 $K(r)\lesssim r^{-2\alpha}$ 于 $r\ge1$，$K(r)\lesssim r^{-2\beta}$ 于 $0<r\le1$。故 $u$ 尾可积，$J(v)\lesssim1+|v|^{1-2\beta}$ 于紧集，在一维横截面也局部可积。

**结论。** $M_f$ 在 $\Re z>0$ 有唯一全纯延拓且 $|M_f(z)|\le1$。存在总质量分别为 $I(f)/2$ 与 $I(f)/4$ 的有限非负测度 $\nu,\rho$，支在 $[0,\infty)$，使
$$
 \boxed{\begin{aligned}
         1-M_f(z)&=\int\frac{z}{z^2+u^2}\,\nu(du),\\
         \frac{1-M_f(z)}{1+M_f(z)}
                  &=\int\frac{z}{z^2+u^2}\,\rho(du).
 \end{aligned}}                                                     \tag{1}
$$
若 $\zeta_j$ 枚举右半平面内的全部零点并按重数计，则
$$
       \boxed{\qquad \sum_j \Re\zeta_j\le I(f)/4 .\qquad}             \tag{2}
$$
因此 $\Re z>I(f)/4$ 无零。在正实轴另有
$$
 \begin{aligned}
     M_f(\lambda)&\ge\frac{4\lambda-I(f)}{4\lambda+I(f)},\\
     2\lambda|M_f'(\lambda)| &\le1-M_f(\lambda)^2,\\
     \left|\frac{M_f(\lambda)-M_f(\lambda')}
                     {1-M_f(\lambda)M_f(\lambda')}\right|
               &\le\frac{|\lambda-\lambda'|}{\lambda+\lambda'} .
 \end{aligned}                                                      \tag{3}
$$
最后一行于常值 $M_f\equiv1$ 时按零解释。特别地，对实强度 $b$，把 $f$ 换成 $bf$，右侧 (2) 只乘 $b^2$。这些结论不预设 $X$ 的尺度律。

## 独立移动各个时间间隔

先取任意多张时间面 $t_1<\cdots<t_n$ 上的实窗 $f_j$。时间面内允许使用更一般的实可测读数 $U_j$。令 $B_j$ 为乘 $e^{i U_j}$ 的酉算子，$\Omega=1$，$H\ge0$ 为面转移的正生成元。由于[单面 Markov 性][plane]，
$$
       E e^{i\sum U_j}
          =\langle\Omega,B_1e^{-d_1H} B_2 e^{-d_2 H}\cdots
                              e^{-d_{n-1}H}B_n\Omega\rangle,\quad
                   d_j=t_{j+1}-t_j .
$$
右侧可将每个 $d_j$ 独立换成 $\Re z_j>0$，模不超过一，记为 $M(\mathbf z)$。因此
$$
          \boxed{\quad 2\sum_j(\Re z_j)|\partial_{z_j} M|
                                  \le1-|M|^2 .\quad}              \tag{4}
$$
事实上在单位圆盘取
$$
         z_j(w)=i\Im z_j+(\Re z_j)\frac{1+\theta_j w}{1-\theta_j w}
$$
并取 $|\theta_j|=1$ 使所有 $\theta_j\partial_{z_j}M$ 同相。对 $M(\mathbf z(w))$ 用圆盘 Schwarz 引理，先用圆盘自同构把 $M(\mathbf z(0))$ 送到零即可。

对体窗，将 $X(f_\lambda)$ 用 $\sum_j\delta_j X_{\lambda t_j}(f(t_j,\cdot))$ 作 Riemann 和近似。对每个正实 $\lambda$ 按二点的横截面可积性和迹的均方连续性，有均方收敛。每个近似的特征函数在右半平面作 $z_j=z d_j$ 的共同换元，模不超过一；由正规族和唯一性收敛到所需延拓。对面窗先沿其法向磨光至体窗，$t$ 轴保持在原面内，令磨光宽趋零在每个实 $\lambda>0$ 处用[面迹近似][trace]。再由正规族给出同一结论。这里从未单独在三维空间中的一条直线上取场迹。式 (3) 后两行由右半平面的 Schwarz 引理即得。

## 无穷长窗的精确常数

设 $V(\lambda)=E X(f_\lambda)^2$。由两时间差的变量代换，
$$
   \lambda V(\lambda)=\int dt\,dx\,dy\,du\ f(t,x)f(t+u/\lambda,y)
                                      K(\sqrt{u^2+|x-y|^2}).
$$
绝对值可用共同紧支撑上界及 $J$ 支配，故当 $\lambda\to\infty$ 时，左边趋于 $I(f)\ge0$。将窗取绝对值给同样的有界性。由 Wick，
$$
       E|X(f_\lambda)|^4\le3\big(E X(|f|_\lambda)^2\big)^2
                             =O_f(\lambda^{-2}).
$$
用翻号与余弦四阶余项得
$$
          \lim_{\lambda\to\infty}\lambda(1-M_f(\lambda))
                   = I(f)/2,\qquad
          \lim_{\lambda\to\infty}\lambda
                   \frac{1-M_f(\lambda)}{1+M_f(\lambda)}= I(f)/4. \tag{5}
$$
这里第一轴尾上界严格快于 $1/|u|$ 对精确常数至关重要。

## 右半平面的测度与零点

由模上盖和 (5)，(1) 两个左侧都是实轴取实值的非负实部函数。分母在右半平面不为零，否则极大模原理与 (5) 矛盾。对其中任一个记为 $A(z)$。同[右半平面表示 (2)][pick]，置 $p(w)=A((1+w)/(1-w))$，用 $\Re p(r e^{i\theta})d\theta/(2\pi)$ 的弱极限。测度质量为 $p(0)$，且关于共轭对称。圆盘积分核 $(\xi+w)/(\xi-w)$ 将 $\xi=1$ 原子变为 $cz$；其它共轭点按 $u=|(1+\xi)/(1-\xi)|$ 配对给 $(1+u^2)z/(z^2+u^2)$，含 $u=0$。故 $A(z)=cz+\int z/(z^2+u^2)\,\gamma(du)$，$c\ge0,\ \gamma\ge0$。对 $\lambda A(\lambda)$ 用单调收敛及 (5)，$c=0$，测度的总质量正好如 (1)。第二式的实轴上界 $I(f)/(4\lambda)$ 给 (3) 首行。

最后选任意有重数的有限零点子表 $S$，反复用 Schwarz 引理剥去各零点的半平面 Blaschke 因子，得
$$
       |M_f(\lambda)|\le
                \prod_{\zeta\in S}
                    \left|\frac{\lambda-\zeta}{\lambda+\bar\zeta}\right| .
$$
两侧取负对数乘 $\lambda$，再送 $\lambda\to\infty$。左边趋于 $I(f)/2$，右边趋于 $2\sum_{\zeta\in S}\Re\zeta$。由有限表任意得 (2)。这个步骤不需假设虚轴上的连续延拓。

## 与稀疏阵列的距离

若各份窗在时间轴的投影两两不交，则 $I(\sum_i a_i\tau_{x_i}h)=(\sum_i a_i^2) I(h)$，无论各份的符号。对[主端阵列](../zero/array.md)即使选择每一时间支撑都错开的中心，强度取 $\tau=(N g_X(R))^{-1/m}$ 后，(2) 的右端在权重平方和可比 $N$ 时仍可有 $N\tau^2\to\infty$ 的量级。此外 (2) 控制几何变量的零点，不能把它直接当作复强度根的总和。本页没有排除[主端 (1)](../zero/gap.md)的幂次分离。

[plane]: ../../20261211-tangent-uniqueness/fk/single.md
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
[basis]: ../../20261211-tangent-uniqueness/REFERENCE.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
