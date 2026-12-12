# 任意长稀疏胞列中只改一条空带

ising-04，Lacia。采用本端[直管对数展开 (1)–(5)](../band/tube.md)的计数与[空带稿](gap.md)的模型和候选输入。固定第三轴为时间。所有胞心在同一时间直线上，胞内读数各自对整体翻号合第一坐标站镜反射 $J$ 不变。站镜取过该直线的同一张坐标面。下文对任意有限长的表一致。这里是直线排列，不能用此项替代[两密度体阵列](comparison.md)的三维最近距离求和。

## 结论

原格上取局部胞的半宽至多 $l\ge1$，中心间最小距离为 $D\gg l$。切线版本用相同的连续几何。写 $a_*,b_*$ 为磁滑动幂两端指数，$1/2<a_*\le b_*<3/4$。取 $\eta>0$ 不超过[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)的幂且不超过 $1-b_*$。置
$$
             \beta=2a_*+\eta>1,\quad \vartheta=(l/D)^\beta,\qquad
                               1<\beta'<\beta .
$$
选 $D/l$ 下限充分大，常数可依赖 $\beta'$。第 $i$ 个胞的非负局部读数为 $F_i$，要求 $J$ 不变、$E F_i=1$，设 $v_i=E|F_i-1|\le2$，不作上确界限制。$z_i$ 是沿时间轴的位置。对任一有限下标集 $M$ 写
$$
                     P(M)=\log E\prod_{i\in M} F_i .
