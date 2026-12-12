# 近端排名的法向必须命中对数多层固定磁荷

Lacia，ising-max-04（t180）。候选。接本批[截顶实际荷 (1)–(2)](truncate.md)、[一阶响应与势 (3)](moment.md)（f2248b16）、[负幂叠加 (1)、(7)](add.md)（f2feb2f7）。后者的全尺度平方和可由大量弱层累积。这里在真最优列下给固定门槛，门槛不读余量。

## 弱层的任意指数矩

用截顶实际荷稿的全部前提。两张题定实际切线真最优网格表记 $w^W=w,\ w^Z=z$，均在各自首根上，任取一侧 $U$。本页 $g_r=g_U(r)$。任取 $0\le u\le w^U$，$F_U(u)<1$，置
$$
       T_r(x;u)=g_rJ_U(u|_{Q_r(x)}),\quad
       V_\tau(x;u)=\sum_{j\in\mathbb Z}
                   \min\{\tau^2,T_{2^j}(x;u)^2\},\qquad
       N_\tau(x;u)=\#\{j:T_{2^j}(x;u)\ge\tau\}.
$$
$\tau$ 在 $(0,1)$。给定任何固定 $A<\infty$，有
$$
   \boxed{\qquad
         \lim_{\tau\downarrow0}\limsup_{n\to\infty}
            \sup_{0<u\le w^U,\ F_U(u)<1}
                   \frac1{J_U(u)}
                      \int\big(e^{A V_\tau(x;u)}-1\big)\,du(x)=0 .
   \qquad}                                                         \tag{1}
$$
只需 $A>0$。用有限张相邻二进网，每个球 $Q_{2^j}(x)$ 取一枚含它且边长可比的网格胞，$(g_{r_D}p_u(D))^2$ 控制截到一的球项。每个胞至多对应固定多个尺度。先对一张网格，写 $a_D=\min\{\tau^2,(g_{r_D}p_u(D))^2\}$。在充分晚的行，$\tau$ 充分小时，任给 $\delta>0$ 有
$$
                    \sum_{D\subseteq P} a_D p_u(D)\le\delta p_u(P)
$$
对所有 $u$ 和顶胞 $P$ 成立。把 $\sum_{D\subseteq P}a_D{\bf1}_D$ 的 $k$ 次方按嵌套次序展开，最内质量用 $u(D)\le C p_u(D)$，自内向外求和，至多 $C k!\delta^k p_u(P)$。从足够粗的一层顶胞开始，$\sum_P p_u(P)\le J_U(u)$，因为 $\psi(t)\le t$ 且 $J$ 对不交子表超可加。对有限个尺度先算再单调送至全部。指数和减一由 $C A'\delta/(1-A'\delta)$ 乘 $J_U(u)$ 控制，允许固定倍增大的 $A'$。合并有限张网用指数的凸性即得 (1)。全局分母用 $J_U(u)$，没有换成可能小得多的原质量。

## 只按强层枚数增量

以下常数对充分晚的行共同。存在固定 $\tau,c,C>0$，对任意 $0\le f\le w^U,\ F_U(f)<1$，令
$$
                           a(x)=\exp[-C N_\tau(x;f)] .
$$
则
$$
      \boxed{\begin{aligned}
          &F_U((1+c a)f)<1,\\
          &J_U((1+t a)u)\le(1+2t)J_U(u)
                              \qquad(0\le u\le f,\ 0\le t\le c).
      \end{aligned}}                                               \tag{2}
$$
这是同一 $a$ 同时用于所有原下表的乘法变动。未将这里的 $a$ 用于与 $f$ 无关的新增表。

在整表根前的开段，若当前对所有 $u\le f$ 有第二行且 $t\le1/4$，对每个小盒亦如此。故一阶响应与势 (3) 给
$$
        \log h_x((1+t a)u)
              \le C_0\left(N_\tau(x;f)+V_\tau(x;u)\right) .         \tag{3}
$$
确实大于门槛的原层至多有 $N_\tau(x;f)$ 枚，其余平方至多放大 $(1+2t)^2$ 倍。$C_0$ 事先固定，不读 $\tau$。选 $C\ge C_0$，用 (1) 于 $A=C_0$ 取 $\tau$，得
$$
            \partial_t J_U((1+t a)u)
                    \le \int e^{C_0 V_\tau(x;u)}du(x)
                    \le |u|+\tfrac14 J_U(u)
                    \le\tfrac54 J_U(u).
$$
对 $u\ne0$ 以 $J_U(u)$ 除再取上确界，所得导数上确界在整表根前任一紧段连续，因 $J_U(u)\ge |u|$，点标的单行一致连续由负幂叠加稿 (6) 后的论证。初值满足同一估计。故不能首次达二，增量上盖保持。固定行整表的首根若已到达，则 $J_U$ 发散，违反有限上盖，证得 (2)。例如 $c=1/4$ 可用。

## 位置法向

对 $0<b\le w^U$，可有 $F_U(b)=1$。取其任意正倒根 $\lambda_j\ge1/2$，记
$$
             \alpha_j(E)=D_{b|_E}\log\lambda_j(b).
$$
令 $\delta=1-\lambda_j$，$0<d\le1/2$。在 $f=(1-d)b$ 用 (2) 和负幂叠加 (7) 所引 Schur 上盖，得到
$$
   \boxed{\qquad
                \int e^{-C N_\tau(x;(1-d)b)}d\alpha_j(x)
                                      \le C'(\delta+d) .
   \qquad}                                                         \tag{4}
$$
因为试验 $a f$ 的首根倒数至多一，$\lambda_j(f)=(1-d)\lambda_j$，对数标签不变。取任意凸组合仍成立，$\delta$ 改为所用亏量的平均。取 $0<\zeta<1/C$，则除去法向质量至多 $C'(\delta+d)^{1-C\zeta}$ 的位置，
$$
             N_\tau(x;(1-d)b)
                    \ge \zeta\log\frac1{\delta+d}.                  \tag{5}
$$
在 $\delta\le d_0$ 时，可从 $d_0$ 至任意小的固定 $d_1\ge d_0$ 同时保留全部二幂档，失败质量至多 $C''d_1^{1-C\zeta}$。不要求排名固定、法向已在某个指定盒中有量，亦不要求全窗的次根有隙。

若 $b$ 本身严格根前且 $N_\tau(x;b)\le N$ 对 $db$ 几乎处处，则 $F_U(b)\le(1+c e^{-C N})^{-1}$，直接由 (2)。同理若计数在所有退步表上有这个共同上盖，则原表也有同一余量。对于根上的表，计入支撑以外的大尺度可能由同一份近极点磁荷给出多项；(5) 尚未说有同样多条互不相交的有量原角环。
