# 有号场的几何间隔与净磁荷级数

沿用[实际振幅](amplitude.md)、[有号首项][rank]及[两种屏蔽类型](extremal/dichotomy.md)的输入。这里各组间只需充分大的固定倍率。外场组内的形状可以任意，兼容硬钉和软场。使用实际磁荷，不使用配对切线的唯一性。

## 量与结论

在正轴上取 $o_j=d_j e_1$，$d_{j+1}\ge Ld_j$，$L$ 为充分大的固定数。$h_j$ 支在 $B_{s_j}(o_j)$，$1\le s_j\le \epsilon d_j$，$\epsilon$ 固定充分小。$\ell$ 是原格远端泛函，$W_h$ 是原格单独加 $h$ 的归一密度。置
$$
 \begin{gathered}
 g_j^\circ=\sqrt{G(0,o_j)},\quad
 c_j=\ell(W_{h_j}),\quad a_j=\ell(W_{|h_j|}),\\
 t_j=g_j^\circ a_j,\quad x_j=g_j^\circ c_j,\quad
          \rho_j=(s_j/d_j)^\gamma,\quad p_j=|x_j|+\rho_j t_j .
 \end{gathered}
$$
$\gamma>0$ 可取固定小常数。$|x_j|\le t_j\le C(s_j/d_j)^\alpha$，$\alpha>1/2$ 是磁幂界的衰减指数。令 $b_n$ 是前 $n$ 组给出的归一截断二点在远端的极限，$b_0=1$。则每个 $b_n$ 严格正，存在 $\lambda>0$ 使
$$
 \boxed{\quad
    \left|-\log b_n-\sum_{j\le n} x_j^2\right|
       \le C\sum_{j\le n}(\rho_j t_j^2+x_j^4)
                         + C L^{-\lambda}\sum_{j\le n}p_j^2 .
       \quad}                                                       \tag{1}
$$
若 $\sum_j\rho_j t_j^2<\infty$，则
$$
    \boxed{\qquad
       \lim_n b_n>0
                 \quad\Longleftrightarrow\quad
              \sum_j G(0,o_j)\ell(W_{h_j})^2<\infty .
           \qquad}                                                  \tag{2}
$$
两边类型的极限都存在。固定整个无穷表再送远站沿负轴至无穷，所得比值仍趋于 $\lim b_n$。若 $b_n\to0$，这个零极限对全部方向成立。若 $d_{j+1}/d_j\to\infty$，$s_j/d_j\to0$，且净荷平方和发散而余项级数收敛，则 $-\log b_n\sim\sum_{j\le n}x_j^2$。

## 在每组以前保留两份函数

用 $P_S$ 表给出界面 $S$ 的原格条件期望。取 $\Sigma_j=\partial B_{\lfloor d_j/5\rfloor}(0)$，$M_j=P_{\Sigma_j}\sigma_0$，有 $\|M_j\|_\infty\le C g_j^\circ$。前 $j-1$ 组的归一权记为 $U$，只要 $b_{j-1}>0$，令
$$
        F=(\sigma_0-E_U\sigma_0)U/b_{j-1}.
$$
则 $E U=1,\ EF=0,\ \ell(F)=1$。在 $\Sigma_j$ 上记
$$
     U_j=P_{\Sigma_j} U,\qquad F_j=P_{\Sigma_j} F,\qquad
     e_j=\|U_j-1\|_\infty+
             \|F_j-M_j\|_\infty/g_j^\circ .
$$
$e_1=0$。这是各步都重新以已得到的响应定标。下面直接归纳，所以不用先假定它有一致正下界。

把当前第 $j$ 组的权投到绕 $o_j$ 半径 $\lfloor d_j/5\rfloor$ 的界面，记为 $W$。由[环带稿 (9)](series.md)的外片估计，写 $N$ 为 $\sigma_{o_j}$ 在该面上的预测，
$$
  E W=1,\quad \ell(W)=c_j,\quad
  W_{\rm o}=c_j N+O_\infty(\rho_j t_j),\quad
  W_{\rm e}=1+O_\infty(\rho_j t_j^2),\quad
             \|W-1\|_\infty\le C p_j .                             \tag{3}
$$
下标 o、e 指翻号奇偶。将 (3) 应用于任意有号场，只需[振幅稿 (3)](amplitude.md)和外层奇偶投影。它不用合并稿的单向同号比较。

## 单步与误差递推

以下省略 $j$，$g=g_j^\circ$。两界面分开，故加本组后计算均值和无穷远磁荷时可以先作上面两次投影。令
$$
         p=E U_j W,\qquad r=E F_j W,\qquad
         P=\ell(U_j W),\qquad Q=\ell(F_j W).
$$
则 $b_j/b_{j-1}=Q/p-rP/p^2$。当 $e=e_j\le1$，利用 (3)、$E M_j N=g^2$ 以及联合盒磁荷以 $C/g$ 乘一次范数为上盖，有
$$
 \begin{aligned}
 p&=1+O(e p_j),\qquad
             r=g\,[x_j+O(\rho_j t_j+e p_j)],\\
 P&=g^{-1}[x_j+O(e)],\qquad
             Q=1+O(\rho_j t_j^2+e p_j).
 \end{aligned}                                                       \tag{4}
