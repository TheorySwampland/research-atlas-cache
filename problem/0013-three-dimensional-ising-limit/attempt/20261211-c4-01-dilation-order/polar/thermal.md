# 三次核的热首项与空间导数

本端 ising-01，Lacia。候选。供[角点稿](corner.md)把同窗三次取等传到两条热腿。这里把 t13s [热秩一 (1)–(2)][rank]、[热近对系数 (4)–(5)][charge]和[孤立磁腿 (1)][far]用于实际切线，另用同端[热双臂准乘 (2)][product]、[双侧热幂 (1)][wedge]、[远端磁系数 (2)–(3)][mag]、[分离点传递][point]、[分离三次核的层插值][thin]及其全尺度输入。这些上游仍按候选使用。下文不假设有尺度律、共形性或跨切线的混合序。

## 归一与结论

取一条三维临界最近邻、零场、无限体积自由态的实际磁切线 $Z$，允许固定正常数倍。用欧氏距离，$K_Z(s)$ 为径向二点核，$g_Z=\sqrt{K_Z}$。令 $p_Z(x,y,z)$ 为[三次损失核 (3)][cubic]，即 $P_Z(f)=[t^3]J_Z(tf)=\int p_Z f^{\otimes3}$。它对称且与 $K_Z(\operatorname{diam}\{x,y,z\})$ 可比。置
$$
        T_Z(x,y;z)=K_Z(|x-z|)+K_Z(|y-z|)-6p_Z(x,y,z).
$$
这是两枚近磁点的中心化积与一枚外磁点相乘的远端磁系数。设 $1/2<\alpha\le\beta<3/4$ 为[磁滑动幂][power]的两端，$g_Z(R)/g_Z(r)$ 在 $r\le R$ 时介于 $c(r/R)^\beta$ 与 $C(r/R)^\alpha$ 之间。

存在唯一一对正的光滑函数 $A_Z,B_Z$ 于 $(0,\infty)$，取 $A_Z(1)=1$。对 $r=|x-y|$、$R=|z-y|$，$0<r\le R/C_0$ 时有
$$
    \boxed{\quad
     T_Z(x,y;z)=A_Z(r)B_Z(R)\big[1+O((r/R)^\gamma)\big].
    \quad}                                                         \tag{1}
$$
$A$ 取近端热系数，$B$ 取带外磁点的热系数。下列各式中的 $\gamma>0$ 可同时缩小。在 $0<r\le R$ 上有
$$
 \begin{aligned}
  c(r/R)^{1-\gamma}
      &\le A_Z(r)/A_Z(R)\le C(r/R)^\gamma,\\
   A_Z(r) B_Z(r)&\asymp K_Z(r),\\
  |\partial_s^j H(s)|&\le C_j H(s) s^{-j}
                 \qquad (H=A_Z,B_Z,K_Z,\ j\ge0).
 \end{aligned}                                                      \tag{2}
$$
特别地 $B_Z(r)/B_Z(R)$ 在 $r\le R$ 时介于 $c(R/r)^{2\alpha+\gamma}$ 与 $C(R/r)^{2\beta+1-\gamma}$ 之间。常数在 $K_Z(1)=1$ 的所有切线上统一。若 $V=b Z(\ell\,\cdot)$，$b,\ell>0$，则
$$
     A_V(s)=A_Z(\ell s)/A_Z(\ell),\qquad
     B_V(s)=b^2 A_Z(\ell) B_Z(\ell s).                             \tag{3}
$$

式 (1) 的余项可微分到四阶。对 $0\le j\le4$，$r\le R/C_0$，
$$
  \left|\nabla_x^j\{T_Z(x,y;z)-A_Z(r)B_Z(R)\}\right|
       \le C r^{-j} A_Z(r)B_Z(R)(r/R)^\eta                         \tag{4}
$$
有统一 $\eta>0$。只对外点求导时可用外距支付导数
$$
             |\nabla_z^j T_Z(x,y;z)|
                 \le C R^{-j} K_Z(R)(r/R)^\eta .                    \tag{5}
