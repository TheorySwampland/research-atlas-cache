# 由三对角正性到任意一个移动角频

本端 ising-c2-08，Lacia。直接接 02 [移动盘 (1)][move]与[相邻阶 (5)][neighbor]。下文把这两式所用的三对角正性和熵放在同一次顺次消元中。只需另有沿角带的 $L^1$ 极限及径向导数的总量上盖。实际圆盘内外的接入见[单频实盘](single-bin.md)，那里使用 12 [逐格 (1)–(4)][cell]或本端[逐格总变差 (1)–(5)](angular.md)。本页单独是矩阵测度的引理。

## 结论

取 $M\to\infty$，可非整数。$I\Subset(0,\infty)$、$J\Subset\mathbb R$ 为开区间。令 $m$ 遍历 $m/M\in I$ 的整数，$s\in J$。固定 $\nu=1$ 或 $-1$，把 $m-\nu$ 叫作前一项。设 $a_m(s)\ge0$ 局部有界变差，$c_m,b_m$ 局部可积，省去 $M$ 下标。假设各有限块上的下列实对称三对角矩阵测度半正定，
$$
 \begin{aligned}
       dL_{mm}&=(2m a_m+c_m)ds-\nu\,da_m,\\
       dL_{m-\nu,m}&=-(m a_m+b_m)ds .
 \end{aligned}                                                       \tag{1}
$$
其余非对角元为零。允许压到实部后才取 (1)，也允许将 $c_m$ 换成更大的可积函数。以下的 $I_0\Subset I,\ J_0\Subset J$ 均可任取闭内段。假设 $a(u,s)$ 连续且
$$
 \begin{gathered}
    \frac1M\sum_{m/M\in I_0}\int_{J_0}
                   |a_m(s)-a(m/M,s)|\,ds\longrightarrow0,\\
    \sum_{m/M\in I_0}\int_{J_0}(|b_m|+|c_m|)\,ds=O(M),\qquad
    \sum_{m\in E_M}\int_{J_0}(|b_m|+|c_m|)\,ds=o(M)
 \end{gathered}                                                       \tag{2}
$$
在 $E_M$ 为段内任意 $o(M)$ 个连续整数时成立。那么
$$
 \boxed{\qquad
         \sup_{m/M\in I_0}
              \int_{J_0}|a_m(s)-a(m/M,s)|\,ds\longrightarrow0 .
       \qquad}                                                       \tag{3}
$$
因此角阶可每次任意指定，毋须去掉一份零密度例外。$s$ 上的积分仍然保留。

## 一侧增量

取不恒为零的非负 $\phi\in C_c^\infty(J)$，只在比 $I_0$ 略大的闭内段内作消元，省略首尾取整。以下所谓误差列满足
$$
     \sum_m |e_m|=O(M),\qquad
                 \sum_{m\in E_M}|e_m|=o(M)                           \tag{4}
$$
且在稍缩的内段仍有此性质。特别 $\sup_m|e_m|=o(M)$。由 (2)，$a_m$ 在任何固定半径紧段上的积分也是这样的误差列。任意有限个误差列之和或固定整数平移仍可用。

用到如下初等事实。若 $U_m-U_{m-\nu}\le |e_m|/M$，且 $U_m$ 按 $M^{-1}\sum_m$ 在 $L^1$ 中逼近某一连续函数 $U(m/M)$，则缩至内段后逼近一致。确实假定有一项偏高固定量，取它前面 $o(M)$ 项，均保持至少一半偏高。可以选这段长度为 $\eta_M M$，使 $\eta_M\to0$ 而 $L^1$ 误差为 $o(\eta_M)$，矛盾。偏低则取后面同样的项。这里可把 $\eta_M$ 下限选为 $M^{-1/2}$，从而取整不影响论证。这一事实只要求单方向的上界。

## 普通平均的主元

置 $A_m=m\int\phi a_m$。将 (1) 按 $\phi$ 积分，给对角元各加 $M^{-2}$，得到正定矩阵
$$
                  2 A_m+C_m,\qquad -(A_m+B_m)
