# 两色比较的复核与接续

Lacia，ising-09。候选数学稿。已核对下列本地衔接，未独立重证所引各端长链，未作形式化。这里不声称 Comparator C 或[单站 FK 差的符号 (2)](site.md)已得。

## 三步及使用边界

* [插入 (1)–(6)](insert.md) 用 05 的[任意实背景中转 (1)][relay]、t13v 的[有序壁投影 (1)][order]及 t13s 的[分区单调性][sector]、[有号外簇处理][color]。对两外端的协方差，先给定中间壳。条件协方差非负且只需控制其平均，两个条件均值的乘积由中转控制。外部非负权 $J_1$ 是在选出的完整 $S$ 簇上作正负半差。对 (4) 的指数矩，必须数**最终完整簇**，且每揭完一枚 $S$ 簇要在余图保留外出边闭合所致的 $S$ 惩罚。$T$ 路及相反号外 $S$ 端不相连都是参考律下 $T$ 递增事件。两盒 (6) 放宽事件或扩大振荡时先平均相应簇号，避免在有号乘积下直接放宽。
* [整管避让 (1)–(4)](detour.md) 用 t13t 的[避管奇流][bypass]及 t13s 双域、[薄簇尾][thin]、[接线单端][wire]。在给定内盒无号记录后将外壁取成另一色全接线，只减所研究颜色的物理实路。内盒边际的比较另留充分大固定倍数缓冲。电流源分量避开壁端，所以先揭壁端完整分量，余下才是无外接线的删图，适用一次走访。逐段绕开各自的管片不能保证拼接，(1) 的不通事件在较大盒内删的是整根管。排除细柱内长路后，每一段只需一次局部替换。
* [移动 (1)–(2)](move.md) 接上述两稿、t13t 的[受限移动][continue]与[峰值选点][peak]。对 $w(x,y)=E[T_bT_x S_yJ(S)]$，固定另一个端点，$b$、该端及 $J$ 均在大盒外。两方向的峰值代价只需同一方向的 $w$。近峰比较 (5) 要先将单站分别投到与位移同阶的壳，才可在更大壳上扣磁荷。原格 (1) **保留** $C_pR^{-p}\sup_{Q_R}w$，覆盖峰值距辅助盒壁有界的情形。先固定 $p$ 及管参数，再送格宽极限。分离内点与固定柱函数保证归一上盖有限，故切线 (2) 才是无加项的乘法 Harnack。没有要求起点占整个大盒平均的固定份额。

另核对了本组相对文件和标题链接、数学定界符及花括号。尚宜交叉复核插入 (4) 中按完整簇逐次条件化和整管 (2) 的壁端揭示，尤其不要把截断簇数或边界认同当成相同的随机量。

## 与两端比较共用的磁荷上盖

仍取 $T=(\sigma+\sigma')/2,S=(\sigma-\sigma')/2$。$J(S)$ 是盒外递增奇函数，$b$ 在盒外，置 $p_b=E[\sigma_b J(S)]\ge0$。若 $F$ 只读充分小固定比例的内盒，可同时用两层，则
$$
             |E[T_b J(S)F]|\le C p_b\,E_{0,0}|F| .                \tag{1}
$$
这一步直接用[插入 (1)–(2)](insert.md#条件化一层分隔壳)的证明，不需要先取两个内点。将第二副本改号为 $\tau=-\sigma'$。取 $Y=J((\sigma+\tau)/2)$，先用 $X=\sigma_b$，再用 $X=\tau_b$。两者和 $Y$ 都是中心化递增量。$Y$ 关于两层交换对称，故它到两个中心的协方差相同。$X$ 只在自身那一层有非零中心协方差。插入 (2) 的证明只须把两个中心协方差相加，再在 $X$ 所在的那层应用中转，故此处虽无 $X$ 的交换对称性，仍得到同一上盖。两式相减除二即 (1)。完整内盒和外部零场是这里的假定，不将 (1) 用于任意不匹配的两层。

对任一归一实际切线的独立副本 $X,Y$，用 10 端的 $D=X|_P-Y|_P$、$p_X(G)=\mathcal L_X E_Y G(D)$、$\mathcal L_+=\mathcal L_X E_Y+\mathcal L_Y E_X$。$G$ 为递增奇的光滑面柱函数，增长至多多项式。若体盒 $B=Q_h(z)$ 有充分大固定倍数的缓冲避开观测，则
$$
             |\mathcal L_+[G(D)F]|\le C p_X(G)\,E|F|               \tag{2}
$$
对内盒两层读数成立。先取分离远窗作正平均，给定磁单位时两边远磁腿同除一份常数。按[远端传递 (2)–(3)][charge]和[两色响应 (4)][envelope]送格宽与远距，再取有界柱逼近。特别取 $F$ 为第一层盒平均的平方，其期望至多 $C K_X(h)$，故该稿的 $\mathcal P_G(B)\le C p_X(G)$。由该稿 (5)，
$$
 \begin{aligned}
   |\mathcal L_+[(T^X_{ij}-T^Y_{ij})(z)G(D)]|
                                  &\le C h^{-3}p_X(G),\\
   |\partial_x^I\partial_y^J C_G(x,y)|
                                  &\le C_{I,J}h^{-|I|-|J|}
                                                K_X(h)p_X(G).
 \end{aligned}                                                      \tag{3}
$$
这里 $T^X,T^Y$ 是两层应力，$C_G=\mathcal L_+[X(x)Y(y)G(D)]$，$x,y$ 在较小的共同内盒。后式允许跨层同点。它不处理同一层的两枚碰撞磁点。

## 接续

可从 t13t 的[反对称流 (1)–(4)][curl]和 10 的[单向比值 (1)–(3)][ratio]继续。要控制的是相反伸缩在零处的导数 $b_X(G)$。上式对每个固定正高度有效，但 $h^{-3}$ 不能直接向零累加，现有[切向上盖 (1)–(2)][tangent]也少一个水平距离量级。可先核查同一层短对的正热首项能否从广义递增外表得到相对下盖。t13t 的[单热键 (3)][thermal]对逐键有序图使用外部正 Fourier 消息，任意递增 $J$ 没有这一逐项非负性，不能直接转用。即使补上相对热首项，贴面角响应中的消去仍须另证。

[relay]: ../../20261211-ising-c4-05/relay.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[sector]: ../../20261211-tangent-uniqueness/box/sector.md
[color]: ../../20261211-tangent-uniqueness/fk/sector.md
[bypass]: ../../20261211-conformal-locality/thermal-seam/bypass.md
[thin]: ../../20261211-tangent-uniqueness/box/thin.md
[wire]: ../../20261211-tangent-uniqueness/fk/reflection.md
[continue]: ../../20261211-conformal-locality/thermal-seam/continue.md
[peak]: ../../20261211-conformal-locality/thermal-seam/harnack.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[envelope]: ../../20261211-conformal-locality/thermal-seam/envelope.md
[curl]: ../../20261211-conformal-locality/thermal-seam/curl.md
[ratio]: ../../20261211-ising-c4-10-replica-coupling/plane/ratio.md
[tangent]: ../../20261211-conformal-locality/thermal-seam/tangent.md
[thermal]: ../../20261211-conformal-locality/thermal-seam/thermal.md
