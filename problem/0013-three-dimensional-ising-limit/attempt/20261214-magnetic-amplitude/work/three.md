# 三个相邻距离的判据

固定题定原格。采用[格点二点展开 (1)](point.md)、[多项式读数的变化率 (2)](index.md)及其候选输入。写 $G(n)=E\sigma_0\sigma_{n e_1}$，只用这一个轴上的二点。定义
$$
        d_n=-\frac{\log G(n+1)-\log G(n)}
                            {2\log(1+1/n)},\qquad
        J_n=n(d_n-d_{n-1}),\qquad n\ge2 .
$$
标准化使纯粹的 $G(n)=C n^{-2\Delta}$ 有 $d_n=\Delta$。在实际临界格上，$d_n\to\Delta$，且
$$
 \boxed{\quad
       \text{纯幂}\quad\Longleftrightarrow\quad
       \sum_{n\ge2}(\log n)\, |d_n-d_{n-1}|<\infty .\quad}           \tag{1}
$$
同样的等价判据用距离按二倍排列，
$$
 \boxed{\quad
       \text{纯幂}\quad\Longleftrightarrow\quad
          \sum_{j\ge1}j\,\left|\log
             \frac{G(2^j)G(2^{j+2})}{G(2^{j+1})^2}\right|<\infty .
           \quad}                                                   \tag{2}
$$
两个检验都不用先指定 $\Delta$。一个只需一列的充分条件为，对某个 $\epsilon>0$，
$$
 \boxed{\quad
          \liminf_{n\to\infty}(\log n)^{2+\epsilon}|J_n|=0 .\quad}    \tag{3}
$$
也可将 $J_n$ 换成 $\log[G(n)G(4n)/G(2n)^2]$。在任一定义下，若在趋于无穷的整数中两种弱符号各出现无穷次，也够纯幂。条件 (3) 只需有界下极限也足够。这里尚未证明真实原格有这样的列。

## 反射谱给出的连续插值

有 $[0,1]$ 上的概率 $\mu$ 满足 $G(n)=\int x^n d\mu(x)$。取有限横截面、自由横边界与无限长柱。逐层转移矩阵是对角正矩阵夹着单站矩阵 $(e^{\beta_c s t})_{s,t=\pm1}$ 的张量积，故对称正定。除以最大特征值，以首特征向量乘中心站自旋取谱测度，得到柱上的公式，因自旋平方为一它是概率。让横截面增大，有限高自由柱可先送高度到无穷，铁磁自由耗尽给题定二点，再取测度弱极限即得。令
$$
              g(r)=\int x^r d\mu(x)\quad(r>0),\qquad
                   H(t)=\log g(e^t)+2\Delta t .
$$
这是本文唯一使用的插值，$G(R)$ 在[格点稿](point.md)中仍按向下取整。对每个固定整数 $k\ge1$，
$$
       |r^k g^{(k)}(r)|\le C_k g(r/2)\le C_k' g(r)
                                                     \qquad(r\gg1).
$$
第一步用 $s^ke^{-s}\le C_k e^{-s/2}$，第二步由固定倍率比较和单调性。故 $H$ 的各固定阶正阶导数均有界，且 $g(r)$ 与 $G(r)$ 的对数只差 $O(1/r)$。特别，[格点展开 (1)](point.md)可原样用于 $H(t_j+s)-H(t_j)$。

## 连续各阶与整数分块的差

令 $a_j=H(t_{j+1})-H(t_j)$，$t_j=\log R_j$，$\tau=\log B$。由固定倍率比，$a_j\to0$。按[格点展开](point.md)，$a_j$ 满足[变化率稿 (1)](index.md)。若它是任意次幂小量，或为快支，则所有固定阶 $H^{(k)}(t)$，$k\ge1$，也都为 $O_{k,A}(t^{-A})$，$A>0$ 任意。

否则以 $\alpha$ 为变化率稿给出的指数。对任意固定 $k\ge1$，有
$$
    \boxed{\displaystyle
      H^{(k)}(t_j+s)=
        \frac{a_j}{\tau}\,
          \frac{(-1)^{k-1}(\alpha)_{k-1}+o(1)}{t_j^{k-1}},
                   \qquad s\ \text{在固定紧集}.}                   \tag{4}
$$
这里 $(\alpha)_l=\alpha(\alpha+1)\cdots(\alpha+l-1)$，$(\alpha)_0=1$。

