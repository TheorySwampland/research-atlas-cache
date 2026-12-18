# 磁振幅的充要条件只读一层最近邻键

采用[切口 (1)–(5)](cut.md)、[剪切的逐阶展开 (1)](ray.md)、[单磁链上的斜率比较 (1)][slope]、[每步速度 (3)–(4)](speed.md)与[迭代对数 (5)](logarithm.md)的候选输入。这里二、四阶读数均取无场临界原格。记
$$
 \begin{aligned}
    D(x)&=P_3(x)-\tfrac12(P_1(x)+P_2(x)),\\
    L(n)&=\sum_{y\in\mathbb Z^2}\ell(\sigma_0D(y,n)),\qquad
        S_D(n)=\sum_{y\in\mathbb Z^2} E[D(0)D(y,n)] .
 \end{aligned}
$$
$L$ 有号，$S_D$ 非负。下文去掉 $L$ 的无穷远磁荷和无界平面。$W(t)=1$ 对 $0<t\le e$，$W(t)=tW(\log t)$ 对 $t>e$。

## 结论

$J_n=n(d_n-d_{n-1})$，$d_n$ 为[三格二点稿](three.md)的实际磁斜率。存在 $\eta>0$ 使
$$
          \boxed{\quad nL(n)=-\frac{l_D}{4}J_n+
                    O((\log n)^{-2-\eta}).\quad}                  \tag{1}
$$
因此不用输入维数和标尺，
$$
 \boxed{\begin{gathered}
      \text{纯幂成立}
           \quad\Longleftrightarrow\quad
                         \sum_{n\ge2}(\log n)|L(n)|<\infty,\\
      (\log n)W(\log n)\, n|L(n)|
           \longrightarrow
         \begin{cases}
             0&\text{纯幂成立},\\
             +\infty&\text{纯幂失败}.
         \end{cases}
 \end{gathered}}                                                       \tag{2}
$$
任一无穷稀疏列有界足够。若纯幂失败，$L(n)$ 最终严格定号。$R^\Delta Z_R$ 趋于正无穷时为负，趋于零时为正。已有[横面稿 (1)](layer.md)对 $S_D$ 的四次对数判据只须一次四点自配对，不用远磁根，但那里阈值给充分条件。这里保留磁根后得到充要条件。

更精确地，在慢支 $\kappa\in(0,1]$，$u$ 为[极限方向](speed.md)，$d_*=b(\log B)^\kappa$。有
$$
   \boxed{\begin{aligned}
     n L(n) &= -\pi l_D\kappa d_* c(u)(\log n)^{-1-\kappa}
                                   +o((\log n)^{-1-\kappa}),\\
     \lim_n \frac{L(n)}{n\sqrt{S_D(n)}}&=-\sqrt{8\pi}\,c(u).
   \end{aligned}}                                                       \tag{3}
$$
这给磁磁标量系数在实际慢方向上的有号值。两项共有的分块标尺与速度都已消掉。首项为零时仍要看 (2)。

## 从幂上盖得到差的额外一次

令 $g(r)$ 为[三格稿 (4)](three.md)的轴向正谱插值，插值对象是二点自身。记
$$
         \lambda(t)=-\tfrac12\partial_t\log g(e^t),\qquad
         E(t)=d(e^t)-\lambda(t).
$$
沿慢支，由三格稿及[剪切展开 (1)](ray.md)，$E(t_j+s)$ 也有任意精度的 $(x_j,s)$ 多项式展开。由[原格斜率比较 (1)][slope]与[每步速度 (4)](speed.md)，
$$
             |E(t)|\le C t^{-1-\kappa},\qquad
           |\lambda''(t)|\le C t^{-2-\kappa}.                       \tag{4}
$$
首式用指数核与 $j^{-1-\kappa}$ 的卷积，原稿的中心差斜率与 $\lambda$ 只差 $O(e^{-t})$。第二式由三格稿 (4) 的三阶式及一步磁增益 $O(j^{-\kappa})$ 得出。

