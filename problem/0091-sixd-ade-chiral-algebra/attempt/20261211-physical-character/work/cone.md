# 光滑小圆的几何与超荷

这是[最低层判据](edge.md)的候选背景。这里 $k\ge1$ 是圆锥角 $2\pi/k$ 的参数。只用每个有限 $k$ 的光滑空间，计算的是原 Hilbert 空间指标的连续变形。$k$ 不要求为整数。极限空间的 Hilbert 空间不能先验替代变形前的物理 Hilbert 空间。

## 一族度量

在三个复平面按 $(z_1,\bar z_2,z_3)$ 的取向选矩坐标 $\mu_i\ge0$、周期 $2\pi$ 的角 $\theta_i$，角荷即 $(h_1,-h_2,h_3)$。设
$$
M=\mu_1+\mu_2+k\mu_3,\quad t=\mu_3/M,\quad B=t(1-kt)/k,\quad
v=(-k\mu_1/(\mu_1+\mu_2),-k\mu_2/(\mu_1+\mu_2),1).
$$
取光滑不增截断 $0\le\chi\le1$，在 $[0,1/2]$ 为一、在 $[1,\infty)$ 为零。令
$$
\delta=\tfrac1{10}k^{-4},\qquad \epsilon=\tfrac1{100}k^{-7},\qquad
D=(1-1/k)\epsilon^2(1-e^{-t/\epsilon^2})\chi(t/\delta).
$$
可进一步减小 $\epsilon$ 的数值前因子，使截断区曲率下界误差在整族上一致小。$\epsilon$ 记几何尺度，不是超荷。用辛势
$$
2G=\mu_1\log\mu_1+\mu_2\log\mu_2+k\mu_3\log\mu_3+M f(t),\qquad
f''=(B+D)^{-1}-B^{-1}.
$$
度量为 $G_{ij}d\mu_i d\mu_j+G^{ij}d\theta_i d\theta_j$，下标矩阵是 Hessian，上标矩阵是逆。$G$ 的仿射项无关紧要。$B+D=t+O(t^2)$ 保证第三面上的对数系数修正为一，另外两面已经是标准系数。$t$ 接近 $1/k$ 时修正的 Hessian 为零。各个面交叉处同样只有标准坐标极点。直接对秩一修正求逆得
$$
G^{ij}=2\,\mathrm{diag}(\mu_1,\mu_2,\mu_3/k)+2M D v v^t.
$$
因此在正象限内部正定。令 $s=\sqrt{2M}$，度量是 Kähler 锥 $ds^2+s^2g_k$，锥顶不参加径向量子化。连结空间 $s=1$ 是光滑五球。在前三球面的单位圆度量与 Hopf 形式 $\eta$ 下，其度量为
$$
g_k=\frac{dt^2}{4(B+D)}+(1-kt)g_{S^3}+\frac{t}{k}d\theta_3^2
       +D(d\theta_3-k\eta)^2. \tag{1}
$$
Reeb 场 $\xi=\partial_{\theta_1}+\partial_{\theta_2}+k\partial_{\theta_3}$ 长恒为一，$k=1$ 为原圆球。$t\ge\delta$ 处令 $\sin^2\alpha=kt$，(1) 恰为
$$
d\alpha^2+\cos^2\alpha\,g_{S^3}+k^{-2}\sin^2\alpha\,d\theta_3^2.
$$
半径 $a=\sqrt{t/k+D}$ 的圆在 $t=0$ 光滑收缩，且处处 $a\le 1/k+O(\epsilon)$。帽外在时间方向补上 $-d\tau^2$，再除以 $\sin^2\alpha$，得到单位半径 global $\mathrm{AdS}_5$ 乘半径 $1/k$ 的圆，$\cosh\rho=1/\sin\alpha$。

