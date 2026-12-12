# 只看一份固定有界平面函数的磁化率

Lacia，`ising-trace`。用[面信息 (1)–(4)](fisher.md)、[原格角向主部 (3)–(5)](sum.md)和[应力自身定权 (7)](weight.md)的候选前提。以下平面函数本身没有应力常数、截止半径或任意选定的系数。其定义在同一张原格面上保留全部微观自旋。

## 函数

在 $x_3=0$ 给定 $\xi$，写 $P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2,\ D=P_3-(P_1+P_2)/2$。定义
$$
       f(\xi)=\sum_{t=2}^\infty t\,E[D(0,t)\mid \xi],\qquad
        U(y)=E[f\,\tau_y f],\qquad y\in\mathbb Z^2 .
$$
则 $f$ 翻号偶、平面方格群不变、中心化且有界连续。写 $\xi_l$ 为面内半径 $l$ 的方片，有
$$
 \boxed{\quad
     \| f-E[f\mid\xi_l]\|_\infty\le C/l,\qquad
                        |U(y)|\le C(1+|y|)^{-2}.
 \quad}                                                             \tag{1}
$$
单站读数按[面信息 (2)](fisher.md)上盖于 $Ct^{-3}$，$t>l$ 的和为 $O(1/l)$；较低部分换成方片预测时付
$C\sum_{2\le t\le l}t^{-2}(t/l)^{1+\kappa}\le C/l$。由此有唯一连续版本，因为所有有限图样正概率。方片上
$$
          \left\|\frac1R\sum_{x\in B_R}\tau_x f-Z_R\right\|_\infty\le C .
                                                                    \tag{2}
$$
给定整张平面后上下两侧独立且镜像同律，故有精确式
$$
      U(y)=\sum_{n=4}^\infty w_n\,H_D(y,n),\qquad
           w_n=\sum_{s+t=n,\ s,t\ge2} st=n^3/6+O(n),               \tag{3}
$$
$H_D(y,n)=E[D(0,0)D(y,n)]$。由 $|H_D(y,n)|\le C(n+|y|)^{-6}$ 得 (1) 第二项。

## 真实迹的有界端点和

对任意充分大的 $M<N$，
$$
    \boxed{\quad
        \sum_{M\le |y|<N}U(y)=
                \frac{\pi l_D^2}{48}\mathcal S(M,N)+O(1) .
    \quad}                                                          \tag{4}
$$
直接在 (3) 把区间条件由 $|y|$ 换成 $n$，再用[原格有号和 (1)](sum.md)最后一行即可。具体对任一分界 $L$，$n<L\le|y|$ 的误差至多 $C\sum_{n<L}n^3 L^{-4}\le C$。$|y|<L\le n$ 至多 $C L^2\sum_{n\ge L}n^{-3}\le C$。$O(n)$ 的改权总共可和。故每次只处理有限区间，不用有号全和换序。用 (1) 对平移交面积的比较再得
$$
        \operatorname{Var}\left(\frac1R\sum_{x\in B_R}\tau_x f\right)
                    =\frac{\pi l_D^2}{48}\mathcal S(n_0,R)+O(1).
                                                                    \tag{5}
$$
这比直接用 (2) 平方要精确。若右侧发散，(2) 和[面分布 (2)](normal.md)给标准化后的高斯极限，及任意有限张固定矩形的白噪声版本。

## 为什么绝对可和也不多要求

以[伸缩稿 (1)](dilation.md)的 $h_j$ 记真迹在二幂层反射范数的指数加权和。则对 $r=|y|\asymp 2^j$，
$$
                            r^2 |U(y)|\le C h_j .                   \tag{6}
$$
这一步必须消去本来就在的无迹自旋二项。记 $\rho^2=r^2+n^2$，$w=n^2/\rho^2$，$v=(y,n)/\rho$。在[原格径向稿](sum.md)的 $\rho$ 单位下，$\rho^6 H$ 是无迹张量上的三个正交投影乘 $Q_0,Q_1,Q_2$ 之和，再加余幂。按[定权 (7)](weight.md)，$Q_0,Q_1,Q_2$ 分别可改为 $Q,-Q,Q$，费用 $C h_{\lfloor\log_2\rho\rfloor}$。这组乘子正好是 $Q$ 乘镜反射 $I-2vv^{\mathsf T}$ 在无迹张量上的作用。又 $D=-\tfrac32 l_D B_{33}$，于是
$$
  H_D(y,n)=
      \frac{9l_D^2 Q(\rho)}{4\rho^6}
              \big[(1-2w)^2-\tfrac13\big]
                   +O(\rho^{-6}h_{\lfloor\log_2\rho\rfloor}).
$$
可将 $Q(\rho)$ 改成 $Q(r)$，由[定权 (7)](weight.md)的一阶导数界，差至多
$C\sum_{j-O(1)\le k\le\log_2\rho+O(1)} h_k$。这两类误差乘 $n^3$ 求和后均为 $O(r^{-2} h_j)$，因为每跨一大档有二次衰减而 $h_k\le C2^{\rho_0|j-k|}h_j$，此处 $\rho_0$ 表 (1) 中充分小的指数权。主项用 $n^3/6$ 和连续积分，格胞及低阶权误差至多 $C r^{-3}$。其积分严格为零，
$$
      \int_0^\infty \frac{u^3}{(1+u^2)^3}
       \left[\left(\frac{1-u^2}{1+u^2}\right)^2-\frac13\right]du
           =\tfrac12\int_0^1 w\big[(1-2w)^2-\tfrac13\big]\,dw=0 .
$$
这证明 (6)。严格来说上式中的指数权来自[伸缩稿 (1)](dilation.md)，与空间半径 $\rho$ 无关。

因此加入[速度稿第 3 项](speed.md)与 07 等选择候选后，
$$
 \boxed{\quad
        \text{完整 C}\quad\Longleftrightarrow\quad
               \sum_{y\in\mathbb Z^2}|U(y)|<\infty .
 \quad}                                                             \tag{7}
$$
充分性由 (4)；必要性用 $\sum_j c_j<\infty$ 从而 $\sum h_j<\infty$ 后逐环带应用 (6)。还等价于
$$
    \exists L<\infty,\qquad
       \limsup_{R\to\infty}
       \Pr\left(\left|\sum_{x\in B_R}\tau_x f\right|\le L R\right)>0.   \tag{8}
$$
若 (5) 有界，取 Chebyshev；若发散，用 (2) 与[面分布 (2)](normal.md)，极限正态在零处无原子。没有证明 (7) 的右端或 (8)。尤其 (1) 本身并不提供严格二次以上的幂。
