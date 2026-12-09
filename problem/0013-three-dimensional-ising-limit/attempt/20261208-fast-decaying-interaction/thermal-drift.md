# 保留原键时的热漂移与累计误差

从零场三维最近邻临界自由态出发，保留全部原键。第一步在每两张相邻细平面之间加 $aP_q(u-v)$ 的铁磁键，$a>0$ 为每站一侧总强度，$P_q(z)=((1-q)/(1+q))^2 q^{\|z\|_1}$，$0<q<1$。以后可以在不同活动层加不同的正键并精确消元。以下比较取无限自由体积，磁源始终是原细格上的两枚自旋。记 $G(r)=\langle\sigma_0\sigma_{re_1}\rangle_{\rm nat}$，已知 $G(r)\leq C/r$。[原格点态界，定理 4.3 式 (22)](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf#page=14)

**结论。** 对固定首层参数，做到 $R=2^N$ 时，对数倍尺误差和换模时的原磁源误差，其绝对值总和至少为 $\log R-O_{a,q}(1)$。即使每个终止尺度 $R$ 都重新选择首层强度 $a_R$ 和尾长，仍有与尾长无关的下界
$$
\tfrac{1}{2}\log R+\tfrac{3}{2}\log\min(a_R,1)-O(1).
\tag{T1}
$$
因此这条只加正键的路线要取得 $o(\log R)$ 的累计误差，必须有 $a_R\leq R^{-1/3+o(1)}$。下面逐项给出两种误差的定义。常数仅依原最近邻模型。

## 第一层已经偏离原临界温度

令 $b=\min(a,1)$、$p=P_q(0)=((1-q)/(1+q))^2$。第一步的细图逐键支配一个有限程各向异性模型：保留全部原最近邻键，只在每条同列轴键上再加无量纲强度 $\delta=bp$。用物理耦合 $J=(1+\delta/\beta_c,1,1)$、逆温 $\beta_c$ 表示这个子模型，写 $T_0=1/\beta_c$。Aizenman–Grimmett 定理 2 假设 $d\geq2$，有限程、平移不变，且正耦合位移生成 $\mathbb Z^d$。上述子模型在整个参数段都满足。其式 (1.6) 对临界温度沿坐标方向的弱导数给出正的连续下界。在 $0\leq\delta\leq1$ 的紧段上该下界一致，积分得到 $T_c(J)\geq T_0+c\delta$。弱导数的下界可先在临界温度函数的各坐标上作光滑化，沿所取线段积分，再利用其局部 Lipschitz 连续性取极限。[Aizenman–Grimmett，定理 2 及式 (1.6)](https://www.statslab.cam.ac.uk/~grg1000/papers/jsp63-817.pdf#page=5)

子模型在原温度 $T_0$ 已进入有序相。Duminil-Copin–Tassion 的磁化下界给 $m_J^2\geq1-[T_0/T_c(J)]^2\geq c_1\delta$，其中 $m_J$ 是全正态的磁化。Raoufi 的平移不变态定理适用于此不可约平移不变的有限程铁磁模型，故符号对称的自由态是全正与全负态各半的混合。全正态中 FKG 不等式给两点至少 $m_J^2$，自由态的偶矩与全正态相同。以 $F_j(r)$ 记第一步加尾、再经过 $j$ 次后续正调键之后的原自旋两点，$F_0$ 因而是第一次加尾模型。GKS 单调性给出
$$
F_j(r)\geq F_0(r)\geq c_1 bp
\qquad(j\geq0,\ r\geq1).
\tag{T2}
$$
后续调键可有较大周期，只要在展开图中仍逐键支配该子模型。对临界温度使用严格单调性的步骤发生在第一步的有限程平移不变子模型上。[Duminil-Copin–Tassion 的有序相下界](https://arxiv.org/abs/1502.03050) · [Raoufi 的不变态分类](https://arxiv.org/abs/1710.07608)

## 尾长增大时，第一步仍留下宽窗磁响应

考虑只加一次强度 $b$ 的第一层，记其两点为 $F_b(n,z)$，其中 $n$ 为轴距，$z$ 为横向位移。写 $m(h)$ 为原临界最近邻模型在无量纲均匀正外场 $h$ 下的磁化。由 Aizenman–Barsky–Fernández 定理 1(iii)，$m(h)\geq c h^{1/3}$ 对充分小的 $h>0$ 成立。取 $h=k b^{3/2}$，常数 $k>0$ 足够小，则 $h\leq b m(h)/2$ 且 $m(h)^2\geq c' b$。[Aizenman–Barsky–Fernández，式 (1.4)](https://webspace.science.uu.nl/~ferna107/papers/_87_ABF_JSP.pdf#page=3)

记 $\Pi(b,h)$ 为加尾强度 $b$、外场 $h$ 下的单位格点对数配分和极限。以原模型的正场态作 Gibbs 变分试探态，FKG 给每条尾键两端的自旋乘积期望至少为 $m(h)^2$。每站朝上一侧的尾键总强度为 $b$，每条无向键只计一次。于是
$$
\Pi(b,0)-\Pi(0,0)\geq
\Pi(0,h)-\Pi(0,0)-h m(h)+b m(h)^2\geq b m(h)^2/2 .
$$
该步也可在有限自由盒直接用 Jensen 不等式，再取体积极限。在固定 $q<1$ 时，核可求和，跨出盒的尾键强度除以体积趋零。另一方面，在有限自由盒上沿 $b$ 积分，GKS 使每条边的二点至多为无限自由态在终点参数 $b$ 的对应二点。故
$$
\sum_{z}P_q(z)F_b(1,z)
\ \geq\ [\Pi(b,0)-\Pi(0,0)]/b
\ \geq\ c_2 b .
\tag{T3}
$$
这样不必假定压强在所选 $b$ 可微。令 $w(u)=(1-q)^2q^{u_1+u_2}\mathbf1_{\{u_1,u_2\geq0\}}$，它非负、和为一。若 $\check w(u)=w(-u)$，几何级数给 $w*\check w=P_q$，$\|w\|_2^2=p$。令 $M_k=\sum_u w(u)\sigma_{(k,u)}$ 为第 $k$ 面的原磁窗。式 (T3) 是 $\langle M_0M_1\rangle\geq c_2b$，故平移不变性与 Cauchy–Schwarz 给 $\langle M_0^2\rangle\geq c_2b$。

## 轴向传递的距离费用

在有限自由横截面 $D$、轴向长度为 $L$ 的周期柱中，令 $B=\beta_c I+bP_q|_D$。指数核的主子矩阵半正定，故 $B\geq\beta_c I$。将两层之间的权重写成高斯核 $g(s,t)=\exp[-\|s-t\|_B^2/2]$，其中 $\|v\|_B^2=v^{\mathsf T}Bv$。每层额外的 $s^{\mathsf T}Bs$ 和原面内作用合并为 $V(s)$，便完全恢复原配分和。用任意实向量序列 $h_k$ 将第 $k,k+1$ 个核改为 $g(s_k-h_k,s_{k+1}-h_{k+1})$，记新配分和为 $Z(h)$。

下面证明 $Z(h)\leq Z(0)$。高斯核有 Gram 表示 $g(x,y)=\langle\phi_x,\phi_y\rangle$，其中 $\phi_x$ 为同一归一化高斯函数在欧氏空间中的平移（取函数与 $\exp[-\|v-x\|_B^2]$ 成正比）。置 $K_h=\sum_s e^{V(s)}|\phi_{s-h}\rangle\langle\phi_{s-h}|$。它是正有限秩算子，与 $K_0$ 平移酉等价。沿周期轴把 Gram 核相乘，得 $Z(h)=\operatorname{Tr}(K_{h_0}\cdots K_{h_{L-1}})$。迹的 Hölder 不等式给绝对值至多为 $\prod_k(\operatorname{Tr}K_{h_k}^{L})^{1/L}=\operatorname{Tr}K_0^{L}=Z(0)$。

取任意横向实向量 $v$、$1\leq n<L$，指定周期增量
$$
h_{k+1}-h_k=(\mathbf1_{\{0\leq k<n\}}-n/L) B^{-1}v .
$$
它们的和为零。对实参数 $s$，$\log Z(sh)$ 在零处最大。计算二阶导数，线性随机项为 $v^{\mathsf T}(\sigma_n-\sigma_0)$，二次扣项的系数给
$$
\operatorname{Var}\big[v^{\mathsf T}(\sigma_n-\sigma_0)\big]
 \leq n(1-n/L)v^{\mathsf T}B^{-1}v
 \leq n\|v\|_2^2/\beta_c .
$$
先让 $L\to\infty$。有限横截面的正转移矩阵有唯一 Perron 态，周期柱和轴向自由柱有相同的极限。再取自由横截面趋于全平面，GKS 允许按此顺序得到无限自由态。取 $v=w|_D$，其尾部的 $\ell^1$ 范数趋零，故换极限时磁窗亦收敛。在零场均值为零，遂有 $\langle(M_n-M_0)^2\rangle\leq np/\beta_c$。

最后把磁窗传回指定原轴点。该有限柱轴向转移矩阵 $T$ 是上述高斯 Gram 矩阵与正对角因子的合成，故半正定。若 $S_u$ 为乘以 $u$ 处原自旋的算子，$\psi$ 为最大特征值 $\lambda$ 的单位正向量，则柱中 $F_b(n;u,v)=\langle S_u\psi,(T/\lambda)^nS_v\psi\rangle$。在此正型中用 Cauchy–Schwarz，送横截面到全平面后由横向平移不变性得 $F_b(n,z)\leq F_b(n,0)$。因而对后续一切只加正键的调节，
$$
F_j(n)\geq F_b(n,0)\geq\langle M_0 M_n\rangle
\geq c_2 b-\frac{np}{2\beta_c}.
\tag{T4}
$$
(T2) 读取同列尾键，(T4) 读取全部横移键的总磁响应，两者均在同一原轴距离成立。

## 逐层模型的换算与宽度一致的门槛

设 $r_j=2^j$，第 $j$ 层使用的真实模型为上述 $F_j$，定义
$$
d_j=\log\frac{F_j(r_{j+1})/F_j(r_j)}{G(r_{j+1})/G(r_j)},\qquad
s_j=\log\frac{F_{j+1}(r_{j+1})}{F_j(r_{j+1})}\geq0,\qquad
A_j=\log\frac{F_j(r_j)}{G(r_j)}.
$$
$d_j$ 是固定该层模型时的倍尺对数差，$s_j$ 是下一次调键在同一原磁源上的对数增量。于是 $A_{j+1}-A_j=d_j+s_j$。若最后一次只读源，可以取 $F_N=F_{N-1}$。累计绝对误差满足
$$
\sum_{j<N}(|d_j|+s_j)\ \geq\ \max_{0\leq j\leq N} A_j-A_0 .
\tag{T5}
$$
$0\leq A_0\leq-\log G(1)$ 与参数无关。若只用一个加尾模型一直精确消元，所有 $s_j$ 都为零。固定 $a,q$ 时，(T2) 使 $A_N\geq\log R+\log(c_1bp/C)$。若采用终止尺度依赖的参数，则单看终点已经要求 $bp\leq R^{-1+o(1)}$ 才可能有 $o(\log R)$ 的累计误差。

为证明 (T1)，对每条长度 $N$ 的轨迹单独使用其 $b,p$。只需讨论 $bR\geq1$，否则 (T1) 的右端至多为常数。取不超过 $\sqrt{bR}$ 的最大二幂 $r$，则 $\sqrt{bR}/2<r\leq R$。分两种情形。

* 若 $p\geq\beta_c c_2\sqrt{b/R}$，在 $R$ 用 (T2)，得到 $F_N(R)/G(R)\geq c b^{3/2}\sqrt R$。
* 若 $p<\beta_c c_2\sqrt{b/R}$，在上述中间二幂 $r$ 用 (T4)，有 $F_{\log_2r}(r)\geq c_2 b/2$，故同尺度之比仍至少为 $c b^{3/2}\sqrt R$。

代入 (T5) 即得结论。它排除了固定正首层强度靠拉宽横向尾来获取原场累计误差控制的方案。若削弱某些原键并重调临界温度，(T2)、(T4) 到后续模型的单调比较需要重新建立。以上误差下界并未决定原临界 $p_*$。

## 对小量调温的容许范围

考虑明确的补偿方式，把所有原最近邻无量纲键从 $\beta_c$ 减为 $\kappa=\beta_c-\tau>0$，宽尾仍加 $aP_q$。后续只加正键。固定 $a,q$，若 $\tau\leq c_3 bp$，足够小的通用 $c_3>0$ 使 (T2) 仍成立（调整其正常数）。事实上，此图支配以逆温 $\kappa$ 取物理耦合 $J=(1+bp/\beta_c,1,1)$ 的子模型。后者临界逆温至多 $\beta_c-c_4 bp$，由前述 $T_c(J)$ 的下界取倒数得到。取 $c_3<c_4/2$ 后，同一有序相磁化不等式给出 $c bp$ 的下界。因此固定宽尾要守住无界尺度，统一削弱原键的幅度至少须达到 $bp$ 的常数倍。

横向磁窗对这种削弱也可单独估计。仍以原 $\beta_c,h$ 的正场态作试探态，每站有三条原最近邻无向键，削弱导致的压强下界损失至多为 $3\tau$。零尾参照压强随 $\kappa$ 单调，所以 (T3) 的右端可取 $c_2 b-3\tau/b$。轴向梯度费用中的 $\beta_c$ 换成 $\kappa$。于是 (T4) 的右端变为 $c_2 b-3\tau/b-np/(2\kappa)$。这些比较给出补偿过小时的必要障碍，尚不能求出临界补偿量或证明按该量调节后的累计误差。

## 在待排除分支上加强必要衰减率

若已知 $G(r)\leq C_\rho r^{-\rho}$，对每个满足该上界的固定 $\rho>0$，可重选上述中间尺度。对 $bR^\rho\geq1$，取不超过 $u=(bR^\rho)^{1/(\rho+1)}$ 的最大二幂 $r$。若 $p\geq \beta_c c_2 b/u$，则 (T2) 在 $R$ 处给 $F_N(R)/G(R)\geq c_\rho b^2 R^\rho/u=c_\rho b u^\rho$。否则 (T4) 在 $r$ 处给至少同阶的比值。当 $bR^\rho<1$ 时下式的右端可用零取代。由此 (T5) 的左端有下界
$$
\frac{\rho^2}{\rho+1}\log R+
\frac{2\rho+1}{\rho+1}\log b-O_\rho(1).
\tag{T6}
$$
在 $p_*\geq3/2$ 时，每个固定的 $\rho<3/2$ 都可任意接近 $3/2$ 并适用此上界假设。若要求累计绝对误差为 $o(\log R)$，先让 $R\to\infty$，再让 $\rho\uparrow3/2$，得到 $a_R\leq R^{-9/16+o(1)}$。这个必要条件适用于无限体积、保留原键且首层在全部相邻面上加尾的轨迹。有限自由盒中一个足以传回原两点的更小强度见[式 (28)](three-plane.md#终止原距预先给定的均匀调键)。两者对应的体积规定不同。
