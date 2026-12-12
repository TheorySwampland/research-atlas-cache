# 单磁预解式乘紧支剖面后的自旋一阶图

ising-04，Lacia。对三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，采用 02 [有界磁点近似 (2)–(7)](../../20261211-ising-c4-02-entropy/pencil/tally.md)、[对楔磁窗 (2)–(5)](../../20261211-ising-c4-02-entropy/pencil/aperture.md)、[磁角尾 (1)、(6)](../../20261211-ising-c4-02-entropy/front/angular.md)、[单磁图 (5)–(8)](../../20261211-ising-c4-02-entropy/pencil/magnetic.md)、[磁方差 (2)](../../20261211-ising-c4-02-entropy/front/variance.md)及各自上游候选。这里仅在有限中心窗内用应力真空谱的密度上盖，不在指定切线上预设该密度。所有结论待交叉复核。

## 结果

取 $J_X$ 为单磁质量嵌入，$M,S$ 为输出质量、静止自旋，$\mathsf J=MS$ 为 Pauli–Lubanski 标量。下列记号与 02 一致，
$$
   R_z(m)=(m^2+z)^{-1},\quad U_z=J_X R_z,\quad
   D=(1+M^2)^{1/2},\quad G(g)=\mu(g),\quad
   \nu(q)=1-G(e^{iqx}),\quad\kappa=G(x^2).
$$
任取 $a>1/2$，固定整数 $l\ge0$，$z\in K\Subset(0,\infty)$。对任意 Schwartz 剖面 $g$，有
$$
 \boxed{\quad
     \|D^{-a}\mathsf J G(g)\partial_z^l U_z\|
                          \le C_{a,l,K}\,p_m(g).
       \quad}                                                       \tag{1}
$$
$p_m$ 是某个固定阶 Schwartz 半范数。常数对实际 $X$ 一致。由 07 [全非真空零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)无需另留零质量项。特别地，任一光滑紧支剖面均可在 07 [混合转动 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)中走一整次 $\mathsf J$，代价在质量一阶图的反对偶内。这里没有对无界剖面 $x^2$ 主张 (1)。

证明用两份不同的估计。02 有界磁点稿 (7) 的近一阶自旋，在未对横壳作二次矩总和时仍然有效。磁角尾稿的复零点在每个非零动量处给任意阶自旋，付较高质量分母。后者只需一次动量积分和二阶自旋。因而两份联合谱上盖可跨过一阶，留出解除磁质量补偿的余量。

## 近一阶

先固定略大的正紧参数带 $[c_0,c_1]$，用 $\omega\in C_c^\infty((c_0,c_1))$，设
$$
    f_\omega=\int\omega(c)R_c\,dc,\qquad
            \int c^j\omega(c)dc=0 \quad(0\le j<h).
$$
$h$ 充分大，随下文预定误差阶固定。取 $0<\sigma<1/10$，$\mathcal J=1+|\mathsf J|$。对 $B\ge1$ 有
$$
      \boxed{\quad
      \|D^{-1/2}\mathcal J^{1-\sigma}G(g(\cdot/B))J_X f_\omega\|
                        \le C p_m(g)\|\omega\|_{C^m}.
      \quad}                                                        \tag{2}
$$

具体先用 $X_t=\sigma_t X$，中心参数 $0<t<1$ 上用 $dt$，允许全体有界中心标签。用 $P_{A,T}$ 表 $D^2\in[A,2A)$，$\mathcal J\in[T,2T)$ 的内部联合谱投影，$A,T\ge1$ 取二幂。先限低频，用固定光滑 Fourier 截断 $\chi_0(q)$，在零点附近为一，支在充分小的 $|q|<d$ 中。记 $\widetilde u$ 表这个 Fourier 乘子作用于横窗 $u$。对 $u_R(x)=R^2 u(x/R)$，$R\ge1$ 取二幂，$u$ 在固定离零环带内光滑紧支，$R=1$ 时可用中心片。按 02 有界磁点稿 (7) 及对楔磁窗 (5)，
$$
 \|P_{A,T}G(\widetilde u_R)J_{X_t} f_\omega\|_{L^2(dt)}
   \le C_\epsilon (ART)^\epsilon A^{-3/4}\min(1,AR/T)
                                 \|u\|_{C^m}\|\omega\|_{C^m}.
                                                                    \tag{3}
