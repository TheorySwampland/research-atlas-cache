# 按真实磁荷分配的任意壁相位

ising-05 · Lacia。条件证明，接[任意背景的方向导数 (1)–(2)](direction.md)、[正钉覆盖 (1)](cover.md)、[动态障碍 (1)–(3)](packing.md)与[选壁 (1)–(3)](metric.md)。采用[清环稿](barrier.md)的原格与耗尽约定。本页写从两项几何输入到加权估计的推导，几何证明与自旋证明可分开复核。

## 结论

取三维最近邻零场临界无限自由态，$G$ 为原格二点，$g_r^2=G(0,\lfloor r\rfloor e_1)$，沿用滑动幂 $0<\alpha_0\le\beta<1$，即 $1\le r\le R$ 时
$$
        c(r/R)^\beta\le g_R/g_r\le C(r/R)^{\alpha_0}.
$$
全部距离用最大范数。$v\ge0$ 为有限站表，$M(tv)=E e^{\mathrm i t\sigma(v)}>0$ 于 $0\le t\le1$。令
$$
 \begin{aligned}
 J(b)&=\frac{\ell(\sin\sigma(b))}{M(b)},\qquad
          j_z(t)=DJ(tv)[e_z],\\
 \mu_t(z)&=\int_0^t v_z j_z(u)\,du,\qquad
 d_z(S)=1\vee\operatorname{dist}(z,S),\qquad
 H_t(S)=\sum_z g_{d_z(S)}\mu_t(z),\qquad H=H_1 .
 \end{aligned}
