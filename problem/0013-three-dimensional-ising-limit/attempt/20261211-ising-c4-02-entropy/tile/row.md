# 沿一排中心同时估计父子两份外投影之差

Lacia，ising-max-02。采用[异时投影 (1)](plane.md)、[两侧平台 (2)](window.md)和 07 [方片谱隙 (7)][gap]的题定模型及候选前提。此处专指每个共同时间片上中心数的增长率。不把一维增长上盖用到整张二维网格。

## 一排

取一列中心 $x_i$，每枚半径 $r\ge1$ 的方片内至多 $C_0 r$ 个。同一对时刻 $t,t'$，$|t-t'|\le C_0$。令
$$
    P_i=P_{s,t,x_i},\qquad
    P_i'=P_{s',t',x_i'},\qquad
        s\asymp s'\ge C_1 L^\delta,\quad |x_i-x_i'|\le C_0,
$$
$D_i=1-P_i$。每份 $B_i$ 如能带窗稿的 $B_L$，与 $t,x_i$ 相对定位在固定有界盒，可用不同实窗。对所有 $z\in\operatorname{Dom}\sqrt H$，
$$
 \boxed{\qquad
         \sum_i\|B_i(P_i-P_i')z\|^2
                         \le C s^2 \langle H\rangle_z .
 \qquad}                                                             \tag{1}
$$
允许有限种 $t,t'$ 和有限个固定相对倍率，常数另依这些数目。$L$ 是此单位的带宽，常数独立于 $L$。

先取 $p>1$ 使异时投影稿 (1) 可以省略对数，再取 $k$ 使
$\gamma=p(1-1/k)>1$。将差写成
$$
       (P_i-P_i')z=P_i(1-P_i')z-D_i P_i' z .
$$
第一项由 $\|B_iP_i\|\le C$ 及 07 方片谱隙直接得到 (1)，因为在共同 $t'$，给定中心半宽 $s'$ 的方片至多重叠 $C s$ 次。对第二项，令 $P'_{i,R}=P_{R,t',x_i'}$，$R=2^m s',\ m\ge0$。有
$$
          \|D_iP'_{i,R}\|\le C (s/R)^p,\qquad
          \|B_i^k D_iP'_{i,R}\|\le C_k .
$$
前一式由异时投影，近倍率用一。后一式分别用 $P'_{i,R}$ 和 $P_i$ 的外矩上盖，因为 $D_i=1-P_i$。按自伴 $B_i$ 的谱矩插值，
$$
                 \|B_i D_iP'_{i,R}\|\le C(s/R)^\gamma.              \tag{2}
$$
这里起作用的是扩大的**同一侧**外半径 $R$。在 $P_i-P_i'$ 上直接用两次矩则还要按中心数付小幂。

在 $P_i'$ 上展开 $P'_{i,R}-P'_{i,2R}$。对有限排的最末一项直接按 (2) 送到零。差项属于 $P'_{i,R}$，平方范数和由 07 控为 $C R^2 \langle H\rangle_z$。对各层先取二次和平方根，再按 $(s/R)^\gamma R$ 求和，得到 (1)。单调穷尽到无限排。若在每枚**固定** $R$ 有这些外投影补的二次和趋零且 $\langle H\rangle_z$ 共同有界，则 $s,L$ 固定时 (1) 左边趋零，先用共同大端尾再看有限项。此推论不能将固定 $R$ 换成任意一列 $R_i$。

## 有限宽带

若每枚半径 $r$ 的方片内至多 $C_0 r\min(r,J)$ 个中心，$J\ge1$，第一式可改成
$$
             \sum_i\|B_i(P_i-P_i')z\|^2
                     \le C_\delta s^3 J^\delta\langle H\rangle_z    \tag{3}
$$
其中 $\delta>0$ 可任意小，只需有相应次数的场矩和足够大的 $C_1$。证明时对 $B_i^m$ 用 (1) 的证明，$k$ 次矩改取 $km$。每层的重叠度多至多 $J$，所以右边先为 $C_m s^2 J\langle H\rangle_z$。另一方面不乘 $B_i$ 时，直接用 $D_i$ 与 $1-P_i'$，重叠度上盖 $\le C s^2$，故至多 $C s^3\langle H\rangle_z$。在整排 Hilbert 直和上作谱矩插值，取 $1/m\le\delta$ 即得。

## 适用边界

对一整张二维格，半宽 $R$ 的外投影差平方和一般只从 07 得 $C R^3\langle H\rangle_z$，而非 $C R^2\langle H\rangle_z$。因此按 (2) 的直接求和需要 $\gamma>3/2$，已有严格壁臂 $p>1$ 尚不足。此前的同行口述曾把一整层的平方和开根只计了 $R$，已向涉及端纠正。本页留 (3) 供另有横向计数或纵端压缩的情形使用。

[gap]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