$$
确实在 $1\le b\le2,\ |k|\le d$，物理波上另有 $b B_+(b)$，在此有正下界。输入 $\chi(k-q)=1$ 于所用支撑。常数的有限阶依赖可见该稿 (3)–(6)，横窗的一切固定次微分和截断尾只需固定阶。这里未使用其 (7) 之后的横带计数。

写 $g_B(x)=g(x/B)$，先作实空间光滑二幂分割，再作 $\chi_0$ 截断。每片可写成 $R^{-2}u_R$，单位窗为固定环窗乘 $g(R\,\cdot/B)$，半范数一致由 $p_{2m}(g)$ 控制。中心片同样成立。故对 $\widetilde g_B$ 将 (3) 乘 $R^{-2}$ 求和，利用 $\min(1,AR/T)\le R\min(1,A/T)$，得到上盖
$$
             C_\epsilon(AT)^\epsilon A^{-3/4}\min(1,A/T)
                                    p_{2m}(g)\|\omega\|_{C^m}.        \tag{4}
$$
取 $0<\epsilon<\sigma/4$，再乘 $A^{-1/4}T^{1-\sigma}$。对 $T$ 的和在 $T\asymp A$ 最大，代价 $C A^{-\sigma+2\epsilon}$，故可对 $A$ 求和。

**不在中心的 Fourier 窗。** 下面补 (4) 对 $g_B-\widetilde g_B$ 的证明。这里不把 02 稿原来 $k$ 在零附近的剥离公式套给任意频率。若 $v$ 为 Schwartz 窗，$\widehat v$ 支在 $|q-\lambda|\le d$，改取物理输出
$$
            1\le b\le2,\qquad |k-\lambda|\le d .
$$
输入仍取原来的 $\chi(k)$ 在 $|k|\le2d$ 为一，支在 $k^2<c_0/2$。所以 $H_v$ 作用在该处严格等于 $b B_+(b) G(v) J_{X_t} f_\omega$，$H_v=b\mu(v(Y+\cdot))$，$Y=i\partial_k$。在 02 有界磁点稿 (7) 证明中**只取 $R=1$ 一片**，可得
$$
 \|P_{A,T}G(v)J_{X_t} f_\omega\|_{L^2(dt)}
      \le C_\epsilon (1+|\lambda|)^L (AT)^\epsilon A^{-3/4}
                       \min(1,A/T)\,p_m(v)\|\omega\|_{C^m}.         \tag{5}
$$
核验这份改动如下。记 $Q=1+|\lambda|$，物理输出的 $1+a_{\rm out}$ 介于 $c A$ 和 $C Q^2 A$，$a_{\rm out}=(M^2+k^2)/(2b)$。令 $n=(2AT)^\eta$，$\eta$ 依 $\epsilon$ 取小。先归一横窗、$\omega$ 的半范数。

