# 外有任意正源时的相对奇偶投影

ising-c4-10 内部 tilt。实际磁切线 $X$ 可用任意正常数单位，$K(r)$ 为二点密度，$g(r)=\sqrt{K(r)}$。记 $M(f)=E e^{X(f)}$，$W_f=e^{X(f)}/M(f)$，$q(f)=L_X(f)=\mathcal L_X(W_f)$。本组沿用[单面稿](../plane/charge.md)、[复用入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)和本页所列候选输入，未独立核验上游。后续见[双包比较](packet.md)和[伸缩速度](speed.md)。

## 真实的外部倾斜

取一份非负有界紧支源 $C$，可用体源或面源。设其支撑不碰以 $x$ 为心半径 $R$ 的开体球。写
$$
 \begin{aligned}
 E_C F&=E[F W_C],&
 \ell_C(F)&=\mathcal L_X(F W_C)-q(C)E_C F,\\
 m&=m_C(x)=E_C X(x),&
 s&=s_C(x)=\ell_C(X(x)).
 \end{aligned}
$$
点在空球中，用局部磁预测或固定光滑小窗再取极限。这里 $s_C$ 也是 $Dq(C)$ 的密度。$0\le m\le C_0 g(R)$，$0\le s\le1$，由正边界臂上盖、FKG 及实场协方差上盖。$s_C$ 随外场增加而非增，用有限图 GHS。无需假设 $C$ 在各处的大小有共同上界。

若 $F$ 只读同心半径 $r$ 以内，$R/r$ 充分大，则对某个统一 $\gamma>0$，
$$
 \begin{aligned}
  |E_C F-\mathcal L_X(F)m|
     &\le C_0(r/R)^\gamma\,\|F\|_1\,m/g(r) &&(F\ \text{奇}),\\
  |\ell_C(F)-\mathcal L_X(F)s|
     &\le C_0(r/R)^\gamma\,\|F\|_1\,s/g(r) &&(F\ \text{任意}),\\
  |E_C F-E F|
     &\le C_0(r/R)^\gamma\,\|F\|_1 &&(F\ \text{偶}),\\
  \boxed{\quad |\ell_C(F)|\le C_0(r/R)^\gamma\,
           \|F\|_1\, \frac{m s}{K(r)}\quad} &&(F\ \text{偶}).
 \end{aligned}                                                       \tag{1}
$$
奇偶指整体翻号。一次范数用原零场。若使用局部可积读数，$E_C,\ell_C$ 可先按有界读数延拓。最后一项保留了两个可能任意小的实响应。先只估 $\ell_C$ 的范数为 $O(s/g(r))$ 再对弱外源取极限，不给出这里的乘积。

## 前三项

使用 t13v 的[相对于任意小磁差 (1)](../../20261211-ising-kac-fold/extremal/order.md)，在完整无场内盒上对有序边界作条件化。具体在原格中，给定较大的外场和较小的外场，处于无场内盒之外，两种内盒边界律由 FKG 可以有序耦合。按该稿对每对边界使用相对误差，再对耦合积分。取两种外场为 $C,-C$ 且 $F$ 奇，给第一行。固定 $C$ 而在外面另给远站 $o$ 两个相反的钉值，取有序差，乘 $[1-(E_C\sigma_o)^2]/2$，这次两端恰为与 $\sigma_o$ 的截断配对。用同一远端二点作分母，给第二行。内盒可用与 $R$ 成固定比例的立方，半径只改变常数。第三行可对零场 $F$ 与 $W_C$ 用 t13s [偶混合 (2)](../../20261211-tangent-uniqueness/thermal/even.md)，外权一次范数恰为一。

## 偶响应为何能同时保留两条腿

先在有限原格，仍记 $g_t^2=G(te_1)$ 为无限自由格的二点。把 $C$ 接到一枚自由鬼点 $p$，保留原图零场，得到铁磁图 $T$。在 $T$ 中指定 $p$ 为正恢复倾斜。任一只读原站的翻号偶读数 $F$ 满足
$$
                  \operatorname{Cov}_C(\sigma_o,F)
                  =\operatorname{Cov}_T(\sigma_o\sigma_p,F).        \tag{2}
