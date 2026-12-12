# 固定数目的单站硬钉与一枚远端自旋

使用 t13s 的[奇块投影和偶块融合 (1)、(3)](../../20261211-tangent-uniqueness/higher/odd-projection.md)、[逐点磁矩](../../20261211-tangent-uniqueness/field/point-zero.md)、[远端磁响应恢复](../../20261211-tangent-uniqueness/transport/charge.md)和本端的[相对投影](order.md)。对象仍为最近邻临界零场自由态。

**结论。** 若 C 失败，则存在固定的正整数 $D<E$，一张有限非空表 $(a_i,b_i,\epsilon_i)$，其中 $a_i,b_i\in\mathbb Q^3$，$\epsilon_i=\pm1$ 且 $\sum_i\epsilon_i=0$，使下式沿两列整数 $R\to\infty$ 分别严格为正和严格为负，
$$
 \boxed{\quad
 E\left[\sigma_{R^E e_1}\,\middle|\,
       \sigma_{\lfloor R^D a_i\rfloor+\lfloor R b_i\rfloor}
                            =\epsilon_i\quad\text{对所有 }i\right].
 \quad}
 \tag{1}
$$
所有硬钉点最终彼此不同。只需把 $a_i$ 取为第一轴上的整点。可以沿公共分母的整数倍取两列而免去取整。两列的严格符号都有同一自然量级的余量，见 (8)。

与[同尺寸硬钉](capacity.md)相比，点数这次不随 $R$ 增长。代价是各组之间的距离使用了高次幂。尚未证明固定有限图样 (1) 的符号不能来回改变。

## 各阶独立换单位的远端磁荷

对于实际切线 $X$，记
$$
 L_X(f)=\frac{\mathcal L_X(e^{X(f)})}{E e^{X(f)}},
 \qquad B_{m,X}=D^m L_X(0).
$$
$B_1[g]=\int g$，偶数阶为零。每个奇数 $m$ 的张量是带一条归一远腿的 $m+1$ 阶连通累积量。暂略下标 $X$，写 $K$ 为二点密度。

对任一固定光滑紧支概率窗 $g$、任意实光滑紧支 $f$，在 $t=0$ 逐个 Taylor 系数有
$$
      D L(tf)[\tau_y g]=
                     1-K(y)\big(L(tf)^2+o(1)\big),
                    \qquad |y|\to\infty .
 \tag{2}
$$
记 $M(f)=Ee^{X(f)}$。左边为
$$
 \frac{\mathcal L_X(X(\tau_y g)e^{t X(f)})}{M(tf)}
                    -L(tf)\frac{E[X(\tau_y g)e^{t X(f)}]}{M(tf)} .
$$
第二项中后一个比为 $K(y)(L(tf)+o(1))$，见[远端展开](remote.md)。第一项的分子为 $M(tf)+o(K(y))$。确实固定偶数阶 $l$ 后，在 $\mathcal L_X$ 定义中加入又一枚极远窗 $\rho_z$。$l$ 枚局部标记与 $y,z$ 两枚外标的乘积协方差由[偶块融合 (1)](../../20261211-tangent-uniqueness/higher/odd-projection.md)上盖为
$$
                 C_{l,f,g}\,|y|^{-\gamma}K(y)K(z)
                  \qquad (|z|\ge 2|y|\gg1).
$$
因为 Wick 上盖只须保留跨组配对，必用两条外腿。局部其余配对绝对可积，格上可先用绝对窗，取切线后再令 $|z|\to\infty$。奇数阶为零。这证明 (2)，无需在无穷级数中取统一误差。

**识别引理。** 若两枚题面方差一的切线 $X,Y$ 满足对每个奇数 $m\ge3$，有一个可以依赖 $m$ 的实数 $c_m$ 使 $B_{m,X}=c_m B_{m,Y}$，则两条切线全律相同。而且每个这样的 $B_m$ 都不为零。

先确证非零。用 $[t^l]$ 表取系数。若 $B_{m-2}$ 非零，则多项式 $P(f)=[t^{m-1}]L(tf)^2$ 也非零。因为
$$
           D P(f)[\tau_y g]\ \longrightarrow\
                        2[t^{m-2}]L(tf)