记锥的标量曲率在 $s=1$ 处为 $\mathcal S$。由 $-\partial_i\partial_j G^{ij}$ 得
$$
\mathcal S=-4\left(D''-\frac{2kD'}{1-kt}\right).
$$
确切地，$v\cdot\partial=M^{-1}\partial_t$ 在固定 $M,\mu_1/\mu_2$ 上成立，沿 $v$ 的 $v$ 导数为零，$\operatorname{div}v=-k/(\mu_1+\mu_2)$。两次散度给出上式。未截断的帽心 $\mathcal S\ge0$，截断区 $\mathcal S\ge-O(\epsilon^2/\delta^2)$，外区为零。

## 刚性超对称

采用 [Córdova–Jafferis (2.1)–(2.5)](https://arxiv.org/html/1305.2886#S2.SS1) 的六维共形超引力源及其欧氏复化。此处使用标准 SCFT 应力张量多重态的背景耦合。令三形式 $T$ 与 Weyl 规范场 $b$ 为零。用 $U(1)_r$ 抵消 $U(3)$ 标架的行列式连接，保留 $SU(2)_R$。在锥上，手征旋量的真空线是行列式的平方根或其对偶，$r=1/2$ 的双重态正好可以使旋量 $\varepsilon$ 平行。取三个角权全为 $-1/2$，$R=1/2$ 的那个分量是平直端的 $Q_{\mathbf1,3}$。在 $S^5$ 上无平方根拓扑障碍。

具体地，在角向正交标架内取实的 $r$ 连接，荷 $r$ 的协变微分约定为 $d-ir\mathcal A$。行列式连接的角分量为 $\frac12\partial_j G^{ij}$。在此标架
$$
\mathcal A_{\rm pol}=d\theta_1+d\theta_2+\tfrac1k d\theta_3+U(d\theta_3-k\eta),\qquad
U=D'-\frac{kD}{1-kt}.
$$
在光滑标架中减去 $\sum_i d\theta_i$，得
$$
\mathcal A=(1/k-1)d\theta_3+U(d\theta_3-k\eta),\qquad
\mathcal A(\xi)=1-k.
$$
$U(0)=1-1/k$ 保证光滑。帽外 $\mathcal A$ 平坦，荷 $F=h_3+r$ 是共转标架下的圆动量。$F=0$ 时仍有大小 $|r|/k$ 的角向协变动量，其物理效应在 AdS 单位下有限，不能扔掉。

下面核对辅助场方程。$\delta\psi=0$ 对平行 $\varepsilon$ 与零特殊超荷参数成立。$r$ 曲率为 Ricci 形式乘固定归一化，类型为 $(1,1)$，故在纯旋量真空上 Clifford 作用只剩迹。$\delta\chi$ 的曲率项在去迹后正比于 $\mathcal S$ 乘一个 $SU(2)_R$ 双重态。在 $16=(5\otimes4)-4$ 中，$5=3_0+1_1+1_{-1}$，$4=2_{1/2}+2_{-1/2}$，故 $2_{1/2}$ 只出现一次。辅助 $14=\mathrm{Sym}^2_0(5)$ 中的单态可取在 $5$ 上为 $\operatorname{diag}(2,2,2,-3,-3)$。它乘旋量后去 Clifford 迹的映射非零，因为 $\sum D_{ab}\Gamma^a\Gamma^b=0$ 且该对角矩阵可逆。遂有唯一的单态系数解 $\delta\chi=0$。负荷旋量取共轭解。记 $X=s\partial_s$，则 $\nabla X=1$；$X\!\!\!/\bar\varepsilon$ 配以特殊超荷参数 $-\bar\varepsilon$ 解同一方程。理由是 Ricci 形式沿 $X$ 收缩为零，其 Clifford 作用与 $X\!\!\!/$ 通勤。锥的 Weyl 重标度到柱面把这两种旋量变为一对径向共轭参数。

局部闭合可在正交标架中读出。平行旋量及其径向共轭的矢量双线性给 Euler 场和 $JX=\xi$，R 旋转照平直端给 $2R+2r$。协变 Lie 导数沿 $\xi$ 的荷为 $\xi-\mathcal A(\xi)r$，故
$$
D_k=E-\xi-2R-(k+1)r.
$$
这里同一符号 $\xi$ 也记角生成元的本征值。等价地，由 $SU(2)_R$ 交叉反对易子的局部归一化固定 $2R$，再由 $Q$ 自身的荷和 $[Q,D_k]=0$ 唯一确定 $r$ 系数。锥 Weyl 权给 $[E,Q]=Q/2$。由于 $\iota_\xi d\mathcal A=0$，$\Pi=\xi+(k-1)r$ 是按连接水平提升的等距生成元，$[\,\Pi,Q\,]=-3Q/2$。取通勤的 $K_k=E+\Pi/3$，旋转速率恒为 $1/3$，且沿此时间流的水平提升没有剩余 $r$ 化学势。这些结论关乎刚性代数，统一真空常数按[最低层判据](edge.md)处理。

## 有限参数的谱条件

锥上中性三标量的有效曲率质量为零。可对 [Córdova–Jafferis (3.4)–(3.6)](https://arxiv.org/html/1305.2886#S3.SS1) 的费米方程取平行超荷变分来检验，在中性方向 $\not{\mathcal D}(\not\partial\Phi\,\varepsilon)=(\nabla^2\Phi)\varepsilon$。五标量质量矩阵的迹由共形耦合给 $\mathcal S$，辅助矩阵无迹，故带 $r=\pm1$ 的两标量各得 $\mathcal S/2$。柱面上分别为 $4$ 与 $4+\mathcal S/2$。这校验了 $K_k$ 在非紧张量支方向上的稳定性。更具体地，由 $2|\langle \pi,D_\xi\Phi\rangle|\le\|\pi\|^2+\|D_\xi\Phi\|^2$，标量动量与协变梯度的交叉项至多消掉两者各 $1/3$ 份平方。可取 $\epsilon$ 前因子保证仍有严格正下界。这里用正规张量支的二导数平直度量，有限 $k$ 上越深入大场区，局域高导数修正相对于二次约束越小。若只在部分方向发散，先对最大分离尺度的自由 Cartan 因子应用同一估计。

这排除的是沿已知张量支的经典无穷远失稳。要实际应用判据还需要通常的有限体积谱性质，包括在上述光滑静态源下的连续量子理论、下有界且有限窗紧的热谱、无异常破坏所用刚性代数。应区分这些物理要求与已显式求解的背景方程。时不变且无时间分量的背景使纯空间六形式在五维空间上为零，尚须选取连续的反常线平凡化。$H^3(S^5)=0$，本切片没有需叠加的中间维通量。

## 尺度

取从固定三球面起的法向距离 $y$，$dy=dt/(2\sqrt{B+D})$。当 $t\ll1/k$ 时，$a^2=B+D+t^2$。在 $y/\epsilon$ 固定的放大极限，$(y,\theta_3)$ 为光滑单帽，帽外有 $\epsilon\ll y\ll k\epsilon$ 的长平坦小圆区，$a\sim\epsilon$。其后 $k\epsilon\ll y\ll1$ 有 $a\sim y/k$。截断区外沿在 $y=O(\sqrt{k\delta})$，与该处 $\alpha$ 的差为 $O(k\epsilon)$。在前一匹配窗取 $y_0=\sqrt k\,\epsilon$，则
$$
\sup_{y\ge y_0} a/y=O(k^{-1/2}),\qquad
\int_{y_0}^{O(1)}\frac{a}{y}\,d\log y=O(k^{-1/2}+k^{-1}\log k).
$$
这些估计可由 $a\lesssim \epsilon+y/k$ 和上式直接积分。帽内圆纤维的 KK 连接为 $-kD\eta/(t/k+D)$。虽然该系数可达 $k$，对零圆动量的场要取共转 $r$ 连接的水平投影，其 $\eta$ 修正为 $(D-tU)/(t/k+D)$，有界。底度量额外的 $\eta^2$ 系数为 $k t D/(t/k+D)$。这些项与局域径向尺度相比受抑制。核心 $y=O(\epsilon)$ 仍需六维输入，以上小圆估计不能延拓至 $y=0$。
