# 任意局部图样的反射奇通道

取 $\mathbb Z^3$ 最近邻临界零场自由态。以 $Q_r(o)$ 表最大范数闭盒，$G(x,y)=E\sigma_x\sigma_y$，$q_s=G(0,s e_1)$，$g_s=\sqrt{q_s}$。$\theta$ 为过 $o$ 的一张坐标站镜，$\iota$ 为全部自旋翻号。取任意实函数 $F$，只读 $Q_r(o)$ 并满足
$$
                  F\circ\iota=F,\qquad F\circ\theta=-F .
$$
对任意只读 $Q_R(o)^\circ$ 以外的实函数 $H$，$R\ge C_0 r$，有
$$
 \boxed{\quad |E F H|\le C\,\frac rR\,\frac{q_R}{q_r}
                               E|F|\,E|H| .\quad}                    \tag{1}
$$
另取 $v$ 在同一镜面上，$d=|o-v|_\infty\ge C_0\max(r,l)$。若 $H$ 只读 $Q_l(v)$，则
$$
 \boxed{\quad |E F H|\le C\,\frac{rl}{d^2}\,
                    \frac{q_d^2}{q_r q_l}\, E|F|\,E|H| .\quad}       \tag{2}
$$
常数与观测的次数、支撑点数和图样概率无关。式 (1) 适用于 $\iota$ 偶化后的任意图样减去其镜像。若只要求 $\theta$ 奇，去掉两式中因子 $g_R/g_r$ 和 $q_d/(g_rg_l)$ 即得对应上界。

输入为[全尺度比较][scale]、[全尺度平方泡估计][bubble]及其[接线臂][arm]、[内点比较][harnack]、[接线比较][wire]、[任意图样相对混合][mix]。暂不使用严格上幂界。补入[严格上幂界][upper]后，(1) 右边的尺度因子至多 $C(r/R)^{2+\epsilon}$，(2) 至多 $C(rl/d^2)^{2+\epsilon}$。如果直接在尺度协变切线上使用，指数为 $1+2\Delta$。

## 两种自旋必须同时通过

先在镜像对称的有限自由大盒 $\Gamma$ 上推导，所有读数范围固定后自由耗尽。写镜面为 $\Pi$，开正侧为 $P$。对 $x\in P$ 写
$$
 S_x=(\sigma_x+\sigma_{\theta x})/2,\qquad
 T_x=(\sigma_x-\sigma_{\theta x})/2 .
$$
面上只有 $S_x=\sigma_x$。称 $T$ 非零的站集为 $B$，其余点连同镜面为 $S$ 区。给定 $B$，两区非零自旋分别是独立自由 Ising 自旋。镜面内的边保留原强度，其余半图内边及接面边的强度加倍，跨区边消失。

$B$ 服从 FKG 格条件。事实上它的权正比于两区的零场配分函数之积，各用公平先验。对站集的诱导图配分，加入一条边的对数增量非负且随其余边增加而增加，由 GKS 得到对数超模。取补或乘积保持此性质。在两区分别取对应 FK 图，给定 $B$ 条件独立。$T$ 的连接率随 $B$ 增大，$S$ 的随 $B$ 减小，均由自由 FK 增域比较。两类各自的递增事件因而负相关。

把两块读数区域沿镜面折到闭半图，记为 $U,V$。给定类型和两张 FK 图，每簇独立赋公平号。若无 $T$ 簇同时碰两块，翻转所有碰 $U$ 的 $T$ 簇就对内读数实现 $\theta$，且不动外读数。对 $S$ 簇做同一操作实现 $\iota\theta$。从而
$$
 |E FH|\le \|F\|_\infty\|H\|_\infty\,
       \Pr_S(U\leftrightarrow V)\Pr_T(U\leftrightarrow V).          \tag{3}
$$
对只有镜像奇性的读数单用 $T$ 即可。外部读数可先由最近邻 Markov 性缩至 $\partial Q_R$，对 $U$ 只需考虑 $\partial Q_r$ 的折影，因为连接须经过该层。

给定要连接的两组站，把它们强制为 $S$，每组内部的非零自旋同号。这样只会增加 $S$ 的连接率。的确，条件于类型的同号事件概率随 $S$ 区增加，由 GKS 及同号指标的非负系数展开得到。类型的改权与连接率同向，给定类型的 FK 图也只增加组内接线。展开回原格，这等于把每组及其镜像收缩为一个自由点。两组的取向相关等于接线后两点。因此由[接线比较][wire]和[内外接线][mix]分别有
$$
   \Pr_S(U\leftrightarrow V)\le
     \begin{cases}
          Cg_R/g_r & \text{内外},\\
          C q_d/(g_r g_l)&\text{两盒}.
     \end{cases}                                                   \tag{4}
