# 交替平铺与长稀疏段不能返还单层流的对数损失

这里回答反复加入一档高密度点集、再走任意长临界稀疏段能否恢复此前损失。对[单层确定性流](critical.md)，答案是否定的，且每次磁化方差受控的层级都要收取一笔固定费用。它限制的是用两个**独立**单层速度的较小者下盖同翻的方法。它不限制[共同报告](../reveal.md)或真正的两层最优输运。证明把 t13v 的[通常梯度与磁荷分支](../../../20261211-ising-kac-fold/extremal/gradient.md)用到有间隙的多级表，另用[三近一远 (3)](../../quadratic/overlap.md)等原格工作输入。

## 可以任意选择的层级

用[数字表](digit.md)的 $B,r_j$ 与间隙条件，每级的数字数现在只要求 $2\le N_j\le B^2$，实际数字仍能按给定间隙排下。$M_j=N_1\cdots N_j$，$M_0=1$，$E_j$ 为第 $j$ 级表。定义
$$
   w_0=1,\qquad w_j=M_j q_{r_j}\ (j\ge1),\qquad
   L_j=\sum_{h=0}^j w_h,\qquad
   N_\delta(n)=\#\{1\le j\le n:w_j\ge\delta L_j\},
$$
固定 $0<\delta<1$。计数中的级别称为可用级别。第 $j$ 级的原格二点行和为 $\asymp L_j$，因为最小公共块为第 $h$ 级的点数在 $M_h/2$ 到 $M_h$ 间。因此 $w_j\ge\delta L_j$ 等价于该级站平均的方差至多为固定倍的 $q_{r_j}$，比较常数可随 $\delta$ 变化。位于其间的层级不受限制。

以整表 $A=E_n$、$P=R=r_n$ 为例，$H=X_P(f)$ 取[稀疏下盖](sparse.md)的体窗。令 $Z^b_t$ 是由独立初始标准高斯产生的确定性观测流，终点边际为 $Y_i=\sigma_i+W_i$ 在倾斜 $bH$ 下的分布。$W_i$ 为独立于自旋的独立标准正态。置
$$
             V_i(t)=g_P^{-1}\partial_b Z^b_{t,i}\ge0 ,
              \qquad |b|\le b_0 .
$$
$b_0>0$ 固定充分小。$I$ 表独立均匀标。以下结论也适用于整表乘任意**固定**正整数倍率 $k$，此时 $P=kR$，$g_{kr_j}\asymp_k g_{r_j}$，可用级别仍按原来的表计数。

**结论。** 存在 $c,C>0$，只依赖以上固定参数，使
$$
 \boxed{\qquad
   E\sqrt{V_I(1)}\le C\exp(-cN_\delta(n)).
 \qquad}                                                           \tag{1}
$$
若另一层独立地产生速度 $U_i$，$\sup_i E U_i\le C$，则 $E\min(V_I(1),U_I)\le C'\exp(-cN_\delta(n))$。这是先给定 $I$ 后用 $\min\le\sqrt{V_I U_I}$。两层完全同律时也如此。因而不能把这项当作实际最优值的上盖，同格同倾斜在交换对称的构造下始终保留正比例。

还记 $C_t$ 为真实观测的条件协方差。取固定小 $c_0>0$，$s_0=c_0/L_n$。有
$$
 \boxed{\qquad
   \int_{s_0}^1\left(1-\frac t{M_n}E\sum_{i,j\in A} C_{t,ij}\right)
                      \frac{dt}{t}\ge cN_\delta(n)-C .
 \qquad}                                                           \tag{2}
$$
故在[临界表的行和估计](row.md)里，单靠安排层级不能同时要求这种积分有界和可用级别数趋于无穷。

## 在各个可用级别分开两种梯度

本节用未倾斜的零场律。写 $\ell$ 为原格[远端系数](../charge.md)，把独立高斯私有噪声先积掉。令
$$
           A_j=M_j^{-1}\sum_{i\in E_j}Y_i,\qquad b_j=g_{r_j}
$$
（固定倍率时用其本身的格距）。在可用级别上 $\ell(A_j)=1$，$\|A_j\|_2\le C_\delta b_j$，且任意固定高矩有同一单位的上盖。对 $J(u)=\sin(\tau u)$，固定充分小 $\tau>0$，
$$
    b_j\ell(J(A_j/b_j))-E J'(A_j/b_j)\ge c_\delta>0.              \tag{3}
