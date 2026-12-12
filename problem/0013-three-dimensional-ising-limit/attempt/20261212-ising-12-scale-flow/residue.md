# 有限区间的相位恢复与半轴卷积的零点

Lacia，ising-12。第一节是独立的实分析引理。第二节用在[带权圆盘](weight.md)中，替代 02 [中心等号 (2) 后的半轴求逆](../20261211-ising-c4-02-entropy/glide/resolve.md)。系数允许复数。此处不要求传递核的 Laplace 变换无零点。

## 半轴引理

令 $k\in L^1(0,\infty)$ 满足 $|k(u)|\le C e^{-a u}$，$a>0$，且对某个 $b\ge0$，
$$
        D(z)=\int_0^\infty k(u)e^{-zu}du,\qquad
        |D(z)|\ge c (1+|z|)^{-b}
          \quad(\Re z\ge0,\ |z|>C_0).
$$
记 $\Lambda$ 为 $D$ 在开右半平面的零点表，含重数 $m_\lambda$。这是有限表，因为 $D$ 全纯至 $\Re z>-a$。若 $h\in L^2(0,\infty)$ 且
$$
              \int_0^\infty k(u)h(x+u)du=0\qquad(x>0)
                                                               \tag{1}
$$
几乎处处成立，则
$$
 \boxed{\quad
         h(x)=\sum_{\lambda\in\Lambda} e^{-\lambda x}p_\lambda(x),
                          \qquad \deg p_\lambda<m_\lambda .
 \quad}                                                          \tag{2}
$$

将 $h$ 以零延到负半轴。记 (1) 左边在全轴上的函数为 $q(x)$。对 $x<0$，按 Cauchy 有 $|q(x)|\le C'e^{ax}\|h\|_2$。于是
$$
       H(z)=\int_0^\infty e^{zx} h(x)dx,\qquad
       Q(z)=\int_{-\infty}^0 e^{zx}q(x)dx
$$
分别在左半平面及 $\Re z>-a$ 全纯。在 $-a<\Re z<0$，绝对收敛换序给 $D(z)H(z)=Q(z)$。故 $H$ 延拓为全平面亚纯函数。虚轴上的极点均可去，因从左侧有 $|H(z)|\le\|h\|_2(-2\Re z)^{-1/2}$。余下极点都在表内。在 $\Re z\ge-a/2$ 有 $|Q(z)|\le C'\|h\|_2$。为在虚轴左侧也有高频控制，注意只需在 $\Re z\ge0$ 使用 $D$ 的下界。将 $H$ 扣去各极点的主部和得到整函数 $H_0$。在右半平面 $H_0$ 至多按 $(1+|z|)^b$ 增长。在左半平面远离虚轴亦有界。在 $|\Re z|\le1/2$ 用半径一圆盘面积平均，左端半盘上的 $|\Re z|^{-1/2}$ 一致可积，右端半盘用多项式上盖，去掉含极点的固定紧集即可。故 $H_0$ 是多项式。沿负实轴趋零，故恒为零。每项 $(\lambda-z)^{-j}$ 对应 $e^{-\lambda x}x^{j-1}/(j-1)!$，用负竖线上的 Fourier 唯一性得 (2)。

## 两枚互逆权

取实 $0<d<1/4,\ \tau\in\mathbb R$ 和 $r>0$。设 $L(t)$ 是 $|t|>r$ 上的实函数，各阶弱导数在两条射线上均为二次可积。假设对 $L$ **及其任意阶导数**，对 $s>r$ 及 $\epsilon\in\{1,-1\}$ 都有
$$
     \int_{|t|>s}
       \frac{(t^2-s^2)^d}{s-it}
       \left(\frac{|t-s|}{|t+s|}\right)^{i\epsilon\tau}L(t)\,dt=0 .
                                                               \tag{3}
$$
则 $L$ 在两条射线上均为零。

确实，取 (3) 与另一符号的共轭，相加、相减即可分别保留 $s$ 和 $it$ 分子。再作 $t\mapsto-t$，以正半轴上的
$E_j(t)=L(t)+(-1)^j L(-t)$，$j=0,1$，须注意 $\tau$ 在负半轴也改变符号。为避免混同两个奇偶式，直接写 $\vartheta(t)=\tau\log((t-s)/(t+s))$（$t>s$）。(3) 两个符号的实部和差及虚部和差给出
$$
 \begin{aligned}
   \int_s^\infty w_s(t)\cos\vartheta(t)\,E_0(t)\,dt &=0,&
   \int_s^\infty t w_s(t)\sin\vartheta(t)\,E_0(t)\,dt&=0,\\
   \int_s^\infty t w_s(t)\cos\vartheta(t)\,E_1(t)\,dt &=0,&
   \int_s^\infty w_s(t)\sin\vartheta(t)\,E_1(t)\,dt&=0,\\
              w_s(t)&=(t^2-s^2)^d/(s^2+t^2).
 \end{aligned}                                                    \tag{4}
$$
各项绝对可积，因为 $d<1/4$。接下来不能把 (4) 的正弦与余弦当成相同幂权。

写 $s=r e^x,\ t=se^u$，$h_j(x)=\sqrt{r e^x}E_j(r e^x)$。在 (4) 中第一列取 $j$ 相应行，第二列取同一行并乘适当的 $s$ 次幂，使两核分别为
$$
       k_j(u)\cos\vartheta_u,\qquad
       k_{1-j}(u)\sin\vartheta_u,\qquad
       k_j(u)=e^{-(3/2-j-2d)u}
                     \frac{(1-e^{-2u})^d}{1+e^{-2u}},\qquad
       \vartheta_u=\tau\log\frac{1-e^{-u}}{1+e^{-u}} .
$$
两核都消去同一个 $h_j$。以系数 $1,i$ 相加，所得核指数下降，在 $u=0$ 形如
$$
       2^{d-1-i\tau}u^{d+i\tau}
            +u^{1+d+i\tau}a_+(u)+u^{1+d-i\tau}a_-(u)
$$
其中 $a_\pm$ 在零的右邻域光滑。这用 $k_0,k_1$ 的首系数相同。扣去 $2^{d-1-i\tau}u^{d+i\tau}e^{-u}$ 后余项及一阶导数在零为零，二阶导数绝对可积。故其 Laplace 变换在 $\Re z\ge0$ 一致为
$$
       2^{d-1-i\tau}\Gamma(1+d+i\tau)(1+z)^{-1-d-i\tau}
                             +O(|z|^{-2}) .
$$
首项的模可比于 $|z|^{-1-d}$，满足引理的假设。

于是 $L(t)$ 在 $t>r$ 和 $L(-t)$ 在 $t>r$ 都属于由两份固定零点表给出的有限维空间，其元素为 $t^{-1/2-\lambda}$ 乘 $\log t$ 的多项式的和，$\Re\lambda>0$。同理所有导数仍在同一空间。取实部最大的非零指数项，若 $L$ 非零，足够高阶求导必将指数实部移出整个表，首系数非零。不同复指数的指数多项式线性无关，可在 $\log t$ 上用常系数微分算子逐项分开。此为矛盾。

**使用条件。** 在带权圆盘中，$L$ 来自已作实时间磨光的任意局域自伴算子。对它取任意阶实时间导数等于对算子作同阶导数再乘符号，局域支撑仍在同一个略大菱形内。并非对 (3) 在 $s$ 上求导。