$$
$e_z$ 是站 $z$ 的单位方向，$\ell$ 是远端磁泛函。$j_z(t)\ge1$ 由虚场删图公式及远端传递，见[清环稿的单站段](barrier.md#远端与单站)。故 $\mu_t$ 为正测度，总质量 $J(tv)$。在齐次项中这按插槽均分磁荷，所有时刻均用同一背景 $tv$。

在任意非空有限站集 $S$ 全正条件下，记 $\Phi_S(b)$ 为特征函数的相位，从零沿射线连续提升，$D_S^t(z)=\partial_{e_z}\Phi_S(tv)$。允许 $S$ 与虚源相交。则有模型常数 $h_0,C>0$ 使每一这样的 $P$ 满足
$$
 \boxed{\begin{aligned}
   H(P)\le h_0\quad\Longrightarrow\quad
       &0\le D_P^t(z)\le C g_{d_z(P)}j_z(t)\qquad(z\in\mathbb Z^3),\\
       &0\le\Phi_P(tv)\le C H_t(P)\qquad(0\le t\le1).
 \end{aligned}}                                                     \tag{1}
$$
右侧不依赖首根余量、壁面积、连通性或虚源离壁的最小距离。仅要求整个加权磁荷充分小。$v=0$ 也允许，方向导数仍有意义。

## 几何输入及可用记录

固定 $0<a<1-\beta$。暂设 $H(P)\le\delta^2$，$\delta>0$ 稍后按模型常数取小。记 $D_x=d_x(P)$。按[动态障碍](packing.md)取各时刻 $t$ 的实闭盒 $B_i(t)$，半径 $R_i(t)$。每一枚早时盒包含在某枚晚时盒内，且后者的半径不小于前者。称 $(S,s)$ 在时刻 $t$ 可用，若 $S$ 为非空有限站集，$s\ge1$，且
$$
 \operatorname{diam} S\le s,\qquad H(S)\le C_0\delta,\qquad
           \operatorname{dist}(S,B_i(t))\ge\gamma\min(s,R_i(t))
                        \quad\text{对所有障碍}.
                                                                    \tag{2}
$$
$C_0$ 预取足以覆盖选壁引理的常数，$\gamma>0$ 为该引理固定的裕量。$(P,s)$ 对所有足够大的 $s$ 全程可用。可用记录在全部较早时刻仍可用。对每个 $x\in S$，几何输入给出
$$
     g_d\mu_1(Q_{8d}(x))\le C\delta(d/D_x)^a
                         \qquad(1\le d\le D_x).                    \tag{3}
$$

若 $(S,s)$ 在 $t_0$ 可用，取 $x\in S$、$d\ge1$ 及 $0\le t\le t_0$。记
$$
       \theta_d(x;t,t_0)=g_d(\mu_{t_0}-\mu_t)(Q_{8d}(x)).
$$
[选壁引理](metric.md)给一份尺度 $u$，满足
$$
 \begin{gathered}
     c\min(s,d)\le u\le d/4,\qquad u\ge c d\,\theta_d(x;t,t_0),\\
                   u\ge c d\quad\text{若 }d\ge D_x .
 \end{gathered}                                                      \tag{4}
$$
若 $u$ 大于固定门槛，则有同一时刻 $t$ 可用的 $(T,u)$，$T\subset Q_{u/2}(x)$，它在 $Q_{c_0 u}(x)$ 外分隔该内盒与 $Q_{u/2}(x)$ 外侧。

[方向稿 (1)](direction.md#格上小盒)适用于此种 $T$，允许它是有厚度的真实格点分隔集。确实给定 $T$ 后，内外独立。实零场中转取心 $x$、半径 $c_0u$ 的小固定倍，远端上盖用 $T\subset Q_{u/2}(x)$。因此只需固定足够小的 $\lambda>0$。若 $A\subset Q_{\lambda u}(x)$，$z\notin Q_{u/2}(x)$ 且 $\Phi_A(tv),\Phi_T(tv)\le b\le1/32$，便有
$$
          D_A^t(z)\le Cg_u j_z(t)+ C b^2 D_T^t(z).
                                                                    \tag{5}
$$
以下把 $u$ 的固定门槛取到至少一，并覆盖全部格点取整所需的常数。

## 固定时刻的方向上盖

暂设时刻 $t$ 的全部可用记录均有 $\Phi_S(tv)\le b$。$b>0$ 只依赖模型与几何常数，稍后取小。对任意固定 $z$ 有
$$
           D_S^t(z)\le C g_{\min(s,d_z(S))}\,j_z(t)
                       \qquad((S,s)\text{ 在 }t\text{ 可用}).       \tag{6}
$$

为证，令 $L$ 为相应左端除以 $g_{\min(s,d_z(S))}j_z(t)$ 的上确界。先说明它有限，此步常数可依赖固定的 $v,z,t$。对任意给定图样，条件特征函数模至少为 $M(tv)>0$，故方向导数绝对值至多 $1/M(tv)$。当 $d_z(S)$ 超过包住 $v,z$ 的固定半径的大倍数时，将 $e^{\mathrm i t\sigma(v)}$ 及 $\sigma_z e^{\mathrm i t\sigma(v)}$ 各自在 $S$ 全正条件下的均值与原均值比较。由[有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)及单臂上盖，两份差均为 $O_{v,z,t}(g_{d_z(S)})$，与条件事件概率无关。无条件磁化是纯虚数，故取商后其实部也满足该界。这证明 $L<\infty$。

记 $d_*=d_z(S)$。若 $d_*\le2s$，按 $r\le 1\vee|x-z|_\infty<2r$ 把 $S$ 分成二幂环片，非空者有 $d_*/2<r\le3s$。每片再分成固定数目的小片，以片内格点 $x$ 为心，半径不超过 $\lambda c r/4$，$c$ 如 (4)。对于大于固定常数的 $r$，在 (4) 取 $t_0=t,d=r$，于是 $u\ge c r/3$，可用 (5)。所选 $T$ 距 $z$ 至少 $r-u/2\ge u$，故 $D_T^t(z)\le Lg_u j_z(t)$。每小片费用至多
$$
              C(1+b^2 L)g_r j_z(t).
$$
若 $r$ 有界，只有固定数目的站，用[方向稿 (2)](direction.md)即可。对 $S$ 用[正钉覆盖 (1)](cover.md)中已知总角小的版本，所有子片的导数只须相加再乘一个固定常数。对 $r$ 求和，$\alpha_0>0$ 给 $\sum g_r\le Cg_{d_*}$。

若 $d_*>2s$，只将 $S$ 分为固定数目半径至多 $\lambda c s/2$ 的小片，在片内中心取 $d=d_*$。这时 $u\ge cs$，其余同上。$s$ 有界时也可直接用单站。所得上盖为 $C(1+b^2 L)g_s j_z(t)$。因而 $L\le C_1+C_1b^2L$，取 $C_1 b^2<1/2$ 即得 (6)，常数不再依赖 $v,z,t$。

## 回到较早时刻

设从零到 $t_0$ 以前，每个时刻的全部可用记录均满足上述小角前提。取在 $t_0$ 可用的 $(S,s)$。下证
$$
                  \Phi_S(t_0v)\le C(\delta+\delta^{1-\beta}).       \tag{7}
$$
即使 $t_0$ 自身尚未给出小角前提也可用。沿 $tv$ 积分，每站费用为 $v_z D_S^t(z)\,dt$。$d_z(S)\le2s$ 的站直接用 (6)，总计至多 $C H_{t_0}(S)\le C C_0\delta$。

其余站固定同一枚 $x\in S$，按 $d\le |z-x|_\infty<2d$ 分成二幂层。$d>s$，且 $d_z(S)\asymp d$。在较早时刻 $t$ 用 (4) 取这一层的 $u$。若 $u$ 达到固定门槛且 $\lambda u\ge s$，可直接用 (5) 于整份 $A=S$，由 (6) 上盖 $D_T^t(z)$。否则 $u\le C s$，直接对原记录用 (6)。于是
$$
             D_S^t(z)\le C g_{1\vee u}\,j_z(t).                      \tag{8}
$$
当较早时刻给出的尺度缩到与原记录直径可比时，第二种估计覆盖整个记录。这就避免了再按 $s/u$ 的面积比付费。

若 $d\ge D_x$，(4) 给 $g_{1\vee u}\le Cg_d$，按该层自身的 $\mu_{t_0}$ 质量支付，合计至多 $C H(S)$。若 $s<d<D_x$，由 (4) 和滑动幂，
$$
     g_{1\vee u}
        \le C g_d\big(s/d+\theta_d(x;t,t_0)\big)^{-\beta}.
$$
在这一层可将 $\sum_z v_z j_z(t)$ 上盖为 $Q_{8d}(x)$ 内的总和。简记 $\theta(t)=\theta_d(x;t,t_0)$，则这一层的整个积分至多
$$
     C\int_0^{t_0}(s/d+\theta(t))^{-\beta}(-\theta'(t))\,dt
            \le \frac{C}{1-\beta}\theta(0)^{1-\beta}
            \le C'\delta^{1-\beta}(d/D_x)^{a(1-\beta)} .            \tag{9}
$$
末步用 (3)。此处 $s/d>0$，即使有时钟不走的区间也无奇点。$a(1-\beta)>0$，故这些二幂层的上盖几何可和，证明 (7)。

## 首次越界与最终权

取 $\delta$ 充分小，使 (7) 的右端小于 $b/2$。对任意固定 $v$，全部有限记录的相位沿剂量有共同的 Lipschitz 常数 $\sum_z v_z/\min_{[0,1]}M(tv)$，因为每个条件配分均有上述模下盖。全部记录在零剂量相位为零。若存在时刻及当时可用的记录相位大于 $b$，取这类时刻的下确界 $t_0$。在 $t_0$ 可用的记录均由 (7) 上盖于 $b/2$。其后可用的记录在 $t_0$ 也可用，故共同 Lipschitz 界排除紧接 $t_0$ 的越界，也排除恰在 $t_0$ 的越界，矛盾。此论证不要求某个最坏记录取到上确界。

对 $P$ 用 (6)，取 $s$ 大于其直径及 $d_z(P)$ 即得 (1) 的方向界。沿剂量积分给第二式。$\delta^{1-\beta}$ 只用于封闭辅助壁的小角前提，最终估计保留 $H_t(P)$ 的一次幂。

用 $\Omega_P(tv)=E[e^{\mathrm i t\sigma(v)}\mid\sigma_P]/M(tv)$。由[方向稿第一节](direction.md#有限图)及[复鞅差稿 (3)–(4)](martingale.md)，减小 $h_0$ 后还有
$$
 \boxed{\begin{aligned}
   \|\Im\Omega_P(tv)\|_\infty+
           \|\Re\Omega_P(tv)-1\|_\infty^{1/2}&\le C H_t(P),\\
   \|\partial_t\Im\Omega_P(tv)\|_\infty&\le C\partial_t H_t(P),\\
   \|\partial_t\Re\Omega_P(tv)\|_\infty&\le C H_t(P)\partial_t H_t(P).
 \end{aligned}}                                                     \tag{10}
$$
对方向恰为 $v$ 时，若 $P$ 碰到 $v$，$a_{v,P}$ 的实部除余图项外还含 $\sum_{j\in P} v_j\sigma_j$。该项递增且在全正图样最大，故 $\|X_P\|_\infty=D_P(v)$，$Y_P$ 的振幅仍至多 $2\tan(4B)D_P(v)$。取 $B=\Phi_P(tv)$，用 $\partial_t\Omega_P=\Omega_P(\mathrm i X_P-Y_P+Q)$ 即得 (10)，零角可按极限处理。

本页只在原格上使用整份条件图样。对固定有界紧支密度和有限张矩形片，[格胞传递 (1)–(4)](limit.md)给壁距权及其剂量导数的收敛，允许虚源碰到壁。此处没有假定切线上整壁条件律的存在。