$$
末项用 $\ell(F_j)=1$，以及 $\ell(M_j W_{\rm o})=0$。在 $rP$ 中，$\rho_j t_j |x_j|\le\rho_j t_j^2$，故
$$
      l_j:=b_j/b_{j-1}=1-x_j^2+O(\rho_j t_j^2+e_j p_j).
                                                                    \tag{5}
$$
选 $\epsilon$ 小即可保证 $l_j\ge1/2$。

向下一界面传递前的两份函数是
$$
        U'=\frac{U_j W}{p},\qquad
        F'=\frac{(F_j-r U_j/p) W}{p l_j}.
$$
归一和中心化直接给 $E U'=1, EF'=0,\ell(F')=1$。两份函数距 $1,M_j$ 的上确界按各自单位至多 $C(e_j+p_j)$。给定下一界面时，用一般混合于 $U'-1$，再用[有号投影][rank]于 $F'-M_j$，后者的磁荷**恰为零**，且 $P_{\Sigma_{j+1}}M_j=M_{j+1}$。于是
$$
             e_{j+1}\le C(d_j/d_{j+1})^\lambda(e_j+p_j).           \tag{6}
$$
这里用了两界面以外的最近邻隔断，故已投影的 $F',U'$ 给下一外面的预测与保留前面全部原始场完全相同。

固定 $L$ 大使 $C L^{-\lambda}<1/4$，再把 $\epsilon$ 减小，就闭合 $e_j\le1$ 及 $b_j>0$ 的归纳。由几何卷积
$$
               \sum_{j\le n} e_j p_j
                        \le C' L^{-\lambda}\sum_{j\le n}p_j^2 .
$$
将 (5) 取对数即得 (1)。若净荷和余项都可和，实际单步对数损失**绝对**可和。若净荷平方和发散而余项可和，则 $p_j^2\le2x_j^2+2\rho_j t_j^2$，吸收误差给出趋零。若两个几何比例都趋于理想端点，对任意晚的尾段可将 $C'L^{-\lambda}$ 取到任意小，尾段初值的几何衰减只花有限常数。这给最后的等价式。

## 先固定无穷表

在 $|z|_\infty=n$ 时，将截断放到两组之间。具体取 $j$ 为最后一个 $d_j\le n/C_0$ 的组，$C_0$ 固定充分大。面半径取 $\min(n/10,d_{j+1}/4)$，与 $n$ 可比，且距第 $j$ 组至少固定大倍，因 $L$ 充分大。记这张面为 $S$，此时后续各组与它分开。在此投影前 $j$ 组的归一权 $U$ 和 $F=(\sigma_0-E_U\sigma_0)U/b_j$。由 (6) 的同一证明，其距一和 $M=P_S\sigma_0$ 的上确界分别至多 $C(e_j+p_j)$ 和 $C g_n(e_j+p_j)$。在 (2) 的正极限情形有 $p_j\to0$，由 (6) 又有 $e_j\to0$。对任意 $z$，以全部后续场为基础，按[有号图样的共同实场赔率][odds]，给原点内界面任意两图样时 $\sigma_z$ 的均值差至多 $C g_n$。这一步用界面至单点的接线比较，距离和半径都与 $n$ 可比且点在面外。故归一到原点界面后，$U$ 有一致正下界，$F$ 有 $C g_n$ 上盖，跨过界面的协方差除以 $G(0,z)$ 至多 $C b_j$。这已给零极限的全方向上盖。若 $z$ 为固定站，有限体积与无穷表极限均可先用实场的统一边界影响处理。

当 $z=-n e_1$ 且 $b_j$ 趋于正数，给 $z$ 也取半径 $c n$ 的完整界面。两边的单点投影都为 $O(g_n)$，可先用前述 $1+o(1)$ 与 $M+o(g_n)$ 分别替换原点的 $U,F$，对归一协方差的误差为 $o(1)$。固定 $K\gg1$。对 $d_{j+1},\ldots,d_l\le K^2 n$ 的各中间组，一共有 $O_K(1)$ 个。可将每组先投到自己的 $d_i/5$ 界面，彼此互不接触，也不碰原点及负轴端的两面。由 (3)，每份条件权均为 $1+o(1)$，因为 $p_i\to0$。所有更外组的权可以同时保留。于是直接去掉这些中间组只花 $o_K(1)$ 的相对误差。最后再用两区混合，去掉全部更外组只花 $C K^{-2\alpha}$。这时两面的预测配对恢复零场 $G(0,z)$，两端均值恢复零。先送 $n$ 再送 $K$ 即证负轴结论。

[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[odds]: ../20261211-tangent-uniqueness/box/posterior.md
[mix]: ../20261211-tangent-uniqueness/fk/mixing.md
