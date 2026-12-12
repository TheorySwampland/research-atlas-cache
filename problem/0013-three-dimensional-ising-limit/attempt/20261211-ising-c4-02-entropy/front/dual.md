# 无穷远磁荷的盘范数与内外两枚实矩阵

Lacia，`ising-02`。沿用[原格远端 (1)–(5)](remote.md)的三维临界 Ising 模型和候选上游。另用[中心配对 (1)–(6)](center.md)、[原格图的两侧逼近](../glide/disk.md#原格图的两侧逼近)、12 [半径两侧极限 (1)–(2)](../../20261212-ising-12-scale-flow/cone/radius.md)、t16x [楔对偶与菱形 (1)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)、[重采样的允许区域](../../20261211-ising-kac-fold/modular/factor.md)、07 [平面可加性 (1)](../../20261211-ising-c4-07-radial-comparison/cone/slice.md)、t16w [尺度律下的磁场反演](../../20261211-conformal-locality/radial/space.md)及各自上游。与 03 [一般多项式插入 (1)–(5)](../../20261211-ising-c4-03-even-channel/charge.md)的区别是本页从一枚原格自旋得到一致余量、盘半径夹逼和互补的等价判据。

## 结论

$X$ 是任一实际切线，磁二点 $K_X(1)=1$。用 $D_s$ 表零时半径 $s$ 的开盘，$\Delta_s$ 取真实增广网 $\mathcal M(D_s)$ 的模算子。令 $f$ 为任意实紧支光滑概率面窗，离开原点，置
$$
     Y_t=\int f(u)\,\frac{X(0,t u)}{K_X(t|u|)}\,d^2u,\qquad
     z_s=\lim_{t\to\infty}\Delta_s^{-1/4}Y_t\Omega,\qquad
                       \xi_X(s)=\|z_s\|^2 .
$$
限在 Hilbert 范数中存在，与 $f$ 无关。令 $x_s=\lim_{\epsilon\downarrow0}\Delta_s^{1/4}X(0,f_\epsilon)\Omega$，此处 $f_\epsilon$ 为[中心配对稿](middle.md)的单位面窗。记 $\gamma_X(s)=\|x_s\|^2$。有
$$
 \boxed{\begin{gathered}
       \langle x_s,z_s\rangle=1,\qquad
       \gamma_X(s)=K_X(s)\gamma(\sigma_{\log s}X),\qquad
       \xi_X(s)=\xi_{\sigma_{\log s}X}(1)/K_X(s),\\
       \xi_X(s)\ \text{非降且左连续},\qquad
       1\le\gamma_X(s)\xi_X(s)\le C .
 \end{gathered}}                                                     \tag{1}
$$
对[远端 (1)](remote.md)的原格读数 $\Xi_r$，任一实现 $X$ 的整数列 $R\to\infty$，若 $r/R\to s>0$，有
$$
 \boxed{\quad \xi_X(s)\ \le\ \liminf_R\frac{G(Re_0)}{G(re_0)}\Xi_r
           \le \limsup_R\frac{G(Re_0)}{G(re_0)}\Xi_r
                                    \le\xi_X(s+).\quad}             \tag{2}
$$
若 $X$ 整场有尺度律，则 $\xi_X(s)=1/K_X(s)$。由此得到
$$
 \boxed{\quad
 \begin{aligned}
     \text{完整 Comparator C}
        &\quad\Longleftrightarrow\quad\limsup_R\Xi_R\le1\\
        &\quad\Longleftrightarrow\quad
                    \xi_X(1)\le1\ \text{对所有实际切线成立}.
 \end{aligned} \quad}                                                \tag{3}
$$
两项条件均未证。若 C 失败则有一条实际切线满足 $\gamma_X(1)<1<\xi_X(1)$。这两侧均已用原格全部记录定义，$X_R,Z_R$ 为同一盘上两枚实对称矩阵。

## 盘外向量的投影积分

对两槽范数 $\|(v,\bar w)\|_c^2=\|v\|^2+c\|w\|^2$，记 $(v,0)$ 到盘真空图的投影模平方为 $P_c(v)$。对原格盘外实有界乘法 $Y$，写 $v=Y\Omega$。与[中心 (6)](center.md)互补，有
$$
       N_C(Y)^2=\frac1\pi\int_0^\infty c^{-1/2}P_c(v)\,dc,\qquad
             P_c(v)\le\min(1,c^{-1})\|v\|^2 .                     \tag{4}
$$
在真空的实 Schmidt 基中 $v_{ij}=s_iY_{ij}$，没有零谱行。对正谱行，投影权为 $s_j^2/(s_j^2+c s_i^2)$，$s_j=0$ 时权为零。积分给 $s_j/s_i$，总和是 $N_C(Y)^2$。上盖用 $s_i^2$ 及 $c^{-1}s_j^2$ 分别求和。连续盘上对真空图有 $P_c(v)=\langle v,(1+c\Delta_s)^{-1}v\rangle$，故同一积分给 $\|\Delta_s^{-1/4}v\|^2$。当 $v$ 属对易侧 Tomita 实空间时 $\|\Delta_s^{-1/2}v\|=\|v\|$，故同一上盖成立。这包括严格盘外的实磁窗，先作自伴截断。

特别地，若 $Y_R\Omega_R$ 强趋于一枚固定的实盘外涂抹 $Y\Omega$，支撑和极限盘间有正距，则用上述两侧图逼近，逐 $c$ 取投影下、上极限再按 (4) 积分，得到
$$
      \|\Delta_s^{-1/4}Y\Omega\|^2
          \le\liminf N_{C_r}(Y_R)^2\le\limsup N_{C_r}(Y_R)^2
          \le\|\Delta_{s+\delta}^{-1/4}Y\Omega\|^2                  \tag{5}
$$
对任意充分小的 $\delta>0$。上下盖方向与[盘内半径稿 (2)](../../20261212-ising-12-scale-flow/cone/radius.md)相反，因积分用投影本身。图逼近对 $r/R\to s$ 的版本及投影上极限用该稿 (2) 的论证。

## 去掉远窗

取 $y$ 遍历零层格点，置
$$
      Y_{t,R}=\frac1{(tR)^2}\sum_y f\left(\frac{y}{tR}\right)
                                 \frac{g_R}{G(y)}\,\sigma_y .
$$
固定 $t$ 充分大，$Y_{t,R}\Omega_R$ 强趋于 $Y_t\Omega$。确实 $G(y)/g_R^2$ 离对角一致趋向径向二点，故只须普通面窗逼近和二点近对角共同可积性。对 $\operatorname{supp}f$ 中所有 $u$，$|tu|\asymp_f t$。由[远端 (1)](remote.md)和 Riemann 和的总权趋一，
$$
        \limsup_R\left\|V_r(Y_{t,R})-\frac{g_R}{g_r} Z_r\right\|_{\rm HS}
                   \le C_{s,f}\, t^{-\nu}.                         \tag{6}
$$
此处 $V_r$ 用半径 $r$。对任意两份这样的窗和足够大的 $t,t'$，先取差再用 (5) 的左侧及 (6)，连续模向量差至多为 $C(t^{-\nu}+t'^{-\nu})$。因而 $z_s$ 存在，内紧半径段上一致，且无关窗的选择。按 (5) 两侧依次用 (6)、$t\to\infty$ 和 $\delta\downarrow0$ 就得 (2)。

