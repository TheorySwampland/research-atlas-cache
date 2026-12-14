# 正硬壁给出真空二点的正核分解与一条锐的面积矩不等式

## 1　逐位置分解

用[矩阵场序 (1)–(2)](matrixghs.md)、[位移场 (1)–(2)](dfield.md)、[混高三点 (1)](dmixed.md)、[单壁磁矩](elmagnetic.md)以及各自候选输入。题定格的任一实际磁切线，取 $z=(x,t),w=(x',u)$ 在正半空间，$D_y$ 是正硬壁位移，$C_+(z,w)$ 是磁协方差，$G(z-w)$ 是无壁真空二点。沿用
$$
   m(t)=E_+\phi(z),\qquad H_t(y-x)=\kappa_+(D_y,\phi(z)),\qquad
   b(t)=\int H_t=-m'(t),\qquad M(t)=\int |y|^2 H_t(y)\,d^2y .
$$
以下为纸面候选。定义
$$
 N_y(z,w)=-\kappa_+(D_y,\phi(z),\phi(w)),\qquad
 N_y(z,z)=2m(t)H_t(y-x).
$$
这是在两磁槽上连续、逐项非负且半正定的核。若 $z\ne w$，有
$$
 \boxed{\begin{split}
     C_+(z,w)&=\int_0^{\min(t,u)}
                 \int N_y(z-a e_3,w-a e_3)\,d^2y\,da,\\
      G(z-w)&=\int_{-\infty}^{\min(t,u)}
                 \int N_y(z-a e_3,w-a e_3)\,d^2y\,da .
 \end{split}}                                                       \tag{1}
$$
第二式给出一份严格单侧的正核分解。沿任意方向均可这样表示。切去一段后剩下的部分恰是另一份物理协方差。它没有把实际场本身高斯化。

证明。固定一枚第一内层自旋为求导根，作非负场下的矩阵 GHS。其负三点在任意有限个磁点槽上半正定，乘位移和磁单位后分离传入。两槽重合时用格自旋平方为一，恰给所列对角。由[混高稿第 2 节](dmixed.md)的近对偶余幂，对固定离壁正距，$\operatorname{Cov}_+(D_y,\phi(z)\phi(w))$ 在 $w\to z$ 时趋零，故这是连续延拓。整面平移对连通二点作一次导数，即第一式的积分核。将壁移到较低体点时，协方差趋零，由[混高二点](dlpair.md)；移到负无穷时回到真空，由两枚固定小球上预测和远壁赔率。非负性允许先有限积分再取极限。对体窗也成立，因 $G$ 局部可积，对有号窗先用绝对值；任意与壁正距的窗在第一式中理解为将核按到壁处截断。差 $G-C_+$ 在每一正高度的对角延拓为 $m(t)^2$，亦由第二式中 $a<0$ 的积分或同一短距余幂。

## 2　同高度时的两个概率密度

令
$$
 \begin{split}
   p_t(x)&=H_t(x)/b(t),\quad f_t=\sqrt{p_t},\quad
   \ell(t)=\sqrt{M(t)/b(t)}\asymp t,\\
   A_t(r)&=\frac{\int N_y((0,t),(r e_1,t))\,d^2y}{2m(t)b(t)},\quad
   L_t(r)=\int f_t(y)f_t(y-r e_1)\,d^2y .
 \end{split}
$$
$p_t$ 和它的平移是两份概率密度。由核的 Cauchy 不等式，
$$
 \boxed{\begin{gathered}
   G(r e_1)=\int_0^\infty A_t(r)(-d m(t)^2),\qquad
      G(r e_1)-C_+((0,a),(r e_1,a))
                     =\int_a^\infty A_t(r)(-d m(t)^2),\\
      0<A_t(r)\le L_t(r),\qquad
      A_t(r)\asymp (1+r/t)^{-6},\qquad
      L_t(r)\asymp (1+r/t)^{-3}.
 \end{gathered}}                                                    \tag{2}
$$
两函数在零取一，均为二维径向正定函数。$L_t$ 为两个归一平方根的重叠。其幂界由 $f_t(x)\asymp t^{-1}(1+|x|/t)^{-3}$ 的卷积，上盖分最近中心，下盖取近一中心。说明 $A_t$ 的远界。当 $r\ge 4t$，在距较近水平中心 $l\le r/2$ 处，位移与这个点为近对（距离按 $t+l$），另一点在距离可比于 $r$ 处。将[混高 (1)](dmixed.md)的一根放在第一层传极限得
$$
             N_y\asymp g_X(t)^2 t^6 (t+l)^{-3}r^{-6}.
$$
在其余 $O(r)$ 区域上盖 $C g_X(t)^2 t^6 r^{-9}$。远过 $r$ 时近对变为两枚体点，上盖 $C g_X(t)^2 t^6 r^{-3}l^{-6}$。积分得 $g_X(t)^2 t^5 r^{-6}$。在 $r\le4t$ 用近壁的固定比例区域和同一混高式给下盖，趋零时亦可用对角连续性，上盖用 $L_t\le1$。正定性由同时平移后对 $y$ 积分。

## 3　控制一维积分，最佳形状为 Poisson 核的平方

在任意高度，
$$
 \boxed{\qquad
  \int_0^\infty A_t(r)\,dr+c t
       \ \le\ \int_0^\infty L_t(r)\,dr
       \ =\ 2\ell(t)-\ell(t)
         \int_{\mathbb R^2}\left|
           \ell(t)^{-1}\nabla\widehat f_t(k)
                   +\frac{k}{|k|}\widehat f_t(k)
                         \right|^2\,\frac{d^2k}{(2\pi)^2}.
          \qquad}                                                  \tag{3}
$$
首个常数统一严格正，由 (2) 在一个充分大的固定倍率档直接相减。次式中 Fourier 核取 $e^{-ikx}$。确实左侧的 $L_t$ 径向积分等于
$\int|\widehat f_t(k)|^2 |k|^{-1}d^2k/(2\pi)^2$，可直接对一条直线作一维 Plancherel，径向性恰给系数一。又 $\|\widehat f_t\|_2^2=1,\ \|\nabla\widehat f_t\|_2^2=\ell(t)^2$，频域用所写规范。将 $\operatorname{div}(k/|k|)=1/|k|$ 分部积分即得。内圈无边项因 $f_t\in L^1$，外圈可光滑截断再取极限。

平方项为零当且仅当
$$
          p_t(x)=\frac{2}{\pi}
                   \frac{\ell(t)^4}{(|x|^2+\ell(t)^2)^3}.           \tag{4}
$$
在频域解径向一阶方程得 $\widehat f_t$ 正比于 $e^{-\ell(t)|k|}$，反变换为二维 Poisson 核，再按二次归一即得。相应 $L_t(r)=(1+r^2/(4\ell(t)^2))^{-3/2}$。特别这条平方恰在[固定端的磁位移形状](dboundary.md)上消失，而第一个差额即使在固定端也严格正。

还有实际体场的不等式
$$
   \int_0^\infty G\big(\sqrt{r^2+4a^2}\, e_1\big)\,dr
       \le \int_0^\infty [G(r e_1)-C_+((0,a),(r e_1,a))]\,dr
       \le 4\int_a^\infty m(t)\sqrt{b(t)M(t)}\,dt
                           -c'\int_a^\infty m(t)b(t)t\,dt .        \tag{5}
$$
右侧由 (2)–(3)。左侧用[镜像差](ehyperbolic.md)第 1 节的矩阵序，限制到同高同一直线，取长区间常数测试除以长度。核在零附近有共同有限延拓，在无穷可积，因滑动幂 $\alpha>1/2$。所以左侧可取一维零动量。式中平方项还可以原样保留。此处没有把矩阵序改成逐点序。

## 4　固定端的磁化常数

在[固定端](dboundary.md)的归一 $G(r)=r^{-2d}$ 下，$m(t)=m_Qt^{-d}$，(4) 成立且 $\ell(t)=t$。在 (2) 取 $r=1$，得
$$
        1<2d m_Q^2\int_0^\infty t^{-2d-1}
                             (1+1/(4t^2))^{-3/2}dt
          =4^d m_Q^2\,d\,\mathrm B(d,3/2-d).
$$
因此以通常一点评价 $\langle\phi(z)\rangle=a_\phi(2t)^{-d}$ 表示，
$$
          \boxed{\quad a_\phi^2>\frac{1}{d\,\mathrm B(d,3/2-d)}.\quad} \tag{6}
$$
这里 $\mathrm B$ 是 Euler beta 函数。注意 $d\,\mathrm B(d,3/2-d)=\Gamma(1+d)\Gamma(3/2-d)/\Gamma(3/2)$ 在 $d>1/2$ 时大于一，因 $\log\Gamma$ 严格凸。故仅 (6) 的数值界弱于镜像差对角的下界。它的额外信息是等式的缺口可逐尺度读出，是两枚磁点槽在位移响应内的 Cauchy 余量。更强的显式振幅限制见[双曲距离谱](ehyperbolic.md)。
