# 各初态的能量扩散与慢谱极限

**范围**　[原题](../../problem.md)用方差一的 $H$。下文证明，每步取固定阶 Majorana 共轭的均值时，对每个中心带初态，任意步数后能量律和 Ornstein–Uhlenbeck 转移律的 $W_1$ 距离为 $O(N^{-1/2}\log N)$。允许在任意步之间插入完全去相干，或保留全部相干性，还允许每步避开有界多个方向。证明使用文献的 Jacobian 界。末节结合[阶数传播](ladder.md)给出去相干转移的 $L^2$ 算符范数极限。这里只控制了能量测试，精确本征态内的局部观测量仍待控制。

## 一致的测试估计

固定常数 $s_0,d_0$。取偶数 $2\le s\le s_0$，记
$\Phi_s(X)=\binom Ns^{-1}\sum_{|I|=s}\Gamma_I X\Gamma_I$。
可以在任意实正交标架中计算这个和，它不变，因为外幂系数的变换是正交阵。允许把其中至多 $d_0$ 根方向删去，改取剩余方向中的所有 $s$ 元组的均值，所得通道记为 $\Psi$。以

$$
 c_l^{(s)}=\mathbb E_I(-1)^{|I\cap[l]|},\qquad
 r_s=c_4^{(s)},\qquad h_s=-\log r_s
$$

表示未删方向时的乘数和时长，$I$ 均匀取自 $[N]$。对固定 $l,s$，有 $c_l^{(s)}=1-2sl/N+O(N^{-2})$，故 $h_s=8s/N+O(N^{-2})$，充分大时有定义。

对第 $a$ 步取上述任一 $\Psi_a$，阶数为 $s_a$。另可在每步前后插入任意保单位的完全正映射，条件是它逐点固定 $H$ 的函数代数。以 $\mathcal K_a$ 表示包含这两次插入的 Heisenberg 映射，$L$ 步后测试算符为 $\mathcal K_1\cdots\mathcal K_L(f(H))$。所有选择都可以依赖样本。记

$$
 t=\sum_{a=1}^L h_{s_a},\qquad
 P_t f(x)=\mathbb E_Z f(e^{-t}x+\sqrt{1-e^{-2t}}\,Z),\qquad Z\sim\mathcal N(0,1).
$$

取正宇称上的任意初态 $\omega$。以概率至少 $1-Ce^{-cN}$，同时对上述全部选择、所有 $L\ge0$ 及所有实 $1$-Lipschitz 函数，有

$$
 \left|\omega\left(\mathcal K_1\cdots\mathcal K_L(f(H))-(P_t f)(H)\right)\right|
 \le C\left(\frac{\log N}{\sqrt N}+\frac{\omega(H^2)}N\right).
 \tag{1}
$$

常数只依赖两个固定上界。特别是从任意能量为 $x\in[-1,1]$ 的本征态出发，最终测得的能量律在 $W_1$ 距离下逼近 $\mathcal N(e^{-t}x,1-e^{-2t})$，误差对整个样本的中心带一致。也可从带内任意叠加出发，此时目标是把初始能量分布按同一个高斯核演化。若在每步都插入完全能量去相干，得到的恰是由 $T^{(s)}_{ij}=\langle\psi_i,\Psi(P_j)\psi_i\rangle$ 逐步相乘的经典过程。

## 两项输入

下文所有无下标范数均为算符范数。在共同的指数高概率事件上，

$$
 \|H\|\le C\sqrt N,\qquad
 H^2=QI+R+X_8,\qquad
 |Q-1|\le C N^{-3/2},\qquad \|R\|\le C N^{-1/2}.
 \tag{2}
$$

这里 $Q=M^{-1}\sum J_I^2$，$M=\binom N4$，而 $R,X_8$ 分别为全 Clifford 代数的四、八阶部分。复用旧单元[四次平方界](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/quartic-square-channel.md)。本端核对的推导如下。奇重合在平方中抵消。令 $G$ 为独立的 $H$ 副本，$P_4$ 表示阶数投影。利用减去独立的零均值副本、再正交旋转两组高斯量，$\|R\|$ 的 $2N$ 次均值范数 $u$ 至多为 $\|P_4(HG+GH)\|$ 的同一范数。给定 $H$，后者来自自伴高斯列，其方差矩阵为

$$
 4[\alpha_0 H^2+(\alpha_2-\alpha_0)R+(\alpha_4-\alpha_0)QI],\quad
 M(\alpha_0,\alpha_2,\alpha_4)
 =\left(36,1+8(N-6)+\binom{N-6}2,6\binom{N-4}2\right).
$$

这三个整数数出与两给定四元组各交两个指标的四元组数，给定两组的交数依次为 $0,2,4$，奇数情形仍抵消。高斯矩阵列 $\sum g_j A_j$ 的算符范数的 $2N$ 次均值范数至多为 $C\sqrt N\|\sum A_j^2\|^{1/2}$（自伴 $A_j$，维数至多 $2^N$）。可对迹偶矩分部积分，将 $\operatorname{Tr}(A_jY^a A_jY^{2k-2-a})$ 在 $Y$ 的本征基上以加权算术均值界为 $\operatorname{Tr}(A_j^2 |Y|^{2k-2})$，逐次递推。先应用于 $H$ 再条件应用于上述列，用卡方矩得到 $u^2\le C(1+u)/N$。取 Markov 界与卡方集中得 (2)。

