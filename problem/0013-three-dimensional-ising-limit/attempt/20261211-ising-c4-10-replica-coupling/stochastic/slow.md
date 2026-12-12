# 任意慢增长的总参数与单次选表

沿用[标量稿](flow.md)、[原格稿](array.md)、[梯度稿](gradient.md)的全部候选输入。此处把两个极限改成只用一次深度极限。起步、主窗和频率保持固定，$q=1+n^{-1/2}$。主段一次斜率参数为 $\epsilon=A_n/\sqrt n$，其中
$$
             A_n\to\infty,\qquad A_n=o(n^{1/4}).
$$
可以在所有场律给出以前预先指定 $A_n$，例如 $\log\log(n+e^e)$。对任意场对，两条律相同的情形仍逐次取等。若在指定立方上的起步满足标量稿的严格不等式 $\ell_*\ne\tfrac12\log[Q_Y(w)/Q_X(w)]$，则
$$
 \boxed{\quad
       \lim_{n\to\infty}\ell_n/A_n=
       \begin{cases}
          c_\eta Q_X(w)/d_X & \ell_*>\tfrac12\log[Q_Y(w)/Q_X(w)],\\
          -c_\eta Q_Y(w)/d_Y & \ell_*<\tfrac12\log[Q_Y(w)/Q_X(w)].
       \end{cases}
       \quad}                                                       \tag{1}
$$
同一列的普通梯度 $P$ 还满足
$$
             \lim_{n\to\infty}\frac{\log E P^r}{A_n^2}
                    =\frac12 r(r-1)\Delta\qquad(r\in\mathbb R).     \tag{2}
$$
各个 $n$ 先按原格稿取逐次极限，随后取 (1)–(2)。也可在每个 $n$ 上选一张实际表，同时满足[微分同翻正下盖](array.md#同一表的其它预算)、[任意稀疏行和](array.md#同一表的其它预算)与 (1)–(2) 的所需误差。固定 $n$ 只需取有限多项，例如 $|r|\le n$ 的 $1/n$ 网，余下固定实 $r$ 用 $\log E P^r$ 的凸性从双侧邻点插值。其所需的是从两侧各取得**两个**相邻点，才能用邻差斜率给下盖。

## 证明

写 $\delta=n^{-1/2}$，$A=A_n$。因 $\epsilon^2=o(\delta)$，[标量稿 (8)](flow.md) 仍给
$$
      B_i\asymp \min(i+1,1/\delta),\qquad
      V_{i+1}=V_i/q+d(u_i)+O(A^2\delta).
$$
各常数从某项起与 $A,n$ 无关。取 $i_0=\lceil C_0\delta^{-1}\log n\rceil$。前 $i_0$ 步的总变化为 $O(A\delta\log n)=o(1)$。在 $i\ge1/\delta$ 时用 $|u_{i+1}-u_i|\le C A\delta^2$，原稿的几何求和给
$$
        B_i=(q/\delta)d(u_i)+O(A^2)\qquad(i\ge i_0).
$$
故在全部后续步有
$$
       \ell_{i+1}-\ell_i=
          \frac{A}{n}\big[F(\ell_i)+O(A^2\delta)\big],\qquad
       F(l)=c_\eta\frac{Q_X(w)e^{2l}-Q_Y(w)}{d_X e^{2l}+d_Y}.
$$
不需要在越来越长的区间上使用 Euler 全局误差。若起步在零点上方，$\ell_{i_0}\to\ell_*$ 仍与零点有固定间距，$F$ 在其右侧有固定正下界。误差趋零，所以此后每步向右，且对任意固定 $M>\ell_*$，至多 $C_M n/A$ 步后一直有 $\ell_i\ge M$。这批早期步占比趋零。用 $F$ 的有界性，先固定 $M$ 令 $n\to\infty$ 再送 $M\to\infty$，按全部步求平均得 (1)。在下方时取相反数同证。

对 (2)，用[梯度稿 (3)](gradient.md)的独立乘积。均方偏差的平均仍趋于 $\Delta$，且 $n\epsilon^3/A^2=A/\sqrt n\to0$。起步真梯度有固定上下界，对数代价除 $A^2$ 消失。于是得到 (2)。由此失配时，尽管每个固定阶普通梯度矩都只按 $n^{o(1)}$ 增长（取 $A_n=o(\sqrt{\log n})$），两份磁荷比中较大者仍可按 $e^{c A_n}$ 增长。这里较大者指比值及其倒数中的较大者。原格正反上盖尚未证明。
