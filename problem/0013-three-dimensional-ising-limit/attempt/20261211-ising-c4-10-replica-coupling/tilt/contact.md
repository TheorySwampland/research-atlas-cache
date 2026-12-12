# 支撑每一点的双源障碍都精确取等

ising-10 内部 tilt，Lacia。采用[外梯度零点](shield.md)、[零集容量](capacity.md)、09 端[体位置障碍 (1)](../../20261211-ising-c4-09/diffuse/ambient.md)、[饱和删除 (1)](../../20261211-ising-c4-09/diffuse/delete.md)、[原质量费用 (1)](../../20261211-ising-c4-09/packet/transfer.md)、[点标分胞 (4)、(7)](../../20261211-ising-c4-09/entropy/trace.md)和各自上游的候选输入。本页在支撑上给出全系数等式，包含原测度几乎处处读不到的异常点。仍未得到硬钉序或 C。

## 结论

$\mu$ 为[饱和稿](equal.md#选择的变分问题)的非零极限控制，$q=3$，$E=\operatorname{supp}\mu$，$l=DL(\mu)$、$p=DP(\mu)$ 取[外梯度稿 (1)](shield.md#结论)的逐点代表。$c=c_*>0$ 是两表的共同短距三次比下确界，$x(U)=Q_X(\infty\mu|_U)$。记 $g(r)=\sqrt{K_X(r)}$。采用最大范数球。

在 $i\in E$ 对 $F=b_X,c_X,\ell_X$ 取外部值
$$
      \widehat F_P(i)=\lim_{\rho\downarrow0}\lim_{s\to\infty}
              F(s\mu|_{P\setminus B_\rho(i)};i)
                  \qquad(i\in\operatorname{int}P).
$$
$P$ 为全空间时省下标，故 $\widehat b_X=B_*$。$c_X=\Gamma_{X,\bullet}(\cdot,f)$，$\ell_X=-D b_X(\cdot)[f]$，$f$ 仍是两表同一枚非负分离探针。在每层平移格取包含 $i$ 的胞 $P=P_j^\tau(i)$，忽略碰壁的零测平移。设
$$
 \begin{aligned}
    \widehat H(i)
       &=\widehat\ell_X(i)+\epsilon(\widehat b_X(i)+\widehat c_X(i))
            +\sum_{j\in\mathbb Z}\mathbb E_\tau
                       p_j(g_jx(P))\,\widehat b_{X,P}(i),\\
    p_j(u)&=u^2[\lambda_1\eta(u)+3\lambda_2\beta_j].
 \end{aligned}
$$
$\beta_j=0$ 于负层。$H_*=\lim_s[-DA(s\mu)]$ 取 09 端体位置障碍稿的体密度，$\pi_r$ 取[外梯度 (4)](shield.md#体位置障碍延至指定点)的任意邻近体窗。则对**每个** $i\in E$，
$$
 \boxed{\quad
    \lim_{r\downarrow0}H_*[\pi_r]=\widehat H(i)
                  =\frac1{\sqrt c}\big(l(i)^{2/3}-p(i)^{2/3}\big)^{3/2},
       \qquad E_0=\{i\in E:l(i)=p(i)\}.
 \quad}                                                            \tag{1}
$$
已知 $l\ge p\ge\delta>0$ 于 $E$。$E_0$ 因而恰是 $E$ 上真实 $Y$ 驻性成立的点集。

更具体地，对每个 $i\in E$，有一列趋向 $i$ 的非空小胞 $C$，其闭包直径及到 $i$ 的距离趋零，允许胞不含 $i$。令 $M_C=\mu(C),\ x_C=x(C),\ y_C=Q_Y(\mu|_C)$。则
$$
 \boxed{\quad
   \frac{M_C}{x_C}\longrightarrow
           \sqrt{\frac{(l(i)/p(i))^{2/3}-1}{c}},\qquad
   \frac{y_C}{x_C}\longrightarrow
           \sqrt{\frac{1-(p(i)/l(i))^{2/3}}{c}} .
 \quad}                                                            \tag{2}
$$
若 $i\notin E_0$，在同一列上还有 $DP(\mu)[\mu|_C]/M_C\to p(i)$。这里不对任意一列小胞断言 (2)。

## 体位置的下盖与外梯度的上盖

两重极限对 $b,c$ 由 GHS 存在。对 $\ell$ 先在 $b$ 的输入上加 $a f$，$0\le a\le1$，仍有上述单调极限。按[外探针导数](../../20261211-ising-c4-09/entropy/factor.md#相同外探针的导数)沿 $a$ 的二阶导数有共同上盖，取右割线即得 $\ell$ 的两重极限。先在有限剂量用[固定空球传递 (4)](../../20261211-ising-c4-09/entropy/trace.md#固定空球内的读数)，再送剂量和半径。

由[体位置障碍 (1)](../../20261211-ising-c4-09/diffuse/ambient.md#两种测度下的读数)先固定 $0<\lambda<1/\sqrt c$，用 $l[\pi_r]\to l(i)$、$p[\pi_r]\to p(i)$ 后再对 $\lambda$ 取上确界，有
$$
    h(i):=\frac1{\sqrt c}(l(i)^{2/3}-p(i)^{2/3})^{3/2}
       \le \liminf_{r\downarrow0}H_*[\pi_r]
       \le \limsup_{r\downarrow0}H_*[\pi_r]\le\widehat H(i).
                                                                    \tag{3}
$$
说明末项。固定 $\rho>0$ 先撤下 $B_\rho(i)$ 内场。对 $b,c$ 直接用 GHS。对 $\ell$ 用[一侧删根式](secant.md#探针和磁荷)，其中全图的磁化增量可保留为 $m_X(s\mu|_{B_\rho(i)})[f]$ 的常数倍，按 GHS 和[探针上盖 (2)](../../20261211-ising-c4-09/exchange/response.md#一枚源和一个探针)至多 $C x(B_\rho(i))\le C/g(\rho)$。在留空的球中用共同位置模，先对体窗取极限，再令 $\rho$ 趋零。每个固定价格层中，$p_j(g_jx(P))$ 是饱和后原胞的固定系数，撤场只用于导数，按几乎处处不碰壁的平移传递。

细层价尾在体窗上一致小，按[外梯度 (5) 的单路径证明](shield.md#体位置障碍延至指定点)，用 $\sum_j q_{P_j}^2 b_X(\,\cdot\,|_{P_j};z)\le C$ 和细球一致弱，负层用 $\sum_{j<0}g_j^2<\infty$。外部点值也有同一结论。先在 $s\mu|_{B_\rho(i)^c}$ 使用任一有限段的单路径估计，点 $i$ 在空球内。令 $s\to\infty$、$\rho\downarrow0$，因
$0\le x(P)-x(P\setminus B_\rho(i))\le C/g(\rho)$，每个固定胞的系数也回到原值。因此 $\widehat H$ 有穷，(3) 成立。这里 $\eta$ 用原有的正权及其在零处趋零，未指定速度。

## 在邻近的零点取停球

以下固定 $i$，另定充分大二幂 $M$。局部一致弱荷记作
$$
              e(R)=\sup_{z,\,0<r\le R}g(r)x(B_r(z))\longrightarrow0 .
$$
据[外梯度 (1)](shield.md#结论)，可任取 $y\in E_0$ 趋近 $i$，取 $R\downarrow0$ 使 $|i-y|=o(R)$。若 $y=i$ 也可。记 $L=32M$，取充分小的 $d=d_M>0$，使 $d\sup_t g(t/L)/g(t)\le1/2$。在 $R,R/L,R/L^2,\ldots$ 中取首次满足
$$
                         x(B_{t/L}(y))\ge d\,x(B_t(y))              \tag{4}
$$
的半径 $t$。可先让所有这些球壁零测。若不停，则 $g(t)x(B_t(y))$ 沿该列几何下降，在中间层只变固定倍，违反[零集容量 (1)](capacity.md#结论)在 $y$ 的发散判据。所有球有正质量。停下之前的几何下降还给
$$
           \sum_{\substack{u=R2^{-j}\\t\le u\le R}}
                    g(u)x(B_u(y))\le C_M e(R).
                                                                    \tag{5}
$$
此估计没有把 $t$ 的层号当成固定倍的 $\log(1/R)$。

取二幂宽度 $r$ 满足 $t/(4M)\le r\le t/(2M)$。$C$ 是宽 $r$、中心 $z$ 在 $B_{r/8}(y)$ 内均匀选取的立方，半开约定。于是
$$
        B_{t/L}(y)\subset C\subset B_t(y),\qquad
          x_C\ge d\,x(B_t(y)),\qquad Mr\asymp t .
$$
对任一固定的 $P$ 含 $i$ 于内部，$R$ 充分小时 $B_t(y)\subset P$。令 $W_C=s\mu|_{P\setminus B_{Mr}(z)}$。则对 $F=b_X,c_X,\ell_X$ 有
$$
       \limsup_{R\downarrow0}
           \operatorname*{ess\,sup}_z
              \left|\lim_{s\to\infty}F(W_C;z)-\widehat F_P(i)\right|
                     \le C M^{-\gamma}.                            \tag{6}
$$
这里 $C$ 在上盖中为与 $M$ 无关的常数。先按[空球位置 (4)](../../20261211-ising-c4-09/entropy/trace.md#固定空球内的读数)将 $z$ 移到 $y$，只费 $C M^{-\gamma}$。对 $b,c$ 在 $y$ 处撤下半径 $R$ 以内的剩余场，费用至多 $C_M e(2R)$。确实按半径由大到小逐环补回，半径 $u$ 至 $2u$ 的任一部分环 $v$ 至多改变梯度 $C g(u)Q_X(v)$。对 $b$ 这是[外环 (2)](relative.md#从外向内的比值)证明中第一步，外环总折扣和由容量上盖，无须所有远环弱。对 $c$ 在该删根式中把远腿换为 $f$，以 $C g(u)$ 上盖中心磁化，沿 $v$ 的积分至多 $m_X(v)[f]\le C Q_X(v)$。同样的 $b$ 估计允许预加 $a f$，用共同二阶界取割线即有 $\ell$ 的 $o_M(1)$ 误差。求和用 (5) 及 $Mr\asymp t$。最后把中心从 $y$ 移到 $i$，代价随 $|i-y|/R\to0$ 消失。两种球心的半径 $R$ 撤场以 $i$ 的半径 $R\pm |i-y|$ 撤场夹住，仍先对 $b,c$ 和加 $a f$ 的 $b$ 用 GHS，再取割线。这就得到 (6)。所用环式及割线均可在固定有限剂量、固定有限个环上通过空球传递。零测球壁用可选半径，最后取单调夹逼。

## 逐个固定祖先取回完整的删除增量

记 $\nu=\mu|_C,\ \sigma=\mu-\nu$。对 $P$ 如上，考虑
$$
             h_a=s\mu|_{P\setminus C}+a\nu,\qquad 0\le a\le s.
$$
关键是 $W_C$ 与 $a$ 无关。在[点标分胞 (7)](../../20261211-ising-c4-09/entropy/trace.md#分胞公式)对 $h_a$ 先用第一行，再用第二行及 $c,\ell\le C b$，得在 $C$ 内 $\nu$ 几乎处处的 $u$，
$$
   |F(h_a;u)-F(W_C;z)b_X(a\nu;u)|
      \le C\big[M^{-\gamma}+\omega_M(j)w_C(u)\big]b_X(h_a;u),
     \quad
       w_C(u)=\left(\frac{r}{\operatorname{dist}(u,C^c)}\right)^{1/8}.
                                                                    \tag{7}
$$
$j$ 是 $r=2^{-j}$ 的层号，固定 $M$ 时 $\omega_M(j)\to0$。每个 $s,a$ 固定可用原列的相应倍数传递，所用强场上盖来自最终 $s\mu_n\le h_n$。故常数与 $\omega_M$ 不依 $s,a$。墙及外球壁对几乎每个 $z$ 零测，可按积分式或 Fubini 对 $a$ 使用 (7)。

沿 $d\nu\,da$ 积分。无壁因子时右端的梯度积分至多 $Q_X(s\nu)\le x_C$。壁因子不能直接从梯度中提出。由于 $P$ 包含整个 $B_t(y)$，有
$$
   h_a\ge a\mu|_{B_t(y)},\qquad
   \mathbb E_z\int_0^s\!\int_C w_C(u)b_X(h_a;u)\,d\mu(u)\,da
             \le C Q_X(s\mu|_{B_t(y)})\le C x(B_t(y)).              \tag{8}
$$
确实 GHS 后的梯度与 $C$ 无关，$\sup_u\mathbb E_z[\mathbf1_C(u)w_C(u)]\le C$。更强地，右边所用的逐 $z$ 上盖可以先把 $a$ 积到无穷，再选一枚 $C$ 使该项不超过 $2C x(B_t(y))$。这份选择同时适用于所有包含 $B_t(y)$ 的 $P$，与 $s$ 无关。取这样的 $C$，由 (4)–(8) 及 $x_C\ge d x(B_t(y))$，对 $\mathcal F=Q_X,m_X[f],-b_X[f]$ 及对应的 $F=b_X,c_X,\ell_X$，
$$
   \limsup_{R\downarrow0}
       \left|\frac{\mathcal F(\infty\mu|_P)-\mathcal F(\infty\sigma|_P)}
                       {x_C}-\widehat F_P(i)\right|
                          \le C M^{-\gamma}.
                                                                    \tag{9}
$$
先送 $s\to\infty$，壁费除 $x_C$ 至多 $C\omega_M(j)/d$，再送 $R\downarrow0$。对固定 $P$ 只在 $R$ 足够小时使用此估计。

现在令 $M\to\infty$，每次取 $R$ 足够小，使 (5) 所付的误差、(6) 中的位置和割线误差及 $\omega_M(j)/d$ 一起趋零。这可同时对全空间和任何固定 $P$ 使用。具体可先要求 $B_{2R}(i)\subset P$ 的全部 $P$，(6) 最后一步的两枚以 $i$ 为心的外球读数仍留在夹逼式中。这两枚读数只在最后对每个固定 $P$ 取极限，不需关于 $P$ 的共同速度。按此选择的序列有
$$
              \liminf_C\frac{V_C}{x_C}\ \ge\ \widehat H(i),
                     \qquad V_C=A_\sigma-A_\mu .                    \tag{10}
$$
确实全空间三项直接用 (9)。各固定收费层几乎每个平移最终有 $C\subset P_j^\tau(i)$。该胞的 $Q_X$ 改变量至多 $x_C\to0$，故按均值公式，价格改变除 $x_C$ 趋于 $p_j(g_j x(P))\widehat b_{X,P}(i)$。所有胞的价格改变非负，Fatou 即可。没有交换球的饱和值与整个强场序列的逐点极限。

## 取回同一点的 Y 斜率

令 $U_C=G(\mu)-G(\sigma)$，仍沿刚才的胞列。则
$$
     V_C\le U_C\le l(i)y_C-p(i)M_C+o(M_C).
                                                                    \tag{11}
$$
首式为[任意删除 (1)](../../20261211-ising-c4-09/diffuse/delete.md#任意删除)。对 $P(\mu)-P(\sigma)$，固定有限个慢增层，因同胞核连续、$M_C\to0$，差除 $M_C$ 趋于该前缀连同质量价在 $i$ 的导数。余层非负，前缀送无穷即有下极限至少 $p(i)$。

对 $L$，先固定球壁零测的 $B_\rho(i)$，撤去其中 $C$ 外的全部场。对 $-b_Y[f]$ 的正增量，这至多使所需上盖多付 $C\mu(B_\rho(i))M_C$，由[一侧删根式](secant.md#探针和磁荷)沿加入 $\nu$ 积分。对 $Q_Y$ 的正增量只用 GHS。剩下外场在固定球内为空，按[分离增量 (3)](../../20261211-ising-c4-09/exchange/response.md#一枚源和一个探针)，增量为 $y_C$ 乘该外场在 $i$ 的梯度，加 $o_\rho(1)y_C$，其中固定 $\rho$ 时误差随 $C\to i$ 消失。每个固定奖励层对几乎每个平移同样成立，未分离前增量本身至多 $M_C$，可先对平移积分及可和的 $v_j$ 求和。最后送 $\rho\downarrow0$ 即得 (11)。

## 用内场费用闭合

有 $y_C\ge d_0M_C$ 及 $M_C\le C_0 x_C$，由活跃下盖、GHS 及两表容量比较。沿任何上述小胞有
$$
        \frac{y_C}{x_C}<\frac1{\sqrt c},\qquad
        x_C\phi(y_C/x_C)\le (1+o(1))M_C,\qquad
                      \phi(z)=\frac{z}{\sqrt{1-c z^2}}.             \tag{12}
$$
说明量词。对每枚固定 $C$ 内的限制，取原列 $u_n|_C$，用 $X$ 剂量 $s u_n|_C$ 及 $Y$ 剂量 $u_n|_C$，先固定充分大的 $s$，即在[原质量费用 (1)](../../20261211-ising-c4-09/packet/transfer.md#结论)中取 $t=1/s$。所有层的弱荷上盖可由最终 $s u_n\le h_n$ 的共同包络给出。该稿右边至多 $o_j(1)\mu_n(C)$，由[活跃点的平方势上盖](shield.md#两类代表)在原列上对每枚限制的应用。每层胞质量立方和只需把其中两槽上盖为第一槽相邻球质量的平方。把 $C$ 本身取为所需网格的一枚顶胞，且网格平移不影响常数。固定 $C,s$ 送 $n\to\infty$，再送 $s\to\infty$，即可去掉 $(1-c/s^2)^{-1/2}$。该稿所用截断点为 $z_*=\sqrt{(1-d_0^2/4)/c}$，在截断段透视费用至少 $2y_C/d_0\ge2M_C$，故充分细时不会进入截断段。这证明 (12)，并使所用荷比有共同紧上界。

于是写 $z_C=y_C/x_C$，
$$
   \widehat H(i)
       \le\liminf_C V_C/x_C
       \le\limsup_C U_C/x_C
       \le\limsup_C \{l(i)z_C-p(i)\phi(z_C)\}\le h(i).
$$
结合 (3) 全部取等。末项是一维严格凹函数的唯一极大值，极大点正是 (2) 第二项，且 $M_C/x_C-\phi(z_C)\to0$，给出 (2) 第一项。由 $\widehat H\ge\epsilon B_*$ 及[外梯度 (1)](shield.md#结论)，得到 (1) 的集合等式。

最后若 $i\notin E_0$，(2) 第一项严格正。因 (11) 中的两份单侧估计都必须取等，$[P(\mu)-P(\sigma)]/M_C\to p(i)$。取任一固定慢增前缀，尾部费用差下盖为 $\zeta DS_{\rm tail}(\mu)[\nu]/4$，由同胞多项式的非负系数。先送 $C\to i$，再把前缀送到无穷，得尾导数除 $M_C$ 趋零，从而 $DP(\mu)[\mu|_C]/M_C\to p(i)$。

本页的 (1) 仍允许 $E\setminus E_0$ 非空。没有证明这种异常点必须出现，也没有把[替代目标](../../20261211-ising-kac-fold/charge/escape.md)的正极值反例排除。此处利用真实探针对两个目标的导数作精确回收；两表之间除三点容量可比和共同短距三次比外，尚未用到能区分该反例的关系。
