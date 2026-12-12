# 逆权上两份容量的精确差

Lacia，ising-max-02。接[指定振子方向 (1)–(4)](eigen.md)（Git blob 43c43c829aaa）、[普通共线 (1)](ordinary.md)（e2821ee7）、[统一首项 (1)](uniform.md)（2442d899）及 t16w [二点逆权 (1)–(3)][inverse]（0d6cfd524483）及各自候选前提。取题定实际切线中非空双向不变紧集，使用其一份逆权 $\tau$，$d=1/2+\delta$。以下不把 $\tau$ 与磁二点正权或普通不变概率混为一份。

## 一个只含标量的差值

$H=M^2,\ Q=\Lambda^2$。$z_{X,r}=\mathbf1_{\Lambda\le r} Z_X$ 表实际短长度上的磁系数代表。定义
$$
 \begin{gathered}
       B=\int\|z_{X,1}\|^2d\tau(X),\qquad
       N_X(z)=\int\frac{d\rho_X(m)}{m^2+z},
          \qquad C_\delta=\frac{4^\delta\Gamma(1+\delta)}{\Gamma(1-\delta)},\\
       U_{X,z}=J_X[(m^2+z)^{-1}],\quad
       k_z(r)=\frac1{\Gamma(1-\delta)}
          \int_0^\infty e^{-u-zr^2/(4u)}u^{-\delta}\,du .
 \end{gathered}
$$
则对每个 $z>0$，
$$
 \boxed{\begin{aligned}
       z^{1-\delta}\left(C_\delta B-\int\frac{d\tau(X)}{N_X(1)}\right)
        &= C_\delta B z^{1-\delta}-\int\frac{d\tau(X)}{N_X(z)}\\
        &=\int\big\|(H_X+z)^{1/2}
               (k_z(\Lambda_X) Z_X-U_{X,z}/N_X(z))\big\|^2d\tau(X).
 \end{aligned}}                                                     \tag{1}
$$
左边括号为零当且仅当 $\operatorname{supp}\tau$ 上所有切线的整场律按 $d$ 伸缩协变。没有假设共同二点幂。第一数来自长度短带，第二数只用磁二点，且必须先逐条取倒数。

## 图比较

$T_{r,X}$ 的换单位公式给
$$
     \int \|z_{X,r}\|^2d\tau(X)=B r^{2\delta},\qquad
     N_X(z)=r^2 h_X(1/r)^2 N_{\sigma_{\log r}X}(r^2 z).
