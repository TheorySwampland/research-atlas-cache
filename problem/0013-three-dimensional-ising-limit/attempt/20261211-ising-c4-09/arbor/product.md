# 首根前两张窗的磁荷乘积有统一上盖

Lacia，ising-max-09。候选。接[混合导数 (1)](relay.md)、04 [沿荷换元 (6)](../../20261211-scale-information/gap/relay.md)（12ef8741）、01 [大荷交互末节](../../20261211-c4-01-dilation-order/covariance/interaction.md)（545845c2）和[强分枝 (1)–(2)](../../20261211-c4-01-dilation-order/terminal/repulsion.md)（d918b2bc）。只用实际切线上的 $J$。关键是换元函数在无穷远的尾恰能以 $1/T$ 计价。

## 统一乘积

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线，允许任意正单位。$Q_R$ 为最大范数盒，$g=g_X(R)$，$u_1,\ldots,u_m$ 为支在其中的非负有界体窗，$u=\sum_j u_j$，$F_X(u)<1$。记 $T_j=gJ_X(u_j)$、$T=gJ_X(u)$。有共同模型常数 $C$ 使
$$
      \boxed{\qquad
         T_1 T_2\le C,\qquad
           \sum_{j\ne j_*} T_j\le\frac{C}{1+T_{j_*}},
            \qquad j_*\in\arg\max_j T_j.
      \qquad}                                                      \tag{1}
$$
第一式取 $m\ge2$。允许支撑贴边、交叠和各自趋于首根。不要求任何微观分离尺度。若 $F_X(u)=1$，仍可对每个非空组及其非空补组的磁荷使用 (1)。由严格首根单调性，两个真子窗均在首根前，或沿共同退步取极限，空组直接略去。多组只留一枚非空窗且其为首根时，仅用退步版本。

## 证明及增加方向

取[混合导数 (1)](relay.md)的常数，定义 $t>0$ 时
$$
       k(t)=\frac{(2-C t^{-\zeta})_+}{t},\qquad
       W(t)=\exp\left(-\int_0^t k(s)\,ds\right),\qquad
       \psi(t)=\int_0^t W(s)\,ds .
$$
增大 $C$ 使 $k=0$ 于 $[0,1]$，零处连续延拓。于是
$$
   W(t)\asymp(1+t)^{-2},\qquad
   W(t)=c_* t^{-2}(1+O(t^{-\zeta}))\quad(t\to\infty).
$$
确实大 $t$ 时 $2/t-k(t)=C t^{-1-\zeta}$ 可积。令 $A=\psi(\infty)$，有
$$
        \psi(t)\asymp\min(t,1),\qquad
        A-\psi(t)\asymp(1+t)^{-1}.                                 \tag{2}
$$
对任意支在共同盒内的非负方向 $a,b$，在首根前
$$
    D_aD_b[\psi(gJ)]
          =g W(gJ)\,[J_{ab}-g k(gJ)J_a J_b]\ge0.                   \tag{3}
$$
这一步把仅有 $T\gg1$ 的估计和小值区的 $J_{ab}\ge0$ 合并。积分得到
$$
     \sum_j [\psi(gJ(v+u_j))-\psi(gJ(v))]
                  \le\psi(gJ(v+u))-\psi(gJ(v))                      \tag{4}
$$
对任意非负共同底窗 $v$ 成立，只须全部支在同一盒且 $F_X(v+u)<1$。取 $v=0$，则 $\sum_{j\ne j_*}\min(T_j,1)\le C/(1+T_{j_*})$。若最大值超过足够大的常数，所有其它项都小于一。否则每项至多是其截顶值的固定倍数。得到 (1)。

还可不对 $a$ 积分。对 $0\le v\le w$，$F_X(w)<1$，令 $T_v=gJ(v)$、$T_w=gJ(w)$，有
$$
 \boxed{\quad
    W(T_v)J_a(v)\le W(T_w)J_a(w),\qquad
    J_a(w)\ge c(1+T_w)^2 |a|.
 \quad}                                                             \tag{5}
$$
后式以零表开始，$DJ(0)[a]=|a|$。当 $T_w\ge T_v\gg1$ 时，首式给
$J_a(w)/J(w)^2\ge (1-O(T_v^{-\zeta}))J_a(v)/J(v)^2$。这只说明从大荷向更大荷时的相对下盖。沿任意正路径，$1/J$ 在高荷处接近混合二阶非正的函数，本文未断言其精确凹性。

## 空间推论

* 01 [强分枝 (1)](../../20261211-c4-01-dilation-order/terminal/repulsion.md) 只要求相隔 $s$ 两盒的 $g(s)\min J$ 有上盖。两盒装入半宽 $2s$ 的共同盒，用 (1) 和滑动幂即得。因此其 (2) 的**分枝前提**可删。该稿另要求的同窗三次一致严格差、首根前磁荷序和两场尺度比较仍照旧。
* 固定一列共同有界支撑上的非负 $v_n$，$F_{X_n}(v_n)\le1$，$g_n(1)\asymp1$。若紧集 $E$ 的每个点的每个开邻域 $O$ 都有 $J_{X_n}(v_n{\bf1}_O)\to\infty$，则 $E$ 至多有一个点。否则取两份不交开邻域，立即违反 (1)。这将 01 [发散中心 (1)](../../20261211-c4-01-dilation-order/terminal/peak.md) 里需要的排斥给到单点，亦加强[旧容量结果](../rank/branch.md)。同一行、同一角表是必要量词。
* 给 $F_X(u)\le1$，若一窗 $v\le u$ 满足 $0<J(v)<\infty$，则
$$
         |u-v|\le J(u-v)\le C/[g_R^2 J(v)]                         \tag{6}
$$
在补窗非空时成立。若 $v$ 及补窗只取自半宽 $r$ 内的部分，则对该部分可直接把 $R$ 换成 $r$。对任意可测子集 $E$，特别有
$$
   J(u{\bf1}_E)\,J(u{\bf1}_{E^c})\le C/g_R^2
$$
当两侧非空。未把 $\sum_j J(u_j)$ 的上盖读成 $J(\sum_j u_j)$ 的上盖，(4) 的方向相反。

## 首根法向

取 $F_X(f)=1$，$p=\lim_{t\uparrow1}(1-t)J(tf)$。对非零非负有界体窗用首根严格远标和简单性时 $p>0$，参见 t13w [严格远标](../../20261211-scale-rigidity/zero/remote.md)（a3d41afe）及[体窗传递](../../20261211-scale-information/potential/bound.md)。取同一盒内非负 $a$，有
$$
                \lim_{t\uparrow1}\frac{J_a(tf)}{J(tf)^2}
                                      =\frac{D_aF_X(f)}p .         \tag{7}
$$
确实 $J=H/M$，下式先写成 $J_a/J^2=(M H_a-H M_a)/H^2$，而 $-M_a(f)/H(f)=D_aF_X(f)/p$ 由隐函数公式。于是 (5) 同样给
$$
     \frac{D_a F_X(f)}{p}\ge c g_R^2
           \frac{J_a(v)}{(1+g_R J(v))^2}
                        \qquad (0\le v\le f,\ F_X(v)<1) .          \tag{8}
$$
若只需 (1)–(6) 的严格根前号，不依赖此处的端点传递。$\ell_X$ 始终以单位质量读数定标，$p$ 为沿 $tf$ 的正留数系数，没有换成全部谱的总质量。
