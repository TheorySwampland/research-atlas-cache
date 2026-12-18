# 有限个迭代对数判定稀疏列上的纯幂

这里给出[相邻三格稿 (3)](three.md)的**充要**加强。沿用该稿全部候选输入，特别是[固定精度非振荡](precision.md)在[原格中心轨道 (6)](limit.md)上的推论。$m=\dim E$，$M=\max(1,m)$。只在自变量充分大时用自然对数，置
$$
       l_0(t)=t,\quad l_{k+1}(t)=\log l_k(t),\qquad
                   L_k(t)=\prod_{i=0}^{k-1}l_i(t).
$$

## 主结论

在题定原格上
$$
   G(n)=E\sigma_0\sigma_{n e_1},\qquad
   d_n=-\frac{\log(G(n+1)/G(n))}{2\log(1+1/n)},\qquad
   J_n=n(d_n-d_{n-1}).
$$
则
$$
  \boxed{\begin{aligned}
        \text{纯幂}
     &\quad\Longleftrightarrow\quad
           \liminf_{n\to\infty}
              (\log n)L_M(\log n)\,|J_n|=0\\
     &\quad\Longleftrightarrow\quad
           \liminf_{n\to\infty}
              (\log n)L_M(\log n)
               \left|\log\frac{G(n)G(4n)}{G(2n)^2}\right|=0 .
  \end{aligned}}                                                       \tag{1}
$$
两行的下极限都可换成极限，两份非负量各自在扩充轴上有极限。即使只在一条任意稀疏的整数列上读到所需小量也足够。当 $m\le1$，权是 $(\log n)^2$。$m=2$ 时再乘 $\log\log n$。若不知道 $m$，可对每个固定正整数 $k$ 以 $k$ 代 $M$ 逐项要求下极限零，甚至只要求下极限有限。**各 $k$ 可用不同的列。** 这里并未得到真实二点的上述小量或有界性。

## 沿中心轨道的商

只需看慢支，因快支由[相邻三格 (4) 的快速小量版](three.md)直接满足全部条件。用 $x_j\in E$，$r_j=|x_j|\sim b j^{-\kappa}$。把 $O_A(j^{-A})$ 对每个 $A>0$ 都成立的误差称为快速小量。在满足[变化率稿 (1)](index.md)的实序列中模去快速小量。这些序列具有任意精度的多项式展开，故对加、乘、固定移位封闭。由该稿的幂下盖，每个非零类最终严格同号且模长至少为 $c j^{-p}$，其中 $p$ 可以依赖该类。这是一个整环，取其分式域 $\mathcal K$。下文可任选实际序列代表，分母在尾部不为零。所有等式均可用实际序列计算，快速小量不影响比较。

有三条性质。

1. 每个非零 $a\in\mathcal K$ 有正幂上下盖，即 $c j^{-p}\le |a_j|\le Cj^p$，并与一个有理函数 $Q(x_j)$ 渐近等价。后者只需分子、分母各取一次充分高精度的多项式近似。
2. 每个商在扩充实轴有极限。对每个固定常数 $c$ 比较分子减去 $c$ 倍分母，若为快速小量则商趋于 $c$，否则差最终严格同号。两不同聚点不可能共存。特别 $a_{j+1}/a_j\to1$，否则与上下盖矛盾。若 $a\to0$ 而非快速小量，则 $\delta a_j=a_{j+1}-a_j$ 非零且最终与 $a$ 异号，因快速小量的尾和仍是快速小量。
3. 若 $t_0,\ldots,t_k$ 在 $\mathcal K$ 中最终正、各趋于无穷，且
$$
              \log t_{i+1}=o(\log t_i)\quad(0\le i<k),
$$
则 $k+1\le m$。事实上，各 $t_i$ 可换成与之等价的有理函数，增长次序不变。任意两个不同的非负整数幂单项式之比趋于零或无穷，由第一个不同的指数决定。因此这些有理函数代数独立，数量至多为坐标数 $m$。这里不要求原来的形式级数收敛，也不要求整个分式域作为域有限生成。

## 一个正序列的收敛检验

对 $\mathcal K$ 中任一最终正的序列 $a_j$，有
$$
     \boxed{\displaystyle
            \sum_j a_j<\infty\quad\Longleftrightarrow\quad
                             L_m(j)a_j\to0 .}                        \tag{2}
$$
收敛时对**每个**固定 $k\ge1$ 都有 $L_k(j)a_j\to0$。发散时 $L_m(j)a_j$ 趋于正数或正无穷。相同断言也包括非负快速小量。下面证明这一点。

从[逐步速度 (3)](speed.md)取
$$
                 t_0(j)=\frac{-\kappa |x_j|^2}
                                     {x_j\cdot f(x_j)}\sim j .
$$
$f$ 解析，故这份商属于 $\mathcal K$。$\delta t_0$ 有扩充极限，由 $t_0(j)\sim j$ 对差取平均，必有 $\delta t_0\to1$。令 $b_0=t_0 a$。在第 $i$ 步已经有
$$
 \begin{gathered}
       t_0,\ldots,t_i,b_i\in\mathcal K,\qquad t_i\sim l_i(j),
       \quad \delta t_i>0\ \text{最终成立},\qquad b_i\sim L_{i+1}(j)a_j,\\
        a_j\sim b_i \frac{\delta t_i}{t_i}.
 \end{gathered}                                                       \tag{3}