$$

## 原格上的两个因子

省去场下标。原格距离先用最大范数。记 $q_s=G(0,\lfloor s\rfloor e_1)$，$P(s,t)$ 是[热双臂稿][product]中的准乘量，$L$ 是最近邻边取值一的[热泛函][rank]，$\mathfrak l$ 是单枚自旋取值一的[磁泛函][mag]。置 $\epsilon_0=\sigma_0\sigma_{e_1}$。对非零格向量 $a,c$，$d=|a|\le t/C_0$、$t=|c|$，有
$$
 \begin{aligned}
 &\mathfrak l\big((\sigma_a\sigma_0-G(a,0))\sigma_c\big)\\
 &\quad = L(\sigma_a\sigma_0)\,
            \mathfrak l\big((\epsilon_0-E\epsilon_0)\sigma_c\big)
               +O\big(q_d P(d,t)(d/t)^\gamma\big).
 \end{aligned}                                                      \tag{6}
$$
确实，先把 $\sigma_a,\sigma_0$ 分别投到各自半径 $d/10$ 的小盒面，乘积 $F$ 的绝对值由 $Cq_d$ 上盖。$d$ 有界时可直接用原自旋。投影不改变 $L$，因定义它的外测试在两盒外。把 $\sigma_c$ 换成其半径 $t/10$ 盒面上的预测 $V$，绝对值至多 $C\sqrt{q_t}$。将 $\mathfrak l$ 限制到半径 $4t$ 盒内，由[有号磁首项 (1)][odd]及最近邻 Markov 性，其密度 $H$ 只读该完整盒面，$|H|\le C/\sqrt{q_t}$。故左边就是 $\operatorname{Cov}(F,VH)$。外记录 $VH$ 避开半径 $t/2$ 的内盒，且一致有界。对这份协方差用热秩一式即得 (6)。这一步先用磁泛函的局部密度，再用热投影，因而没有无穷远额外磁腿的误差倍增。

由[热近对系数 (4)][charge]与[孤立磁腿 (1)][far]，
$$
   L(\sigma_a\sigma_0)\asymp q_d/P(1,d),\qquad
   \mathfrak l\big((\epsilon_0-E\epsilon_0)\sigma_c\big)
                                     \asymp P(1,t)                 \tag{7}
$$
后式只需 $t$ 充分大。乘积恰与 $q_d P(d,t)$ 同阶，故 (6) 是相对幂余量。

## 传到连续空间

沿取得 $Z$ 的格径列 $n\to\infty$，写磁点为 $u_n\sigma$，先取 $K(1)=1$，故 $u_n\asymp 1/\sqrt{q_n}$。对向量 $a,c$ 现分别写 $i=\lfloor na\rfloor$、$k=\lfloor nc\rfloor$。取
$$
 \begin{aligned}
      A_n(a)&=u_n^2 P(1,n)L(\sigma_i\sigma_0),\\
      B_n(c)&=\mathfrak l\big((\epsilon_0-E\epsilon_0)\sigma_k\big)/P(1,n).
 \end{aligned}
$$
在任意正紧环上两个函数都有一致正上下界。各取局部弱星极限 $A(a),B(c)$。因两个自变量独立，乘积在正紧环的积上也弱星收敛，可先对积测试再用一次范数稠密性。对 $|a|\le|c|/C_0$，(6) 左边乘 $u_n^2$ 收敛到 $T(a,0;c)$。这是[磁传递 (2)–(3)][mag]的点版，先把三枚互异点换成各自固定正宽物理缓冲的条件预测，乘积乘 $u_n^3$ 有界，再用固定远端、[分离磁矩][point]及远端幂误差。格上等式的 $u_n^2$ 来自三枚磁点及磁泛函除一次 $u_n$。实点极限在分离紧集上一致。

