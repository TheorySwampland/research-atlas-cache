# 积分协方差的正实部与局部角前缀

这里把 [角前缀的局部问题](prefix.md#局部检验)、[01 端逐根收缩 (8)](../../20261211-c4-01-dilation-order/walk/ray.md) 和全部实数阶的 Hessian 写在同一个周期积分里。与 [01 端原函数 (1)–(3)](../../20261211-c4-01-dilation-order/walk/primitive.md) 的正实部判据及整数矩重合，本页 (3) 包括任意实 $p>1$。**一般符号未证。** 取连通有限铁磁图，严格正整数权 $v$，$N=\sum_i v_i$。记 $V=\sigma(v)$，$Z(h)=\mathbb E e^{h\cdot\sigma}$，$C(z)=\nabla^2\log Z(zv)$，Hessian 按站场取，$G=C(0)$。令
$$
            K(z)=\int_0^z C(w)\,dw\qquad (\Re z>0).
$$
从零沿右半平面取原函数，因 Lee–Yang 无零而定义良好。

## 一个周期

取 $Z(\mathrm i\theta_j v)=0$ 的全部 $0<\theta_1<\cdots<\theta_N<\pi$，用 [实环面根法向](../deform/modulus.md#预备) 的单纯性。对有号实向量 $u$，定义列向量 $\alpha_j$ 与实对称矩阵 $L_j$，
$$
     \alpha_j=\frac{\mathbb E[\sigma\sin(\theta_j V)]}
                         {\mathbb E[V\sin(\theta_j V)]},\qquad
       u^T L_j u=\frac{\mathbb E[(\sigma(u)-\alpha_j^T u\, V)^2
                                               \cos(\theta_j V)]}
                         {\mathbb E[V\sin(\theta_j V)]}.
$$
于是 $\alpha_j^T v=1$，$L_j v=0$，对反射的根有 $\alpha_{N+1-j}=\alpha_j$，$L_{N+1-j}=-L_j$。令
$$
        A_j=\alpha_j\alpha_j^T,\quad
        W(s)=\sum_{\theta_j<s}L_j\qquad(0<s<\pi),
$$
并把 $W$ 以 $\pi$ 为周期延拓。它在周期端点附近恒零，跳点本身的取值不重要。记
$$
  P_x(y)=\Re\coth(x+\mathrm i y)=\frac{\sinh(2x)}{\cosh(2x)-\cos(2y)} .
$$
则
$$
 \boxed{\quad
     \Re K(x+\mathrm i y)=\sum_j P_x(y-\theta_j) A_j
                       +\int_0^\pi P_x(y-s)W(s)\,ds,\qquad x>0 .
 \quad}                                                            \tag{1}
$$
特别地，局部角前缀符号 $W(s)\succeq0$ 等价于整个右半平面 $\Re K(z)\succeq0$。必要性可在非根点令 $x\downarrow0$，右边趋于 $\pi W(y)$。此时也等价于逐点的加强
$$
             \Re K(x+\mathrm i y)
                     \succeq \sum_j P_x(y-\theta_j) A_j.            \tag{2}
$$

### 证明

$Z(zv+a u)$ 在 $z=\mathrm i\theta_j$ 附近随 $a$ 变动的根为
$$
       z_j(a)=\mathrm i\theta_j-a\alpha_j^T u+
                  \tfrac12\mathrm i a^2 u^T L_j u+O(a^3).
$$
这是 [隐微分公式](prefix.md#局部检验)。以根的局部因子求对数二阶导，$C$ 的主部为 $-A_j/(z-\mathrm i\theta_j)^2-\mathrm i L_j/(z-\mathrm i\theta_j)$。因 $v_i$ 为整数，$C$ 是 $e^{2z}$ 的有理函数，且 $v_i>0$ 使它在 $\Re z\to\pm\infty$ 时趋零。于是
$$
             C(z)=-\sum_j A_j\operatorname{csch}^2(z-\mathrm i\theta_j)
                          -\mathrm i\sum_j L_j\coth(z-\mathrm i\theta_j).
$$
确实两端同主部，无穷远因 $\sum L_j=0$ 同趋于零。右边是
$$
       \sum_j A_j\coth(z-\mathrm i\theta_j)
                          +\int_0^\pi W(s)\coth(z-\mathrm i s)\,ds
$$
对 $z$ 的导数，第二项按 $s$ 分部积分。此原函数在 $z=0$ 的实部为零，故其实部等于 $\Re K$，得到 (1)。在 $y$ 非根时 $P_x$ 的卷积极限可用每周期积分 $\pi$ 及离开端点一致趋零直接验证。

## 全阶与逐根的差

把 $\alpha,L$ 随根作周期延拓，$r$ 枚举全部正根。对 $p>1$ 记 $S_p=\sum_{r>0}r^{-p}$。有
$$
 \boxed{\quad
       \frac{D^2 S_p(v)}{p(p-1)}
           =\sum_{r>0}r^{-p} A_r+\int_0^\infty s^{-p} W(s)\,ds .
 \quad}                                                            \tag{3}
$$
具体地，在 $p=2$ 时
$$
          G-2\sum_{r>0}r^{-2}A_r
                     =2\int_0^\infty s^{-2} W(s)\,ds .              \tag{4}
$$
因此 (2) 同时蕴含 01 端的 (8) 和全体 $p>1$ 的强 Hessian 下盖。每个 $p=2k$ 便是 [重复窗问题 (3)](prefix.md#充分条件) 所需的零场非负性。实际上 (3) 的第一项也等于 $(4/p^2)\sum_{r>0} D(r^{-p/2}) D(r^{-p/2})^T$。

为证明 (3)，单根隐微分给
$$
    D(1/r)[u]=r^{-1}\alpha_r^T u,\qquad
    D^2(1/r)[u,u]=u^T L_r u.
$$
第二式用 $a=\mathrm i\epsilon t$ 代入上面的根式再解 $z=\mathrm i t$。逐根求导的形式结果为 (3) 右侧首项，加上 $(p-1)^{-1}\sum r^{1-p}L_r$，后者按跳点分部积分给 (3) 的积分项。$p>2$ 时可直接逐项求导。对每站严格正的 $v$ 及邻近窗，实环面零集紧且所有法向同号非零，故隐微分给根的倒数的一阶导为 $O(1/r)$、二阶导为 $O(1)$，常数共同。正根排名在小邻域内彼此不交，且第 $j$ 个正根至少 $c j$。最后一点由 $|Z(zv)|\le e^{C|z|}$ 与中心值一的 Jensen 公式。故 $p>2$ 时有一致可和的二阶导上盖。

对 $1<p<2$，用 [压力公式 (2)](fraction.md#三种背景的顺序) 对窗求两次导。给 $D^2 S_p$ 的积分为
$$
               \frac{p\sin(\pi p/2)}{\pi}
                   \int_0^\infty t^{1-p} C(t)\,dt .
$$
在严格正锥的紧子集，$C(t)$ 在正无穷指数衰减，近零有界。按 $K$ 分部积分，变为 $(p-1)$ 乘 $K(t)t^{-p}$ 的积分再乘前系数。由 (1) 和
$$
    P_t(s)=\sum_{\ell\in\mathbb Z}
                      \frac{t}{t^2+(s+\ell\pi)^2},
    \qquad
   \int_0^\infty\frac{t^{1-p}}{t^2+a^2}\,dt
                =\frac{\pi |a|^{-p}}{2\sin(\pi p/2)}
$$
得到 (3)。第一式可将两边算 Fourier 系数，或用 $\coth$ 的部分分式。$W$ 有界且每周期支撑离端点有正距，绝对积分可交换。对 $p=2$，用 (1) 在 $y=0$ 处除 $x$ 送零，成对合并正负根可得 (4)。这样避免了 $1<p\le2$ 时直接对无穷根表逐项求两次导的困难。

## 已知局部结果

* 当 $0<y<\theta_1$，$W(y)=0$。在 $\theta_1<y<\theta_2$ 的段上 $W(y)=L_1$，由 [首根曲率](strict.md#首根) 在 $v$ 的横截面上严格正。$N\le3$ 时由反射已覆盖所有段。
* 在 $x>0$ 且 $\phi_{xv}(y v)<\pi/2$、$0\le y<\theta_1$ 时，$\partial_y\Re K(x+\mathrm i y)=-\Im C(x+\mathrm i y)\succeq0$，由 [相位曲率 (1)](strict.md#相位的严格性) 和连续性。因 $K(x)$ 是实协方差积分，故这一部分有正实部。
* 对 $p>2$ 固定正整数窗，若连通且横截面非平凡，$W$ 的第一段非零值在横截面上严格正，后面各段有统一模上盖。故对充分大 $p$，$\int s^{-p}W(s)\,ds$ 在横截面上严格正。这给 (3) 的大阶逐根版本，门槛不保证与图或窗无关。

数值脚本 [ray.py](ray.py) 给 (4) 左边有正非对角元的例子。因此不能仅从它消去 $v$ 及每个非对角非正的充分条件得到所需符号。
