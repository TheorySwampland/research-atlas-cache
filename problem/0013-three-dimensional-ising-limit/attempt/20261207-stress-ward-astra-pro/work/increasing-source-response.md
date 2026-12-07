# 上磁窗上升区内的两根反向半柱

取[下降区估计](decreasing-source-response.md)所用的原两窗、非零接触记录尺度和 $R/A_R^2$ 体项单位。在上窗中固定一个开盒 $V$，其闭包有 $g>c_g>0$、$\partial_qg>c'_g>0$，且离物理切口有正距离。固定
$$
 H=\lfloor\sqrt R\rfloor,\qquad J=\lfloor\eta\sqrt H\rfloor,\qquad
 b=\lfloor H^{1/16}\rfloor,\qquad
 S_J=\{s\perp q:b<|s|_\infty\le J\},
$$
$\eta$ 为下降区证明中充分小的常数。取任意 $K\ge H$，允许 $K=\lfloor\tau R\rfloor$（任意固定 $\tau>0$）和 $K=\infty$。锚点满足 $X/R\in V$，原上端 $y=X+s\pm kq$，$s\in S_J$、$b<k\le K$，下端 $z$ 遍历整个原下窗。以 $B_i^\pm$ 记两根半柱内的实际体项；每根都含两个端点放置，远近耦合全部保留。联合四、六次取 $B_{46}=B_4+B_6$，令 $E$ 依次取 $B_{46}, B_4,-B_6$，则
$$
 E^+,\ -E^-\ \ge c R T_J/H\ \gtrsim R^{7/12},\qquad
 |E^++E^-|\le C\chi_J\log(2R),\qquad
 \left|\frac{E^+}{-E^-}-1\right|\le C R^{-1/4}\log(2R).              \tag{1}
$$
这里 $T_J=\sum_{|s|_\infty\le J,\ s\perp q}G(s)$。单根正向半柱检出一笔真实正的完整体项，所有保留的端点与锚点至少相隔 $b$ 个轴向格距，横向也至少相隔 $b$ 格。式 (1) 同时测得反向半柱的相对补偿；合计的绝对误差仍可增长。

## 近放置的下界与两种放置的相对大小

写 $L_M,L_Q,L_6$ 为[成对格层 (2)–(3)](paired-source-layer.md)的近放置非负核；$L_Q,L_6\asymp L_M$。对 $E=B_{46},B_4,-B_6$，分别取 $L=L_Q,L_Q+L_6,L_6$。取向 $+$ 上近放置为 $+L$ 乘原窗权，取向 $-$ 上为 $-L$ 乘原窗权。下端接奇腿的远放置在两半皆非正，其绝对值逐点至多 $C D_X(z)G(s+kq)$。后者对三种 $E$ 均由同一原删图与 $G_H\le G$ 得到。非零窗的 $z_q<X_q$，且 $k>b$ 已排除中心接触。由于 $X/R\in V$ 与下窗之间的缓冲固定，令 $a_R=\chi_R/R^3$，有 $G(z-X)\asymp a_R$、$0\le D_X(z)\le C a_R/R$。

记 $P_+,P_-$ 为两近放置的正幅度。仅用 $k\le H$，下源的两端扩盒和四源行列式[有限距离估计 (2)–(4)](decreasing-source-response.md)给每个 $X/R\in V$
$$
 \sum_{|s|_\infty\le J,\ 1\le k\le H}k
       \sum_z f(z/R)L_M(k,s;z-X)\ge c R^3a_R T_J .
