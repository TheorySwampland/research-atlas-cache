# 带局部脉冲的谱测度与转移的逐行误差

**结论**　在真实四次系综中，允许标记依赖同一组耦合，只要它由下述局部脉冲产生。以此把 [physical.md (6)](physical.md) 的全谱行平均升级为任意宽度至少 $N^{-5/2+\zeta}$ 的初能窗内的均方估计，覆盖每个固定偶阶的固定单项式。以下是纸面推导。初态仍在各能窗中求平均，未控制最坏初态。

## 脉冲命题

沿用 [propagation.md](propagation.md) 的全自旋空间 $\mathcal S$、其归一化迹 $\tau_0$ 和物理时间 $U_t=e^{it\sqrt N H}$。取确定的 Clifford 单项式 $A_j=\Gamma_{S_j}$ 及确定实数 $s_j$，令

$$
 B(J)=\prod_{j=1}^n U_{s_j}A_j U_{-s_j},
 \quad d=\sum_j |S_j|,\qquad
 L=|s_1|+\sum_{j<n}|s_{j+1}-s_j| .
$$

乘积按从左到右的顺序。给定固定 $0<\beta<1$、$u_0,\epsilon>0$，存在 $c_\beta>0$，对全部 $d\le N^\beta$、$L\le c_\beta\log N$ 的脉冲列一致地有

$$
 \boxed{\quad
 \sup_{u_0\le |u|\le N^{2-\epsilon}}
        \mathbb E\big|\tau_0(U_u B(J))\big|^2 = O(N^{-\infty}).
 \quad}
\tag{1}
$$

$O(N^{-\infty})$ 表示小于每个指定的固定逆幂。上确界在期望之外。正宇称迹版本同样成立，见下文。脉冲个数可随 $N$ 增长。

## 对偶动量的低 Hermite 阶测试

令 $g(x)=(2\pi)^{-M/4}e^{-|x|^2/4}$，$M=\binom N4$。在 $\mathcal H=\operatorname{End}(\mathcal S\otimes\overline{\mathcal S})$ 上用归一化 Hilbert–Schmidt 内积，矩阵向量的 $L^2$ 范数包括标准实高斯变量 $J$。对

$$
 C(J)=B(J)^\ast\otimes\overline{B(J)^\ast},\qquad
 \Psi_u=\mathscr F_x[g(x)(U_u(x)\otimes\overline{U_u(x)})]
$$

有
$$
 \mathbb E|\tau_0(U_u B)|^2=
 \langle\mathscr F_x(g C),\Psi_u\rangle_{L^2(dp;\mathcal H)} .
\tag{2}
$$

$C$ 可以依赖无序，这是逐点的迹恒等式再用 Plancherel。对 $u\ge u_0$，[propagation.md (19)](propagation.md) 已证 $\Psi_u$ 在 $Y\le a$ 的质量为 $O(N^{-\infty})$，其中 $a>0$ 固定，$Y$ 是左乘第一份 $H(p)/\sqrt N$。对负 $u$，由 $x\mapsto-x$ 得相反方向的界。

设 $C_{\le k}$ 是 $C$ 在 Hermite 总阶不超过 $k$ 的投影。有某个只依赖于 $a$ 的 $c>0$，当 $k\le cN$ 时，

