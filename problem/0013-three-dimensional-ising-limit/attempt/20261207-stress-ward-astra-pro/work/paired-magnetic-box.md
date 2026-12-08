# 上磁端两侧有限区域中的原四次、六次体项

沿用[原两磁窗、非零接触记录及物理半空间](flat-flux-calibration.md)。上端 $y$、下端 $z$ 满足 $y_q-z_q\ge cR$。$B_4(X),B_6(X)$ 保留原星 Wick 展开的全部系数，四次含六点全连通和全部 $(3+1)(1+1)$ 分裂，六次含八点全连通和全部分裂。分别取
$$
 E=-(B_4+B_6),\qquad -B_4,\qquad B_6 .
$$
令 $H=\lfloor R^{1/3}\rfloor$，$b=\lfloor H^{1/8}\rfloor$，$J=\lceil C_1H^2\rceil$，其中 $C_1$ 为下文固定的常数。对每对磁端保留两个相同形状的区域
$$
 X=y+s\pm jq,\qquad s\perp q,\quad b<|s|_\infty\le H,\quad b<j\le J .
$$
用原权 $R g(y/R) f(z/R)/(2A_R^2)$ 作和，所得读数记 $E^+,E^-$。两个区域全部在原物理切口上方，离上端至少 $b$ 个轴向和横向格距，离下端有宏观缓冲。令 $T_H=\sum_{|s|_\infty\le H,\ s\perp q}G(s)$。对三个 $E$ 分别有
$$
 E^+\ge cR\big[T_H/H+\sum_{j=12b}^{H}G(jq)\big]\ge c'R^{23/24},\qquad
 |E^++E^-|\le C\chi_H\log(2H),\qquad
 \left|1+E^-/E^+\right|\le C R^{-1/3}\log(2R).                     \tag{1}
$$
这三个物理读数在反向区域均为负；不需要预设完整半空间的读数有界。正 Coulomb 分支上还可在同一批有限区域得到
$$
 E^+\ge cR\log R,\qquad
 -E^-\ge cR\log R,\qquad
 \left|1+E^-/E^+\right|\le C R^{-1/3}.                              \tag{2}
$$
两种磁端放置均已计入。(1)–(2) 的相对界不需要近根避让率。在这两个区域，标准多极修正的应变权为零。

## 有限右段的轴键协方差

对每对磁端固定 $s$。写
$$
 F_k=\operatorname{Cov}(\sigma_{y+s+kq}\sigma_{y+s+(k+1)q},\sigma_y\sigma_z),
 \qquad d_X=\sigma_{X-q}-\sigma_{X+q}.
$$
当 $X=y+s+jq,\ j>b$ 时两磁端都在锚点的负半侧，故
$$
 c\,(F_{j-1}-F_j)\le \langle E(X)\sigma_y\sigma_z\rangle
       \le C\,(F_{j-1}-F_j),\qquad F_{j-1}-F_j\ge0 .                 \tag{3}
$$
因为差恰为 $\langle d_X\sigma_X\sigma_y\sigma_z\rangle$。原六次与它的双边比较见[删去反射奇磁臂 (2)](reflected-ursell-response.md)，原十族四次和原四、六次合计见[同文 (8)–(9)](reflected-ursell-response.md)。保持每个原有系数是 (3) 中三种符号同时成立的条件。

置 $a_R=\chi_R/R^3$。在这列磁落差记录上，缓冲区内所有下端磁腿均为 $\asymp a_R$，轴向一步差至多 $Ca_R/R$。[记录尺度的有限倍率下界](decreasing-source-response.md) · [格差和滑动红外界](translation-current-estimate.md) 取 $L=\lceil C_0 H\rceil$，稍后固定 $C_0$。四点开关给 $F_k$ 至少是两个交叉配对之差的绝对值。对 $b\le k<L$ 展开一格差，得到
$$
 F_k\ge c a_R[G(s+kq)-G(s+(k+1)q)]-(Ca_R/R)G(s+kq).
$$
这里近端的差非负，远端普通腿有上述下界。对 $k$ 作等权平均，于是只需在同一批横坐标上比较两个端面。记 $S=\{s:b<|s|_\infty\le H\}$，则
$$
 \sum_{S}G(s+bq)\ge cT_H-C(b+1)^2,\qquad
 \sum_{S}G(s+Lq)\le C\chi_H/L\le C' T_H/C_0 .                       \tag{4}