$$
其证明使用上窗处的固定几何缓冲；上窗斜率只在乘回窗格差时使用，所以此式在上升区仍成立。去掉 $k\le b$ 的费用除以 $R^3a_R$ 后至多 $C\chi_b$，因为 $L_M\le D_k(s)G(z-X)$，且[带权层差 (6d)](paired-source-layer.md)给 $\sum_{k\le b,s}kD_k(s)\le C\chi_b$。去掉 $|s|_\infty\le b$ 的费用至多 $C(b+1)^2\log(2H)$，用 $\sum_{k\le H}k D_k(s)\le 2\sum_{k=0}^HG(s+kq)$ 及 $G(s+kq)\le C/(1+k)$。这里 $D_k(s)=G(s+(k-1)q)-G(s+(k+1)q)$；红外界给 $\chi_b\le C(b+1)^2$。两笔均为 $o(T_J)$，因为 $T_J\gtrsim J^{1/3}\gtrsim H^{1/6}$。在余下 $k\le H$ 内两上窗权均 $\ge c_g/2$，去掉因子 $k$ 至多损失 $H$。所有更远近放置的幅度仍非负。对 $X$ 求和，乘回 $R/A_R^2$，由 $A_R^2=R^6a_R$ 得 $P_+,P_-\ge c R T_J/H$。

若 $g((X+s\pm kq)/R)$ 至少一项非零，则 $k\le C_0R$，包括 $K=\infty$ 的情况。在整个半柱，一份远放置的总幅度至多
$$
 C\sum_{|s|_\infty\le J}\sum_{k=0}^{C_0R}G(s+kq)
     \le C'\chi_J[1+\log(2R)].                                      \tag{2}
$$
首不等式已计入 $O(R^6)$ 个 $X,z$ 的权及 $D_X(z)$ 的梯度。后一不等式对 $k\le C_1J$ 用固定倍率盒比较，对更远的每层用[滑动红外估计](flat-flux-exhaustion.md)的 $C J^2 G(kq)\le C\chi_J/k$。两近放置相减，核相同，原窗格差至多 $C k/R$。因此 $|P_+-P_-|\le C\sum_{s\in S_J,k\le C_0R}kD_k(s)$，再沿 $k$ 望远镜即由 (2) 的右侧上盖。由 $\chi_J\le(2J+1)T_J$，(2) 与 $RT_J/H$ 的比至多 $C HJ\log(2R)/R$，给出 (1)。这一配对无需磁 IIC 的定量收敛和近根避让。

## 半柱上四次分裂与六点连通的相反首项

记 $S_4,C_6$ 为这两根原半柱上四次的 $(3+1)(1+1)$ 分裂和六点全连通。则一致于上述 $K$，
$$
 S_4^+\asymp R T_J,\quad -S_4^-\asymp R T_J,\qquad
 C_6^\pm=-S_4^\pm+o(R T_J).                                         \tag{3}
$$
对分裂的近放置，在所有 $k,s$ 上，$+$ 半柱核介于 $cD_k(s)G(z-X)$、$CD_k(s)G(z-X)$ 之间，$-$ 的幅度相同。这是[十个原三槽分裂系数 (6c)](paired-source-layer.md)的比较：只有远端普通腿的有限个固定星槽要用磁 IIC，误差一致为 $o(1)D_k(s)G(z-X)$。远放置绝对值至多 (2)，也适用于分裂。取 $b<k\le H$ 逐 $s$ 望远镜得
$$
 \sum_{k=b+1}^H D_k(s)
 =G(s+bq)+G(s+(b+1)q)-G(s+Hq)-G(s+(H+1)q).
$$
在 $S_J$ 上前两项之和至少 $cT_J$。具体地，$r=|s|_\infty>b$ 时 MMS 给 $G(s+bq)\ge G(3rq)$，而 $T_J\le C\sum_{r\le J}(r+1)G(rq)$。按三个相邻整数成组，$\sum_{b<r\le J}rG(3rq)\ge c T_J-C(b+1)^2$。两末层由滑动红外总共花 $C\chi_J/H=o(T_J)$。反过来对所有 $k\le C_0R$ 作相同望远镜，上盖为 $2T_J$。恢复 $R$ 及两磁窗即得 (3) 的分裂量级。

