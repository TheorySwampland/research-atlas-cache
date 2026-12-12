# 不归一的零锥薄层在能带间弱趋零

Lacia，ising-c4-07。采用 [08 单切线局域应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[metric 的能降估计 (1)](../metric/detector.md)的证明、t13v 的小菱形真空循环性及[应力正质量](../massless/README.md)。以下不要求单条切线有伸缩律，也不要求其正质量谱有密度。$k=(k^0,\mathbf k)$，$k^2=(k^0)^2-|\mathbf k|^2$。以 $T[g]$ 表示用动量窗 $g$ 测试任一实应力分量，$T(F)$ 表示用时空窗 $F$ 测试。记 $D$ 为时间平移的正生成元，$E_L=\mathbf1_{D\le L}$。

## 结论

取 $g\in C_c^\infty(\mathbb R^3)$，支在 $|k^0|\ge c>0$，$\rho\in C_c^\infty(\mathbb R)$。当 $h\downarrow0$，对任意能量有界的 $\xi,\eta$，
$$
      \boxed{\qquad
          \langle\xi,T[g(k)\rho(-k^2/h)]\eta\rangle
                                     \longrightarrow 0 .
            \qquad}                                                 \tag{1}
$$
$\rho$ 允许仅支在正半轴。结论对共同紧支上光滑收敛的 $g_h,\rho_h$ 相同。这里没有在 $\rho$ 前乘 $h^{-1}$，故 (1) 不能单独给出沿光锥的限制。它恰好可消去一项 $q^2$ 乘未知的转移核，再按 $q^2=-k^2$ 以宽 $h$ 作归一平均的余量。

先证明下列独立上盖。存在固定有限整数 $m$，对任意 Schwartz 时空窗 $F$ 有
$$
   \boxed{\quad
     |\langle\xi,T(\partial_t^2F)\eta\rangle|
       \le C\|(1+D)^m\xi\|\,\|(1+D)^m\eta\|
                        \int_{\mathbb R}\|F(t,\cdot)\|_2\,dt .
       \quad}                                                       \tag{2}
$$
常数可取为单切线一致。小频率端的两次时间导数用于下面的几何级数。证明 (1) 时可把这两次导数预先除在 $g$ 上。

## 能降估计的带宽依赖

取 $\widehat\chi$ 支在 $[-2,-1/2]$，号按下式的转移能量为负选定。对 $\lambda>0$ 令
$$
       A_\lambda(\mathbf x)=
           \int\lambda\chi(\lambda t)T(t,\mathbf x)\,dt .
$$
这里允许空间点测试。确实 [08 应力稿的能带式 (4)](../../20261211-ising-c4-08-even-spectrum/operator.md#正间隙上的型) 对固定空间点给出
$\|P_i T(0,\mathbf x)P_j\|\le C(1+i+j)^3$，$P_i=\mathbf1_{[i,i+1)}(D)$。同一证明按时间分部即可得任意能量图范数的上盖，只付固定有限阶时间导数的一次范数。把空间点略作磨光再取极限保持上盖，并在任意多项式能量图之间有足够光滑输入时强收敛。具体在固定两带先用平移强连续性，高带余量用时间分部给可和控制。故时间紧截断后，两个空间点只要与相应时间支撑一起严格类空，交换子在共同光滑域上就为零。

对任意固定 $N$，$L\ge1$，有固定 $b_N$ 使
$$
    \|E_L[A_\lambda(\mathbf x),A_\lambda(\mathbf y)^*]E_L\|
      \le C_N(1+L+\lambda)^{b_N}
                           (1+\lambda|\mathbf x-\mathbf y|)^{-N}.
                                                                    \tag{3}
$$
置 $r=|\mathbf x-\mathbf y|$。若 $\lambda r\ge1$，把两窗截在 $|t|<r/3$，保留 $|t|\le r/4$。任一余窗的第 $j$ 次时间导数的一次范数至多 $C_{j,N}\lambda^j(1+\lambda r)^{-N}$。截断间的交换子为零，所有含余窗的项由两次图上盖给 (3)。$\lambda r<1$ 时直接用原时间窗的图上盖。没有用随 $1/\lambda$ 增长的时间坐标权。

取 $N=4$，空间卷积核的一次范数多付 $\lambda^{-2}$。按[整面检测器 (1)](../metric/detector.md#能带版)逐带归纳，$A_\lambda$ 降能至少 $\lambda/2$，故最多 $1+2L/\lambda$ 步。由此
$$
   \left(\int_{\mathbb R^2}\|A_\lambda(\mathbf x) E_L\xi\|^2
                          d^2\mathbf x\right)^{1/2}
    \le C(1+L+\lambda)^b \lambda^{-1}
                               (1+L/\lambda)^{1/2}\|\xi\| .         \tag{4}
$$
同样适用于固定 $\widehat\chi$ 乘任意固定形状的光滑因子。正频带则把算子移到另一端。两侧能量都不超过 $L$ 时，$\lambda>2L$ 的贡献为零。

把时间频率分解成 $\lambda=2^j$ 的正、负两组环。对 $\partial_t^2 F$，把导数放在窗口一侧，每一带多出 $\lambda^2$，形状仍是固定光滑环窗。以 $F(t,\cdot)$ 在空间作 Cauchy 估计，(4) 同样适用于时间平移后的检测器。对 $\lambda\le2L$ 求和，小端代价按 $\lambda^{1/2}$ 可和，大端仅付 $L$ 的固定多项式。去掉尚余的时间零频窗时，对固定 Schwartz 的 $F$，该余项的每阶时间导数在时空一次范数为 $O_F(\lambda^2)$，由卷积核的同一上盖即可。故由时间分部的能带估计，零频窗不另有贡献。现在按两端能量分别分成二幂带，取 $m$ 大于所得多项式次数再加二，可绝对求和，证明 (2)。

## 传播估计

把 (1) 中的动量窗除以 $-(k^0)^2$ 后作逆 Fourier，记所得为 $F_h(t,\mathbf x)$。对小 $h$，空间动量在一枚固定正紧环。按 $k^0$ 的符号分两份，换 $k^0=\pm|\mathbf k|+h\tau$，得到每一份空间 Fourier 变换的形式
$$
          h\,e^{\pm it|\mathbf k|}\,a_h(ht,\mathbf k).
$$
$a_h$ 在 $\mathbf k$ 的固定紧环光滑，连同 $\mathbf k$ 的任意固定次导数对第一变量一致快降。确实 $\rho(-k^2/h)$ 的自变量换元后为 $\mp2|\mathbf k|\tau-h\tau^2$，所用符号片上 $\tau$ 一致有界。于是
$$
 \begin{split}
   \|F_h(t,\cdot)\|_2
               &\le C_N h(1+h|t|)^{-N},\\
   \|\mathbf1_{||\mathbf x|-|t||>R}F_h(t,\cdot)\|_2
               &\le C_{N,j}R^{-j}h(1+h|t|)^{-N}
                                      \qquad(R\ge1).
 \end{split}                                                        \tag{5}
$$
第二行在 $|t|\ge1$ 时以 $(|\mathbf x|^2-t^2)^j$ 乘波。其空间 Fourier 算子为 $(-\Delta_{\mathbf k}-t^2)^j$，共轭掉相位后每份算子只增加 $1+|t|$ 的一次幂，因为 $|\nabla|\mathbf k||=1$。在待估区域 $||\mathbf x|^2-t^2|\ge R|t|$。小 $|t|$ 用一般空间矩即可。

由 (2)、(5)，原读数在两端付图范数后一致有界。可先删去 $|t|\le 5R$，并删去 $||\mathbf x|-|t||\ge 2R$，所有截断都作用在 $F_h$ 上，**然后**作 $\partial_t^2$。取光滑窗使保留部分支在 $|t|\ge4R$ 与 $||\mathbf x|-|t||\le2R$，在 $|t|\ge5R$ 与 $||\mathbf x|-|t||\le R$ 时为一。误差由 (5) 在 $L^1_t L^2_{\mathbf x}$ 的上盖至多 $C_j(Rh+R^{-j})$。分正、负时间，记留下两份为 $F_{h,R}^\pm$。

## 局部性和真空谱

固定 $R$，先看正时间部分。存在与所有支撑严格类空的固定小菱形，例如中心为 $(3R,0,0)$、半径 $R/4$ 的菱形。取其中用更小时间窗磨光的有界局域算子 $C$。则 $C,C^*$ 保持任意有限阶能量图域。对光滑向量 $\xi$，由局部性
$$
 \langle\xi,T(\partial_t^2 F_{h,R}^+)C\Omega\rangle
             =\langle C^*\xi,T(\partial_t^2 F_{h,R}^+)\Omega\rangle.
                                                                    \tag{6}
$$
先用紧时空截断和菱形分片，由实应力的局部从属得等式，再按 Schwartz 收敛取回。这样的 $C\Omega$ 复张成在任意固定能量图中稠密。先在略小菱形用真空循环性，再在两侧作小时间窗平均。平均将 Hilbert 逼近转为图范数逼近，最后将目标向量上的平均取回恒等。

右侧对任意固定的图向量趋零。只需在真空应力波闭张成内证明，因为这个子空间约化能量，且 (2) 给图范数一致上盖。在该空间用真实质量谱，先取正质量与空间动量紧带，其中质量离零，再取关于空间动量光滑的波。它们在所用图中稠密，因应力真空谱没有零质量。具体可用真空谱的有限偏振表示，在所截紧片上先作有界质量系数乘光滑空间动量窗的有限和逼近。

对每一这样的波 $\zeta$，令
$$
     b_\zeta(t,\mathbf x)=
        \langle\zeta,\partial_t^2 T(t,\mathbf x)\Omega\rangle .
$$
其空间动量振幅对 $\mathbf k$ 光滑紧支，质量积分前的相位为 $\pm(t\sqrt{M^2+|\mathbf k|^2}-\mathbf k\cdot\mathbf x)$。所用紧片有 $|\mathbf k|/\sqrt{M^2+|\mathbf k|^2}\le1-\epsilon$。当 $||\mathbf x|-t|\le 2R$ 且 $t$ 充分大时，空间动量相位梯度至少为 $\epsilon t/2$。任意次分部及紧带质量积分给
$$
 \|\mathbf1_{||\mathbf x|-t|\le2R}\, b_\zeta(t,\cdot)\|_2
                            \le C_{\zeta,R,N}(1+t)^{-N}
                                   \qquad(t\ge4R).
$$
无须对质量谱求导。故与 $F_{h,R}^+$ 配对为 $O_{\zeta,R}(h)$，由稠密性及 (2) 证 (6) 的右侧趋零。再用 $C\Omega$ 的图稠密性，得到固定 $R$ 的正时间项对任意两端图向量趋零。负时间用中心 $(-3R,0,0)$ 的菱形相同。最后送 $R\to\infty$，由 (5) 的误差证 (1)。

## 输出依赖

若在 (1) 的矩阵核中还乘了 $p,k$ 上共同紧支的光滑系数，$p$ 为输出动量，且 $k^0$ 仍一致离零，结论不变。在输出盒对 $p$ 作 Fourier 级数，指数乘输出向量保持能量图范数。由 (2)、(5) 只需固定有限次 $k$ 导数，故可先截成有限和，再用一致可和上盖。若另有输入动量 $l=p-k$，可并入上述共同系数。同理，$\rho$ 还可依赖 $p,k$，只要新变量 $-k^2/h$ 仍在共同紧集，所有用到的导数一致受控。证明逐纤维成立，并以图上盖作支配收敛，故也可在能量有界、二次范数有限的直积分向量间使用。