* 该稿 (3) 的有界磁窗不变。锐面式 (4) 中用 $v$ 取代中心片 $\widetilde g_1$。其证明只用横窗 Schwartz 半范数和负能量图，输出转到普通范数多付 $Q$ 的固定幂。截断两楔体使其距离楔边大于 $c/n$，用该稿小 $R$ 分支的 $\ell=c'/n$，没有离零横窗要求。故用 $v$ 的 Schwartz 近似即可。取 $V=A$，使用原稿表内的中段和上尾，求导只施于未舍去的主项。
* 原稿 (5) 的真空输入带改为 $a_{\rm in}\le C Q^2 A n,\ |k_{\rm in}|\le n,\ b_{\rm in}\le C n^{10}$。切转移 $a$ 的误差同前，$k,b$ 的尾只在固定负图读，增大 $p_m$ 和固定矩阶即可。即使 $|\lambda|\gg n$ 也可用 $p_m(v)$ 的 Fourier 快降，或将 $k$ 带略放至 $Q n$。原稿 (6) 的逐项上盖中，$a_{\rm in}$ 的增量为 $C Q^2$ 倍，$|k_{\rm in}|\min(V,b_{\rm in}^{-1})\le\sqrt{2a_{\rm in}V}$，输出 $k,a$ 分别至多 $C Q,C Q^2 A$。因此真空波及一次 $\mathsf J$ 所需的波仍以 $C Q^L n^C A^{5/4}$ 和 $C Q^L n^C A^{9/4}$ 为界。能带积分只多付固定 $Q$ 幂，因 $M_{\rm in}\le\sqrt{2a_{\rm in}b_{\rm in}}$。反向零旋转中乘 $a_{\rm out}$ 的那个生成元仍用原稿 (6) 后的较小上盖。
* 恢复 $(1+a_{\rm out})^{-2}$ 只需下界 $c A$。误差可先取得 $C Q^L(2AT)^{-10}$，在撤去 $T$ 截断前仅用普通范数。固定幂 $n^C$ 的次数由原稿的表和有界近似确定，$L$ 与半范数阶数允许随 $\epsilon$ 改变。故这一步不改变 $\eta$ 可取任意小的结论。