此时对任意固定紧段 $I$，
$$
           E(t+s)-E(t)=O_I(t^{-2-\kappa}) \qquad(s\in I).            \tag{5}
$$
先看 $E(t_j)$。由[变化率 (2)](index.md)，若它是每次幂小量，各固定移位亦然；否则其任意固定 $l$ 阶差是 $O_l(j^{-1-\kappa-l})$。在 $s$ 上取定展开多项式的次数 $K$，预先取误差阶 $>2+\kappa$。用 $0,\tau,\ldots,K\tau$ 的实际值 Newton 插值，如[三格稿 (5)](three.md)。减常数后只含正阶差，得到 (5)。把 $t$ 放到所属档内再用一次即可。不需要向阶梯函数 $d$ 求导。

对 $v\ge0$ 用 (5) 分段及 (4) 的二阶 Taylor，
$$
 \begin{aligned}
  d(e^{t+v})-d(e^t)
           &=v\lambda'(t)+O((1+v)^2t^{-2-\kappa}),\\
  F(e^t)  &=d(e^t)+\lambda'(t)+O(t^{-2-\kappa}).
 \end{aligned}                                                       \tag{6}
$$
第二行用[切口 (2)](cut.md)。再用该式的单面行得
$$
             n L(n)=-\tfrac{l_D}4 \lambda'(\log n)
                                    +O((\log n)^{-2-\kappa}).
$$
相邻割线与 $\lambda'$ 的差为 $O(1/n)$，故 (1) 可取 $\eta=\kappa$。快支直接有幂误差。由 $W(t)=t^{1+o(1)}$ 和[三格判据 (1)、(7)](three.md)得 (2) 和符号。

## 归一常数

由[磁增益 (1)](step.md)和[磁矩表 (1)](series.md)，
$$
          \lambda(t)=\Delta-4\pi d_* c(u)t^{-\kappa}
                                             +o(t^{-\kappa}).
$$
详述从窗到斜率的换算。在 $t_j$ 和 $t_{j+1}$ 比较 $D_R$，去掉磁增益后剩余表的变化是 $O(w_j)$，因为相邻 $x_j$ 之差有此上盖，取足够高精度多项式即可。$G(R)/D_R$ 的变化也如此，由[点值恢复 (3) 后](point.md)的 $H_j(0)$ 展开。磁增益的线性项为 $4\pi\tau c(x_j)$，带两腿需乘二。再用[相邻三格 (4)](three.md)即得。若 $c(u)\ne0$，该稿指数恰为 $\kappa$，一次斜率导数为 $4\pi\kappa d_* c(u)t^{-1-\kappa}(1+o(1))$。若 $c(u)=0$，同一导数为 $o(t^{-1-\kappa})$，不用对小量直接求导。代入上式，按[速度稿 (4)](speed.md)除以 $n^2\sqrt{S_D(n)}$ 得 (3)。

## 只用有限表

对 $n\ge2$，取 $z=n^3 e_1$，也可把远根按坐标有号置换平均。定义
$$
       L_{\rm fin}(n)=\sum_{|y|_\infty\le n^2}
                   \frac{E[\sigma_0D(y,n)\sigma_z]}{G(z)} .
$$
有 $\eta'>0$ 使 $n(L_{\rm fin}(n)-L(n))=O(n^{-\eta'})$。确实对 $|x|\asymp r,\ x=(y,n)$，把 $D$ 与磁点各换成固定比例小壳，乘积上盖 $C r^{-3} g_r$。远根也先向半径 $|z|/8$ 的小壳预测，付 $C g_{|z|}$。由[有号首项 (2)][rank]可将远根替换为磁荷，逐点误差不超过 $C r^{-3}(r/n^3)^\zeta$。每档有 $O(r^2)$ 个点，在 $n\le r\lesssim n^2$ 上先取共同 $O(n^{-\zeta})$ 的增益，再按二幂求和。未读尾直接用 $C r^{-3}$ 得 $O(n^{-2})$。故 (1)–(3) 全部保留。远根分母 $G(z)$ 仍按同一临界原格的二点读取。

[slope]: ../../20261212-ising-trace-ward/slope.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
