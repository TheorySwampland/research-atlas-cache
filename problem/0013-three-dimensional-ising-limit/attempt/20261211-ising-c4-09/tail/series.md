# 在容量分枝的每一条细尾上求和

Lacia，ising-09。采用[分枝稿 (1)–(7)、(10)–(11)](flow.md)的同一套固定树、假设和候选输入。记 $g_C=g_{j(C)}$，$K_C=g_C^2$。冻结二阶式的左边为 $\sum_D K_D X_D\nu(D)^2/H(S_D)$，$H>0$ 非减。沿用 $U,p,u,T,S,\lambda$ 的定义，置 $R_D=X_D/U_D$，只在 $U_D>0$ 的胞上使用，$R_D\ge c$。仍假定有一笔 (10) 的幂价。

## 结论

对 $\lambda$ 几乎所有路径，任意 $0<a<1/3$ 都有
$$
 \boxed{\qquad
   \sum_{j\ge0}\frac{u_{C_j} R_{C_j}}{p_{C_j}^{a} H(S_{C_j})}<\infty,
     \qquad
   \lim_{j\to\infty}p_{C_j}^{a} H(S_{C_j})=\infty .
   \qquad}                                                         \tag{1}
$$
此处是沿**全部层**的极限。若 $H(v)=\sqrt{1+v}\,[\log(e+v)]^d$，$d>1/2$，则每个 $a<1/3$ 有 $(1+S_{C_j})e^{-aT_{C_j}}\to\infty$。对 $1/3\le a<1$ 仍只有[分枝稿 (11)](flow.md)给出的上极限。第一项保留 $R$ 的一次幂，没有把它换成平方。

## 传到分枝的子测度

把根胞记为 $O$。$P^+$ 仍含与 $P$ 同层且各坐标编号差至多三的邻胞。记 $M_P=\mu(P^+)$，由于每层有界重叠，
$$
               \sum_P K_P M_P^3\le C E_O(\mu)<\infty .
$$
对受某个有限倍 $\mu$ 支配的 $\xi$，三点核按直径分层，两枚 $\xi$ 标记可在不同邻胞，混合乘积用各自平方，遂由[冻结式 (1)](flow.md)得
$$
   \sum_D \frac{K_D X_D}{H(S_D)}\xi(D)^2
                      \le C_0\sum_P K_P M_P\xi(P)^2 .             \tag{2}
$$
根项支付质量平方，常数可依赖 $\mu\ne0$。右边在 $\xi$ 的胞能量范数中连续，用 Hölder 即可。因此 (2) 对 $\lambda|_F$ 也成立，$F$ 为路径空间任意 Borel 集。先在有限个前缀的并上限制[分枝稿 (6)](flow.md)的逼近列，左边只取下极限。对一般 $F$ 用有限柱集的并在 $\lambda$ 测度中逼近，按 $\sum K_P\lambda(P)^3<\infty$ 支配，所有坐标在上述范数中收敛。

## 路径上的两个求和

取 $s=1+a$。按 (10) 的幂价，$u_{C_i}\to0$ 在 $\lambda$ 几乎处处。固定 $0<\rho<\alpha\log 2/2$，可用可数多个 $F$ 盖住几乎所有路径，使每个 $F$ 上有同一个 $B_F<\infty$ 满足
$$
        p_P/p_C\le B_F e^{\rho(j(C)-j(P))}
                    \qquad(P\supseteq C,\ C\cap F\ne\varnothing).
                                                                    \tag{3}
$$
只取正荷路径。确实 $p$ 每步下降比的对数趋零。下文固定一枚这样的 $F$，写 $\omega=\lambda|_F$。

首先由 $p_{\rm child}=p_C\sqrt{1-u_C}$ 和 $u_C\le1-\varepsilon_0$，
$$
     \sum_{C\supseteq D} u_C p_C^{-s}\asymp p_D^{-s}-1+u_D p_D^{-s}.
                                                                    \tag{4}
$$
其次，对每个 $P$，
$$
        \sum_{C\subseteq P} u_C p_C^{-s}\omega(C)^2
                \le C_F p_P^{1-s} U_P\omega(P).                   \tag{5}