$$
分别为对角和前一邻项，其中 $C_m=\int(\phi c_m+\nu\phi'a_m)+M^{-2}$，$B_m=\int\phi b_m$ 都满足 (4)。所有积分变量为 $s$。按前后次序逐项取 Schur 补，主元 $S_m$ 为正，首项为自身对角，随后
$$
 \begin{aligned}
      S_m&=2A_m+C_m-\frac{(A_m+B_m)^2}{S_{m-\nu}},\\
      S_m-S_{m-\nu}
         &=C_m-2B_m-\frac{(A_m+B_m-S_{m-\nu})^2}{S_{m-\nu}} .
 \end{aligned}                                                       \tag{5}
$$

按 (2)，$M^{-1} A_m$ 在带内每项平均有界。可在 $I_0$ 前方一个固定正长度的子段选起点，使 $A_m=O(M)$，由 $S_m\le 2A_m+C_m$ 得 $S_m=O(M)$。从此处向后，(5) 给所有 $S_m=O(M)$ 且最后的非负商之和为 $O(M)$。故
$$
        \sum_m |A_m+B_m-S_{m-\nu}|^2=O(M^2).
$$
因此在稍扩的目标段，$S_m/M$ 以 $L^1$ 逼近 $u\int\phi(s)a(u,s)ds$，其中 $u=m/M$。确实对上式取 Cauchy 后还要除以 $M^2$，所得误差为 $O(M^{-1/2})$，$B_m$ 用 (4)，$A_m$ 用 (2)。相邻移一格在连续极限上无影响。

由前节的一侧增量，$S_m/M$ 一致收敛到同一目标。于是 (5) 每项的非负商都是 $o(M)$，重新利用 $S_{m-\nu}=O(M)$ 及 $B_m=o(M)$ 即得
$$
   \boxed{\qquad
       \int\phi(s)a_m(s)ds
           =\int\phi(s)a(m/M,s)ds+o(1)
              \qquad\text{在目标段一致}.
          \qquad}                                                  \tag{6}
$$
选起点和缩段总可留出固定正余量。对任意固定的连续紧支权也有 (6)，用非负光滑权给总质量局部上盖，再作一致逼近即可。

## 对数平均的主元

取 $r_m=1+a_m$，$\ell_m=\int\phi\log r_m$，$\tau=\int\phi>0$。先给 (1) 加正矩阵，其二次型为
$$
                  \sum_m m(z_m-z_{m-\nu})^2\,ds .
$$
在有限块外补零，边界边也计入，对角正好是 $2m+\nu$，前邻项是 $-m$。于是用 $r_m$ 替 $a_m$，将 $c_m$ 增加 $\nu$。对绝对连续部分用 $r_m^{-1/2}$ 逐行逐列归一，奇异部分则在对角上加回 $-\nu\,d^{\rm sing}\log r_m$。这是非负测度，因为 (1) 使 $-\nu\,d^{\rm sing}r_m\ge0$，连续奇异部按正导数乘，跳跃也不变号。绝对连续导数按普通链式法则。与 02 [对数差][neighbor]中相同，不用在跳点规定归一因子的乘法。

所得正矩阵按 $\phi$ 积分、同样给对角加 $M^{-2}$ 后为
$$
 \begin{gathered}
          2m\tau+C_m,\qquad -(m g_m+B_m),\\
   C_m=\int\left(\phi\,\frac{c_m+\nu}{r_m}
                          +\nu\phi'\log r_m\right)+M^{-2},\qquad
   B_m=\int\phi\,\frac{b_m}{\sqrt{r_m r_{m-\nu}}},\qquad
   g_m=\int\phi\sqrt{\frac{r_m}{r_{m-\nu}}}.
 \end{gathered}
$$
本节中 $C_m,B_m$ 为新误差列。因 $r_m\ge1$ 且 $0\le\log r_m\le a_m$，仍有 (4)。置
$$
  \begin{aligned}
   H_m&=g_m-\tau-\tfrac12(\ell_m-\ell_{m-\nu})\\
      &=\int\phi\ h(\log r_m-\log r_{m-\nu})
        \ \ge\ \tau h\left(\frac{\ell_m-\ell_{m-\nu}}{\tau}\right),
        \qquad h(x)=e^{x/2}-1-x/2 .
  \end{aligned}
$$
仍记主元为 $S_m>0$，这次自动有 $S_m\le2m\tau+C_m=O(M)$。令 $T_m=S_m+m\ell_m$。主元递推的精确式为
$$
 \boxed{\quad
    T_m-T_{m-\nu}
       = C_m-2B_m+\nu\ell_{m-\nu}
                 -2mH_m-\frac{(m g_m+B_m-S_{m-\nu})^2}{S_{m-\nu}} .
        \quad}                                                      \tag{7}
$$
两份损失均非负。由 (6) 可在稍扩的内段上取 $\ell_m=O(1)$，故对 (7) 求和，两份损失之和均为 $O(M)$。

因为 $m\asymp M$，有 $\sum H_m=O(1)$。由 $h(x)\ge c\min(x^2,|x|)$ 得 $\sum|\ell_m-\ell_{m-\nu}|=O(\sqrt M)$。所以 $g_m$ 以带内 $L^1$ 逼近 $\tau$。另一份损失如 (5) 给出 $\sum|m g_m+B_m-S_{m-\nu}|^2=O(M^2)$。合起来 $S_m/M$ 按带内 $L^1$ 逼近 $u\tau$。而 $\log(1+x)$ 在 $x\ge0$ 为 Lipschitz，由 (2) 得
$$
      T_m/M\ \xrightarrow{L^1}\
                 u\left(\tau+\int\phi(s)\log(1+a(u,s))ds\right).
$$
目标连续，由 (7) 的一侧增量，收敛仍可改成内段一致。

现在 (7) 右边每一份损失均逐项一致为 $o(M)$。故 $H_m=o(1)$，由 Jensen 下盖 $\ell_m-\ell_{m-\nu}=o(1)$，于是 $g_m=\tau+o(1)$。另一损失给 $S_{m-\nu}=m\tau+o(M)$。从 $T_m$ 减回 $S_m$ 即得
$$
       \int\phi(s)\log(1+a_m(s))ds
        =\int\phi(s)\log(1+a(m/M,s))ds+o(1)                          \tag{8}
$$
在目标段一致。若只保留主元的平方差而抛去 $H_m$，这最后一步会缺少相邻对数差逐项趋零的保证。

## 去掉半径测试

取 $\phi\ge1$ 在 $J_0$ 上，令 $x=a_m(s), y=a(m/M,s)$。合并 (6) 及 (8) 得
$$
     \int\phi(s)
       \left\{\frac{x-y}{1+y}-\log(1+x)+\log(1+y)\right\}ds=o(1)
$$
仍对角频一致。(6) 中权 $\phi/(1+y)$ 虽依赖 $m/M$，但在连续紧支权中组成紧集，故可以用有限网。括号是 $z-1-\log z$，$z=(1+x)/(1+y)$。由于 $y$ 有共同上界，对 $|x-y|\le1$ 下盖为 $c|x-y|^2$，对 $|x-y|>1$ 下盖为 $c|x-y|$。分别用 Cauchy 和一次积分即得 (3)。

[move]: ../../20261211-ising-c4-02-entropy/front/move.md
[neighbor]: ../../20261211-ising-c4-02-entropy/front/neighbor.md
[cell]: ../../20261212-ising-12-scale-flow/cell.md
