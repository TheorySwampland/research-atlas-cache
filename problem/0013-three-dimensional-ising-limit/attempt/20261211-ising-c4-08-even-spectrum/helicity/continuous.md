# 光滑正密度、内部质量和抛物线速度

本页增强[反例](example.md)。保留它的 $C=100$ 及[完整交换式](identity.md)，但更换角矩阵的实现，并加入内部质量算子 $\mathsf M$。每个标量读数都有光滑严格正密度，且在 $\mathsf M$ 的二次型域上满足
$$
 \begin{aligned}
   \Gamma_g&=\tfrac12[G(g),[\mathsf M^2,G(g)]],\qquad
       G(g)=\int g(x)\mu(dx),\\
      0\le\Gamma_g&\le G((g')^2)-G(g')^2,\\
      \Gamma_{x^2}&=4\kappa,\qquad h=\kappa .                         \tag{1}
 \end{aligned}
$$
第一行和第二行适用于实 $g\in C_b^\infty$，$\Gamma_g$ 与 $\mu,h$ 强对易。第三行作为乘法算子等式理解，型计算先用辅助长度紧带。$\mathsf M J_j=J_j M$，$M$ 是输入质量乘法。由此可见 [02 的内部速度上盖](../../20261211-ising-c4-02-entropy/harmonic.md) 即使加上抛物线的速度等号，也不够消去 [反例 (1)](example.md)。这里没有实现作用在局域代数上的半侧包含，也没有为所有剖面得到速度等号。

## 同一角矩阵的另一种实现

全实轴取
$$
   d\beta(r)=\frac{2\,dr}{\pi(1+r^2)^2},\qquad \theta=\arctan r,\qquad
     c=\cos(4\theta),\quad s=\sin(4\theta),\quad u=\cos(2\theta).
$$
记 $\langle \cdot\rangle$ 为各块内按所列概率积分，$\nu$ 仍对每个参数点取一份关于 $r$ 的标量概率。每块空间是参数概率的实 $L^2$。下表中的常数块为一维，两个圆以 $\varphi$ 为参数、取归一圆周测度。倒数两块的 $a,\nu_a$ 在表下说明。

| 块 | $(d,e,v,w)$ 分量 | $\nu$ |
| --- | --- | --- |
| 第一圆 | $(\cos\varphi,0,8,0)$ | $(1+\tfrac34\cos\varphi\,c)\,d\beta$ |
| 第二圆 | $(\cos\varphi,0,0,8)$ | $(1+\tfrac34\cos\varphi\,s)\,d\beta$ |
| 常数一 | $(0,1,2,0)$ | $d\beta$ |
| 常数二 | $(0,0,\sqrt{12},0)$ | $(1-c/2)\,d\beta$ |
| 常数三 | $(0,0,\sqrt3,-\sqrt3)$ | $(1+s/2)\,d\beta$ |
| 常数四 | $(0,0,\sqrt3,\sqrt3)$ | $(1-s/2)\,d\beta$ |
| 常数五 | $(0,0,3,0)$ | $d\beta$ |
| 常数六 | $(0,0,0,\sqrt{26})$ | $d\beta$ |
| 区间一 | $(0,0,\sqrt5,0)$ | $\nu_a$ |
| 区间二 | $(0,0,0,\sqrt5)$ | $\nu_a$ |

区间为 $0<\zeta<\pi/2$，取 $a=\sin\zeta$，概率为 $3a^2da$。令 $\nu_*=(1-c/5)d\beta$，$\nu_a$ 为 $\nu_*$ 在 $r\mapsto ar$ 下的推前。由[角矩 (2)](identity.md)，$c,s$ 对 $\beta$ 的零、一、二次矩都为零。故各标量概率均值零，两个区间上的方差为 $a^2$，其余块为一。并且
$$
           \int_0^1 3a^2\,\nu_a\,da=(4+2u)d\beta/5 .
$$
确实，对 $|r|^k$ 的积分，左边除以 $\int |r|^k d\beta$ 后为
$$
     \frac{3}{3+k}\left(1+\frac{k(2-k)}{15}\right)
          =1-\frac k5 ,
$$
等于右边的比值，按偶性及虚轴上的 Mellin 唯一性即得。

第一圆取恒等反射，第二圆取 $\varphi\mapsto\varphi+\pi$ 后再乘 $-1$。常数三与四交换，常数六及区间二乘 $-1$，其余恒等。如此保持 $d,e,v$，反转 $w$，并反射所有标量读数。对表中各行的四列向量，按相应 $\nu$ 加权作外积、积分并相加，就得[反例 (2)](example.md)。例如 $dv,dw$ 由两圆各给 $8\cdot(3/4)\cdot(1/2)=3$ 乘对应三角函数。$vv$ 的密度系数为
$$
           64+4+(12-6c)+6+9+(4+2u)=99+2u-6c ,
$$
$ww$ 为 $64+6+26+(4+2u)=100+2u$，$vw$ 为 $-3s$，$ev$ 为 $2$。

## 质量算子

仍按[反例 (4)](example.md)定义三标签和酉伸缩。以 $k$ 表每个标量概率的方差，$h=\kappa=\lambda^2 k$，故其值至多 $\lambda^2$，所有支撑比较不变。$d$ 所在的两块均有 $k=1$，故仍有 $q_\kappa=4$。只用到 (2) 的位置核也完全不变。

在参数空间上取非负自伴算子 $A$。圆上为 $-2\partial_\varphi^2$，常数块为零，区间上由闭型
$$
             \int |\partial_\zeta f|^2\,3a^2da
$$
定义，取区间内部有弱导数且函数和所列导数均平方可积的最大型域。此型是闭的，因为在任一内部紧片权有正下界，可先在紧片取弱导数极限再穷尽。常数为零特征向量。因而
$$
                 A d=2d,\qquad A e=A v=A w=0 .
$$
$A$ 与反射对易。令 $\mathsf M^2$ 是下列非负闭型对应的自伴算子，
$$
   \mathfrak m(f)=\int_0^\infty
            \left(\|\partial_\lambda f\|^2+
                      \lambda^{-2}\|\sqrt A\,f\|^2\right)d\lambda . \tag{2}
$$
型域要求 $f\in H^1(d\lambda;\mathcal N_{\mathbb C})$，积分有限且 $f(0)$ 的反射奇部分为零。闭性由两个闭型和迹的连续性，稠密性可用远离零点的乘积窗。辅助长度伸缩使 $\mathsf M$ 具有质量的一次权。在参数零模的偶、奇部分分别得到半轴 Neumann 及 Dirichlet 算子，$d$ 方向得到 $-\partial_\lambda^2+2/\lambda^2$。后者由 $\mathcal H$ 对角化。可先对 $M$ 在正半轴紧含的光滑波作核微分，$\mathcal H$ 像在 $\lambda\downarrow0$ 时为 $O(\lambda^2)$，在无穷迅速衰减，故由分部积分属于 (2) 的算子域。此类波是质量平方乘法的图核，取闭包并用两边自伴即得对角化。因此三标签都交织 $\mathsf M$ 和质量乘法。没有假定在其余重数上质量也必须取这三种边界中的某一种。

## 所有光滑剖面的速度

$G(g)$ 是实值乘子，其在各点的值记作
$$
                     m=\int g(\lambda r)\,d\nu(r).
$$
设 $p(r)=g'(\lambda r)$。乘子的径向导数为 $\langle p,r\rangle_{L^2(\nu)}$，以下为简洁省略该内积的下标。按 (2)，$\Gamma_g$ 应为如下乘子，
$$
 \begin{array}{c|c}
      \text{块}&\Gamma_g\\ \hline
      \text{圆}&|\partial_\lambda m|^2+2\lambda^{-2}|\partial_\varphi m|^2\\
      \text{常数}&|\partial_\lambda m|^2\\
      \text{区间}&|\partial_\lambda m|^2+\lambda^{-2}|\partial_\zeta m|^2 .
 \end{array}                                                        \tag{3}
$$

在圆上用 $X=c$ 或 $s$，$\epsilon=3/4$。令 $\beta_0$ 为 $\beta$ 密度，有
$$
 \begin{gathered}
       -(\beta_0 b_X)'=\beta_0 X,\qquad
       b_c=\frac{r(r^2-3)}{3(1+r^2)},\quad
       b_s=\frac{1-3r^2}{3(1+r^2)},\\
      \int b_X\,d\beta=\int r b_X\,d\beta=0,\qquad
                     \int b_X^2\,d\beta=\frac19 .
 \end{gathered}
$$
直接求导和 Beta 积分即可检查。前两个零矩也来自 $X$ 的一、二阶矩消失。于是
$$
       \lambda^{-1}\partial_\varphi m=\langle p,b\rangle,\qquad
       b=\frac{-\epsilon\sin\varphi\, b_X}{1+\epsilon\cos\varphi\,X}.
$$
$b$ 正交于 $1,r$，而 $2\|b\|^2\le 2\epsilon^2/(9(1-\epsilon))=1/2$。由于 $\|r\|=1$，Bessel 不等式给
$$
     \Gamma_g\le\|p\|^2-|\langle p,1\rangle|^2 .
$$
各常数块只用 $r\perp1,\ \|r\|=1$。

在区间上按 $\nu_*$ 的变量 $t$ 写 $r=a t$。有
$$
  \partial_\lambda m=a\int t p(at)\,d\nu_*(t),\qquad
  \lambda^{-1}\partial_\zeta m=\cos\zeta\int t p(at)\,d\nu_*(t).
$$
故 (3) 也是 $\|p-\langle p,1\rangle\|^2$ 的下界，因为 $t$ 对 $\nu_*$ 有均值零、方差一。

这证明了 (1) 中的上盖。为确认 (3) 的型意义，由上述计算和 $\|g'\|_\infty$ 上界，$m$ 及 $e^{i\tau m}$ 乘法保持 (2) 的导数要求。又 $|m-g(0)|\le\lambda\|g'\|_\infty$ 一致，故保持零点边界。代入 (2) 展开乘积导数，$\tau^2$ 系数即 (3)，这同时验证了二重对易子的型公式和强交换。加入外部坐标 $Y$ 并以 $g(Y+\cdot)$ 代入时，横向导数只额外给 $G(g')^2$。

## 抛物线

取 $g(x)=x^2$，$m=\lambda^2 k$。在圆及常数块 $k=1$，径向导数的平方为 $4\lambda^2$。区间上
$$
       |\partial_\lambda m|^2+\lambda^{-2}|\partial_\zeta m|^2
             =4\lambda^2(a^4+a^2\cos^2\zeta)=4\lambda^2 a^2 .
$$
故确有 $\Gamma_{x^2}=4\kappa$。在辅助长度紧带上，$e^{i\tau m}$ 和 (2) 的乘积导数直接有意义。一般有界剖面的上盖取等则是更强条件。例如常数一上非仿射的有界 $p$ 不落在 $\operatorname{span}\{1,r\}$ 时，就有严格余量。