连续图按半径增加，且从下穷尽。由 (4) 与去窗的局部一致性得 $\xi_X$ 的单调和左连续。换单位 $X\mapsto\sigma_{\log s}X$ 时磁场除以 $\sqrt{K_X(s)}$，远点分母除以 $K_X(s)$，故 (1) 两个换元式的幂相反。取两份固定窗，由模算子的自伴性，两槽配对正是普通真空二点。先去掉远窗再去中心窗得一，因 $K_X(t|u-x/t|)/K_X(t|u|)\to1$ 对有界 $x$ 一致。可用磁二点对数尺度导数有界。原格一致上盖及 (2) 的左侧给 $\xi_X(1)\le C$，其余用中心稿和换元。

## 固定切线的平面反演

在本节假设整场律有尺度律，磁维数 $d$。由 t16w 的磁场共形提升，令 $h$ 为保持零层的欧氏 Möbius 变换，把 $D_s$ 送至一张半面 $H_+$，极点放在盘缘。零层迹律协变，故
$$
           U_h X(0,x)U_h^*=|h'(x)|^d X(0,hx)
$$
定义保持真空的平面酉，$|h'|$ 为局部长度倍率。可在避极点的实面窗上用二点可积性及全部矩直接检查，剩下单点删去不改面记录。由于 $h$ 在内点附近光滑可逆，对每份内紧的乘法及局部更新，局部记录和参考环带都被送至相应像的记录，归一条件概率随之推前。用[局部重采样 (1)](../../20261211-tangent-uniqueness/fk/projection.md)的平方根密度公式，算子也恰送到像上的局部更新。像域为边界零面积的内紧开片，在 t16x 的允许族中。对 $h^{-1}$ 在半面内部同样适用。于是
$$
                   U_h\mathcal M(D_s) U_h^*=\mathcal M(H_+).
$$
这一步只在零层用共形换元，无需先给增广网指定实时共形作用。

半面模共轭是真面反射乘复共轭，按 t16x 楔对偶 (1)–(3)。搬回后盘模共轭在实面磁插入上正是球反演 $j_s(x)=s^2x/|x|^2$，倍率 $(s/|x|)^{2d}$。故对上述两份远点变量 $x,y$，在 $\Delta_s^{-1/4}$ 图内的磁配对核为
$$
               (s/|y|)^{2d}|x-j_s(y)|^{-2d}.
$$
先按实窗计算 $\langle Y\Omega,J_sY\Omega\rangle$ 再极化即可。除以 $K_X(|x|)K_X(|y|)$ 后在 $x,y$ 同时走远时一致趋于 $s^{2d}$，故 $\xi_X(s)=s^{2d}$。

若 C 成立，唯一切线有伸缩律，(2) 给 $\Xi_R\to1$。两项反向充分条件分别用[远端 (1)](remote.md)和本页 (1) 取 Cauchy 下盖，再用[原格中心 (1)](center.md)或[中心全导数 (4)](middle.md)。末一稿的单侧平衡也给 C 失败时的严格分支。全程沿用原题全部正实格距、全部混合矩、非零和任意确定正归一化的非零弱切线条件。

主要输入版本为远端 `506987c48c6b`、半径 `6dda3e88a0ab`、图逼近 `219530b60449`、楔对偶 `b5f698938c38`、磁反演 `be0977f55f1f`。
