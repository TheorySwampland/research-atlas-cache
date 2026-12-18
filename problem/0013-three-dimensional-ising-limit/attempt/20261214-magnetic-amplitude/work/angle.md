# 二次漂移下磁单位的第二个对数

本页只分析[方向稿](tangent.md)中 $\ell=3$ 的慢支。沿用[磁增益 (1)](step.md)和[三点归一 (7)–(8)](layer.md)的前件。取
$$
 \tau=\log B,\qquad
     h(\xi)=U_3(\xi)=-\frac{2\pi\tau}{3}C(\xi,\xi,\xi)
       \quad(|\xi|=1),\qquad h(u)=a>0,\qquad b=1/(3a).
$$
$u$ 是实际慢支的极限方向，$C$ 是维数三标量三点型，$c$ 是磁磁标量三点系数。写
$$
                      \beta=-2\,c(u)/C(u,u,u).
$$

**结论。**

* 任意重数下，若 $u$ 是 $h$ 在球面上的非退化临界点，或者更一般地它在一片 Morse–Bott 临界子流形上，便有 $Z_R=A R^{-\Delta}(\log R)^\beta(1+o(1))$，$0<A<\infty$。
* 若 $\dim E=2$，无须非退化假设。此时有
$$
  \boxed{\displaystyle
       Z_R=A R^{-\Delta}(\log R)^\beta
                     (\log\log R)^\gamma(1+o(1)).}                 \tag{1}
$$
取 $e$ 为与 $u$ 正交的单位向量。只有在
$$
                C(u,e,e)=C(u,u,u)/2,\qquad C(e,e,e)\ne0             \tag{2}
$$
且实际角度走下述慢支时，才取 $\gamma=-2 c(e)/C(e,e,e)$。其余情况取 $\gamma=0$。两份比不随相关单位向量换号而改变。这些公式并未断言真实模型具有边际方向，或已排除其中任一个非零比值。

## 把角度的时间单独取出

在实际分块轨道上，写 $r_j=|x_j|\sim b/j$，$\xi_j=x_j/r_j\to u$，$\nabla_S$ 为球面梯度。[有限阶归约 (10)](jet.md)给
$$
 \begin{aligned}
     r_{j+1}&=r_j-3 h(\xi_j)r_j^2+O(r_j^3),\\
     \xi_{j+1}&=\xi_j-r_j\nabla_S h(\xi_j)+O(r_j^2).
 \end{aligned}                                                       \tag{3}
$$
取 $s_{j_0}=0$，$s_{j+1}=s_j+r_j$。有 $s_j\sim b\log j$，$r_j\le C e^{-c_0 s_j}$。在球面局部坐标中以端点位置和负梯度速度作三次 Hermite 插值。由 (3) 弦速度对两端的误差 $O(r_j)$，故所得曲线 $\xi(s)$ 服从
$$
     \xi'(s)=-\nabla_S h(\xi(s))+O(e^{-c_0s}).
$$
缩小 $c_0$ 可覆盖初段。

有两个可和性事实，
$$
   \int^\infty |h(\xi(s))-a|\,ds<\infty,\qquad
                    s_n=b\log n+b_0+o(1).                         \tag{4}
$$
说明第一式。由解析梯度不等式，$|h-a|^\theta\le C|\nabla_S h|$，可取 $1/2\le\theta<1$。设 $E(s)=h(\xi(s))-a+K e^{-c_0 s}$。取 $K$ 足够大，晚时有
$$
           -E'\ge c(|\nabla_S h|^2+ e^{-c_0s})\ge c'|E|^{2\theta}.
$$
$E\downarrow0$，所以 $E(s)\le C(1+s)^{-1/(2\theta-1)}$，$\theta=1/2$ 时取指数。两种均可积。由 (3) 的径向式，
$$
           \log r_n=-3a s_n+C_0+o(1),
