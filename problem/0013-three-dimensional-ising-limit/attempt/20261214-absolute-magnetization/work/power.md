# 分档幂权与纯幂单位的临界指数

取题定原格，记 $B_n=[0,n)^3\cap\mathbb Z^3$、$v=n^3$、$U_n=\sum_{B_n}\sigma_x$，总和不乘格胞体积。$Q_n=E U_n^2$，$\bar\chi_n=Q_n/v$。取[分档稿](partition.md)的 $D,S_c$ 及[份额](share.md) $\omega_n$。下文的 $P(h)$ 专指每站齐次磁压，$m=P'$。只在标明处使用临界幂界。

## 同时增加体积和阈值

有逐档的原格单调性
$$
 \begin{aligned}
    d_n(h)&=v^{-1}D(h\mathbf1_{B_n})
                 \ \uparrow\ d(h)=P(h)-hm(h)/2,\\
    S_{vc}(U_n)&=1/d_n^{-1}(c)\ \uparrow\ 1/d^{-1}(c),\\
    v^{-1}\mathcal N_{vc}(U_n)^2
            &\ \uparrow\ \sup_{h>0}2[P(h)-c]/h^2 .
 \end{aligned}                                                     \tag{1}
$$
每个箭头沿**全体正整数** $n$，$h,c>0$ 固定。长方盒也可逐边增加。写 $S_c(U_n)$ 指 $S_c(\mathbf1_{B_n})$。

证明用同一原格上的平移和 GHS。$A\mapsto D(h\mathbf1_A)$ 的单点增量随已有集合增加而非减，因为 [分档稿 (1)](partition.md) 的矩阵逐项非负。对 $K(A)=\log E e^{h\sum_A\sigma}$ 同样成立，用 FKG 即可。按字典序逐点加入，将除以体积的结果写为均匀一站的平均增量。把取到的站平移到零，三个坐标由同一组三个独立均匀数 $u_i\in[0,1)$ 取 $\lfloor nu_i\rfloor$。每侧可用的长度都随 $n$ 非减，已加入的站是平移后的盒同固定字典序负半部的交。因此这两个每站量都单调。

每站 $K$ 趋于 $P$ 由热力学极限，固定 $h>0$ 时凸性及齐次磁压可微给导数收敛。$d$ 连续严格增，从零到无穷。可由正场解析、单调以及 $h-\log 2\le P(h)\le h$ 看出，左界也可用零场 FKG 让盒中所有自旋取正。故反函数逐点收敛。末式直接交换两个上确界。

## 一族无指定探针的定标

任意非零有限非负格窗 $f$ 取
$$
 \begin{aligned}
   L_\alpha(f)^2
      &=2\int_0^\infty c^\alpha S_c(f)^2\,dc
       = Q(f) E_{\omega_f}c^\alpha\\
      &=\frac4{1+\alpha}\int_0^\infty
                    D(t f)^{1+\alpha}\,\frac{dt}{t^3},
                     \qquad -1/2<\alpha<1 .                        \tag{2}
 \end{aligned}
$$
末步以 $1/t^2=\int_t^\infty 2s^{-3}ds$ 换序。零点 $D(tf)=O_f(t^4)$，无穷远为 $O_f(t)$，故积分有限。由分档凸性和 Minkowski，$L_\alpha$ 正齐次、凸、逐站非减且保留增键序。$\alpha=0$ 恰好给标准差。除 $\alpha=0$ 外，末行只需测正场的压强与磁化，也未指定要规范到同一方差的窗。

令 $p=1+\alpha$，以 $L_\alpha(U_n)$ 简记盒读数。由 (1) 与单调收敛，
$$
 \boxed{\quad
    n^{-3p} L_\alpha(U_n)^2
       \ \uparrow\
       I_\alpha:=\frac4p\int_0^\infty d(h)^p\frac{dh}{h^3}
                         \in(0,\infty].
 \quad}                                                            \tag{3}
