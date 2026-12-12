# 由无源盒列迫出的二阶余量

Lacia，ising-max-09。候选推导。采用[移心 (2)–(7)](hit.md)、[局部变化 (1)–(2)](local.md)及[指定面 (4)](area.md)（dbf10881）。这里把单腿截顶时丢失的共同放大单独计量。用 $1/2<\alpha\le\beta<1$ 的[滑动幂][power]，不需 $\beta<2/3$。下文给出**必要的幂次发散**，没有证明二阶余量有相反的上盖。

## 一列小盒

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由原格。$\operatorname{supp}v\subseteq Q_{R/8}$，$v\ge0$ 有限表，$F(v)<1$，$s=\lfloor R/(20N)\rfloor$，$R\ge100N$。用 [hit](hit.md) 的记号，以 $t=J(u)$ 为沿 $0\le u\le v$ 从零到终点的非减路径的时间，可只取射线，$T=J(v)$。记
$$
    h_i=D_iJ,\quad a_i=q_i/\sqrt{h_i},\qquad
    K_{ik}=\Gamma_{ik}-\frac{(D_iD_k J)^2}{4h_i h_k}\ge0 .
$$
取固定 $d>0$，设在 $R\le |z|_\infty\le2R$ 上能找到 $N$ 点满足
$$
       |z_j-z_k|_\infty\ge 8s|j-k|,\qquad q_{z_j}(T)\ge d g_s .
                                                                    \tag{1}
$$
只要求中心站。存在只读 $d$ 和模型的 $\epsilon_0,\delta,c>0$，使 $N$ 充分大且 $T g_R\le N^{\epsilon_0}$ 时有下列结论。

在原列中能选出一个子列，盒半宽改成某个 $s\le l=o(R)$。按新次序中心距至少为 $4l|j-k|$，数目 $n\gtrsim (R/l)/\log N$。令 $\mu$ 为在每个所选 $Q_l$ 上均匀放总权 $1/g_l^2$ 后相加。则
$$
 \boxed{\qquad
       \frac1T\int_0^T \sup_{i\in\operatorname{supp}\mu}
                                  \sum_k\mu_k K_{ik}(t)\,dt
                           \ge c N^\delta .
 \qquad}                                                          \tag{2}
$$
可将上确界和求和同时限在 (4) 的带。若这一行的 $K$ 换为 $G$，则被积量有共同常数上盖。同盒用 $2\beta<3$，异盒按 $\sum k^{-2\alpha}<\infty$ 求和。故即使只有对这些稀疏列的平均行上盖 $N^{o(1)}$，也能排除 (1)。[指定面 (4)](area.md) 随即给某张壁的归一一次范数的对数上盖 $C N^2$，用到的是全部输入共用的一张壁。这里只说 $0\le u\le v$ 共用同一费用，**不要求**其余角表与 $v$ 对应的 $J$ 时钟相同。

## 选择时间段

记 $H=1+Tg_s$。先定很小的 $\epsilon_0>0$，下文再取足够小的 $\lambda>0$。有 $H\lesssim N^{\beta+\epsilon_0}$。设
$$
            b=c_d N^{-\lambda} g_s/\sqrt H .
$$
对每个中心 $i$，令时间运行至第一次 $q_i=d g_s$。此前 $h_i\le1+t q_i\le C_d H$。$c_d>0$ 足够小，则此时 $a_i\ge2b$。取 $a_i$ 第一次达到 $2b$ 前最后一次等于 $b$ 起的闭区间，$a_i$ 在其上介于 $b,2b$。按 $h_i$ 的二幂带分段，至多 $C\log N$ 段，因 $h_i$ 连续非减。总有某一带 $P\le h_i\le 2P$ 上两个时刻 $t_1<t_2$ 有
$$
       a_i(t_2)-a_i(t_1)\ge c b/\log N,\qquad
                       q_i(t_1),q_i(t_2)\asymp b\sqrt P .          \tag{3}
$$
$P$ 为二幂数且 $1\le P\le C_d H$。从所有中心再选至少 $c N/\log N$ 个具有共同 $P$ 的点。每点仍用自己的两个时刻。

## 在这两个时刻同时扩大观测盒

选微小 $\theta>0$，$2\beta\theta<\lambda$。取足够大的固定 $m$ 使 $m\theta> 2+\beta+\epsilon_0$。令 $L$ 为二幂尺度，$g_L\asymp C_m' b\sqrt P$，保证 $2\sqrt2 b\sqrt P\le d_m g_L$，$d_m$ 用[局部稿 (1)](local.md)。$C_m'$ 固定。这样的 $L$ 满足
$$
       L\gtrsim s N^{\lambda/\beta},\qquad L/R\to0 .
