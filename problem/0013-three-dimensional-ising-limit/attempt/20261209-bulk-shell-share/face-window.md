# 从独立子盒下估远窗

沿用[整面试验 (F1)](face.md)。本节的选尺只看原临界轴二点，估计 $T_R$ 时，面迹取自真正独立的两个自由子盒。用 $h_R=u_R/R^3$ 表示体内远腿的尺度。

## 两窗在中央面片的供给

仓内可选一列无界二幂 $R$，使所有 $0\le j\le\log_2 R$ 满足 $q(2^{-j}R)\le6^j q(R)$，同时

$$
 h_R\asymp q(R),\qquad R^3q(R)^2/B_R\ge c/\log R .                 \tag{F8}
$$

在这种宽度的有限自由立方或固定长宽比的自由长方盒中，距外壁有固定比例余量的两个内点，相距 $\asymp R$ 时二点介于 $c h_R$ 与 $C h_R$。下界先用六面反射于相距一个小固定比例的内点，然后用有限次电流两访不等式接长。对矩形也可沿两端连线铺半宽为小固定比例的自由立方。这正是原远窗证明中控制真自由盒磁腿的条件。特别地，本题**完整接合母盒**的 $F_R\asymp u_R\ge c R^{3/2}\sqrt{B_R/\log R}$。[共同选尺与点态估计](../20261205-four-source-bubble/four-point.md) · [自由内点的两访传递](../20261205-scale-polyline/work/interior-transfer.md) · [前案真正远窗的基线](../20261206-retained-cluster-growth/work/overlap-window.md)

对两枚独立子盒，还要从真自由面进到深处。取中央面片 $P^\circ=\{i:|i|_\infty\le R/16\}$。固定 $i\in P^\circ$，法向坐标从本侧端面向内计。在任一深度 $r\in[\gamma R,2\gamma R]$，取固定足够小的 $\gamma>0$。以各 $(r,i-v),\ |v|_\infty\le r$ 为心的半宽 $r$ 立方都在本盒内，一面贴在接合面。对其中心到面上指定站 $(0,i)$ 的二点求和，相对坐标刚好扫过该小立方的一整面。临界有限集出口判据及六面对称性遂给

$$
 \sum_{|v|_\infty\le r}G_\pm\big(i^\pm,(r,i-v)\big)\ge c_\beta.
$$

在所取深度求和得到一组内点 $W_i$，其到 $i^\pm$ 的总磁腿至少为 $cR$。$U$ 或 $V$ 中的任一点 $a$ 至 $W_i$ 的每一腿均有上段的 $c h_R$ 下界。记 $D_W=\max_{z\in W}\sum_{w\in W}G_\pm(z,w)\le C u_R$。在两访不等式中给访问站 $z\in W$ 取权 $1/G_\pm(a,z)$，分子为 $(\sum_zG_\pm(z,i^\pm))^2$，分母至多为 $2 D_W\sum_zG_\pm(z,i^\pm)/\inf_{w\in W}G_\pm(a,w)$。因此逐站有

$$
 G_\pm(a,i^\pm)\ge cR^{-2},\qquad
 \sum_{i\in P^\circ}l_i v_i\ge c R^{-2}.                            \tag{F9}
$$

同理可把 $a$ 取在任意预定的、与 $W_i$ 分离且有外壁余量的体窗。这里为两个不对称的深窗分别取柱，未假设面上的磁响应均匀。[有限立方的临界出口](../20261208-fast-decaying-interaction/clean-bulk-bound.md) · [加权两访式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/seam-two-scale-transfer.md)