第二项输入为任意实单位方向 $v$ 的虚时间估计

$$
 \sup_{|\operatorname{Re} z|\le c\sqrt N}
 \|e^{zH}\gamma(v)e^{-zH}\|\le 2 .
 \tag{3}
$$

这里使用 [Cai–Zhan–Zlokapa v2，第 5 节式 (5.32)](https://arxiv.org/html/2610.05953v2) 的论文结论，取文中的耦合参数 $\sqrt{N^3/(6M)}$。已核对旧单元[混合反对易子论证](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/uniform-breaking-strength.md)。具体地，对实 $b$ 写 $A_b=e^{bH}\gamma(v)e^{-bH}$，则 $\{A_b,A_b^\ast\}/2$ 与 $\{A_{2b},\gamma(v)\}/2$ 相似。后者是 Jacobian 在 $v$ 上的压缩，根据论文界，当 $|b|\le c\sqrt N$ 时其范数至多为 $2$。前者为正，因此同样有这个范数界，推出 $\|A_b\|\le2$。再用实时间酉性得 (3)。这一路径在全自旋空间成立。故对上述任意 $s$ 元组对应的 $U=\Gamma_I$，逐因子相乘及圆周求导给出

$$
 \|\operatorname{ad}_H^j U\|\le 2^s j! (C/\sqrt N)^j .
 \tag{4}
$$

例如单个这样的跳跃，从任意本征态出发，$\sqrt N$ 倍能量变化的绝对值有一致有界的小正指数矩。直接在 (3) 的乘积上分别取实参数 $\pm c\sqrt N$，作用到该本征态即可。

## 光滑测试的一步展开

设 $g=P_b f$，$b>0$，$f$ 为 $1$-Lipschitz，令 $l=e^{-b}$、$a=(e^{2b}-1)^{1/2}$。高斯卷积给 $\|g^{(j)}\|_\infty\le C_j l a^{1-j}$（$1\le j\le4$）。写 $\delta=\operatorname{ad}_H$，有

$$
 \left\|g(H)U-U g(H)-(\delta U)g'(H)-\tfrac12(\delta^2 U)g''(H)\right\|
 \le C l a^{-2}\|\delta^3 U\|.
 \tag{5}
$$

注意这里所有函数因子在右侧。为避免从逐矩阵元估计转到算符范数的维数损失，定义

$$
 R_y(z)=\frac{g(y+az)-g(y)-azg'(y)-(az)^2g''(y)/2}{l a z^3}.
$$

按连续性补零点。$|z|\le1$ 时，Taylor 积分余项及其导数由三、四阶导数控制。$|z|\ge1$ 时用 $g$ 的 Lipschitz 界及前两阶导数，得到 $|R_y(z)|+|R_y'(z)|\le C/|z|$。因此 $\sup_y\int (1+u^2)|\widehat R_y(u)|^2du\le C$。在 $H$ 的本征基上将矩阵元 $B_{ij}$ 乘以 $R_{\lambda_j}((\lambda_i-\lambda_j)/a)$，所得算符可写成

$$
 \int e^{iuH/a} B e^{-iuH/a}
       \operatorname{diag}(\widehat R_{\lambda_j}(u))\,du
$$

（傅里叶常数并入定义）。用向量测试，对积分以权 $(1+u^2)^{-1}$ 作 Cauchy–Schwarz，范数至多为 $C\|B\|$。取 $B=\delta^3 U$ 即得 (5)。

对通道 $\Psi$ 所用的 $U$ 作均匀平均，令 $C_j(\Psi)=\mathbb E_U U\delta^j U$。由 (4)，删除至多 $d_0$ 根方向所丢的比例为 $O(1/N)$，故

$$
 \|C_j(\Psi)-C_j(\Phi_s)\|\le C N^{-1-j/2},\qquad j=1,2.
 \tag{6}
$$

对未删方向的通道，记 $r=r_s$、$v=c_8^{(s)}$，用 (2) 及共轭乘数得到

$$
 \begin{aligned}
 C_1(\Phi_s)&=(r-1)H,\\
 C_2(\Phi_s)&=\Phi_s(H^2)-2rH^2+H^2\\
 &=(1-r)^2H^2+(1-r^2)I
   +(v-r^2)(H^2-I)+(1-v)(Q-1)I+(r-v)R .
 \end{aligned}
 \tag{7}
$$

特别地，$v-r^2=O(N^{-2})$，且 $1-v$ 与 $1-r$ 同为 $O(N^{-1})$。比较 (5) 乘上左侧 $U$ 后的均值与 $P_{h_s}g$ 的标量二阶 Taylor 展开。标量步长 $(r-1)x+\sqrt{1-r^2}Z$ 在 $|x|\le C\sqrt N$ 上三阶绝对矩为 $O(N^{-3/2})$。由 (2)、(4)–(7)，对任意态 $\zeta$ 有

$$
 \left|\zeta\left(\mathcal K g(H)-(P_{h_s}g)(H)\right)\right|
 \le C e^{-b}
 \left[\frac{1+a^{-1}+a^{-2}}{N^{3/2}}
 +\frac{1+\zeta(H^2)}{a N^2}\right].
 \tag{8}
$$

其中 $R g''(H)$ 直接用范数，$(H^2-I)g''(H)$ 则在该态中以二阶矩控制。插入映射不影响测试输入，左侧的插入可吸收到态中且不改变 $\zeta(H^2)$。

## 总误差

先控制每个中间态 $\omega_j=\omega\circ\mathcal K_1\cdots\mathcal K_j$ 的二阶矩。由 (6) 及 $\Psi(H^2)=H^2+2C_1(\Psi)H+C_2(\Psi)$，有 $\|\Psi(H^2)-\Phi_s(H^2)\|\le C/N$。而 $\Phi_s(H^2)=vH^2+(1-v)QI+(r-v)R$，故

$$
 \omega_{j+1}(H^2)\le (1-c/N)\omega_j(H^2)+C/N,\qquad
 \sup_j\omega_j(H^2)\le\omega(H^2)+C .
$$

令 $\epsilon=1/N$。先将终端测试换为 $P_\epsilon f$，在 $H$ 的谱上损失至多 $C/\sqrt N$，因为 $|P_\epsilon f(x)-f(x)|\le C(\epsilon |x|+\sqrt\epsilon)$。对目标 $P_t f$ 也有相同损失，由半群性质将 $P_\epsilon$ 置于外侧，$P_t f$ 仍为 $1$-Lipschitz。现在在每一步用 (8)，左侧态取实际中间态，右侧时长取 $b=\epsilon+\sum_{k>j}h_{s_k}$。时长从末端向前按至少 $c/N$ 的间隔增加，因而

$$
 \sum_j e^{-b}(1+a^{-1})\le C N,\qquad
 \sum_j e^{-b} a^{-2}\le C N\log N .
$$

这两式分别来自零点邻域的 $b^{-1/2}, b^{-1}$ 及远处的指数衰减。作望远镜求和即得 (1)。

## 去相干半群的算符极限

此处取 $s=4$ 且不删方向，$\mathsf T$ 为每步都作完全去相干的 $D$ 行转移矩阵，$D=2^{N/2-1}$。按升序将本征态编号，用 $U_N$ 将归一化 $\ell^2$ 等距嵌入 $L^2(0,1)$ 的 $D$ 个等长区间上的阶梯函数。以标准高斯分位数把 $P_t$ 转到该空间，记为 $\mathcal P_t$。对每个固定 $t_0>0$，

$$
 \sup_{t\ge t_0}
 \left\|U_N\mathsf T^{\lfloor Nt/32\rfloor}U_N^\ast-\mathcal P_t\right\|
 \xrightarrow{\Pr}0,\qquad
 \sup_{t\ge t_0}
 \left\|U_N e^{tN(\mathsf T-I)/32}U_N^\ast-\mathcal P_t\right\|
 \xrightarrow{\Pr}0 .
 \tag{9}
$$

这两式的算符范数在 $L^2(0,1)$ 上。由[阶数传播 (35)–(39)](ladder.md)，$\mathsf T$ 的第 $k+1$ 大本征值对每个固定 $k\ge0$ 满足 $N(1-\lambda_{k+1})/32\to k$，相应归一化本征向量在归一化 $\ell^2$ 上逼近 $h_k(E_j)/\sqrt{k!}$。此处 $h_k$ 表示概率论 Hermite 多项式。该篇 (35) 及阶数正交也给出每个固定阶经验矩收敛到标准高斯矩。因此按能量排序的阶梯函数 $E_j$ 依概率在每个固定有限 $L^p$ 中收敛到标准高斯分位数。具体可从任意子列再取子列使全部矩几乎处处收敛，由高斯矩确定性得到分位数逐点收敛，再用更高阶矩控制尾部。故上述每个本征投影在算符范数下收敛到相应 Hermite 投影。高斯生成函数表明 $\mathcal P_t$ 在这些完备正交方向上的乘数为 $e^{-kt}$。

固定 $K$，前 $K$ 项的乘数在 $t\ge t_0$ 上一致收敛，常数方向单独保留。余项的算符范数上极限依概率至多 $e^{-K t_0}$，因为第 $K+1$ 大本征值对应 $k=K$，且[四次多项式下界](time.md)给 $\lambda_{\min}(\mathsf T)\ge-C/N^2$。令 $K$ 趋于无穷得 (9)。

(1) 对初态一致，但只测 Lipschitz 能量函数。(9) 可测试任意 $\ell^2$ 单位向量，但无法无损地从归一化 $\ell^2$ 转到单个本征态。两式都没有将反复共轭的量等同于初态中的局部期望值。