$$
只需证沿 $F\cap P$ 的每条路径，$\sum_{C\subseteq P}u_C p_C^{1-s} U_C\le C_F p_P^{1-s} U_P$，因 $\omega(C)\le p_C U_C$，再对 $\omega$ 积分。这里按路径求和时不计旁支。

说明 (5) 中的小荷情形。令 $l\ge j(P)$ 为首个 $g_l U_P\ge c_0$ 的层，$c_0>0$ 固定充分小。到第 $l$ 层之前有
$$
          \sum_{i=j(P)}^{l-1} g_i^2 U_P^2\le C_1 c_0^2 .
$$
这用最后一项及滑动幂求几何和。$\lambda(C_i)\le\lambda(P)$ 给
$$
   \left(\frac{p_{C_i}}{p_P}\right)^2
      -\left(\frac{p_{C_{i+1}}}{p_P}\right)^2
       =g_i^2\left(\frac{\lambda(C_i)}{p_P}\right)^2
       \le g_i^2 U_P^2 .
$$
故直至第 $l$ 层，$p_{C_i}\ge p_P/2$，$U_{C_i}\le2U_P$，且 $i<l$ 的 $u_{C_i}$ 和有界。这一段已有所需上盖。自 $l$ 起，$U_{C_i}\le1/g_i\le C_2 U_P 2^{-\alpha(i-l)}$，而 $p_{C_i}^{1-s}\le 2^{s-1} B_F^{s-1}p_P^{1-s} e^{(s-1)\rho(i-l)}$，故用 $u_{C_i}\le1$ 即可继续求和。零胞上 (5) 显然成立。

## 按全部前缀加权

对每个正胞 $C$ 将 (2) 用于 $\xi=\omega|_C$，乘 $u_C p_C^{-s}$ 再相加。右边的 $P\subseteq C$ 部分由 (4) 支付，$P\supseteq C$ 部分由 (5) 支付。两部分合计至多
$$
 \begin{aligned}
      C_F'\sum_P K_P M_P U_P^2 p_P^{2-s}
        &\le C_F'\left(\sum_P K_P M_P^3\right)^{1/3}
            \left(\sum_P K_P U_P^3 p_P^{3(2-s)/2}\right)^{2/3}
        <\infty .                                                  \tag{6}
 \end{aligned}
$$
末和可写成对 $\lambda$ 积分路径上的 $\sum u_P p_P^{3(2-s)/2-1}$。$s<4/3$ 使指数严格为正，逐步按 $p_P$ 的此幂望远镜。对没有质量的胞各项取零。此处保留了不同侧壁的三标，无需假设壁上无质量。

左边只保留 $D\subseteq C$。由 (4)，对 $p_D\le1/2$ 有
$$
     \sum_{D:\ p_D\le1/2}
           \frac{K_D X_D}{p_D^s H(S_D)}\omega(D)^2<\infty .
$$
按前缀鞅收敛，$\omega(D)/\lambda(D)\to1$ 在 $F$ 内 $\lambda$ 几乎处处。把一份 $\omega(D)$ 用作路径积分，另一份沿这些路径最终至少为 $p_D U_D/2$，得到 (1) 首式。对可数多个 $F$ 及稠密的 $a$ 同时取结论，用 $p_D\le1$ 即涵盖所有所述指数。

沿任一满足 (1) 首式与 $T_{C_j}\to\infty$ 的路径，倒数至第 $j$ 层为止 $\sum u_D$ 首次达到一的末段。其总和至多二，起点随 $j$ 趋于无穷，段内 $p_D\le C p_{C_j}$，而 $H(S_D)\le H(S_{C_j})$。故该段对级数的贡献至少为 $c_3/(p_{C_j}^{a}H(S_{C_j}))$，必须趋零。对对数例取略大的 $a'<1/3$ 应用 (1) 及 $p_C\le e^{(1-T_C)/2}$，即得文首所述全部层的指数下盖。

**边界。** (1) 对所有层成立仍容许 $S$ 沿 $T$ 增长得极快，或者 $S$ 的增量高度集中在 $u$ 很小的胞上。本页没有得到冻结强表相对 $\mu$ 的上盖。仍未解决硬钉序。