这就给出 (5)。将 $\widehat g_B(1-\chi_0)$ 按上述固定宽度作光滑单位分割。因 $\widehat g_B(q)=B\widehat g(Bq)$，远离零时各片的任一固定阶半范数均可用 $C_N (1+|\lambda|)^{-N}p_{m'}(g)$ 一致控制。将 (5) 求和即得高频部分的 (4)。

**转回指定的切线。** 在上述 $L^2(dt)$ 界中换 $\omega_t(c)=\omega(e^{-2t}c)$，$g_t(x)=g(e^t x)$，预先扩大参数带并缩小 $d$。可将两族各在略大 $t$ 段内光滑截断再作 Fourier 级数，$\omega$ 的系数仍有相同零矩。绝对可和的半范数界只多付固定阶导数。这样 $M_t=e^t M$，$\mathsf J_t=e^t\mathsf J$，$x_t=e^{-t}x$，磁波仅乘 $(e^t K_X(e^t))^{-1/2}$，见 02 单磁图 (7)–(8)。所有固定权在该段一致等价，所得就是 (2)。

## 高自旋与二阶

对任意正紧 $z$ 带另有
$$
         \|D^{-5}\mathcal J^2 G(g_B)U_z\|
                        \le C(1+\log B)^2 p_m(g).                  \tag{6}
$$
只需 02 磁角尾稿的零点及真空谱上盖。令 $L_0=|S|/D^2$。对 $u\ge4$ 及 $0<q\le1$，该稿 (1) 的最大模证明给
$$
  \|\mathbf1_{L_0>u}D\nu(q)U_z\|
                 \le C q^{-k} e^{-c q u} .
$$
先取 $q$ 充分小，使用 $\Re s=q/2$ 作边界。其余 $q$ 及 $q\ge1$ 取固定的 $\Re s=s_0>0$，$2s_0<\min(q,\sqrt z)$。将该稿 (6) 证明中的因子分母取 $s+q-2s_0+i\operatorname{sgn}(j)M$，则在 $s=\sqrt z$ 的模平方比一至少小
$$
        c q/(1+q^2+M^2).
$$
$D$ 图的边界值至多 $C(1+q+|s|)^k$，由单磁质量上盖和 $G(e^{iqx})$ 的一阶图上盖。依次截正紧质量和有限自旋，除去内因子及足够的 $(1+s)$ 幂，取最大模再撤去截断。故 $q\ge1$ 的上盖可取 $C(1+q)^k e^{-c u/q}$。负参数用横反射。

另一方面，$\|D\nu(q)U_z\|\le C q^2$ 对 $|q|\le1$ 成立。确实 02 磁方差稿 (2) 中用 $1-\cos(qx)$ 及 $\sin(qx)$，在导数方差内可扣掉原点常数，故能量平方至多 $C q^4\|\sqrt\kappa U_z\|^2$。剖面仅要求在原点值为零，若需导数也取零，可扣掉切线 $qx$，因质心为零且方差不变。线性项可先截断，在一阶图的极限由同一等式给出。取门槛 $u=C_0(1+|\log |q||)/|q|$，在门槛下用二次小量，在上方按二幂带用指数上盖，便有
$$
        \|D L_0^2\nu(q)U_z\|\le
                C(1+|q|)^k (1+|\log |q||)^2  .
$$
大动量时也可只在上述指数尾按二幂带求和，放大 $k$。因 $|\mathsf J|\le D |S|$，$D^{-5}|\mathsf J|^2\le D L_0^2$。$\mathsf J U_z=0$，所以积分 $\widehat g_B(q)$ 后得到 (6)，另加的常数项用普通向量上盖。这里没有将 $|S|/(1+M^2)$ 的单独控制直接升为 $|\mathsf J|/(1+M^2)$ 的控制。

## 插值和补偿

将 (6) 对 $\omega$ 积分，与 (2) 在共同谱上作 Hölder，分别取权 $2\sigma,1-2\sigma$。写
$$
     a_*=\tfrac12+9\sigma,\qquad b_*=1+\sigma+2\sigma^2 .
$$
于是
$$
   \|D^{-a_*}\mathcal J^{b_*} G(g_B)J_X f_\omega\|
           \le C (1+\log B)^2 p_m(g)\|\omega\|_{C^m} .              \tag{7}
$$
取 $\sigma$ 充分小使 $a_*<a$ 且 $b_*<3/2$。

沿用 02 单磁图稿末节的补偿。取 $\Theta_z(c)=\sum_{j<h}z^j\eta_j(c)$，$\int c^i\eta_j(c)dc=\delta_{ij}$ 于 $i<h$。对
$$
                   \partial_z^l\big(R_z-f_{\Theta_z}\big)
$$
先用前 $N$ 个正阶矩为零的光滑近似恒等核逼近 $R_z$ 的参数，$N\ge h$。在 (7) 取 $B=1$，宽度 $\varepsilon$ 时上盖至多 $C_N \varepsilon^{-m-1-l}p_m(g)$，固定幂不依赖 $N$。底空间的误差为 $O_N(\varepsilon^{N+1})$ 乘 $\|g\|_\infty$，直接用 $U_z$ 的各阶导数。取相邻二幂宽度的差，按权 $1/b_*<1$ 与底空间插值，选择 $N$ 充分大即得 $D^{-a}\mathsf J$ 图收敛及所需上盖。

余项以 $B=2^i$ 取 $\Theta_z^{(i)}(c)=B^{-2}\Theta_{z/B^2}(c/B^2)$，对相邻差用 (7)。具体在 $\sigma_{-\log B}X$ 上，质量与 $\mathsf J$ 都除以 $B$，内部位置乘 $B$，磁参数变成 $z/B^2$。新测试恰是 $g_B$。两份 $\Theta$ 的归一化差有上述零矩，所有半范数一致有界。还原原图代价至多
$$
              C (1+\log B)^2 B^{-2-2l+\delta_++b_*}\, p_m(g)
                   \quad\big(\delta_+=\beta-\tfrac12<\tfrac14\big).
$$
这里用 $R_{B^2 c}(m)=B^{-2}R_c(m/B)$，磁倍率至多 $C B^{\delta_+}$，负次幂 $D^{-a_*}$ 不增加代价。因 $b_*<3/2$，对 $B$ 可和。未取差的尾在普通范数中趋零，故由闭性得到 (1)。

**范围。** 两份输入均只在同一个实际切线的有限中心窗和对应的物理张量下使用。由所有固定阶参数导数的上盖，(1) 中的 $z$ 导数也可按图范数读取。可先对联合谱截断作 Taylor，用多一阶导数的界撤去截断。未在此处使用压力符号或伸缩不变测度。

## 远横壳

保留 02 有界磁点稿 (2) 比 (7) 多的那一项。对任一固定离零环带支撑的 $u\in C_c^\infty$，$u_R(x)=R^2u(x/R)$，$R\ge1$，则任意 $\epsilon>0$ 有
$$
   \boxed{\quad
       \|D^{-1}\mathsf J G(u_R)\partial_z^l U_z\|
                    \le C_{\epsilon,K,l}\|u\|_{C^m} R^{3/4+\epsilon}.
       \quad}                                                       \tag{8}
$$
证明只需小 $\epsilon$。仍取 $0<\sigma<1/20$，下文容许再减小。将 (3) 右边多乘 $\min(1,\sqrt{A/R})$，按 $A^{-(1-12\sigma)/2}T^{1-\sigma}$ 对 $T,A$ 求和。$T$ 的分界在 $AR$，(3) 的小幂先取 $\epsilon_0<\sigma/10$，费用变为
$$
           C R^{1-\sigma+2\epsilon_0}
               A^{-1/4+5\sigma+2\epsilon_0}\min(1,\sqrt{A/R}).
$$
$\sigma$ 充分小时 $A$ 的分界在 $R$，总和至多 $C R^{3/4+5\sigma}$。$\widetilde u_R-u_R$ 的每个固定阶 Schwartz 半范数都任意幂快降，用 (2) 即可。转回指定切线时半径只变固定倍，中心补偿的 Fourier 展开同 (2)，对单位窗作 $t$ 导数不增加 $R$ 的幂。故得到
$$
 \|D^{-(1-12\sigma)}\mathcal J^{1-\sigma}G(u_R)J_X f_\omega\|
         \le C R^{3/4+5\sigma}\|u\|_{C^m}\|\omega\|_{C^m}.
$$
另一份 (6) 的费用为 $R^2(1+\log R)^2$。仍给 (6) 权 $2\sigma$，得到 (7) 中 $b_*$ 不变，$a_*=(1-2\sigma)(1-12\sigma)+10\sigma<1$，右边的 $R$ 代价至多 $C R^{3/4+9\sigma}$。

用同一近似恒等消去 $R_z-f_{\Theta_z}$ 中的参数涂抹。为保持壳幂，先从宽度 $c R^{-\nu}$ 起作二幂缩小，$\nu$ 可充分小，$c>0$ 使支撑留在指定带内。起步费用至多 $C R^{3/4+9\sigma+\nu(m+1+l)}$，相邻差在底空间的费用为 $O_N(R^2\varepsilon^{N+1})$，取 $N$ 充分大时插值后的差之和可小于 $C R^{-1}$。补偿参数相邻差在 $\sigma_{-\log B}X$ 上的壳半径变成 $BR$，横窗须再乘 $B^{-2}$，故总倍率为
$$
         C B^{-4-2l+\delta_++b_*}(BR)^{3/4+9\sigma}.
$$
对 $B=2^i$ 可和。先减小 $\sigma$，再减小 $\nu$ 即得 (8)。

因此若光滑 $g$ 在 $|x|\ge1$ 满足 $|g^{(j)}(x)|\le C_j |x|^{v-j}$，$v<5/4$，则
$$
                 G(g)U_z\in\operatorname{Dom} D
                         \cap\operatorname{Dom}(D^{-1}\mathsf J).
                                                                    \tag{9}
$$
对每个远壳将 (8) 乘 $R^{v-2}$ 求和即可。一阶质量图也有强收敛。对两截断差 $g_*$，因 $g_*(0)=0$ 且导数在其支撑上至多 $C(1+|x|^{1/4})$，磁方差 (2) 给
$$
        \|(M^2+z)^{1/2}G(g_*)U_z\|^2
           \le \langle U_z,G(|g_*'|^2)U_z\rangle\to0 .
$$
普通极限由 $|g(x)|\le C(1+x^2)$、$\kappa U_z$ 存在及共同位置谱识别。对 $z$ 的固定阶导数同样成立，质量图可再用 $(M^2+z)\partial_z^l U_z=-l\,\partial_z^{l-1}U_z$ 和普通范数收敛。只有 (8) 需要横向窄带计数。