据此，(1) 先对几乎处处向量成立。最大范数换欧氏距离仅改变常数。由 (7)、[准乘 (2)][product]及[两侧幂 (1)][wedge]，对 $|a|\le|c|$，
$$
  \frac{A_n(a)}{A_n(c)}\asymp\frac{q_{|i|}}{q_{|k|}}P(|i|,|k|),\qquad
  A_n(a)B_n(a)\asymp u_n^2 q_{|i|}.
$$
若最大范数次序反向且两距离可比，在此式用定倍比较。传递第二式时可先将 $B_n$ 取在独立向量 $a'$ 且 $|a'|\asymp |a|$，避免同变量弱星乘积。得 (2) 前两行的几乎处处版本。

这些因子可选连续径向版本。把 $T(a,0;c)$ 对 $M<|c|<2M$ 积分并除以同环 $B$ 的积分。由 (1)，在任意固定正紧环上所得连续径向函数以一致的相对 $O(M^{-\gamma})$ 逼近 $A$，先按本质上确界理解。连续函数之差的本质上确界等于上确界，故有连续径向极限。类似地在 $\delta<|a|<2\delta$ 对 $a$ 积分再除以同环 $A$ 的积分，用 $\delta\downarrow0$ 得 $B$。这里用 $T$ 在三点共同刚性运动下不变。故 (1)、(2) 前两行在各自范围内处处成立。若另有一对这样的因子，比较任意两枚固定内径、令外径趋于无穷，两枚近端因子的比确定到一个正常数。固定外径再令内径趋零，远侧因子也确定。重取常数使 $A(1)=1$。由于 $T_V(x,y;z)=b^2T_Z(\ell x,\ell y;\ell z)$，唯一性给 (3)。

## 分离时的多项式导数费用

记 $D$ 为三点直径，$d$ 为最短边。所有 $j\ge0$ 有
$$
    |\nabla_x^j p_Z(x,y,z)|
              \le C_j K_Z(D)d^{-j}(D/d)^N ,                        \tag{8}
$$
其中 $N$ 不依赖 $j$。此外对 $s\in[1/2,2]$、$0<\delta<1/10$，
$$
    |\partial_s^j T_Z(\delta e_2,0;s e_1)|\le C_j\delta^{-N}
                           \qquad(K_Z(1)=1).                       \tag{9}
$$
(9) 里 $s$ 的导数没有额外的 $\delta^{-j}$。

说明[分离三次核的层插值][thin]在此处的费用。以 $D=1,K_Z(1)=1$ 为单位。为得 (8)，先取一方向使三点投影两两相距至少 $c d$，用旋转不变性把它取作第一轴。三枚点各换成半径 $c' d$ 的格上盒面预测，乘磁单位后上确界至多 $C d^{-\beta}$。将磁泛函暂换成距离 $M$ 的第四点除以远处二点，即以 $Z(-M e_1)/K_Z(M)$ 计算磁系数，取三点中一枚为坐标原点。第四点也换成所处半径 $M/10$ 盒面预测。对其余三点中一枚改变第一轴位置，在半径 $c''d$ 的复盘内得到绝对值至多 $C d^{-3\beta} M^{2\beta}$ 的全纯函数。确实，四块所占格层相隔空隙，块内的有界乘子在平稳层转移中的算子范数由其上确界控制，对两端向量用普通平稳概率 Cauchy–Schwarz 即可。空层用非负自伴转移的复幂，实部为正时是压缩。先在格点上取实移位的全纯插值，再以正规族传到物理距离，分离点极限确定全部实值。每个固定 $M,d$ 都先送格距趋零。显式二点腿单独取两块，得到相同类型上盖，亦给 (2) 中 $K$ 的导数界。