$$
第一式中第 $r$ 圈有 $8r$ 点，每点的磁腿至少为 $G(3rq)$，而 $T_H\le C\sum_{r\le H}(1+r)G(rq)$。把三个相邻的径向整数成组并用单调性即可，去掉前 $b$ 圈至多损失 $C(b+1)^2$。[截去内盘后的磁质量](increasing-source-response.md) 已有 $T_H\gtrsim H^{1/3}$，从而该损失为 $o(T_H)$。第二式是滑动上界 $G(s+Lq)\le C\chi_H/(H^2 L)$ 与 $\chi_H\le(2H+1)T_H$。故可一次取 $C_0$ 足够大。远腿差产生的损失在平均前至多 $C a_R\chi_{(C_0+2)H}/R=o(a_RT_H)$，用固定倍率盒比较及 $H=o(R)$。得到
$$
 (L-b)^{-1}\sum_{s\in S}\sum_{k=b}^{L-1}F_k\ge c_1 a_R T_H/H .
$$
另一方面，$F_b\ge F_k$ 由 (3) 的单调性。对末键用两交叉配对上界及滑动红外界，
$$
 \sum_{s\in S}F_J\le C a_R\chi_H/J\le C' a_R H T_H/J .
$$
因 $J=o(R)$，远腿上界在这里仍一致。取 $C_1$ 足够大，末键至多花去前述下界的一半。由此有限段的 $\sum_s(F_b-F_J)$ 至少为 $c a_R T_H/H$，在每对磁端上成立。原窗权和为 $\asymp R/a_R$；代回 (3) 即为 (1) 首式。

还可以让平均深度随横向圈变化，以控制 (1) 中的轴向二点和。置 $Q_m=G(mq)$。在 $r=|s|_\infty>b$ 的每条线上对 $b\le k<6r$ 平均，以 $F_b\ge F_k$。由同一行列式，近端那一串相邻差之和是 $G(s+bq)-G(s+6rq)\ge Q_{3r}-Q_{6r}\ge0$，用到了 MMS 的一范数下界与无穷范数上界。远腿差的平均至多 $Ca_R Q_r/R$。计该圈 $8r$ 点后得
$$
 \sum_{S}F_b\ge c a_R\sum_{r=b+1}^{H}(Q_{3r}-Q_{6r})
                     - (C a_R/R)\sum_{r\le H}rQ_r .
$$
误差中的一维和至多 $C T_H$，因为第 $r$ 圈的各站有 $G(s)\ge Q_{2r}$，用单调性把两个相邻的径向整数分组即可。对 $12b\le m<3H$，满足 $b<r\le H,\ 3r\le m<6r$ 的整数 $r$ 至少有 $cm$ 个。所以右边的正和下盖 $c\sum_{12b\le m<3H}m(Q_m-Q_{m+1})$，进而下盖 $c\sum_{j=12b}^H(Q_j-Q_{3H})$。边缘项 $HQ_{3H}\le C T_H/H$，因为整个横盘每站均有 $G(s)\ge Q_{2H}$。有限末键、上述平均误差也都花至多 $Ca_RT_H/H$。已单独证明 $\sum_S(F_b-F_J)\ge c a_R T_H/H$，将两份界以固定正比例相加即吸收所有损失，得到 (1) 中含 $\sum_{j=12b}^H Q_j$ 的下界。

为了给出与分支无关的显式幂，取 $K=\lceil C_2 b^{3/2}\rceil\le H$。原临界盒下界 $\chi_K\ge c K^{4/3}$ 见[格上磁质量的下界](native-shell-balance.md)。MMS 及红外上界 $Q_m\le C/(1+m)$ 给
$$
 \chi_K\le C\sum_{0\le m\le K}(1+m)^2 Q_m
     \le C'b^2+C''K^2\sum_{j=12b}^H Q_j .
$$
取固定 $C_2$ 充分大就有 $\sum_{j=12b}^H Q_j\ge c K^{-2/3}\ge c'/b$。这在实际下界中给 $R/b\asymp R^{23/24}$。若有更强的轴向二点下界，(1) 中的原磁腿和可直接保留。

在正 Coulomb 分支，每一条线还可以把起始键移到 $r=|s|_\infty$ 来下界 $F_b$。写 $A_c=\lim_{j\to\infty}jG(jq)>0$，$M_R=(R/2)\langle F_fF_g\rangle\asymp R$。在第 $r$ 圈，交叉配对行列式的首项是 $G(y-z)[G(s+rq)-G(s+(r+1)q)]$，每站误差至多 $C/(rR^2)$。一圈的近端差之和等于 $4A_c/(\sqrt3\,r)+o(1/r)$，由锥面 Coulomb 一阶导数和正方形四边积分得到。[锥面行列式与四边积分 (7)](center-sextic-line.md) 从 $b<r\le H$ 求和，乘原窗权后误差 $O(H)$，而末键总价为 $O(R)$，因为 $T_H=O(H)$。因此三种读数在乘各自 (3) 的正常数前，同一个轴键读数都至少为
$$
 \big[4A_c/\sqrt3+o(1)\big] M_R\log(H/b)-O(R).