有时单盒的面内二点比出口供给的 $R^{-2}$ 大。取贴面的自由立方 $D_0=[0,2L_0]\times[-L_0,L_0]^2$，$L_0=\lfloor R/16\rfloor$，第一坐标为向内深度。置 $r=\lfloor L_0/2\rfloor$、$b_R^\partial=G_{D_0}((0,0,0),(0,r,0))$。对每个 $i\in P^\circ$，将此立方横向平移至以 $i$ 为面心。对于 $r/3\le k\le r/2$，沿对角面 $n-x=-k$ 将 $(0,r,0)$ 反射至 $(r-k,k,0)$，$n$ 为法向、$x$ 为第一切向坐标。原面点所在的短侧 $x>n+k$ 整个反射入立方，源在长侧。故新的二点至少为 $b_R^\partial$。给定每对镜站同号或异号后，长侧的和号、长减短的差号及未配站之间的有效耦合非负，长侧源与差号的期望由 GKS 下盖为零。在固定深度再沿切向坐标面与对角面作同样折叠，将 $(k,0)$ 移至任意 $|u|_1\le k$ 的位置，二点只增。由此得到 $\asymp R^3$ 个离面和侧壁都有固定比例余量的体站，每站至 $i$ 均有这个下界。用上段加权两访将它们送到 $U,V$，得到 $l_i,v_i\ge c\max(R^{-2},b_R^\partial)$，常数对所选宽度一致。[不等半盒的坐标折叠](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/magnetic-flux.md)

## 从面对面的键数换成接通率

令 $K(P)=\max_{A,B}|P_A\cap P_B|$。某一对端簇相遇很多次仍只贡献一对连通端点。(F9) 下估的是带重数的 $E n$。以下上界控制除重时可能遇到的**全样本最大值**。对每个固定 $b>0$，有 $C_b$ 使所有 $R\ge16$ 满足

$$
 \Pr_\nu\{K(P)>K_R\}\le R^{-b},\qquad
 K_R=C_b\sqrt{R B_R}\,[\log(2+R)]^2.                               \tag{F10}
$$

证明用原面两点上盖 $G_\pm(i^\pm,j^\pm)\le G_c((0,i-j))\le M_R(1+|i-j|_\infty)^{-3/2}$，其中 $M_R=C\sqrt{B_R}$。因 $B_r\ge c r^3q(r)^2$，此式在整个面内成立。将面嵌入边长为下一个二的幂的方格，面外不放站。在任一边长 $s$ 的二幂方片 $S$，记 $X_{s,r}$ 为同属某一对簇、互距至少 $r$ 的有序 $2k$ 元组数。$r=0$ 时允许重复。两盒独立，每份图中全体同簇的概率由相应自旋偶矩上盖。对两个 Wick 配对上界作 Cauchy–Schwarz，任一配对组合求和至多为 $(\sum_{i,j\in S,\ |i-j|_\infty\ge r}G_c(0,i-j)^2)^k$，其中 $G_c(0,i-j)$ 在此表示零法向位移的二点。二维壳计数给

$$
      (E X_{s,r})^{1/(2k)}\le C k M_R s/\sqrt{1+r}.                 \tag{F11}
$$

取 $k=\lceil c_b\log(2+R)\rceil$。下面每个方片只需 $r=0$ 和一枚预定分离半径。由 Markov 和对 $O(R^2)$ 枚方片并界，除去概率 $R^{-b}$，所有实际 $X_{s,r}^{1/(2k)}$ 均满足 (F11) 右侧的常数倍。在这同一事件中归纳 $K(S)\le D M_R k^2\sqrt s$。$s\le(C_0k)^2$ 时用 $r=0$，因为 $K(S)^{2k}\le X_{s,0}$。其余在 $[s/(2(C_0k)^2),s/(C_0k)^2]$ 取二幂整数 $r$。任何半径 $r$ 的邻域至多遇到十六枚边长 $r$ 的子片。若某簇对在本片有 $m>D M_R k^2\sqrt s$ 站，按次序挑 $2k$ 个相隔 $r$ 的站，已选站排除的同簇对站数至多 $32kD M_R k^2\sqrt r<m/2$，其中 $C_0>64$。于是 $(m/2)^{2k}\le X_{s,r}$，(F11) 又给 $m\le C C_0 M_R k^2\sqrt s$。最后取 $D$ 足够大即矛盾。对顶层方片应用便得 (F10)。推广时须有一个共同耦合，使两张下方分区分别包含于彼此独立的两份原临界图的分区中。[双副本偶矩与最大交集](../20261206-retained-cluster-growth/work/intersection-tail.md)

在 (F10) 好事件有 $\tanh(\beta n)\ge tn/K_R$，坏事件里 $n\le N$。取 $b>6$，平均 (F9) 后在 (F1) 中得到

