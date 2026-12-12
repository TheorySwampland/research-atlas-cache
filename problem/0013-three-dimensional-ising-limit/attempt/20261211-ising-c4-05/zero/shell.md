# 逐壳加入源时的磁荷放大

ising-05 · Lacia。条件证明。取实际磁切线的任意正倍数，用[远隔双标记 (1)、(5)](wide.md)、[点导数密度 (2)](trace.md)及[两远一近 (2)](triple.md)。全窗在首根前，不要求共同余量。只需检查所考察的一段半径，允许内核和外部有任意高密度。

## 径向分配

固定点 $x$，$v\ge0$ 为有界紧支体密度，$F(v)<1$。用最大范数记 $r_y=|y-x|_\infty$。定义
$$
   v_r=v\mathbf1_{Q_r(x)},\qquad q(r)=J(v_r),\qquad
   d\nu_x(y)=v(y)s(y;v_{r_y})\,dy,\qquad s(y;u)=\frac{\delta J(u)}{\delta u(y)} .
$$
则 $\nu_x(Q_r(x))=q(r)$。记 $C(x,y,z)$ 为 $D^3 J(0)$ 的分离核，令
$$
    L_x(\nu)=\frac12\iint C(x,y,z)\,d\nu(y)d\nu(z).
$$
若 $0\le a<b\le\infty$ 且 $\eta=\sup_{a<r\le b}g(r)q(r)$ 充分小，则
$$
 \boxed{\quad
   \log\frac{s(x;v_b)}{s(x;v_a)}
     =(1+O(\eta^\gamma))
                \big[L_x(\nu_x|_{Q_b})-L_x(\nu_x|_{Q_a})\big]
           \asymp\int_a^b g(r)^2 q(r)\,dq(r).
 \quad}                                                             \tag{1}
$$
$Q_0$ 按零体积处理，$Q_\infty$ 为全空间。特别，若从零至无穷全段的小量条件成立，便有
$$
             \log s(x;v)\asymp
                    \sum_{m\in\mathbb Z}
                           [g(2^m)J(v_{2^m})]^2 .                   \tag{2}
$$
只在这一个中心检查小量即可。这里每个子球使用自己在未缩小剂量下的真实磁荷。与[原始三次对数式](response.md)相比，不再假设首根倒数小。

## 一枚半径的任意分配

给固定 $r>0$，$y$ 距 $x$ 为 $r$。若一份正测度 $\lambda$ 支在 $Q_r(x)$，有
$$
       |\lambda|=q(r),\qquad
       \lambda(D)\ge J(v_r\mathbf1_D)
                                      \quad(D\text{ 为任意可测子集}),
                                                                    \tag{3}
$$
则[远隔双标记 (1)](wide.md)的磁荷式中可把 $\mu_{v_r}$ 换成 $\lambda$，只改误差常数。事实上 $\lambda\le M(v)^{-2}v\,dz$，因为它在 $D$ 上至多是总荷减去补集的荷，沿着 $v\mathbf1_D$ 加剂量用[单站粗界](limit.md#证明)即可。可在切线上直接取宽度 $\tau r$ 的随机平移网格，$\tau=(g(r) q(r))^{1/4}$。选取[远隔双标记 (2)](wide.md)中总费用合格的一组，费用用 $\mu_{v_r}$ 计算。所用矩形面虽可与源相交，仍由[传递稿 (1)–(2)](limit.md)给出格上极限，或直接用每胞至整份 $\mu$ 的单调上盖传递。于是[远隔双标记 (5)](wide.md)的估计给
$$
            0\le q(r)-\sum_D J(v_r\mathbf1_D)
                         \le C (g(r)q(r))^\gamma q(r).
$$
此步只用乘积展开的无标记部分，故不必把 $x,y$ 留在胞内。两种分配在各胞的质量均下盖该胞的荷。核在单胞的振荡至多 $C\tau^{\gamma_0}g(r)^2$，由[近标连续性 (2)](triple.md)传递，核本身在该几何上与 $g(r)^2$ 双侧可比。对两份测度求和后即得所称替换。$q(r)=0$ 时无需选格。

## 沿壳积分

对任一可测 $D$，有
$$
     J(v_r\mathbf1_D)
         =\int_{Q_r\cap D}v(y)s(y;v_{r_y}\mathbf1_D)\,dy
         \le \nu_x(Q_r\cap D).                                     \tag{4}
$$
确实把 $[0,r]$ 切成有限段，每段从段首的窗沿直线补入该壳，用一阶导数积分。网格宽度趋零时，逐点导数密度由[固定点与移动盒](trace.md#固定点与移动盒)的配对包络传递，也可用子窗单调性夹在该壳两端。上盖 $M(v)^{-2}$ 可积，故等式成立。不等式由角表正系数带来的单调性。$D$ 为全空间时取等号。因此 $\lambda=\nu_x|_{Q_r}$ 满足 (3)。

同样沿各壳求 $\log s(x;\cdot)$ 的增量，用[二阶密度](trace.md)得
$$
       \log\frac{s(x;v_b)}{s(x;v_a)}
          =\int_{a<r_y\le b}
                 \frac{K(x,y;v_{r_y})}{s(x;v_{r_y})}\,v(y)\,dy ,
                                                                    \tag{5}
$$
$K$ 为 $D^2J$ 密度。固定窗下近对角用 $C_v(1+|x-y|^{-2\beta})$ 的 Wick 配对上盖，分母至少一。固定 $x$ 的逐点导数在补壳直线上的求导也由同一配对支配。由 (3) 的替换，(5) 等于
$$
       (1+O(\eta^\gamma))
          \int_{a<r_y\le b}\int_{r_z\le r_y}
                        C(x,y,z)\,d\nu_x(z)d\nu_x(y).
$$
$\nu_x$ 对体积绝对连续，故等半径的点对为零测集。对称化即得 (1)。在 $r_z\le r_y$ 上核与 $g(r_y)^2$ 双侧可比，且半径的推前测度为 $dq(r)$，故得第二项比较。最后对所有二幂层交换非负求和，用
$\sum_{2^m\ge r}g(2^m)^2\asymp g(r)^2$ 及 $q(r)^2=2\int_0^r q\,dq$ 即得 (2)。