$$
事实上两项三阶差是
$$
         \frac{\tau^3}{6b_j^2}
                   \left(3E A_j^2-\ell(A_j^3)\right) .
$$
高斯噪声的配对项在括号内精确抵消。按[三近一远 (3)](../../quadratic/overlap.md)，任取三枚表标和一枚无穷远点，负四阶累积量除远端二点至少为 $c q_{r_j}$。五阶余项由固定高矩及 $\ell$ 在本块的一次范数上盖控制。这证明 (3)。

从 $V=Y_0$ 作为一枚格站的读数开始。以下 $V$ 不再表示观测速度。对于翻号奇、递增光滑读数 $V$，记
$$
 \alpha=\ell(V),\qquad H_V=\sum_i\partial_i V,\qquad d=E H_V.
$$
保留
$$
                  \|V\|_2\le C_1\alpha b_m,\qquad
                  \|H_V\|_2\le C_2 d                              \tag{4}
$$
于上一次使用的第 $m$ 级。下次在可用级别 $j$ 操作，两次之间至少隔开 $p$ 个可用级别。首步也跳过 $p$ 个。取 $W$ 为本块内全部第 $m$ 级子表读数的等权平均。它的 $\alpha,d$ 不变。关键在于
$$
 \frac{\|W-\alpha A_j\|_2}{\alpha b_j}
      +\frac{\|H_W-d\|_2}{d}
         \le C_{\delta,B}(1+C_1+C_2)e^{-c_{\delta,B}p}.            \tag{5}
$$

为证第一项，把每个子表的 $V-\alpha A_m$ 作零磁荷残差，二范数至多 $C_\delta(1+C_1)\alpha b_m$。$m=0$ 对应单站，残差为零。相隔至第 $h>m$ 级才同块的两份残差，协方差由[双缓冲 (4)](../tree.md)上盖为
$$
        C_{\delta,B}(1+C_1)^2\alpha^2 q_{r_h} B^{-2\gamma(h-m)}
$$
某个 $\gamma>0$，最相邻级可调常数。私有噪声在分离时先积分。按级计数，归一第一项的平方只需支付
$$
  C_{\delta,B}(1+C_1)^2\,
      \frac{w_m+\sum_{m<h\le j} w_h B^{-2\gamma(h-m)}}{w_j}.       \tag{6}
$$
每个可用级别 $l$ 有 $L_l\ge(1-\delta)^{-1}L_{l-1}$，故 $w_m/w_j\le\delta^{-1}(1-\delta)^p$。同时固定倍径比较和有界分支数给 $w_h\le C_B^{h-m}w_m$。将和分成 $h-m\le\theta p$ 与其余两段，前段取 $\theta>0$ 充分小，后段用 $L_j/w_j\le1/\delta$，得到所需指数小量。这里没有用中间层都可用的假设。

对第二项，在同一子表用 (4)。不同子表的 $H_V$ 非负，相隔至第 $h$ 级时，按[相对混合](../../fk/mixing.md)其协方差至多 $C_B d^2 B^{-a(h-m)}$，其中 $a>0$ 可缩小。对最相邻的有限档也可用 (4) 调常数。因 $M_h/M_j\le2^{h-j}$，求和得 (5)。

## 逐站预算与小二阶范数

固定小 $\epsilon>0$，分为
$$
          V_\pm=W/2\pm\epsilon\alpha b_j J(W/(\alpha b_j)).
$$
令标量函数导数在 $[1/4,3/4]$ 内。两子项的两种系数各在父系数的四分之一与四分之三间，磁荷用 FKG。按 (5)、(3) 与链式法则，
$$
    \frac{\ell(V_+)}{\alpha}-\frac{E H_{V_+}}d
                  \ge\epsilon c_\delta/2
$$
只需先选足够大 $C_1,C_2$，再取 $p$ 充分大。(4) 的保持用 $\|W\|_2\le(C_\delta+1)\alpha b_j$、$\|H_W\|_2\le2d$ 和两子项的 Lipschitz 常数。故可按每隔 $p+1$ 个可用级别作一次分支。总共至少 $cN_\delta(n)-C$ 步。