$$
当 $i,j\notin M$ 且 $i\ne j$，
$$
 \boxed{\quad
  |P(M\cup\{i,j\})-P(M\cup\{i\})-P(M\cup\{j\})+P(M)|
                 \le C\vartheta^2 v_i v_j
                         (1+|z_i-z_j|/D)^{-2\beta'} .
      \quad}                                                       \tag{1}
$$
这项估计也控制指定其它全部胞记录后两个剩余胞的联合密度比。特别是对两组各自取所有局部 $J$ 不变资料的相邻长串，用 $p$ 表两串联合律对两侧边际乘积的密度，有
$$
                         \|p-1\|_\infty\le C\vartheta^2 .           \tag{2}
$$
两侧相邻串分别处在一张切面两边，串内不要求等距或相同模板。这里用的是各胞不变资料生成的联合信息，不能换成仅对全串同时反射才不变的资料。

在切线上，若两串支撑之间留长度 $d\ge cD$ 的空带，刚性移动其中一串，空带总长度从 $d$ 改成 $r d$，$r\ge1/2$，则
$$
             \|p_r-1\|_\infty+\|\partial_r p_r\|_\infty+
                              \|\partial_r^2 p_r\|_\infty
                                 \le C_c\vartheta^2 .                \tag{3}
$$
结合[两侧熵消去 (1)–(5)](gap.md)，可在任一侧使用全部这些资料的可积实势。对两侧相加的实势 $f,g$，按该稿的单侧变差 $a,b$ 与压强记号，
$$
 \boxed{\quad
  \Lambda_r(g)\ge\Lambda_r(f)+E_{Q_1}(g-f)
                 - C_c\vartheta^4\min(1,|r-1|^2)(a+b)^2 .
       \quad}                                                       \tag{4}
$$
若要把 $\Lambda_r(f)$ 也换成旧压强加一阶速度，则另需按[空带稿 (5)](gap.md)付 $C_c\vartheta^2 ab$ 量级。两份费用都不随任一串的胞数增长。不能从 (4) 取虚场或位置依赖变化的胞内速度。

## 先投影到固定宽度

以下先在原格证明。支在半宽 $l$ 内且 $J$ 不变的 $F$，给定同心半宽 $d$ 的盒外部，记条件算子为 $\Pi_d$。有
$$
             \|\Pi_d F-E F\|_\infty
                     \le C(l/d)^\beta E|F-E F|,\qquad d\ge C_*l .
                                                                    \tag{5}
$$
翻号偶部用偶融合，翻号奇部因同时为镜奇，用[站镜奇上盖](../../20261211-conformal-locality/fold/vector.md)。后一幂为 $1+a_*\ge\beta$，前一幂至少 $2a_*+\eta$。一次范数可在减均值后计算。

令 $r_0=\lfloor D/10\rfloor$，先以 $r_0$ 的固定小比例为半宽取外条件，将每个 $F_i$ 换成 $1+W_i$，
$$
       E W_i=0,\qquad \|W_i\|_\infty\le C\vartheta v_i .
$$
$W_i$ 在相应格壁上，支撑半宽至多 $r_0$，仍然 $J$ 不变。按最近邻 Markov 分隔，所有子表乘积期望均不变。这个替换对记录指标除以其极小概率同样有效。下面估
$$
                   \log E\prod_i (1+\lambda_i W_i) .
$$
在各 $|\lambda_i|\le1$ 的系数绝对和中作估计。初始作用为 $\log(1+\lambda_i W_i)$，Taylor 系数的上确界绝对和至多 $C\vartheta v_i$。

## 跟踪两个标号的作用量

使用[直管稿 (3)–(5)](../band/tube.md#一步操作)的扩大步骤，给出所需的标号估计。当前尺度为 $r$，下一尺度 $r'=B r$，$B$ 为待固定的大整数。每一枚作用 $U_\alpha$ 有中心 $z_\alpha$、半宽 $R_\alpha\ge r$ 及一份标号集合 $I_\alpha$，中心到其中每枚原标号的位置距离不超过 $R_\alpha$。初始每枚作用只有自己的标号。一个新项取所有父项的标号并集，无论有没有多次出现。不同来源的项单独保留，不需要先合并。每个 Taylor 单项式只含所记的标号，每个所记标号也至少出现一次。记 $u_\alpha$ 为 Taylor 系数上确界之和，使用乘法时取该范数的次乘性。条件投影 (5) 逐系数作，取绝对和后保持同一幂。

定义
$$
 \begin{aligned}
    \delta&=\sup_z\sum_{|z-z_\alpha|\le r}
                              e^{R_\alpha/r}u_\alpha,\\
    q_i&=\sum_{i\in I_\alpha} e^{R_\alpha/r}u_\alpha,\qquad
    q_{ij}=\sum_{\{i,j\}\subset I_\alpha}e^{R_\alpha/r}u_\alpha .
 \end{aligned}
$$
后三种求和的索引都是 $\alpha$。$q_i,q_{ij}$ **在整条轴上求和**。初始 $\delta\le C\vartheta$，$q_i\le C\vartheta v_i$，$q_{ij}=0$。令 $L=|z_i-z_j|$。则有统一的 $C,c>0$ 与允许依赖 $B$ 的 $C_B$，使
$$
 \begin{aligned}
   \delta'&\le C(B^{1-\beta}+B e^{-cB})\delta+C_B\delta^2,\\
   q'_i&\le [C(B^{-\beta}+e^{-cB})+C_B\delta]q_i,\\
   q'_{ij}&\le [C(B^{-\beta}+e^{-cB})+C_B\delta]q_{ij}
                       +C_B e^{-c L/r'}q_i q_j .                    \tag{6}
 \end{aligned}
$$
该步取出的常数中，同时含两枚指定标号的系数绝对和至多 $C q_{ij}$。以上只在 $\delta$ 足够小、阈值可依赖 $B$ 时使用。

### 单个成员

重述扩大步骤以核对计数。令 $S_\alpha=R_\alpha+2r'$，当 $|z_\alpha-z_\delta|\le S_\alpha+S_\delta$ 时视为邻居，包含自身。展开 $\prod_\alpha(1+\zeta_\alpha)$，$\zeta_\alpha=e^{U_\alpha}-1$，并将每个子表按连通分量拆开。单成员分量若 $R_\alpha\le r'/C_*$，将 $\zeta_\alpha$ 换成 $\Pi_{r'}\zeta_\alpha$。其它连通分量不变。相容的分量互不碰到所用缓冲，故此替换不改变最外层期望。在取期望前展开对数，把投影过的单成员一次项分为 $E\zeta_\alpha$ 和中心化余项。前者记为本步常数。余下每个对数项取任一成员为中心，取 $2\sum S_\alpha$ 为半宽，按出现重数计。既盖住支撑，也盖住原标号位置。

照 (5) 取 $x=R_\alpha/r$，投影后余项的新权除以旧权至多 $C e^{4+2x/B-x}(x/B)^\beta\le C B^{-\beta}$。未投影的单成员因 $x>B/C_*$ 只需 $C e^{-cB}$。这里 $\|\zeta_\alpha\|$ 的系数绝对和至多 $2u_\alpha$。局部量 $\delta$ 的新轴段要覆盖 $O(B)$ 个旧段，整轴标号量无这一倍数。常数只来自单成员，取出次数可以大于一，但没有新标号。

### 多个成员

以下把[直管稿 (5)](../band/tube.md#聚合物对数项的界)的树计数用于整轴标号。所有总成员数至少二的对数项，在半宽权后可由带根的树级数上盖。为保留额外空间衰减，单成员取
$$
                  y_\alpha=2u_\alpha e^{3S_\alpha/r'} .
$$
其中 $2S_\alpha/r'$ 已支付新半宽权，多留 $S_\alpha/r'$。先取指定的一名成员为根，树和由最小非负迭代
$$
       T_\alpha=y_\alpha\exp\left(2\sum_{\delta\sim\alpha}T_\delta\right)
$$
上盖。两种边色分别标出分量内的树边与不相容图生成树的边，计数见该稿。取根含标号 $i$ 或同时含 $i,j$ 时，对该类所有可能根求和只会多算。令 $B$ 足够大，按 $R_\delta/r$ 的整数部分分档，每个邻域覆盖 $O(B(S_\alpha/r'+1+R_\delta/r))$ 个旧段。因而
$$
          \sum_{\delta\sim\alpha} y_\delta e^{S_\delta/r'}
                         \le C B\delta\,S_\alpha/r' .
$$
此处右端 $\delta$ 是局部作用量，求和下标只作哑变量。$B\delta$ 足够小时保持 $T_\alpha\le y_\alpha e^{S_\alpha/r'}$，且去掉根本身后的和
$$
               T_\alpha-y_\alpha
                      \le C B\delta\,y_\alpha
                                     (S_\alpha/r')e^{S_\alpha/r'} .
$$
因此只要某个成员已经含 $i$，或含二者，所有至少二成员的新项在相应整轴标号量中至多 $C_B\delta q_i$ 或 $C_B\delta q_{ij}$。局部的 $\delta'$ 项同[直管稿](../band/tube.md)至多 $C_B\delta^2$。

还剩两枚标号分居不同成员的项。先排除已有成员同时含二者。取含 $i$ 的成员为根，另有非根成员含 $j$。若 $q_j=0$ 则无此项。否则将树中每个含 $j$ 的非根成员的 $u_\alpha$ 乘 $1+c_B/q_j$，其余不变，$c_B$ 为固定小正数。这至多把局部总量上盖从 $\delta$ 改成 $\delta+c_B$。新树和仍可用上述迭代控制，根未改，故以 $i$ 为根的总量至多 $C_B q_i$。所求项每项至少被放大 $c_B/q_j$ 倍，得到 $C'_B q_i q_j$。最后由于标号位置在成员半宽内且树连通，$L\le2\sum S_\alpha$。前面预留的指数权故给出 $e^{-L/(2r')}$。这证明 (6) 最后一项。上述均为正级数上盖，有限截断后可按绝对收敛传到可数作用表。

## 空间衰减与长串

令 $B$ 足够大，再取 $D/l$ 足够大，(6) 第一行给每步 $\delta'\le\delta/2$，其余两行方括号至多 $B^{-\beta'}$。故第 $m$ 步
$$
      q_i^{(m)}\le C\vartheta v_i B^{-m\beta'},\qquad
      \sum_{m\ge0} q_{ij}^{(m)}
         \le C_B\vartheta^2 v_i v_j
              \sum_{m\ge0} B^{-2m\beta'}
                     e^{-c L/(B^{m+1}r_0)} .
$$
右侧以 $B^m r_0\asymp L$ 为界作几何求和，得 (1) 的上盖。固定有限表时剩余作用总量趋零，因所有中心落在原线段且局部总量趋零。所取常数绝对收敛。故 (1) 控制的是所有同时含 $i,j$ 的对数 Taylor 系数的绝对和，也适用于任意子表和 $|\lambda_i|\le1$。

给定任意两串中的各胞记录事件，先都除以自身边际概率。两串联合概率除两侧概率的对数只留下跨两串的标号项。按含有的任意一对跨串标号上盖，得到
$$
              C\vartheta^2\sum_{k\ge1} k(1+k)^{-2\beta'}
                                       \le C'\vartheta^2 .
$$
同一端不同标号之间的排序距离由 $D$ 的倍数下盖。对矩形事件取并与分割逼近，得 (2)。对切线用对称化有界连续局部柱读数，先在原格对准共同站镜并取格极限，再在每一胞作可测逼近。统一上盖容许概率为零的记录按绝对不等式传递。

## 复长度的边界控制

在空带两端各保留 $d/8$，把各端长串的归一化记录 $F$ 投到相应时间面，记预测为 $U$。先取两侧各自任一非负可积记录，并令本端边际均值为一。按真面 Markov 分隔和时间反射，
$$
                   E(U-1)^2=E[F\,\theta_t F]-1 .
$$
$\theta_t$ 是关于所用时间面的反射。反射后的双串之间有 $d/4$ 的空带，式 (2) 仍可用，只须改变固定的分离倍数，得 $\|U-1\|_2\le C_c\vartheta$。若 $F$ 无界先截断。实际只需对任意侧记录事件除以其概率作此步。

两侧预测之间的剩余转移在 $\Re r>1/4$ 为全纯压缩。对两端的任意归一事件，配对减一的模至多 $C_c\vartheta^2$。按[空带稿中矩形分割的做法](gap.md#两个局部胞)传到密度、并用 Cauchy，即得 (3) 与 (4)。这一步对长串的整份局部信息取上盖，未在过去端或未来端多付一次熵。