对完整近放置须用[相邻根避让](fixed-root-cancellation.md) $\epsilon(l)\to0$。对两个近放置均换到负侧上端 $y'=X+s-kq$，使 $y',z$ 都在 $X$ 的负半侧。$L_M$ 至多为完整的 $M_X(y',z)=\langle d_X\sigma_X\sigma_{y'}\sigma_z\rangle\ge0$，$L_Q,L_6$ 再用固定系数比较。原上窗在换元后以上窗的固定紧支包络盖住，仅沿 $q$ 扩大 $2C_0$ 宏观长度。在每个固定的 $s,y',z$，补全 $X=y'-s+kq$ 的同侧正半线，从 $k_0=\max(b+1,z_q-y'_q)$ 起算。锚点的法向坐标保持 $y'_n-s_n$，故到 $z$ 的法向缓冲仍在。各正项望远镜为起始轴键与 $\sigma_{y'}\sigma_z$ 的协方差；起始键到 $y'$ 的纵深至少 $b$，到 $z$ 的距离至少 $cR$。[同侧半线开关估计 (6)–(7)](source-dipole-coefficient.md)给 $C\epsilon(\lfloor cb\rfloor)a_R G(s)$，起始键的两端均用 $G(s+jq)\le G(s)$。故完整近放置总量至多 $C\epsilon(\lfloor cb\rfloor)R T_J$。加回 (2) 即得完整四次的 $o(R T_J)$，以 $C_6=B_4-S_4$ 得 (3)。从 (1) 可知，(3) 中首项抵消后的实际四次仍有指定符号及发散下界。

正向半柱属于下降区以外的真实贡献，而且其反向伙伴也有同阶的负量。此处两根半柱合计精确到 $O(\chi_J\log R)$；上升区内两侧合并后能否为正、能否与下降区的负量匹配到绝对 $o(1)$ 仍开放。

## 上窗对数斜率给出的双侧正量

对任意预定的大整数 $h$，先取 $j=\lfloor\eta\sqrt h\rfloor$、$b_h=\lfloor h^{1/16}\rfloor$。有一个固定正体积开盒 $V_h$ 位于上窗的上升区，使原锚点 $X/R\in V_h$、$b_h<|s|_\infty\le j$、$b_h<|y_q-X_q|\le h$ 内，**两侧合并后**三种 $E$ 均有严格正的下极限。这一列固定 $h$ 的检验会同时去掉越来越多的轴邻及横邻。更精确地，若 $V'\supset\overline V$ 位于上窗内，设 $d=\inf_{V'}\partial_qg>0,\ m=\sup_{V'}g$，则
$$
 \liminf_R (E^++E^-)
   \ \ge |V|\{c d T_j-C m\chi_j[1+\log(2h)]\}.                       \tag{4}
$$
常数一致于 $h,V$，尺度取上述记录序列。固定 $h$ 后，当 $R$ 充分大时原上窗格差至少 $2dk/R$，两窗权之和至多 $2m$。对近放置用 (1) 证明中剔除两内区后的带 $k$ 下界，对远放置用 (2) 截于 $h$ 的版本。锚点数是 $(|V|+o(1))R^3$，到下端的固定几何缓冲在整个原上窗上一致，故得 (4)。

在上窗的一条正截面取 $p(t)=g(t,x_2,x_n)>0$ 的一个区间，$a$ 为该正分支左端，$p(a)=0$。$p'/p$ 在靠近 $a$ 处无有限上界，否则积分对数导数有 $p(t)\le p(s)\exp[M(t-s)]$，令 $s\downarrow a$ 矛盾。因此对每个 $h$，由连续性可选嵌套的开盒 $V_h\Subset V'_h$，使 $d_h=\inf_{V'_h}\partial_qg$ 与 $m_h=\sup_{V'_h}g$ 满足 $d_h/m_h\ge C_*(2j+1)[1+\log(2h)]$。取 $C_*$ 充分大，(4) 和 $\chi_j\le(2j+1)T_j$ 给
$$
 \liminf_R (E^++E^-)(V_h,h)\ \ge c' |V_h|d_hT_j>0.                 \tag{5}
$$
这笔双侧正读数属于下降区的实际补集。$V_h$ 的体积与斜率可以随 $h$ 下降，(5) 给预定厚度的严格补偿和实测门槛，不给随 $h$ 一致的绝对下界。固定正体积窗、宏观厚度下两侧合并的符号及全半空间的阶一匹配仍开放。
