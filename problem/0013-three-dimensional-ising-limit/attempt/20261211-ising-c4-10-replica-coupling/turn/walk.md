# 可以随切线选步长的回归比较

ising-max-10，Lacia。采用 02 [原格回归 (1)–(5)](../../20261211-ising-c4-02-entropy/balance/return.md)（Git blob 25bde457a092）及其候选输入。本页的概率论步骤不另用场论。$\mathcal K$ 是全体实际磁切线的紧集，$\sigma_x$ 为对数伸缩，$F$ 为固定点集，$S=\mathcal K\setminus F$。假设 $S\ne\varnothing$，取该稿的不变 Radon 测度 $m\ne0$，包括总量无穷的情形。将时间单位固定为该稿的一，即 $\sigma_x$ 把实距离放大 $e^x$。

## 同一见证

设 $g$ 为 $\mathcal K$ 上的连续实函数，沿流有连续导数 $b$，故 $b|_F=0$。写
$$
          f_X(t)=\int_0^t g(\sigma_s X)\,ds .
$$
取紧度量参数空间 $A\ne\varnothing$，$a\mapsto p_a$ 为一族弱连续的实轴概率，满足
$$
     \int t\,dp_a=0,\qquad \inf_a\int t^2dp_a>0,\qquad
                  \sup_a\int e^{\kappa|t|}dp_a<\infty
                                                                    \tag{1}
$$
其中 $\kappa>0$。定义 $D_a(X)=\int f_X(t)dp_a(t)$。则
$$
   \boxed{\quad
      \exists X\in S\cap\operatorname{supp}m,\qquad
                      D_a(X)\le0\quad (a\in A).
          \quad}                                                     \tag{2}
$$
对 $-g$ 同理，给另一枚可能不同的见证。若还有 $r,c>0$ 使 $dp_a(t)\ge c\mathbf1_{[-r,r]}dt$ 对所有 $a$ 成立，则或者 (2) 中的全部量在 $\operatorname{supp}m\cap S$ 上恒零，或者 $\max_a D_a<0$ 与 $\min_a D_a>0$ **各有正 $m$ 测集**。准许参数之间的步长分布相互奇异时，只主张 (2)。

这里的关键是允许在每一步依据所在的切线任选一枚居中概率。不能把逐个 $a$ 的回归积分相消用于一个随 $X$ 变化的选择。还须在同一条轨道上用同一个被比较的 $f$，至多相差仿射函数。

## 由停时前的访问次数恢复尺度测度

令
$$
 k_a(y)=\tfrac12\left(\int |t-y|\,dp_a(t)-|y|\right)\ge0 .
$$
则 $k_a''=p_a-\delta_0$，按分布理解，$D_a(X)=\int k_a(y)b(\sigma_y X)\,dy$。后式可直接二次积分 Taylor 余项，对正负 $t$ 分开使用中心条件。$k_a$ 联合连续，有共同指数尾，而且在某个共同的零点邻域有严格正下界，由 $2k_a(0)=\int |t|dp_a>0$ 及紧性即得。

先构造 $S\times A$ 上的正 Radon 测度 $\nu$，支于 $X\in\operatorname{supp}m$ 且 $a$ 达到 $D_a(X)$ 的最大值，满足
$$
  \boxed{\qquad
    \int\!\!\int k_a(y)h(\sigma_y X)\,dy\,d\nu(X,a)=\int h\,dm
                       \qquad(h\in C_c(S)).
        \qquad}                                                       \tag{3}
$$
取 $R\ge2$，按 $D_a$ 的联合连续性，从可数稠密集选第一枚差距小于 $1/R$ 的 $a_R(X)$，得到 Borel 选择。从 $X$ 出发，令 $Y_0=0$，当 $Y_i=y$，依 $p_{a_R(\sigma_y X)}$ 取下一增量。记 $\tau$ 为 $|Y_i|\ge R$ 的首时刻。从 $m$ 积分，置
$$
  \nu_R=\frac2{R^2}\int_S E_X\!\left[
       \sum_{i<\tau}\delta_{(\sigma_{Y_i} X,\,a_R(\sigma_{Y_i}X))}
                                     \right]dm(X).
$$
对每个 $X$ 都有 $E_X\tau\le C R^2$。事实上将鞅停于 $\tau\wedge N$，二阶矩至少是 (1) 的方差下界乘期望步数。终点绝对值至多 $R$ 加最后一次越界的步长模，若该步长至多 $B$ 即用 $R+B$。否则额外平方可由 $2$ 倍全部已走步中模大于 $B$ 的步长平方和加上 $2R^2$ 支付。取充分大的固定 $B$，由 (1) 吸收。于是停后鞅二次有界，$E_XY_\tau=0$。再对最后一步用并界，得
$$
     \Pr_X(|Y_\tau|> R+l)\le \min(1,C R^2 e^{-\kappa l}),\qquad
                         E_X(|Y_\tau|-R)\le C\log R .
$$

把 $k$ 的定义逐步求和，对每个实 $y$ 得
$$
  2 E_X \sum_{i<\tau} k_{a_R(\sigma_{Y_i} X)}(y-Y_i)
              = E_X|Y_\tau-y|-|y|=:W_{X,R}(y).
$$
当 $|y|\le R$，$|Y_\tau-y|=|Y_\tau|-y\operatorname{sgn}Y_\tau$，又 $R|E_X\operatorname{sgn}Y_\tau|\le E_X(|Y_\tau|-R)$。所以
$$
     |W_{X,R}(y)-(R-|y|)_+|\le C\log R\qquad (|y|\le R).