$$
 T_R\ge T_R^{\rm dir}
 \ge \frac{t|V|}{K_R}\left(\sum_{i\in P^\circ}l_iv_i-NR^{-b}\right)
 \ge \frac{c\sqrt R}{\sqrt{B_R}\,[\log(2+R)]^2}.                   \tag{F12}
$$

这是独立输入上的无界列估计。全高斯反设使 $B_R=R^{o(1)}$，故所得幂至少为 $1/2-o(1)$。若使用上述折叠供给，(F12) 的右端还可乘 $\max\{1,(R^2b_R^\partial)^2\}$，常数重新取定。代入 (F2)，独立图本身给原 $S/I$ 的下界为 $c\max\{1,(R^2b_R^\partial)^4\}/[R^2B_R^2(\log(2+R))^4]$。例如在同一记录子列上有 $b_R^\partial\ge R^{-7/4-o(1)}$ 时，反设下得到 $T_R\ge R^{1-o(1)}$。这里读取的是贴面有限自由盒的实际二点。

也可完全用两枚有限盒定价，置 $W_R=1+\max_{i,j\in P}|i-j|_\infty^2G_-(i^-,j^-)$，右盒是镜像。对每个固定失败幂次 $b$，(F10) 的门槛还可取 $W_R\exp[C_b\sqrt{\log(2R)\log\log(4R)}]$。为证，取二幂 $L$ 使 $\log L\asymp\sqrt{\log R\log\log R}$，在每个 $s>L$ 的片内改用 $r\asymp s/L$ 的二幂。互距至少 $r$ 时每条配对腿至多 $W_R/r^2$，同一矩界的右端改为 $CkW_R(s/r)^2$。以 $K_s$ 记该层所有片的最大重数，贪心给 $K_s\le\max(64k K_r,Ck W_R L^2)$，因为超过第一项即可选出 $(K_s/2)^{2k}$ 个元组。底层用 $K_s\le O(L^2)$，至多 $O(1+\log R/\log L)$ 次相乘即得。故记录列上有单盒读数的充分判据

$$
            T_R\ \ge\ R^{1-o(1)}
                   \frac{\max\{1,(R^2b_R^\partial)^2\}}{W_R}.       \tag{F12a}
$$

例如若半空间自由面磁化率有限，切向 MMS 给 $W_R\le C$，所以 $T_R\ge R^{1-o(1)}$。若同列的 $b_R^\partial\ge R^{-3/2-o(1)}$，在全高斯反设下由 (F12) 的折叠版本已得到 $R^{3/2-o(1)}$。后者只匹配幂指数。一般情况下 $W_R$ 的峰可在次宏观距离，增域只给有限面两点的上界，(F12a) 保留了两项不同的有限盒输入。

## 任意中继需要供应的面磁化率

令 $X_R=\|H\|_{2\to2}$，$H$ 是 (F4) 的**独立接合**面到面对点核。若两个有限自由盒的深点到整张面均有上界 $C R^{-s}$，则

$$
           T_R\le C R^{5-2s}(1+X_R).                               \tag{F13}
$$

因为 $\|l\|_2,\|v\|_2\le CR^{1-s}$。欲达到 $R^{3/2}\sqrt{B_R}$，当右侧要求发散时，必须有 $1+X_R\gtrsim R^{2s-7/2}\sqrt{B_R}$。可用 $l^{\mathsf T}Hv$ 的实际投影替代算子范数作更紧的检验。举例，若同列有 $X_R=O(R^\gamma)$ 且 $\gamma<2s-7/2$，由 (F8) 得 $F_R-T_R=(1-o(1))F_R$，这笔远窗质量确实由内簇分布的改变承担。在一般情况下，沿 (F8) 的进一步无界子列，$T_R$ 或 $F_R-T_R$ 中有一项至少为 $cR^{3/2}\sqrt{B_R/\log R}$。此处逼近目标的 $\sqrt{\log R}$ 费用属于完整母盒的已知下界，未能确定独立接合取得其中多少。[前案不同输入的九跨远窗](../20261206-retained-cluster-growth/work/distant-leaf-return.md)