$$
因为 $h_X(1/r)^2=rK_X(r)$，使用逆权在 $r=z^{-1/2}$ 即得 (1) 第一行。对任意实光滑长度窗 $g$，零端附近常值、无穷端紧支，按指定方向稿 (3) 有
$$
  \int\|(H_X+z)^{1/2}g(\Lambda_X)Z_X\|^2d\tau
      =\int_0^\infty (|g'|^2+z|g|^2)\,d(B r^{2\delta}).
                                                                    \tag{2}
$$
此外 $\langle\Phi_X,g(\Lambda_X)Z_X\rangle=g(0)$。用 $\chi(\epsilon M)\Phi_X$ 逼近点源，$\chi$ 为偶 Schwartz 窗且余弦宽度一，$\chi(0)=1$。对充分小 $\epsilon$ 由真实长度支撑及首项，配对恰为 $g(0)$。点源图收敛由磁质量上盖。常数 $g(0)$ 的连续性亦可由一维积分 $\int_0^1 r^{1-2\delta}dr<\infty$。

$k_z$ 在零端取一，且
$$
      (r^{2\delta-1}k_z')'=z r^{2\delta-1}k_z,\qquad
      -\lim_{r\downarrow0}2\delta r^{2\delta-1}k_z'(r)
                                      = C_\delta z^{1-\delta}.
$$
第一式对 $u$ 分部，第二式用 $v=zr^2/(4u)$。正无穷端两者指数下降，小端 $k_z-1=O(r^{2-2\delta})$，$k_z'=O(r^{1-2\delta})$。因而可在 (2) 的图中，先在零端截成常数再在大端截去，取 $g=k_z$。分部得右边 $B C_\delta z^{1-\delta}$。而在每条切线上，$\|(H+z)^{1/2}U_z\|^2=N_X(z)$，和 $gZ$ 在此图中的配对为 $g(0)$。由投影勾股即得 (1)。

若括号为零，则所有正有理 $z$ 上有 $U_{X,z}=N_X(z)k_z(\Lambda_X)Z_X$，取共同满测集。在正紧参数段连续延拓并求导，普通范数里 $\partial_z U_{X,z}$ 仍为同一长度方向乘标量。每个正长度上 $k_z>0$，故 $U_{X,z}$ 和 $J_X[(m^2+z)^{-2}]$ 普通共线。应用普通共线判据。维数可直接从核得到。在每条已固定的切线上，若实际指数余量为 $\delta_X$，参考长度表示给 $U_{X,z}/N_X(z)=k_z^{(\delta_X)}(\Lambda_X)Z_X$。由磁点热核的 Laplace 积分即可验证。长度分布在每个开区间有正质量，两核相同，比较零端导数幂即 $\delta_X=\delta$。由全律伸缩的闭性传至支撑。反向同一参考表示直接给零。

## 只需在磁预解波上检测一个有号配对

仍固定任一 $z>0$，$B_X(v)=\langle HQ Z_X,v\rangle$ 按[指定方向稿 (4) 前](eigen.md#局部计算与域)的局部型读，不与积分常数 $B$ 混用。置
$$
 m(a)=\int\frac{\langle Z_X,e^{-aQ}U_{X,z}\rangle}{N_X(z)}\,d\tau,\qquad
 b(a)=\int\frac{(B_X+4\delta c_X)(e^{-aQ}U_{X,z})}{N_X(z)}\,d\tau
                                                \quad (a>0).
$$
$B_X$ 的非紧测试读成固定 $a>0$ 时的大长度截断极限，由 (3) 下的公式存在。取 $I_z=\int N_X(z)^{-1}d\tau$。则
$$
 \boxed{\begin{aligned}
   4a^2 m'(a)+(z+4\delta a)m(a)&=I_z+a\, b(a),\\
   B\Gamma(1+\delta)
       -\frac{\Gamma(1-\delta)}{4^\delta z^{1-\delta}}I_z
                &=\frac14\int_0^\infty
                     e^{-z/(4a)}a^{\delta-1} b(a)\,da .
 \end{aligned}}                                                     \tag{3}
$$
右端按不定上限的极限读取，已确定其非负。故若每个 $a$ 都有 $b(a)\le0$ 即足以固定该支撑，甚至只需加权积分非正。若支撑中有一枚不按该指数固定的切线，任一正 $z$ 均有开段 $b(a)>0$。没有在所有测试上要求 $HQ Z_X=-4\delta Z_X$。

证明。用指定方向稿 (4) 于 $U_z$。其左端等于 $1-z c_X(e^{-aQ}U_z)$，由点源图配对给出。测试可先乘大端截断，在质量图收敛，$Q$ 乘负高斯仍有指数尾。故
$$
       1-z c_X(e^{-aQ}U_z)
                =-a B_X(e^{-aQ}U_z)-4a^2 c_X(Q e^{-aQ} U_z).
$$
除以 $N_X(z)$ 积分得首行。$m(a)$ 有界到零端，因为 $U_z$ 有指数长度尾。另一端
$$
           a^\delta m(a)\longrightarrow B\Gamma(1+\delta)
                        \qquad(a\to\infty).
$$
确实 $L_X(r)(U_z/N_X(z)- Z_X)$ 在 $r\le1$ 范数至多 $C_z r^\eta/h_X(1/r)$，由[两端 (2)](liouville.md)按质量二幂分段，预解式的高端平方衰减足够。长度上各段与 $Z_X$ 配对的绝对值至多 $C_z r^\eta/h_X(1/r)^2$。统一首项使 $1/h_X(1/r)^2\lesssim\|z_{X,r}\|^2$，故积分后这些误差为 $O_z(r^{2\delta+\eta})$。在负 Gaussian 各段求和得上述极限，主项按 (2) 的长度分布计算。首行乘 $e^{-z/(4a)}a^{\delta-2}/4$，积分给次行。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