$$
由 (2) 得出。再用 (2) 本身，$B_m$ 必非零。从 $B_1$ 开始归纳即得。

取光滑单位磨光核 $\phi_{h,x}$，对任意紧支光滑实 $b,g$ 有
$$
 \lim_{h\downarrow0}
    \int b(x)B_3[\phi_{h,x},\phi_{h,x},g]\,dx
                 =-2\int b(x)(K*g)(x)\,dx .
 \tag{3}
$$
事实上 $B_3[u,u,g]$ 等于
$$
  \mathcal L_X((X(u)^2-E X(u)^2)X(g))-2 K(u,g)\int u.
$$
磨光平方积分的中心化量在 $L^2$ 消失，见[短点平方](../../20261211-tangent-uniqueness/field/square.md)。在固定局部盒用 $\mathcal L_X$ 的一次范数上界即可得到 (3)。故三阶比例给 $K_X=c_3K_Y$，题面规范迫使 $c_3=1$。较高阶依次用 (2) 和前述非零多项式 $P$，得 $c_m=1$。所有 $B_m$ 相同，沿每一实紧支源的 $L$ 在零点展开相同，实解析延拓和远端磁响应恢复给出结论。

## 固定标记的逐点系数

写 $u_R=R^3/A_R\asymp1/g_R$，$A_R$ 为高斯窗标准差。给定有序互异点组 $b_1,\ldots,b_m$，取 $x_i=\lfloor R b_i\rfloor$。定义
$$
  U_R(t)=
    \frac{\ell(\prod_i(1+t_i\sigma_{x_i}))}
         {E\prod_i(1+t_i\sigma_{x_i})},\qquad
      B_{m,R}=u_R^{m-1}[t_1\cdots t_m]U_R(t) .
 \tag{4}
$$
此处 $B_{m,R}$ 使用当前点组。沿收敛至 $X$ 的任一原格列，$B_{m,R}$ 在互异点组的每个紧集上趋于连续密度 $B_{m,X}(b_1,\ldots,b_m)$。

说明归一及密度识别。任意奇数子标记 $I$ 有
$$
         \ell(\sigma_I)\le C_m\sum_{i\in I}
                   \operatorname{Wick}(I\setminus\{i\}),
$$
由外腿除以远端二点后取极限。对固定互异点组，$u_R^{|I|-1}\ell(\sigma_I)$ 一致有界。[奇块首项 (3)](../../20261211-tangent-uniqueness/higher/odd-projection.md)使这个量能由距离 $lR$ 的一枚外站归一后逼近，误差为 $O(l^{-\gamma})$，常数对紧集一致。先固定 $l$ 用[逐点磁矩](../../20261211-tangent-uniqueness/field/point-zero.md)传递，再送 $l$ 至无穷。各偶矩乘 $u_R^{|I|}$ 同样传递。取 (4) 的多项式系数即有局部一致收敛。

在每个有界区域，所有这些逐胞归一核由有限个部分 Wick 配对之和上盖，腿核至多 $C(1+|x-y|^{-2b})$，其中 $b<3/4$。每个标记只用一次，因此可积且无对角余项。对固定光滑窗按各槽积分，形式变量各只取一次与把乘积改成指数的相应混合系数相同。格上 $\mathcal L$ 的单位是 $\ell/u_R$，每一磁槽带 $u_R$，正好得到 (4)。按[远端读数稿 (3)](../../20261211-tangent-uniqueness/transport/charge.md)及指数矩传递，识别为 $B_{m,X}$ 的密度。

## 把 Walsh 系数变成同一张真实硬钉图样

若 $m\ge3$ 为奇数，取所有 $\varepsilon\in\{\pm1\}^m$，$\omega_\varepsilon=\prod_i\varepsilon_i$。因每个奇子集磁荷为 $O_m(u_R^{1-|I|})$，偶子集矩为 $O_m(u_R^{-|I|})$，固定互异点组有
$$
  u_R^{m-1} 2^{-m}\sum_\varepsilon
              \omega_\varepsilon U_R(\varepsilon)
                 = B_{m,R}+O_m(u_R^{-2}).
 \tag{5}