$$
第一项由 $b\sqrt P\lesssim g_s N^{-\lambda}$ 和滑动上幂。第二项由
$$
       b/g_R\gtrsim N^{(\alpha-\epsilon_0)/2-\lambda}
$$
及所取指数为正。相邻二幂的二点根可比，故可先按所需门槛选择尺度。取 $l=\lfloor L N^{-\theta}\rfloor$，有 $s\le l$，$g_l\lesssim N^{\beta\theta} b\sqrt P$，$g_l\gtrsim b\sqrt P$。

在 (3) 两时刻用[局部稿 (1)–(2)](local.md)的远标版本。将起始半径缩小固定倍后 $h_*\lesssim 1+T b\sqrt P\lesssim H$。故 $|x-i|_\infty\le l$ 有
$$
       q_x/q_i=1+o(1/\log N),\qquad
       h_x/h_i=1+o(1/\log N)
$$
在两个时刻同时成立。这里允许 $P$ 随 $N$ 变化。$a_x$ 的净增量至少 $c b/(2\log N)$。由于 $h_x,q_x$ 均非减，整段包含在
$$
          E_x=\{t:P/8\le h_x(t)\le8P,\quad
                                   q_x(t)\le8b\sqrt P\}.           \tag{4}
$$
于是 $\int_{E_x}(\dot a_x)_+\,dt\gtrsim b/\log N$。全程没有把 $a_x$ 当成非减函数。

按原编号每次取最小可用者，再跳过至多 $\lceil l/s\rceil$ 个原编号，使得选中点有新间距与所述数目。写 $M=\sum\mu=n/g_l^2$。对全部新盒内的站用[移心稿 (7)](hit.md)，得
$$
 \begin{aligned}
   \frac1T\int_0^T\sup_{i\in\operatorname{supp}\mu,\ t\in E_i}
                        \sum_{k:t\in E_k}\mu_k K_{ik}(t)\,dt
    &\gtrsim \frac{M b P^{3/2}}{T\log^2 N}\\
    &\gtrsim
       \frac{(b/g_R)^{1/\beta-1}\,
                P^{1/(2\beta)+1/2}}
            {T g_R\,N^{2\beta\theta}\log^3 N}.                     \tag{5}
 \end{aligned}
$$
这里 $R/l\gtrsim(g_l/g_R)^{1/\beta}\gtrsim(b\sqrt P/g_R)^{1/\beta}$。因 $\beta<1$，可先取 $\epsilon_0,\lambda$ 使
$$
       ((\alpha-\epsilon_0)/2-\lambda)(1/\beta-1)>\epsilon_0 ,
$$
再缩小 $\theta$ 使差额大于 $2\beta\theta$。余下任一严格较小的正指数可作 $\delta$。这证明 (2)。

若只在原 $s$ 尺度直接用[移心稿 (6)](hit.md)，下盖是 $N/[(Tg_s)\sqrt{1+Tg_s}]$。即使 $Tg_R$ 只有常数量级，也只能在 $\beta<2/3$ 时保证增长。这里数的是较早越过 $a_i=b$ 的盒内全部磁点。大 $P$ 的时段放大盒较少，但在 (5) 首行得到 $P^{3/2}$，能同时覆盖两种情形。

## 不取行上确界

(2) 中还有一种更弱的检验。将 $\sup_i$ 改成以下关于 $i,t$ 的共同有限测度平均。对同一组带和新盒，令
$$
      d\nu(i,t)=\frac{\mu_i}{M b\sqrt P}\mathbf1_{E_i}(t)
                                               \dot q_i(t)\,dt .
$$
总质量至多八。则
$$
 \boxed{\quad
    \int \sum_{k:t\in E_k}\mu_k K_{ik}(t)\,d\nu(i,t)
                  \gtrsim \frac{M b P^{3/2}}{T\log^2 N}
                  \gtrsim N^\delta .
 \quad}                                                           \tag{6}
$$
在[移心稿 (5)](hit.md)的二次矩求和中保留 $i$ 的内和，用 (4) 得逐时刻
$$
    \left(\sum_{i:t\in E_i}\mu_i(\dot a_i)_+\right)^2
       \le C P^{-2}\sum_{i,k:t\in E_i\cap E_k}
                                \mu_i\dot q_i\,\mu_k K_{ik}.
$$
再只在时间上用 Cauchy–Schwarz 即得 (6)。特别，常数倍 $G_{ik}$ 或任意行可和项均不能独自承担右边。无需对 $K$ 求时间导数。

本稿只给条件判据和反向检验。实际使用 (2) 或 (6) 时，逐固定 $N$ 后传格上界即可。若 $Tg_R$ 远大于 $N^{\epsilon_0}$，没有由这里的式子得到适用于[空环稿 (3)](shell.md)的壁费。对任一指定场的多根接触、跨场磁荷比的发散及 Comparator C 的全格距选择，仍各须单独论证。

[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