$$
因为 $\sum r_j^2<\infty$，用梯度有界把积分换成左端 Riemann 和只花同一阶可和余量。再用 $\log r_n=\log b-\log n+o(1)$ 即为 (4) 第二式。


于是任意重数下，
$$
 \log A_{R_n}=C_1+\beta\log n
             +4\pi\tau\int_0^{s_n}c(\xi(s)-u)\,ds+o(1).             \tag{5}
$$
这是因为[有限阶归约](jet.md)中二次以上项已绝对可和，一次项恰为 $4\pi\tau r_j c(\xi_j)$。Morse–Bott 情形下局部梯度不等式可取 $\theta=1/2$，由临界子流形法向的二阶 Taylor 式和法向 Hessian 可逆直接得到。故 $E$ 指数小，在每单位段用 Cauchy 及 $-E'$ 上盖负梯度流的长度，再求和，可得 $|\xi(s)-u|$ 指数小。(5) 中最后积分有极限，得到第一项结论。维数一时方向最终不变，同样成立。

## 圆周上的全部退化

取 $\xi=u\cos\varphi+e\sin\varphi$，$\varphi\to0$。$h'(0)=0$，故
$$
       h(\varphi)=a\cos^3\varphi+
               d_2\cos\varphi\sin^2\varphi+d_3\sin^3\varphi ,
       \quad d_2=-2\pi\tau C(u,e,e),\
             d_3=-2\pi\tau C(e,e,e)/3 .
$$
$h''(0)=0$ 当且仅当 $d_2=3a/2$。在此时
$$
                  h(\varphi)=a+d_3\varphi^3
                                  -\tfrac38a\varphi^4+O(\varphi^5).
$$
若 $d_3=0$，则 $\varphi'=\tfrac32 a\varphi^3+O(\varphi^4)+O(e^{-c_0s})$。取 $0<\epsilon<c_0/4$，晚时在 $|\varphi|\ge e^{-\epsilon s}$ 上 $|\varphi|$ 严格增大，不可能回到零，故角度指数小。

若 $d_3\ne0$，在 $|\varphi|=e^{-\epsilon s}$ 的两条边上，$|\varphi|'=O(e^{-2\epsilon s})$，边界却以速度 $\epsilon e^{-\epsilon s}$ 内缩。因此晚时若离开窄带便始终在外。始终在内给指数支，在外有 $\varphi'=-3d_3\varphi^2+O(\varphi^3)$，趋零要求与 $d_3$ 同号。取倒数，先得 $1/\varphi\sim3d_3s$，再得
$$
             \varphi(s)=\frac1{3d_3s}
                      +O\!\left(\frac{\log(2+s)}{s^2}\right).
$$
这就是 (2) 后所说的角度慢支。代入 (5)，二次角误差可积，线性角贡献 $4\pi\tau c(e)/(3d_3)$ 乘 $\log s_n$，再加一份有极限的量。$s_n\sim b\log n$，$n=(\log R_n-\log R_0)/\tau$，故得 (1)。正紧倍率段上两种对数因子之比都趋一，[有限阶归约 (1)](jet.md)恢复所有正实格距。

## 为什么不能仅凭第一个比为零就结束

作为方程层面的检验，取 $E=\mathbb R^2$，$U_3(x,y)=x^3+\tfrac32xy^2+y^3$，$c(x,y)=y$，$4\pi\tau=1$。可取精确解析梯度流 $\dot X=-\nabla U_3(X)$ 的时间一映射。极坐标下改用 $ds=r\,dt$，角度恰满足 $\varphi'=-h'(\varphi)$。由充分小正角出发，$\varphi(s)\sim1/(3s)$，$\log r(s)=-3s+O(1)$，故有慢支走向 $u=(1,0)$。取增益修正为 $g(x,y)=y$。其对数幂系数为零，第二个系数为 $1/3$。这是解析动力学的例子，不是 Ising 或满足交叉对称性的场。它说明若不对真实三点型再加以研究，仅凭一次方向上的相消还不够。