在实直径上，第四点逼近磁泛函的误差至多 $C d^{-3\beta}M^{-\zeta}$，用[远端逼近 (2)][mag]于三块预测的积。对 $M,2M$ 之差在上、下半盘用两常数估计，缩小固定比例的盘内上盖为 $C d^{-3\beta}M^{-\zeta/2}$。这是因为缩小盘内圆弧调和测度可一致取到小于 $\zeta/(2(2\beta+\zeta))$。按二幂求和及 Cauchy 估计，得到 (8) 的方向版本。任意阶 $j$ 可用有限个此类方向的 $j$ 次张量幂张成对称张量空间。对三个单位边方向，避开三个正交大圆的开集内可选到一组基，在这些边方向的小邻域内仍适用。单位边方向三元组紧，故 $c$ 和换基费用可只依赖 $j$。分离点联合实解析性已由[三次核稿末节][thin]给出。换回 $D$ 及磁单位得 (8)。

为得 (9)，把 $0,\delta e_2$ 的两枚预测作同一块，仍先分别取互不相交、半径 $c'\delta$ 的缓冲。该块与移动点 $s e_1$ 的层间距有固定正下界，故此处盘半径可取固定常数。两枚近预测只付 $C\delta^{-2\beta}$ 的乘子费用。其余论证不变，$N$ 可取同一充分大常数。

## 因子导数及相对余量

当 $K_Z(1)=1$，在 $1/2\le s\le2$ 上以
$$
      \frac{T_Z(s e_1,0;M e_2)}{B_Z(M)},\qquad
      \frac{T_Z(M^{-1}e_2,0;s e_1)}{A_Z(M^{-1})}
$$
分别逼近 $A_Z(s),B_Z(s)$。在略大的正紧段有 $O(M^{-\gamma})$ 的一致误差。由 (8)–(9) 及 (2) 前两行，任意 $j$ 阶导数分别上盖为 $C_j M^{N'}$，$N'$ 不依赖 $j$。特别是首项中移动点始终与其最近点相隔固定正距。对相邻二幂逼近之差，取 $k$ 充分大，以零阶和 $k$ 阶在内段插值得到 $j$ 阶上盖 $C_{j,k}M^{-\gamma+(N'+\gamma)j/k}$，可按二幂求和。插值直接用长度 $c M^{-(N'+\gamma)/k}$ 上 $k$ 个点的 Taylor 插值与 $k$ 阶余项。于是因子在此段的各阶导数统一有界，用 (3) 换回一般半径即得 (2) 末行。

对 (4)，在移动 $x$ 的半径 $cr$ 小球内，(1) 余项的零阶上盖为 $C A_Z(r) B_Z(R)(r/R)^\gamma$。而 $k$ 阶上盖由 (2)、(8) 至多为 $C_k r^{-k} A_Z(r)B_Z(R)(R/r)^{N+1}$，用 $K_Z(R)/(A_Z(r)B_Z(R))\lesssim (R/r)^{1-\gamma}$。缩放小球再作上述插值，取 $k$ 充分大得 (4)。对移动外点 $z$，改用半径 $cR$ 的球。对 $z$ 到近对中点的方向有固定正投影比例的每一轴，都可按 (9) 把近对的两枚预测合为一个格层块，整块与移动点有 $cR$ 层间距。将外距换成一作同一层插值及有限方向换基，得 $k$ 阶上盖 $C_k R^{-k}K_Z(R)(R/r)^N$。在这个球内由 (1)、(2) 有 $T$ 的零阶上盖 $C K_Z(R)(r/R)^\gamma$，按半径 $R$ 插值即得 (5)。需要时增大 $C_0$，两尺度可比的部分直接用 (8)。这几处均无须假设近对热次项本来可逐阶微分。

[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md
[far]: ../../20261211-tangent-uniqueness/thermal/far-leg.md
[product]: ../../20261211-tangent-uniqueness/thermal/product.md
[wedge]: ../../20261211-tangent-uniqueness/thermal/wedge.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md#从场律到逐点磁矩
[thin]: ../../20261211-tangent-uniqueness/field/cube/thin.md#分离三次核
[cubic]: ../rank/cubic.md