证明。对任意给定大 $A$，$H(t_j+s)-H(t_j)$ 在每个固定紧段以误差 $O_A(j^{-A})$ 由次数至多 $K=K(A)$ 的一元多项式给出。增大 $K$ 使 $K\ge k$，在 $s=0,\tau,\ldots,K\tau$ 读值，以实际读数替换多项式在这些点的值。固定节点的插值误差在每个固定紧段仍为 $O_A(j^{-A})$。因此
$$
       H(t_j+s)-H(t_j)
          =\sum_{l=1}^{K}{s/\tau\choose l}\delta^{l-1} a_j
                                    +O_{A,I}(j^{-A}).              \tag{5}
$$
更换 $A$ 可以更换 $K$。要对 (5) 求 $k$ 阶导数，先在稍大固定紧段看余项。它的 $2k$ 阶导数一致有界，由反射谱及固定次数多项式的系数上盖。用步长 $j^{-A/(2k)}$ 的 $2k$ 点插值求导，误差至多 $C_{A,k} j^{-A/2}$。这是先在固定 $A$ 下让 $j$ 增大。故所需余量可由预置 $A$ 取得。特别得到快速小量的断言。若 $a_j$ 有正常幂下盖，按[变化率 (2)](index.md)，(5) 求导后从 $l=k$ 起首，余项比首项多一个 $j^{-1}$ 或任意指定的小量，因 $t_j\sim j\tau$ 即 (4)。


## 如何排除一个方向的漂移

因为 $H(t)$ 趋于有限实数等价于纯幂，取 $t_j$ 求和，由 $a_j$ 的二择及最终同号，
$$
              \text{纯幂}\quad\Longleftrightarrow\quad
                              \sum_j |a_j|<\infty .                 \tag{6}
$$
在快速小量分支，(1)–(2) 的级数由导数快速小量直接收敛。其余情况下取 $t=\log n$，令 $j$ 为含 $t$ 的分块档号。由 (4) 对数距离上两邻区间的一阶割线相减，
$$
 \begin{aligned}
       d_n-\Delta&=-\frac{a_j}{2\tau}(1+o(1)),\\
        J_n&=\frac{\alpha a_j}{2\tau\log n}(1+o(1)),\\
       \log\frac{G(n)G(4n)}{G(2n)^2}
               &=-\frac{(\log2)^2\alpha a_j}{\tau\log n}(1+o(1)).
 \end{aligned}                                                       \tag{7}
$$
确实第一行是一阶导数负一半的平均。两邻区间一阶割线之差是 $H''$ 的非负三角核积分，核质量为 $\tfrac12\log((n+1)/(n-1))\sim1/n$。第三行用等长区间的二次差，核质量 $(\log2)^2$。跨越分块点时 (4) 已允许固定邻段。第一行也给出不用计入 $\log n$ 权的等价条件 $\sum |d_n-\Delta|/n<\infty$。

对 $t\in[t_j,t_{j+1})$ 的整档，$\sum1/n$ 趋于 $\tau$，故 (1) 每档费用与 $|a_j|$ 可比。(2) 中每档也有介于两个正常数之间的读数个数，因 $\tau>\log2$。由 (6) 得两项等价。若纯幂失败，必有 $\kappa\le\alpha\le1$ 且 $|a_j|=j^{-\alpha+o(1)}$。于是 $|J_n|=(\log n)^{-1-\alpha+o(1)}$，另一比值的对数同阶，两个量最终各自严格定号。得 (3) 及其变式。$\alpha=1$ 时低于任意多取的正幂的修正仍可能决定 (6)，没有把 (3) 作为必要条件。

## 用一条正谱的方差表示

把 $\mu$ 推到 $m=-\log x$，舍去 $x=0$，再按 $e^{-rm}$ 加权归一为 $\mu_r$。写 $Y=rm$。则
$$
           H'(t)=2\Delta-E_{\mu_r}Y,\qquad
       H''(t)=\operatorname{Var}_{\mu_r}Y-E_{\mu_r}Y,\qquad r=e^t .
$$
因此纯幂也等价于
$$
       \int_2^\infty \log r\,
              |\operatorname{Var}_{\mu_r}Y-E_{\mu_r}Y|\,\frac{dr}r
                                     <\infty .                      \tag{8}
$$
这是 (4)、(6) 在任意分块段上的积分。同理，(3) 中的 $J_n$ 可直接换成上述方差差。反射正性分别给出非负方差与非负均值，尚不规定二者相减的大小。