$$
 \|\mathbf1_{\{|Y|>a\}}\mathscr F_x(g C_{\le k})\|_{L^2(dp;\mathcal H)}
 \le e^{-c' N}\|C\|_{L^2}.
\tag{3}
$$

事实上 $g$ 乘以第 $l$ 阶 Hermite 多项式的 Fourier 变换为 $\widehat g(p)$ 乘以同一多项式在 $2p$ 处的值再乘 $(-i)^l$。这由 Hermite 生成函数直接得到，且在 $|\widehat g|^2 dp$ 下 $2p$ 是标准高斯。写 $b_i=\partial_i$、$b_i^\ast=x_i-\partial_i$ 为高斯降阶和升阶算符，$L_i$ 为左乘第一份 $V_i$，则 $Y$ 在这组变量中为

$$
 (2\sqrt N)^{-1}\sum_i L_i(b_i+b_i^\ast).
$$

因 $\sum_i L_i^\ast L_i=I$，在总阶不超过 $k$ 处，降阶部分除去前系数后范数至多 $\sqrt k$，用 $\sum_i\|b_i f\|^2\le k\|f\|^2$ 即得。其伴随在此处至多为 $\sqrt{k+1}$。因此 $Y^m$ 在该初始子空间上的范数至多 $((k+m)/N)^{m/2}$。取 $m=\lfloor cN\rfloor$，选 $2c<a^2$，即证 (3)。

## 形成脉冲标记所需的阶数

以两份 Clifford 次数之和 $l$ 和高斯 Hermite 总阶 $k$ 作正交分解，设总阶为 $r=k+l$。共轭变换
$X\mapsto (U_t\otimes\overline{U_t})X(U_t\otimes\overline{U_t})^\ast$
的自伴生成元为

$$
 \mathscr L=\sqrt N\sum_i (b_i+b_i^\ast)D_i,\qquad
 D_i X=[V_i\otimes I-I\otimes\overline{V_i},X].
$$

$\mathscr L$ 仅改变 $k$ 一阶、$l$ 两阶，故 $r$ 仅变 $\pm1,\pm3$。若 $X$ 的两份 Clifford 总阶为 $l$，则

$$
 \sum_i\|D_i X\|^2\le C(l/N)\|X\|^2 .
\tag{4}
$$

先分开左右两份的作用。固定四元组的单份交换子把 Clifford 基元送到互异的基元或零，非零条件为奇交。四元组遇到大小 $l'$ 的支撑的比例至多 $4l'/N$。平方、求和及两份合并即得 (4)。

对起始块 $(k,l)$，用 $\sum b_i^\ast D_i$ 的升阶作用，在目标阶 $k+1$ 端取伴随并应用 Cauchy–Schwarz，结合 (4)，得到含 $\sqrt N$ 后的范数至多 $C\sqrt{(k+1)l}$。降阶块由伴随给出。若起始总阶 $r$ 与终止总阶 $r'$ 固定，则相应的两种阶数变化唯一确定，不同起始 $(k,l)$ 的输出互相正交。记 $P_r$ 为总阶投影，就有

$$
 \|P_{r'}\mathscr L P_r\|\le C(r+1),\qquad
 P_{r'}\mathscr L P_r=0\quad\text{除非 }|r-r'|\in\{1,3\}.
\tag{5}
$$

对共轭演化中的 $X$，置 $W(\theta)=\sum_r e^{\theta r}\|P_r X\|^2$。由 (5) 和自伴性，对 $0<\theta\le1$ 有

$$
 |\partial_t W|\le C\theta(W+\partial_\theta W).
\tag{6}
$$

具体地，按 $r,r'$ 配对后权差至多为 $C\theta$ 乘两权的几何平均，再用两平方和控制乘积。可先用 $e^{\theta\min(r,R)}$，相邻两权不同时 $r,r'\le R+3$，故同一不等式对截断权一致成立。生成元是实变量下的线性矩阵乘法，演化的标记在逐点 Hilbert–Schmidt 范数上有界，故截断权可直接微分，最后用单调收敛。让 $\theta$ 按累计演化时长 $v$ 取 $e^{-Cv}$，则 (6) 使权和的增长因子至多为 $\exp(C\int_0^L e^{-Cv}dv)\le\mathrm e$。

从右向左形成 $B^\ast\otimes\overline{B^\ast}$ 时，可递归地在右侧乘 $A_j^\ast\otimes\overline{A_j^\ast}$，间隔用 $s_{j+1}-s_j$ 的共轭变换，最后用 $s_1$ 的共轭变换。每个固定乘子只置换 Clifford 基元并附相位，总阶至多增加 $2|S_j|$。所以

$$
 \sum_r \exp(e^{-CL}r)\|P_r C\|^2\le \exp(1+2d).
\tag{7}
$$

取 $c_\beta$ 使 $1-Cc_\beta>\beta$，即得总阶超过 $cN$ 的平方质量为 $O(N^{-\infty})$，高斯总阶超过同一阈值当然也满足此界。合并 (2)、(3) 和传播估计即证 (1)。若用正宇称迹，令 $\Pi_+$ 为宇称投影，只需在形成测试向量后再按一侧固定乘 $\Pi_+\otimes\overline{\Pi_+}$ 并乘四。该操作保持 Hermite 阶且范数有界，(3) 无需 Clifford 阶限制。这也说明为什么全空间演化的结果可用于所选宇称。

## 每个窄能窗中的转移频率

以下取原题的正宇称谱。固定偶数 $d\ge2$ 和一个确定的 $d$ 次坐标单项式 $A$。写 $D=2^{N/2-1}$，$\tau=\tau_+$，令

$$
 \nu_i^A=\sum_j |A_{ij}|^2\delta_{\omega_{ij}},\qquad
 \omega_{ij}=\sqrt N(\lambda_j-\lambda_i),\qquad
 \nu_i^{(d)}=\binom Nd^{-1}\sum_{|S|=d}\nu_i^{\Gamma_S}.
$$

设 $\nu_d=\mu^{*d}$ 是[物理时间极限](physical.md)中的频率律，$a_d$ 是其特征函数。令 $h_*=N^{-5/2+\zeta}$ 为最小宽度，$\zeta>0$ 固定。对每个固定 $0<\epsilon<1/2$，存在 $c>0$ 使下式对 $\nu_i^\bullet=\nu_i^{(d)}$ 与 $\nu_i^\bullet=\nu_i^A$ 均成立，

$$
 \boxed{\quad
 \sup_{|t|\le c\log N}
 \mathbb E\sup_{I:\, |I|\ge h_*}
    \frac1{D|I|}\sum_{\lambda_i\in I}
    |\widehat\nu_i^\bullet(t)-a_d(t)|^2
 \le C N^{-1/2+\epsilon} .
 \quad}
\tag{8}
$$

为证平均方向版本，取
$C_t=\binom Nd^{-1}\sum_{|S|=d}\Gamma_S U_t\Gamma_S U_t^\ast-a_d(t)I_D$。
由 [physical.md (6)](physical.md) 的双根迹证明，使用 $d$ 和 $2d$ 阶代替四、八阶，有 $\mathbb E\tau C_t^\ast C_t\le C N^{-1+\epsilon}$。这里 $C_t$ 的对角元为 $\widehat\nu_i^{(d)}(t)-a_d(t)$。

取非负光滑紧支撑函数 $K$，在 $[-1,1]$ 上至少为一。对宽度 $\eta=|I|$ 的区间，(8) 中被估量至多为
$\tau K_\eta(H-E)C_t^\ast C_t$，
其中 $E$ 是中心，$K_\eta(x)=K(x/\eta)/\eta$。Fourier 反演按普通变量 $v=\sqrt N\,u$ 积分。在 $|u|\le1$，用
$|\tau U_u C_t^\ast C_t|\le\tau C_t^\ast C_t$，故期望贡献至多 $C\sqrt N\,N^{-1+\epsilon}$。在 $1\le|u|\le N^{2-\epsilon'}$ 取固定 $0<\epsilon'<\min(1,\zeta)$，将 $C_t^\ast C_t$ 展开为确定系数绝对值和有界的脉冲列组合，每列总演化长度至多 $4|t|$、总阶至多 $4d$。由 (1)，缩小 $c$ 后该段期望贡献为 $O(N^{-\infty})$。更远处用 $\|C_t\|\le2$ 和 $\widehat K(\eta\sqrt N u)$ 的快速衰减。以上界对 $E,\eta$ 的上确界均先于期望。

对固定坐标版本，独立旋转 $d$ 标架。给定样本，每行 $\widehat\nu_i^{A(U)}(t)$ 的旋转均值恰为 $\widehat\nu_i^{(d)}(t)$，因为外积标架的二阶矩为标量阵。作为标架函数，该行的 Lipschitz 常数至多 $2\sqrt d$，由[标架集中](multiplicity.md)及尾积分，它与均值之差的 $2q$ 阶矩至多 $(C_d q/N)^q$。固定能量箱内对这些误差的平方按指标取平均，Jensen 不等式给出相同的 $q$ 阶矩界，空箱取零。把 $[-N,N]$ 分成长 $h_*$ 的箱，末箱补足，取 $q$ 为充分大常数倍 $\log N$ 并作并集界。除任意指定的多项式小概率外，各箱平均平方误差至多 $C_d'(\log N)/N$。由 [density.md (2)](density.md) 各箱质量至多 $C h_*$ 且谱落在该区间，同样只损失任意多项式小概率。用整箱覆盖较长窗口，再由系综旋转不变性移回固定坐标。在坏集上用 $4/h_*$ 控制，即得 (8)。

## 分布函数版本

设 $d_{\rm K}$ 为两概率测度的分布函数之差的上确界。由 (8) 进一步有
$$
 \mathbb E\sup_{I:\,|I|\ge h_*}
 \frac1{D|I|}\sum_{\lambda_i\in I}
 \big(d_{\rm K}(\nu_i^\bullet,\nu_d)-C_d(\log N)^{-a}\big)_+^2
 \le C_\epsilon N^{-1/2+\epsilon},
 \qquad a=\min(1,d/4).
\tag{9}
$$

确实，[time.md (1)](time.md) 及弱极限给 $\nu_d([x-r,x+r])\le C_d r^a$。用 [curvature.md (4)](curvature.md) 前的带限平滑论证，把比较分布函数的 Lipschitz 界换成这个 Hölder 界，得到每行距离至多为 $C_d T^{-a}$ 加
$C\int_{|t|\le T}|\widehat\nu_i^\bullet(t)-a_d(t)|\,dt/|t|$，
$T=c\log N$。在 $|t|\le N^{-5}$，可用 $(2\sqrt N\|H\|+\int|x|d\nu_d)|t|$ 控制分子，平方后即使用 $1/h_*$ 粗界也足够。在余下区间以 $dt/|t|$ 为权作 Cauchy–Schwarz，应用 (8) 并把两个对数损失吸收到 $\epsilon$ 中。这就给出 (9)。

在固定中心带内，[propagation.md (22)](propagation.md) 给出 $D|I|$ 与窗内态数以趋一概率同时可比。因此对任何固定正阈值，每个这样的窗口中超过阈值的行占比同时趋零。这个估计容许少量异常行，仍不足以给出全带最坏本征态的结论。

## 时间同号的长乘积

若各演化时间同号，可不用 (7) 的对数时长条件。设 $r_1,\ldots,r_n\ge0$，$t=\sum r_j$，取确定的 Clifford 单项式 $A_j=\Gamma_{S_j}$。假设各前缀的总支撑满足 $|S_1\triangle\cdots\triangle S_j|\le N/16$。例如允许一直重复同一个固定阶单项式，不限次数。对任意确定的收缩 $A$，

$$
 \mathbb E|\tau_0(AU_{r_1} A_1 U_{r_2} A_2\cdots U_{r_n} A_n)|^2
       =O(N^{-\infty}),\qquad u_0\le t\le N^{2-\epsilon}.
\tag{10}
$$

常数对满足条件的确定序列一致，也允许所有 $r_j$ 同时改号，并可改取正宇称迹。

为证此式，从恒等开始，各段都在右侧连续乘同一 $U$，各脉冲时刻在右侧瞬时乘 $A_j$。对逐时乘积 $V$ 使用 [propagation.md](propagation.md) 中的双份波包 $\mathscr F(g(V\otimes\overline V))$。每个开时间段仍服从该文 (2) 的**右乘**演化。瞬时右乘酉脉冲不改变动量密度，也不改变左乘第一份的 $F(Y-u)$ 能量。因此连续性方程的速度估计和该文 (18) 的积分没有脉冲代价。交叉对合的 (9) 只需 $V$ 在实输入处酉，仍逐时成立。

只需另查初始小常数时间上的第一份低阶估计。把截至该时刻的所有演化指数展开，设 Hamiltonian 的总次数为 $k$。逐个 Clifford 基项的最终支撑是脉冲前缀总支撑再与 $k$ 个四元组取对称差，故至多为 $N/16+4k$。超过 $N/8$ 必须有 $k>N/64$。对各段幂次固定的一项，去掉标量系数后，其规范化 Hilbert–Schmidt 范数由 Schatten Hölder 至多为 $(\tau_0 |H|^{2k})^{1/2}$，中间酉乘子不改变此界。所有各段次数和为 $k$ 的标量绝对系数之和等于 $(\sqrt N\,t)^k/k!$，这里 $t$ 是已经经过的时间。由同一 Wick 迹矩界，小常数时间内的尾仍指数小。于是传播证明原样积分至总时长，最后对确定的 $A$ 使用双份测试向量，即证 (10)。

例如取 $A_0$ 为任一固定偶次 Clifford 单项式，$z=x+\mathrm i y$，$y>0$。若 $N^{-5/2+\zeta}\le y\le C/\sqrt N$，$h>0$ 且 $h/y\le C$，则对 $\log N\le l\le C\log N$ 的整数有
$$
 \mathbb E\left|\tau_+\big[(h(z-H)^{-1} A_0)^l\big]\right|^2=O(N^{-\infty}).
\tag{11}
$$
确实，先取 $h=y$。每个因子用半轴 Fourier 积分，独立的正积分变量密度为 $e^{-v}dv$，演化时间为 $-v/(y\sqrt N)$，其余标量是单位相位。把变量相加得到形状参数 $l$ 的 Gamma 分布。总物理时长不足一的概率至多 $C^l/l!$，超过 $N^{2-\epsilon}$ 的概率至多 $2^l\exp(-N^{\zeta-\epsilon}/2)$，其中 $0<\epsilon<\min(\zeta,1)$。中段用 (10)，两端用单位范数界，再乘回 $(h/y)^l$ 至多损失多项式。这里控制的是归一化迹的复幂，不能把相位消去后的迹界当成 [deformation.md (11)](deformation.md) 所需的未归一化 Hilbert–Schmidt 幂界。