$$
此处 $o$ 在外区，有限宿主足以容纳所需各盒。取 $T$ 的两份独立样本 $\sigma,\tau$，$D,E$ 分别为两份不等及相等的域，给定域后各取双倍键 FK 实簇。用 t13s [双域命中与单调性](../../20261211-tangent-uniqueness/box/sector.md)的记号，
$$
           U=(\sigma-\tau)/2,\qquad V=(\sigma+\tau)/2 .
$$
只条件于 $p\in E$，不指定其簇的符号。此事件概率为一半。域序为 $D$ 及其实键增加、$E$ 及其实键减少；固定 $p$ 的域仍有正关联，见所引稿的对数超模证明。此条件下
$$
 \begin{aligned}
   \Pr(o\xleftrightarrow{D} x\mid p\in E)
           &=E[U_o U_x\mid p\in E]=\tfrac12\operatorname{Cov}_C(\sigma_o,\sigma_x),\\
   \Pr(p\xleftrightarrow{E} x\mid p\in E)
           &=E[V_p V_x\mid p\in E]=E_C\sigma_x .
 \end{aligned}                                                       \tag{3}
$$
验算时还可指定两份 $p$ 同为正，此时两份原站在同一外场 $C$ 下独立，上述两个偶积的均值不变。

令 $J$ 为以 $x$ 为心的半宽 $t$ 盒，$t$ 为 $R$ 的充分小固定倍数。两域命中稿在[局部命题证明末段](../../20261211-tangent-uniqueness/box/sector.md#先揭外接的另一种簇)给出一条外簇命中 $J$ 的概率至多为其命中 $x$ 的概率乘 $C_0/g_t$。这一步的条件允许任意盒外域和实键记录，只要求内部固定倍数扩大盒仍完整。故在 $p\in E$ 下也成立。对 $o$ 可再按它是不是 $D$ 站分开，非 $D$ 站时相应事件空。由两种命中事件的反向单调性，(3) 给
$$
 \Pr(o\xleftrightarrow{D} J,\ p\xleftrightarrow{E} J\mid p\in E)
       \le C_0\operatorname{Cov}_C(\sigma_o,\sigma_x)\,E_C\sigma_x/g_t^2 .
                                                                    \tag{4}
$$

若 $F_*$ 为支在 $J$ 内的有界偶函数，则 (2) 的右侧用双副本写为
$$
     \tfrac12 E\big[(\sigma_o\sigma_p-\tau_o\tau_p)
                                  (F_*(\sigma)-F_*(\tau))\big].
$$
前一括号为 $2(U_oV_p+V_oU_p)$，两项贡献相同，由第二份样本整份翻号得到。在第一项中，若 $o$ 的 $D$ 簇或 $p$ 的 $E$ 簇未碰 $J$，翻转那一簇使贡献消失。此处未预先指定 $p$ 的符号。故绝对值至多为 (4) 右侧乘 $C_0\|F_*\|_\infty$。

对原来只读半径 $r$ 内的 $F$，把 $F-EF$ 先投到 $\partial J$，记投影为 $F_*$。条件均值可在原零场无限格中计算，因内图完整且无场，Markov 性保证在 (2) 中可用此投影。由 t13s [偶混合](../../20261211-tangent-uniqueness/thermal/even.md)和[热双臂严格上幂](../../20261211-tangent-uniqueness/thermal/wedge.md)，
$$
           \|F_*\|_\infty
             \le C_0(r/t)^\gamma (g_t/g_r)^2 E|F|.
$$
代入 (4) 正好消掉 $g_t^2$。由 (2) 得
$$
  |\operatorname{Cov}_C(\sigma_o,F)|
       \le C_0(r/R)^\gamma E|F|\,
               \operatorname{Cov}_C(\sigma_o,\sigma_x) E_C\sigma_x/g_r^2 .
                                                                    \tag{5}
$$
这一步没有先用未条件化的 $G_T(o,x)$ 替换截断二点。直接使用 $G_T(o,x)$ 时会多出可能很大的 $E_C\sigma_o E_C\sigma_x$。

## 单位和传递

固定物理源和有限窗口。先原格自由耗尽，再令 $o$ 远离并除以原格二点。令 $u_n$ 为磁场单位。左端远磁泛函除以 $u_n$，(5) 中按零场二点归一的实场协方差比不换单位，$E_C\sigma_x$ 乘 $u_n$，$g_r^2$ 乘 $u_n^2$。因此格宽极限下恰为 (1) 最后一行。前三项同理。原格与连续远端的交换用[有号近似 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)，固定局部读数可乘实指数。点标可先在空球中对 $x$ 取小概率窗，分别传递两项一次插入。若在 (5) 中平均中心，同一物理球内的 $m,s$ 各自有如下局部比较，故只损失统一常数。也可用[点投影](../../20261211-conformal-locality/local/point.md)及空球内的连续代表直接传递。固定面源的格权用面格胞，传递同[面迹稿](../../20261211-tangent-uniqueness/fk/trace.md)。

为说明中心比较，在有序差公式中把局部读数取成相邻中心 $x'$ 的一枚自旋，其位置离 $x$ 不超过 $cR$，先在 $x'$ 周围半径 $cR$ 的格面上投影。投影不改三项所需的同外区配对，磁荷为一，一次范数至多 $C_0 g_{cR}$，由全正臂上盖。按相对差公式取 $c$ 足够小，得 $m_C(x')$ 和 $s_C(x')$ 分别在 $x$ 处对应量的一半和两倍之间。沿任一可用固定个此类空球覆盖的路径，可按固定常数比较。连续任意有界局部读数的 (1) 由有界柱逼近得到，偶奇分别对称化。$L^1$ 版本用同一局部一次范数上盖和密度延拓。

## 平面正源的一个局部增量

若 $C,V$ 都是同平面非负有界紧支源，$V$ 支在以 $x$ 为心半径 $L$ 的面盘，令 $y=x+R n$，$n$ 为单位法向，$R\ge C_1 L$。则
$$
    0\le q(C+V)-q(C)\le C_2 s_C(y)q(V),\qquad
    0\le s_C(y)-s_{C+V}(y)
           \le C_2 g(R)q(V)s_C(y).                                 \tag{6}
$$
两源允许相交，强度没有统一上盖。用 t13t [单镜比较 (2)](../../20261211-conformal-locality/choice/magnetic/opening.md#原格一张镜的正源比较)，将 $V$ 整体沿法向移到 $y$ 周围，记新源为 $V'$。远端探针可在中间镜上取，单份磁荷不改。故只须上盖 $q(C+V')-q(C)=\ell_C(W_{V'})/E_C W_{V'}$。分母至少一，由零场正关联。

这里不能在弱源时直接对整份 $W_{V'}$ 用 (1) 的绝对误差。先把这份均值一的权减一，再在半径为固定大倍 $L$ 的局部壳上投影。t13w [小盒读数 (3)](../../20261211-scale-rigidity/capacity/loss.md#一枚外盒先读掉原格正源)给投影的一次范数至多 $C_0 g(L) q(V)$。奇部甚至有相同的上确界界，偶部一次范数上盖为该量的平方，$g(L)q(V)$ 一致有界。投影保持零场磁荷，且有完整缓冲。用 (1) 第二行即得第一项上界。这里可直接对原格投影作估计后传递，或用[下页](packet.md)的连续开壳投影。

最后，在有限图实正场 $h$ 下
$$
     -\partial_{h_i}\operatorname{Cov}_h(\sigma_o,\sigma_y)
            \le 2\,m_h(y)\operatorname{Cov}_h(\sigma_o,\sigma_i).
$$
由三阶导数对称，先把左边改为对 $h_y$ 求导，再对 t13t [双流根删除 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)求导。删图磁化在零和完整图磁化之间。沿 $C+tV$ 积分并用 $y$ 周围的无场球，$m_h(y)$ 在物理单位至多 $C_0 g(R)$。传递至远端磁荷及点插入，得到 (6) 第二式。因 $q(V)\lesssim 1/g(L)$，令 $R/L$ 大可使这一相对代价任意小。