$$

## 在同号区揭出附面分量

给定类型，在 $S$ 区取一份上述耦合的无源电流，和 $T$ 区的 FK 图条件独立。记 $A\subset P$ 为在此电流中接到镜面的站，揭出全部触面分量、其中的边整数和从它们出发的零边。令 $D=P\setminus A$。给定记录，$D$ 上的类型恰有如下生成法。

* 取 $D$ 上两份独立的原强度自由 Ising 自旋 $\sigma',\tau'$，用 $B=\{i:\sigma'_i\ne\tau'_i\}$。
* 给定此 $B$，仍取 $B$ 上双倍强度的自由 FK 图作为 $T$ 图。

事实上，揭出记录后，类型在 $D$ 上的未归一权为 $Z_{D\setminus B}(2J) Z_B(2J)$ 乘一个不再依赖 $B$ 的因子。两份自旋给定乘积 $\sigma'\tau'$ 后第一份的 Hamilton 量有完全相同的加倍与消边。故对 $u,v\in P$，缺点处按零延拓，
$$
           E G_D(u,v)=2E T_u T_v=G_\Gamma(u,v)-G_\Gamma(u,\theta v).
                                                                    \tag{5}
$$
这里 $G_D$ 指原强度。第二个关键是，给定记录，对两片 $W,W'\subset D$，
$$
       \Pr_T(W\leftrightarrow W'\mid\mathrm{记录})
             \le \frac{2d_D}{1+d_D^2}\le 2d_D ,                    \tag{6}
$$
$d_D$ 为 $D$ 中两片分别接线的二点。和 (4) 一样可强制两片都在 $T$ 区且各片内部同号，类型比较改在 $D$ 上进行。对独立两份自旋，这恰是各自先接线，随后要求两个接线点在两份间分别异号。第一份的两个取向乘积为 $\pm1$ 的权正比于 $(1\pm d_D)^2$，给出 (6)。

## 保住完整缓冲的概率

设 $W$ 为半径 $s$ 的格盒，中心 $u$ 距镜面 $a$，需要保留半径 $Ls$ 的完整缓冲 $\widehat W$。$L$ 是[带孔接线估计][hit]及[内点比较][harnack]要求的固定大常数。对某个充分大的固定 $M$，$s\le a/M$。另一片 $W'$ 用 $v,b,t$ 作相同记号。单站片可以完全免去缓冲，缺点时相应连接不可能发生。

给定类型，可把 $S$ 区无源电流补成自由 FK 图，在电流支撑外各边独立按 $1-e^{-J_e^*}$ 打开，其中 $J_e^*$ 是该区实际耦合。按边对奇偶整数分别求和即可核实，开边在每种奇偶下有相同的权 $\sinh J_e^*$，闭边仅允许偶数且权 $e^{-J_e^*}$，最后在开边子图上数偶子图。若 $A$ 碰到 $\widehat W$，此 FK 图必有从 $\widehat W$ 至镜面的路。由 (4) 的接线论证，强制该片和镜面分别为 $S$ 且同号后，此概率至多为原格把 $\widehat W\cup\theta\widehat W$ 接成一站、镜面接成另一站的二点。这个并集有两个分离的部分，需要对它们合并接线的费用单独说明。
在只收缩镜面的图上，把两片同时钉正。镜面站的磁化由 GHS 至多为单独钉正两片时磁化之和。对每项可将镜面改由以相应中心为心、半径 $\lfloor a/2\rfloor$ 的全正边界上盖，先将片收缩成单站，再比较正边界。故 (4) 右边的相应上界为 $C g_a/g_{Ls}$，取 $M$ 大到它小于 $1/4$。这一比较在有限图上可先通过 GKS 增域。对 $W'$ 同理。

记 $E_T$ 为两片在 $T$ 图中有真实连接。由两区 FK 负相关，
$$
 \Pr(E_T,\ A\cap(\widehat W\cup\widehat W')\ne\varnothing)
 \le\Pr(E_T)\sum_{Z=\widehat W,\widehat W'}\Pr_S(Z\leftrightarrow\Pi)
 \le\tfrac12\Pr(E_T).                                               \tag{7}
$$
此处单站片对应的缓冲项略去。未要求电流的触面事件自身随区域单调。**保留完整缓冲只损失固定倍数**，即使所求穿越概率极小。

## 在余图中换回中心点

设缓冲间有足够距离，中心相距至少 $4L\max(s,t,1)$。在缓冲完整的记录上，
$$
          d_D\le C\,G_D(u,v)/(g_sg_t).                              \tag{8}
$$
这里约定单站的 $g_0=1$。写出异径时的推导。由[带孔接线稿][hit]式 (2)–(3) 的吸收步骤与[内点比较][harnack]，单片钉正的磁化满足
$$
                  m_W^D(y)\le C\,G_D(u,y)/g_s
$$
于足够远的 $y$，只要求 $u$ 有完整缓冲。单站时为等式。此即 (8) 的单站情形。两片均有正半径时，取该稿 (2) 选出的半径 $k\asymp s$ 的壳 $I$，令 $\alpha=\max_I m_W^D\le\epsilon g_k$，$\beta=\max_I m_{W'}^D$。对后者先用另一片的单端式，再在 $u$ 的完整缓冲内应用 Harnack，得 $\beta\le C G_D(u,v)/g_t$。若 $\beta>\epsilon g_k$，取 $d_D\le1$ 已足够。否则两端的[带孔接线稿][hit]式 (4) 和[分隔估计][barrier]给
$$
 d_D\le C g_k^{-2}(\alpha+d_D\beta)(\beta+d_D\alpha).
$$
取固定小的 $\epsilon$，吸收所有含 $d_D$ 项即得 (8)。壳上二点下界的常数与 $\epsilon$ 无关，缓冲倍数在选定 $\epsilon$ 后再定。

由 (5)–(8)，自由耗尽后得到
$$
 \limsup_{\Gamma\uparrow\mathbb Z^3}\Pr_T(W\leftrightarrow W')
     \le C\,\frac{G(u,v)-G(u,\theta v)}{g_s g_t}.                    \tag{9}
$$
两片位置和大小在耗尽时固定，无须选定无限体积上的电流实现。

## 镜像差与补丁求和

设两中心相距 $\asymp D_0$，高度 $a,b\le 2D_0$，同在开正侧。标准的[二阶差分估计](difference.md)给
$$
 0\le G(u,v)-G(u,\theta v)
               \le C\,q_{D_0}\,\frac{ab}{D_0^2}.                     \tag{10}
$$
事实上当两点的横向距离较大时，关于镜法向的轴差是偶函数，二阶差分界沿 $[|a-b|,a+b]$ 求和即给右边。否则 $|a-b|\gtrsim D_0$，用一阶差分和 $\max(a,b)\gtrsim D_0$ 即可。

覆盖过镜盒 $\partial Q_r$ 位于开正侧的部分。按高度 $h\le x_1<2h$ 取二幂 $h\le r$，用半径 $\lfloor h/M\rfloor$ 的补丁覆盖。$h<M$ 时逐站。每带至多 $C_M r/h$ 片，因为靠近镜面的四张侧面在此带的面积为 $O(rh)$，顶面只在 $h\asymp r$ 出现。每片所用的 $g_s\asymp_M g_h$。故
$$
      \sum_{\mathrm{片}}\frac{a}{g_s}\lesssim
           r\sum_{h\le r,\ h\ \mathrm{二幂}}g_h^{-1}
           \lesssim r/g_r .                                         \tag{11}
$$
末步只用 $q_r/q_h\lesssim h/r$。第二张面同理。内外情形取 $D_0=R$，两盒情形取 $D_0=d$。$M,C_0$ 可保证任意两片符合 (9) 的分离要求。在第一种情形，$T$ 连接率至多 $C(r/R)g_R/g_r$，第二种至多 $C(rl/d^2)q_d/(g_rg_l)$。与 (3)、(4) 相乘得到两条上确界版本。

## 取绝对一阶矩

先以 $\partial Q_{Kr}(o)$ 为条件将 $F$ 换成条件期望，固定 $K$ 足够大。该函数保留两个对称性，且上确界至多 $C E|F|$，由[相对混合][mix]。内外情形把 $H$ 换成给定 $\partial Q_{\lfloor R/K\rfloor}(o)$ 的条件期望，其上确界至多 $C E|H|$。两盒情形则取 $\partial Q_{Kl}(v)$。最近邻条件独立使 $E FH$ 不变，两个新区域仍有充分分离，由固定倍程比较吸收半径变化。若只差固定倍数，可增加开头的 $C_0$。这证明 (1)、(2)。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[bubble]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[arm]: ../../20261211-tangent-uniqueness/core/wired.md
[harnack]: ../../20261211-tangent-uniqueness/harnack/local.md
[wire]: ../../20261211-tangent-uniqueness/fk/reflection.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[upper]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[hit]: ../../20261211-tangent-uniqueness/core/hit.md
[barrier]: ../../20261211-tangent-uniqueness/core/barrier.md