$$
这里 $H$ 和 $b$ 的比为 $R$ 的正幂，得 (2) 首式。

## 两个实际区域在原磁窗下配对

给左右两段换到共同的锚点 $X$，上端的位置变成 $X-s\mp jq$。关于过 $X$ 的轴向镜反射上端，近端接奇腿的两项恰好变号，只留下原上窗的格差 $O(j/R)$。远端接奇腿的两项同号，其上窗权之和有界。对每种 $E$，近放置的核由 $C D_j(s)G(z-X)$ 上盖，远放置的核由 $C G(s+jq)D_X(z)$ 上盖，其中 $D_j(s)=G(s+(j-1)q)-G(s+(j+1)q)\ge0$。这两个不等式分别来自[同一奇分量的两磁端放置 (6)、(9)](reflected-ursell-response.md)及固定面 GKS，允许将星槽的有界格移吸收到常数中。实际改变后的 $X,z$ 仍在固定宏观盒且法向相隔 $cR$，故 $G(z-X)\le Ca_R,\ D_X(z)\le Ca_R/R$。原窗及其平移包络有 $O(R^6)$ 对 $X,z$。乘回 $R/(2A_R^2)$ 后即得
$$
 |E^++E^-|\le C\sum_{s\in S}\sum_{b<j\le J}
                  [jD_j(s)+G(s+jq)]
           \le C\chi_H[1+\log(2+J/H)].                              \tag{5}
$$
对 $jD_j$ 可从 $j=1$ 开始；分部求和后只余至多两倍的普通腿和及端层。$j\le 2H+2$ 时普通腿在固定倍率磁盒中，余下每层按滑动红外至多为 $C\chi_H/j$。这证明 (5)。用 $\chi_H\le(2H+1)T_H$ 得 (1) 末式；正分支用 $\chi_H=O(H^2)$ 并除以 (2) 首式，得到 (2) 的比值。

因此上磁端右侧这批有限格点已经要求原四次、六次各自以及它们的原权和，在反向区域给出相同量级的反号读数。(5) 仍允许两区域之间留下大于一的绝对误差。整个半空间的要求是把这笔差额再与其余锚点合并，达到已固定平移接触所需的绝对 $o(1)$。

## 两块有增长体积的原区域达到绝对 Ward 精度

上述推导也适用于 $H=\lfloor R^{1/8}\rfloor$ 与同样的 $b,J$。右段的共同下界是轴键差 (3) 在原窗下的读数，至少 $cR/b$。左、右格点可以按相同的相对位移 $(s,j)$ 配对。保留一组位移 $U$ 时，逐位移对磁窗求有向和、再取绝对值，(5) 的证明给
$$
 \sum_{(s,j)\in U}|E^+(s,j)+E^-(s,j)|
       \le C\sum_{(s,j)\in U}[jD_j(s)+G(s+jq)] .                    \tag{6}
$$
对 $|s|_\infty,j\ge b/2$，每个括号至多 $C/b$。事实上红外界给普通腿 $C/(1+|s+jq|_\infty)$，一阶格差至多 $C/(1+|s+jq|_\infty)^2$，且 $j\le |s+jq|_\infty$。[全方向格差](translation-current-estimate.md)

取 $d=\lfloor H^{1/40}\rfloor$，以边长 $d$ 的不交格点立方块铺相对位移空间。原右段至多遇到 $C H^4/d^3$ 块，因为三个坐标的跨度为 $O(H), O(H),O(H^2)$；全部都大于 $d$。选择一块，使其中原右段的带窗轴键差和最大。由 (3) 该和非负，故选中的块内至少有 $cR d^3/(bH^4)$。把这块补完整，所有增加的位移仍有 $|s|_\infty,j\ge b/2$，仍在两磁端同侧，而且法向处在物理上半空间。故补全只增加轴键差和。相同的一块适用于三种 $E$，它们在这块及其 $j\mapsto-j$ 的镜块上满足
$$
 E^+_{\rm box}\ge c R^{79/160},\qquad
 \sum_{(s,j)\in\rm box}|E^+(s,j)+E^-(s,j)|\le C R^{-1/160}.          \tag{7}
$$
指数来自 $d^3/(bH^4)\asymp H^{-81/20}$ 及 $d^3/b\asymp H^{-1/20}$。位移块在每个尺度只选择一次，两边均对块内全部格点、全部原端点使用原权。也可取 $H=\lfloor(\log R)^{40}\rfloor$；此时边长 $d\asymp\log R$，单侧下界 $cR/(\log R)^{162}$，配对费用 $O((\log R)^{-2})$。所有这些估计适用于两个二点分支。于是从原上半空间同时扣除这两个块，会使四次、六次以及原总余项各只改变绝对 $o(1)$。其余区域仍须与固定接触相配。