$$
只要 $I_\alpha$ 有限，$L_\alpha(U_n/v)\sim\sqrt{I_\alpha}\,n^{-3(1-\alpha)/2}$，该纯幂渐近无须假定 C。读取的是同一批自旋的非线性定标，需另判按此定标的场是否非退化。

## 哪一档会淹没临界涨落

对 $0<\alpha<1$ 有
$$
 \|d\|_{L^p(dh/h^3)}\le \|P\|_{L^p(dh/h^3)}
              \le \frac p{p-1}\|d\|_{L^p(dh/h^3)} .                 \tag{4}
$$
因为 $P(h)=2\int_1^\infty d(uh)u^{-3}du$，由 $P(h)/h^2$ 的导数及无穷端零值即得。Minkowski 中 $\|d(u\cdot)\|_p=u^{2/p}\|d\|_p$。同一比较对任何有限盒的 $K$ 和 $D$ 成立，常数与图、窗无关。

记 $\chi_r=\sum_{|x|_\infty\le r}G(x)$、$s=\limsup_{r\to\infty}\log\chi_r/\log r$。采用[正场稿 (6)–(7)](../../20261211-tangent-uniqueness/field/positive-field.md#全小场的指数与标度读数)及其所用的 $3/2<s\le2$，不采用全尺度平方泡估计。因 $hm(h)/2\le P(h)\le hm(h)$，
$$
 \liminf_{h\downarrow0}\frac{\log P(h)}{\log h}=\frac6{3+s},
 \qquad
 \boxed{\quad I_\alpha<\infty\ \text{若 }\alpha>s/3,\qquad
               I_\alpha=\infty\ \text{若 }0<\alpha<s/3 .\quad}      \tag{5}
$$
严格上侧取略小于下极限的幂作上界。严格下侧沿达到下极限的列，单是 $[h,2h]$ 的积分就无界。这里没有假定 $\chi_r$ 的对数指数有极限。特别地 $\alpha>2/3$ 时已可得一个显式非空的纯幂范围。

若 $\alpha>s/3$，有 $Q_n/L_\alpha(U_n)^2\to0$，因为 $\bar\chi_n\le\chi_n$。此时按盒 $L_\alpha$ 定标的整个场趋零，由平移铺盒及 Wick 矩界亦可见。若 $\alpha=s/3$ 且 $I_\alpha<\infty$，仍然退化。事实上 (4) 和 $P$ 单调给 $P(h)^p/h^2\to0$。取 $h_n=1/\sqrt{Q_n}$，由 (1) 证明中的每站 $K$ 比较得
$$
           P(h_n)\ge n^{-3}\log(3/2),\qquad
           P(h_n)^p/h_n^2\ge c_p \bar\chi_n/n^{3\alpha}.
$$
这里 $h_n\to0$，故结论成立。若已知 $\bar\chi_n\sim Cn^s$，此端点的 $I_\alpha$ 必为无穷，且 (3) 使端点定标同样淹没原场。**纯幂单位出现与该单位能保留非零场是两个独立要求。** (3)–(5) 没有证明 $\chi_r$ 的纯幂渐近，也没有证明 C。

## 整段的下界与临界点

下式量化哪些格距在 (3) 中累积。取 $0<\alpha<1$，
$$
 x_n=\bar\chi_n/n^{3\alpha},\quad
 A_n=L_\alpha(U_n)^2/n^{3p},\qquad
             \frac{A_n}{x_n}=E_{\omega_n}c^\alpha .
$$
仅由原格上的平移、正关联、GHS 和 Wick 即得
$$
       \boxed{\quad A_n\ge c_\alpha
            \sum_{\substack{r=2^j\le n\\j\ge0}} x_r .\quad}        \tag{6}
$$
事实上令 $h_r=Q_r^{-1/2}$，$Q_{2r}\ge8Q_r$ 由分八盒及正相关，故 $[h_r,2h_r]$ 互不相交。在该带上每站盒压 $k_n(h)=n^{-3}\log E e^{hU_n}$ 至少为 $k_r(h_r)\ge r^{-3}\log(3/2)$。在 (2) 用 (4) 的有限盒版把 $d_n$ 从下换成 $k_n$，逐带积分得 (6)。末端另有 $A_n\gtrsim_\alpha x_n$，单用 $r=n$ 即可。

因此只要 $E_{\omega_n}c^\alpha\le C$ 一致成立，必有 $\epsilon>0$ 使
$$
   \boxed{\qquad
        \bar\chi_N/\bar\chi_n\ge c(N/n)^{3\alpha+\epsilon}
                         \qquad(1\le n\le N).\qquad}               \tag{7}
$$
写 $T_j=\sum_{i=0}^j x_{2^i}$。由 (6)，$x_{2^j}\ge c T_j$，从而 $T_{j-1}\le(1-c)T_j$，迭代即得二幂版。取整可用 $\bar\chi_n$ 单调及 $\bar\chi_{2n}\le8\bar\chi_n$，分别来自上述每站 $K$ 的二阶展开及八盒的 Cauchy–Schwarz。特别地，$\alpha=s/3$ 时即使 $I_\alpha=\infty$，也必有一列使归一场趋零。若 $\bar\chi_n$ 正则变化、指数 $s$，则沿全列趋零，因为 (6) 中最末任意固定数目的二幂项分别与 $x_n$ 渐近相等。

反向只用[全宽比较](../../20261211-critical-magnetic-path/paper/scale.tex)和[正场稿 (1)](../../20261211-tangent-uniqueness/field/positive-field.md)。假设 $w_r=(\sum_{|z|_\infty\le r}G(z)^2)/(\chi_r^2/r^3)$ 一致有界。由 $\bar\chi_r\asymp\chi_r$，$h_r$ 与所引稿的 $b_r$ 同阶，$k_n(h_r)\le P(h_r)\lesssim r^{-3}$。在 $h\ge1$ 用 $k_n(h)\le h$，在相邻二幂的 $h_r$ 之间用此每站上盖，在最后 $0<h<h_{2^{\lfloor\log_2 n\rfloor}}$ 用 $k_n(h)\le\bar\chi_n h^2/2$。相邻两带的端点比有统一界。代入 (2)，得到
$$
         \boxed{\qquad A_n\asymp_\alpha\sum_{r=2^j\le n}x_r ,
                                   \qquad j\ge0 .\qquad}           \tag{8}
$$
这里常数也依赖 $w$ 的上界。(7) 使右边被 $C x_n$ 控制，故与统一矩界等价。

在 $1/2\le\alpha<1$，(7) **本身**推出 $w$ 有界。由壳上盖 $\sum_{|z|_\infty\sim r} G^2\lesssim\chi_r^2/r^3$，再用 $2(3\alpha+\epsilon)-3>0$ 求和。于是此范围的等价性无需先取全尺度平方泡稿为假设。特别有
$$
  \sup_n E_{\omega_n}\sqrt c<\infty
       \quad\Longleftrightarrow\quad
   \sup_n w_n<\infty .                                             \tag{9}
$$
反向因壳下盖给 $\sum_{r=2^j\le n}\chi_r^2/r^3\lesssim\chi_n^2/n^3$，重复 (7) 的几何增长推理即得严格大于 $3/2$ 的滑动指数。

以 $L_\alpha$ 选单位时，(7) 给出的正余量还允许把 $\alpha$ 增大一小段。故有效定标的区间在这里有开端点。在其内部，(8) 与 $A_n\gtrsim x_n$ 确保和标准差一致可比，且更高次的统一矩给尾部一致可积。这说明仅靠把幂权调到临界值，不能直接得到非零纯幂极限。