$$
确实把 (4) 的分母在一处作几何展开，其非恒定部分在 $|t_i|\le1$ 时为 $O_m(u_R^{-2})$。Walsh 平均恰留下每个指标指数均奇的项。总次 $m$ 给所需系数，其余总次至少 $m+2$，总次 $l$ 的每项为 $O_m(u_R^{1-l})$（固定总次），可在分母幂次 $m+1$ 截断后用几何尾直接估计。

对 $\varepsilon$ 逐项，$U_R(\varepsilon)$ 正是给定这组站符号后的格磁荷，因此 $\omega_\varepsilon U_R(\varepsilon)$ 只须将全部符号同乘 $\omega_\varepsilon$。对各个 $i$，
$$
                       \sum_\varepsilon\omega_\varepsilon\varepsilon_i=0 ,
$$
所以每张合集正负数目相等。把全部 $2^m$ 枚点组相距 $R^D$ 放置，沿第一轴的不同整数倍即可。由[硬钉磁荷稿 (3)](capacity.md)及其后证明，
$$
 \ell_{\rm all}=
              \sum_\varepsilon\omega_\varepsilon U_R(\varepsilon)
                      +O_m(u_R R^{-(D-1)\gamma}) ,
 \tag{6}
$$
这里 $\ell_{\rm all}$ 表全体图样的格磁荷。该证明只需各组直径至多固定倍 $R$，固定组数，不依赖各组的站数或概率。再多放任意固定有限份这样的合集也一样，允许各份再整体翻号。取 $D$ 使 $(D-1)\gamma>bm$，则 (6) 误差为 $o(u_R^{1-m})$。

## 单站的严格符号

若 C 失败，取两列极限 $X,Y$ 不同。由识别引理有奇数 $m\ge3$ 使 $B_{m,X},B_{m,Y}$ 不成比例。于是有两枚有理互异点组 $A,B$ 使
$$
    \begin{pmatrix}
       B_{m,X}(A)&B_{m,X}(B)\\
       B_{m,Y}(A)&B_{m,Y}(B)
    \end{pmatrix}
$$
可逆。取整数 $p,q$，使第一行点乘 $(p,q)$ 严格为正、第二行点乘严格为负。按 (6) 放置 $|p|,|q|$ 份相应合集，负数用整体翻号。沿两列分别有
$$
     u_R^{m-1}\ell_{\rm all}\longrightarrow
                 2^m\big(p B_{m,Z}(A)+q B_{m,Z}(B)\big),
                          \qquad Z=X,Y .
 \tag{7}
$$
各组平移取不同的 $R^D$ 整倍数，故起始公式中的 $a_i$ 可用第一轴整点。

最后令 $w_R=R^E e_1$。由[远端读数估计 (2)](../../20261211-tangent-uniqueness/transport/charge.md)，
$$
 \left|
 \frac{E[\sigma_{w_R}\mid\text{全图样}]}{G(0,w_R)}-\ell_{\rm all}
 \right|\le C g_{R^D}^{-1} R^{-(E-D)\gamma'} .
$$
选 $E$ 使 $(E-D)\gamma'>b(D+m-1)$。于是第一列和第二列分别有
$$
     \frac{u_R^{m-1}}{G(0,w_R)}
          E[\sigma_{w_R}\mid\text{全图样}]
         \ \longrightarrow\
               2^m\big(p B_{m,Z}(A)+q B_{m,Z}(B)\big).
 \tag{8}
$$
两端异号，证明 (1)。将两条收敛列均取至最靠近的公共分母的倍数不改变切线，由 Schwartz 窗的相对小伸缩误差和方差归一即可。

**等价表述。** C 当且仅当对所有这类固定有限表，不会有两列使 (8) 左端分别有严格正的下界和严格负的上界，这里 $D,E$ 取为上述充分大的值且表限于 (5)–(7) 的合集构造。必要性由 (8) 直接得到。只要求 (1) 的未归一化符号最终不变是充分条件，未将该更强条件列为必要，因为 (8) 的极限可能恰为零。