$$
当 $|y|>R$，$W$ 至多 $2E_X(|Y_\tau|-|y|)_+$，用越界尾有共同可积上盖，其在两侧尾段的总积分为 $O((\log R)^2)$。因此
$$
 \int_{\mathbb R}\sup_X
           |W_{X,R}(y)-(R-|y|)_+|dy=O(R\log R),
$$
其中上确界可直接用前述显式上盖代替。把 (3) 左侧先用 $\nu_R$ 计算，等于
$R^{-2}\int dm(X)\int W_{X,R}(y)h(\sigma_y X)dy$。按 $m$ 不变性，与右侧差的绝对值至多 $C R^{-1}\log R\int|h|dm$。上述论证对非负 Borel 测试用 Tonelli 先成立。

特别对 $S$ 里任一紧集 $B$，由 $k$ 在零旁的下界，
$$
    \nu_R(B\times A)\le C m(\sigma_{[-d,d]}B)                         \tag{4}
$$
其中 $d>0$ 固定，$\sigma_I B=\{\sigma_s X:s\in I,\ X\in B\}$。取模糊收敛子列到 $\nu$。估计 (4) 可用略大的紧邻域给极限同样的上盖，或在 (3) 成立后直接读出。为通过 (3) 的极限，先把 $y$ 光滑截到有限带，再用 (4) 控尾。对 $j< y\le j+1$，有关起点落在 $\sigma_{[-j-1,-j]}\operatorname{supp}h$，其固定宽度加厚的 $m$ 质量与 $j$ 无关，$k$ 指数可和。得到 (3) 和所述支撑，特别 $\nu\ne0$。按 Radon 测度同一性，(3) 可用于任一非负 Borel 测试。

## 紧截断的两端

写 $T=\sigma_1$。用回归稿 (3)–(5) 的 $\eta,D,\tau_\pm,A_\pm,p_\pm$，故 $m=\int_0^1(\sigma_s)_*\eta\,ds$。可按该稿选 $D$ 的距离门槛足够小，使任一 $S$ 内紧集的每一点在统一有限个整数位移内落入 $D$。由该稿 (3) 和紧性可知。若 $F$ 为空则直接用有限 $m$ 积分 (3)，下文的截断无须使用。否则令
$$
       B_N=\sigma_{[-N,N]}D,\qquad C_N=\bigcup_{|j|\le N}T^j D .
$$
二者都是 $S$ 内的紧集，均穷尽 $S$。对连续导数 $b$，
$$
                        \lim_{N\to\infty}\int_{B_N} b\,dm=0.        \tag{5}
$$
先将左侧换为 $\int_{C_N}(g(TX)-g(X))\,d\eta(X)$。确实对 $0\le s\le1$，$\sigma_s X\in B_N$ 与 $X\in C_N$ 两条件之差仅在 $C_{N+C}\setminus C_{N-C}$，因 $\sigma_{[-2,2]}D$ 在固定个整数位移内落入 $D$。该差集的 $\eta$ 质量一致有界，而 $\sup_{X\notin C_{N-C},s\in[0,1]}|b(\sigma_s X)|\to0$，因 $b|_F=0$ 和紧集的统一进入性。对替换后的积分按回归稿 (5) 分解。每一有限间隙中只计首尾各至多 $N+1$ 项或整段，无穷间隙只计一端，望远镜和一致有界。逐间隙极限由支配收敛取得。首返保测性消去各有穷间隙的端项后，余下
$\int_{A_+}g(p_+(X))d\eta-\int_{A_-}g(p_-(X))d\eta$，由该稿 (4) 为零。

在 (3) 中对 $b\mathbf1_{B_N}$ 使用有号积分，把 $B_N$ 指标从 $\sigma_y X$ 改放 $X$，误差趋零。对 $j\le |y|\le j+1$，两指标之差只在
$\sigma_{[N-j-1,N+j+1]\cup[-N-j-1,-N+j+1]}D$ 上。此起点集按 (4) 的 $\nu$ 质量为 $O(1+j)$，$k$ 指数可和。固定 $j$ 时，若指标不同则其中一点在 $B_N$ 外，故两点都趋近固定集，$b$ 一致趋零。因此
$$
                     \lim_{N\to\infty}
        \int_{B_N\times A}\max_{a'}D_{a'}(X)\,d\nu(X,a)=0.           \tag{6}
$$
若处处最大值严格正，与 $\nu\ne0$ 和单调收敛矛盾。得 (2)。

## 有共同密度下盖

由 $k''$ 和 (3)，$\nu$ 的第一边际 $\lambda$ 满足
$$
       \int h\,d\lambda=\int\!\!\int h(\sigma_s X)dp_a(s)d\nu(X,a).
                                                                    \tag{7}
$$
先对沿轨道光滑的紧支测试，用 (3) 于 $h''$，右边 $\int h''dm=0$，左边分部给 (7)。普通连续紧支测试可沿流磨光，指数尾的极限同 (4) 后。若有共同密度下盖，(7) 使 $\operatorname{supp}\lambda$ 在 $[-r,r]$ 下不变，故沿流全不变。再由 (3)，此支撑恰为 $\operatorname{supp}m\cap S$。这里支撑均相对 $S$。

若 $\max_a D_a\ge0$ 在这份支撑上成立，(6) 即迫其恒零。此时每个单独的 $D_a$ 都非正。对每个固定 $a$，$D_a$ 本身是 $\int k_a(y)g(\sigma_y X)dy$ 的轨道导数，由回归稿 (6)–(7) 或 (5) 的同一证明，必在整份支撑为零。对负号亦同。否则两种严格号各在支撑上一个非空相对开集成立，故有正 $m$ 测集。

这一步利用的是原格回归的**两端同分布**。对单独一条连接不同固定点的轨道，若只给沿流的 Lebesgue 测度，则 (5) 未必为零。