在最后使用的第 $l$ 级，把满足 $d\ge\alpha$ 的叶读数相加得 $F$。根据[两份系数的收缩 (9)](../tree.md)，所有叶上较小系数的和至多 $C e^{-cN_\delta(n)}$。所有叶之和恰为 $A_l$，故
$$
 \begin{split}
   0\le M_l\partial_i F\le1,\quad
    \frac1{M_l}\sum_i E[1-M_l\partial_i F]&\le C e^{-cN_\delta(n)},\\
                      \|F\|_2&\le C b_l e^{-cN_\delta(n)} .
 \end{split}                                                        \tag{7}
$$
有限个可用级别的情形直接调常数。下文把 $F$ 在所有第 $l$ 级的平移副本上使用。与最后一级的真实空间距离可以任意大。

## 对任一体窗倾斜测量

回到 $bH$，$|b|\le b_0$。任一第 $l$ 级块上，
$$
                   |\operatorname{Cov}_b(F,H)|
                             \le C g_P e^{-cN_\delta(n)} .         \tag{8}
$$
先说明 $\|F\|_{2,b}\le C b_l e^{-c'N_\delta(n)}$。零场下 $F,A_l-F$ 均为奇递增函数，在自旋与独立高斯的积空间上正关联。展开 $A_l^6$，有奇次因子的混合项由 FKG 非负，其它混合项直接非负，故 $E F^6\le E A_l^6\le C b_l^6$。与 (7) 插值到四阶，再用倾斜密度二范数换律。该密度界和 (7) 第一行还给 $1-M_l\partial_I F$ 的倾斜期望指数小量，其中 $I$ 在本块均匀。

计算 (8) 时把 $H$ 分为距该块中心 $C_0 r_l$ 内外两部分。内部分的中心化二范数至多 $C (r_l/P)^3 b_l/g_P$，由体窗权重和任意实场二点比较。乘上 $F$ 的二范数后用 $(r_l/P)^3 b_l^2\le C g_P^2$ 即够。远处每站 $y$ 对本块的条件赔率影响至多 $C G(y-x)/b_l$，$x$ 为块中心，这正是[外部变化稿 (2)](variation.md)的单远站版本，不需数字集的稀疏计数。故协方差至多 $C E_b|F|\,G(y-x)/b_l$。按 $H$ 的站点权求和至多 $C E_b|F| g_P/b_l$。证明 (8)。

对 $E_b F(Y)$ 在 $b$ 求导，左边由确定性流链式法则给
$$
   E\big[M_l\partial_I F(Z^b_1)\ V_I(1)\big]
                  = g_P^{-1}\operatorname{Cov}_b(F,H).
$$
这里的 $V_I$ 回到观测速度，先在各个末级子表上取均匀位置，然后按子表平均。有限表的原始条件期望及其导数有界，故可作此换序。写 $p_I=M_l\partial_I F$。由 (7) 的换律、(8) 和 $E V_I(1)\le C_f$，
$$
     E\sqrt{V_I(1)}
       \le (E p_I V_I(1))^{1/2}
                    +(E V_I(1))^{1/2}(E(1-p_I))^{1/2}.
$$
这证明 (1)。

最后按[起点尾界 (2)–(3)](critical.md)，将 $n+1$ 换为真实行和上盖的单位 $L_n$，有 $E\log V_I(s_0)\ge\tfrac12\log s_0-C$。证明只用了实场三点上盖和二点行和。沿路径的对数导数下盖给
$$
 E\log V_I(1)\ge -C-\tfrac12\int_{s_0}^1
       \left(1-\frac t{M_n} E\sum_{i,j} C_{t,ij}\right)\frac{dt}t .
$$
而 Jensen 与 (1) 给 $E\log V_I(1)\le C-c N_\delta(n)$，得到 (2)。

特别地，在每次大幅平铺后都把归一方差压到任一固定上盖，就有一档可用级别。即使两次之间插入任意多的[临界档](critical.md)，(1)–(2) 仍然计入全部这样的平铺。此结论要求固定基数与各子块之间的几何间隙。没有声称任意几何的多尺度观测都满足同一式子，也没有排除在两层之间共同选择观测的做法。