$$
若 $b_i$ 不趋于零，它趋于正数或正无穷，级数发散，因为 $\delta t_i/t_i\sim\delta\log t_i$。若 $b_i\to0$，则 $\delta b_i<0$ 最终成立。先取极限
$$
              c_i=-\frac{t_i\delta b_i}{b_i\delta t_i}
                              \longrightarrow c\in[0,\infty].
$$
因相邻比趋一，$c_i\sim-\delta\log b_i/\delta\log t_i$。若 $c>0$，则 $b_i\le C t_i^{-\epsilon}$ 对某个 $\epsilon>0$ 成立，级数收敛且乘上任何固定串的后续对数仍趋零。此时前面任一级较小的权当然也给零。

余下 $c=0$。此时 $\log(1/b_i)=o(\log t_i)$，用性质 3 加入 $1/b_i$ 便知 $i+2\le m$。令 $u=1/c_i\to\infty$。再取一次商，
$$
           \frac{\delta u}{\delta t_i/t_i}\longrightarrow
                 d\in[0,\infty],\qquad
                       \frac{u}{\log t_i}\longrightarrow d.           \tag{4}
$$
首个极限由域的性质，符号因 $u\to\infty$，第二个由求和。由于
$$
          \frac{-\delta\log b_i}{\delta\log\log t_i}
                             \sim\frac{\log t_i}{u},
$$
得到三个可能。


* $d<1$ 时，$b_i\le C(\log t_i)^{-1-\epsilon}$，级数收敛，$b_i$ 乘以 $\log t_i$ 和任意固定串的后续对数也趋零。
* $d>1$ 时，$b_i\ge c'(\log t_i)^{-1+\epsilon}$，级数发散，$L_{i+2}(j)a_j\to\infty$。这里包括 $d=\infty$。
* $d=1$ 时，取 $t_{i+1}=u$，$b_{i+1}=u b_i$。由 (4) 的两个极限，(3) 在下一步仍成立。

这些求和只需以 $\delta\log t_i$ 作为单调分割的步长。比如第一种情形中余和由 $\int^\infty s^{-1-\epsilon}ds$ 比较，分割相邻值之比趋一。每次需要继续之前，已证 $i+2\le m$，故至多在第 $m-1$ 步必须停止。这给出 (2)，也说明发散时可能由哪一层决定符号和尺度。

## 返回三格点

对[相邻三格 (4)–(7)](three.md)的 $a_j=H(t_j+\tau)-H(t_j)$ 用 (2)，这里 $t_j=\log R_j$ 是原来的对数半径，和上节的递推 $t_i(j)$ 无关。若 $a_j$ 是快速小量，全部结论直接成立。否则 $|a_j|$ 属 $\mathcal K$，且在 $R_j\le n<R_{j+1}$ 内一致有
$$
     (\log n)L_k(\log n)|J_n|\sim
                      \frac{\alpha}{2}L_k(j)|a_j| .
$$
因为 $L_k(\log n)\sim\tau L_k(j)$，$k\ge1$。另一检验将系数换成 $(\log2)^2\alpha$。于是 (1) 由[相邻三格 (6)](three.md)成立。发散时再多乘一个对数就趋于正无穷，故逐个 $k$ 的有限下极限亦足够。

同样，若愿意输入 $\Delta$，只要把 (1) 的 $(\log n)|J_n|$ 换为 $|d_n-\Delta|$ 即可，系数改成 $1/2$。这些都是判据，没有把有限层的存在性当成取得小量的证明。


## 免输入重数的一条检验

连固定层数的量词也可以去掉。对 $t>0$ 定义
$$
    W(t)=1\quad(t\le e),\qquad W(t)=t\,W(\log t)\quad(t>e).
$$
每次计算都在有限次后停止。一旦 $t$ 增大，对每个固定 $i\ge0$ 有
$$
           W(t)=L_i(t)\,W(l_i(t)),\qquad W(s)=s^{1+o(1)}\ (s\to\infty).
$$
后式由归纳 $1\le W(s)\le s^2$ 对 $s>e$ 成立，因为 $(\log s)^2\le s$，再递推一次即可。无需 $W$ 在截断点连续。

**单一二择。** 两种三点读数都满足
$$
 \boxed{\displaystyle
    (\log n)W(\log n)\, |J_n|\longrightarrow
       \begin{cases}
          0 & \text{纯幂成立},\\
          +\infty & \text{纯幂失败}.
       \end{cases}}                                                 \tag{5}
$$
对二倍半径的读数亦然。由 (2) 的证明，发散分支 $L_m(j)|a_j|$ 有严格正下极限，且 $W(\log n)/L_m(\log n)\to\infty$。收敛分支在某个固定 $i$ 有 $L_{i+1}(j)|a_j|\le C l_i(j)^{-\epsilon}$，或有 $L_{i+2}(j)|a_j|\le C l_{i+1}(j)^{-\epsilon}$。用 $W(s)/s=s^{o(1)}$ 吸收后续全部因子即可。任意次幂小量分支当然满足第一行。故在任意一条列上只求 (5) 左侧有界就够。这个版本只要求每次对数超过一时继续取对数并累乘，完全不需要指定重数或估计边际速度。
