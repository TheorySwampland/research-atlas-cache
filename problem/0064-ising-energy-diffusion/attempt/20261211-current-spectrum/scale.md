# 可收缩的高权重频率窗口

2026-12-12 UTC。纸面推导。结合 [增长时间的传播估计](excursion.md) 与 [局部中心极限定理](spread.md)。设 $M$ 是单个 Pauli 字 $w$ 的权重，$\sigma_w$ 为绝对位置方差的平方根，$H$ 可取 $L,L_k,K_k$。记
$$
T_M=c_0\left(\frac{\log M}{\log\log M}\right)^{1/3}
$$
（$M$ 充分大，$c_0>0$ 充分小）。对任何固定 $A<\infty$，在全部 $0\le a\le A,\ x\in\mathbb R$ 上一致有
$$
\boxed{\displaystyle
\left|\sigma_w\langle w,\mathbf1_{[x,x+a]}(H)w\rangle
-\frac{a}{\sqrt{2\pi}}e^{-x^2/(2\sigma_w^2)}\right|
\le C_A/T_M .}
\tag{1}
$$
这允许 $a\to0$ 且 $aT_M\to\infty$ 时在 $|x|\le C\sigma_w$ 内有相对误差控制，也给任意单点上 $C/(\sqrt M T_M)$ 的质量上界。这里 $M$ 不是电流记忆函数。

## 一个定量的局域误差

给定小的 $t_0>0$，取 $t_0\le|t|\le T$，$T\ge2$，令 $n=\lceil K(1+2T)^3\rceil$，$K$ 按 [远端估计](excursion.md#定理) 选取。对任意整链 Pauli 配置 $u$，若 $u_0\ne I$，则在长度 $O(n\log n)$ 的原点窗口中，任何确定的输出配置投影 $P$ 都满足
$$
\Phi_u(\mathcal U_t(P))\le1-\exp(-C n\log n).
\tag{2}
$$
记号见 [乘积态论证](spread.md#单个窗口不能确定全部输出)。

证明取 $R=\lceil K_1 n\log n\rceil$，$K_1$ 为稍后选取的大常数。若在 $[-R,R]$ 中某一目标 $w$ 的概率为 $1-\epsilon$，把 $w$ 向外任意延拓。对支撑在该区间的任一物理算子 $A$，$\|A\|_{\rm op}\le1$，有
$$
\|\alpha_t\beta_u\alpha_{-t}(A)-\beta_w(A)\|_2
\le C\epsilon^{1/4}.
\tag{3}
$$
事实上，窗口约化态与目标一维纯态的期望差，对每个收缩至多 $C\sqrt\epsilon$。可用纯化后投到目标方向与其正交补，再用 Cauchy–Schwarz 得到。取系数空间中的左乘 $A$ 和右乘 $\beta_w(A)^*$，由 [左右乘公式](spread.md#单个窗口不能确定全部输出) 得两个向量的交叉内积与 $\|A\|_2^2$ 差至多 $C\sqrt\epsilon$。两向量的范数都等于 $\|A\|_2$，即得 (3)。

特别地，对 $|l|\le R$、$B_l=X_l,Y_l,Z_l$，写 $\beta_w(B_l)=s_l B_l$，有
$$
\|\beta_u\alpha_{-t}(B_l)-s_l\alpha_{-t}(B_l)\|_2\le C\epsilon^{1/4}.
\tag{4}
$$
对 $|l|\le R/2$ 还有交换 $u,w$ 及 $t,-t$ 的版本，误差为 $C\epsilon^{1/4}+C e^{-cR}$。只须在 (3) 中取 $A=\alpha_t B_l$ 在窗口内的归一偏迹，其算子范数不超过一，迹二范数的截断误差由 [支撑速度界](speed.md#定理) 给出。这里 $R$ 远大于 $T$。

对每个 $|j|\le R/2$，在 (4) 中取 $l=j-n$、$B_l=Z_l$。若 $u_j$ 对 $Z_j,Y_j$ 的符号相反，则 [前沿分解](front.md#结论) 的 $z_n,y_n$ 在 $j$ 左侧的符号算子上近似属于不同本征空间。因此
$$
|\langle z_n,y_n\rangle|\le C\epsilon^{1/4}.
$$
只须用两个正交符号投影分解，因总向量范数一，错误分量不超过 (4) 的右边。另一方面，对 $D$ 的时间 $-2t$，[远端估计式 (1)](excursion.md#定理) 的配对下界给
$$
|\langle z_n,y_n\rangle|\ge |a_n b_n|e^{-C(1+2T)}
\ge e^{-C_1 n\log n}.
\tag{5}
$$
最后一步只用 $|t|\ge t_0$、$g\ne0$。若 $\epsilon$ 小于 (2) 中的阈值且常数取得充分大，则每个 $|j|\le R/2$ 的 $u_j$ 必为 $I$ 或 $X$。交换后的估计同样给出 $w_{-n}=I$ 或 $X$，因为这时只需在 $l=-2n$ 使用它，$K_1$ 可使指数尾远小于 (5)。

把 $u$ 在 $[-R/2,R/2]$ 之外改为 $I$，所得 $u'$ 对 $\alpha_{-t} Z_{-n}$ 及 $\alpha_{-t}Y_{-n}$ 的作用相差至多 $Ce^{-cR}$，仍用支撑速度界。又 $w_{-n}$ 对这两位字母的符号相同，故令 $B=\alpha_{-t}Z_{-n}$，有
$$
\|(\beta_{u'} D\beta_{u'}-D)B\|_2
\le C R\,\epsilon^{1/4}+C e^{-c'R}.
\tag{6}
$$
这里对 $D B=g\alpha_{-t}Y_{-n}$ 可直接用 (4)。对 $D(\beta_{u'}B-s_{-n}B)$，先保留支撑在 $[-R,R]$ 内的部分，$D$ 在该输入上的范数至多 $CR$。其余按最远占据点分层，每一层范数有指数尾，$\beta_{u'}$ 不改变支撑，乘层号再求和仍有指数尾。

如果 $u_0=X$，则 (6) 左边是 $2|h|$ 乘以 [固定时间式 (8)](front.md#排除交织) 的范数。取最右点为零的活动部分，反自伴配对给
$$
\big|\|y_n\|^2-\|x_n\|^2\big|
\le C\big(R\epsilon^{1/4}+e^{-c'R}\big)(\|x_n\|+\|y_n\|).
$$
由 [远端下界 (1)](excursion.md#定理)，$\|y_n\|\ge e^{-C_2 n\log n}$ 且 $\|x_n\|\le\|y_n\|/2$。先固定 $K_1$ 充分大，再取 (2) 中的常数充分大，产生矛盾。$u_0\ne I$ 因而不可能有这样的输出概率，证明 (2)。

## 允许增长的时间

重复 [分隔窗口的乘积证明](spread.md#同时观察线性多个窗口)。长度 $2R+1$ 的局域投影在再加 $l$ 格处截断，误差至多 $C(1+R)e^{CT-2l}$，由 [路径计数](rotation.md#局域展开) 得到。取截断半径 $R'=C_3 n\log n$、中心间距 $4R'+10$，$C_3$ 充分大。主项期望和全部增量的代价可使每个窗口的乘积因子至多 $1-\exp(-C_4 n\log n)$。具体地，在该稿求和式中将增量范数换为 $C(1+R)e^{CT-2(l-R)}$、主项上界换为 $p=1-e^{-C n\log n}/2$，使增量代价小于 $(1-p)/2$。计入可取的窗口数至少为 $M/(8R'+21)$，得绝对位置任意输出单字幅度至多
$$
C\exp\left(-M\exp(-C_5 T^3\log T)\right)\qquad (t_0\le |t|\le T).
$$
向动量和压缩空间传递时，分层代价见 [动量传递](spread.md#传到动量与投影空间)，只需将常数增大至 $Ce^{CT}$，用几何平均后仍有相同形式。于是选 $c_0>0$ 充分小，$T=T_M$ 时
$$
|\langle w,e^{itH}w\rangle|\le C e^{-c\sqrt M}
\qquad(t_0\le |t|\le T_M).
\tag{7}
$$

小时间由 [短时矩](rotation.md#在有限字上取短时矩) 及 [统一幅度上界](spread.md#定理)，有
$$
\left|\langle w,e^{itH}w\rangle-e^{-\sigma_w^2 t^2/2}\right|
\le C\big(M|t|^3+|t|^{1/2}\big)e^{-c M t^2},\qquad |t|\le t_0 .
$$
绝对位置只需第一项。动量及压缩的改动在算子范数或非零平移求和后为 $O(|t|)$，与 (3) 的高斯界取几何平均给第二项。这里所引 (3) 是 [高权重稿式 (3)](spread.md#定理)。结合 (7)，记 $\mu$ 为单字时间谱，$\gamma$ 为方差 $\sigma_w^2$ 的中心高斯测度，则
$$
\int_{-T_M}^{T_M}|\widehat\mu(t)-\widehat\gamma(t)|\,dt\le C M^{-3/4}.
\tag{8}
$$

## 去掉平滑

取积分一的非负 Schwartz 核 $K$，$\widehat K$ 支撑于 $[-1,1]$，原点附近严格正。设 $K_T(x)=T K(Tx)$，取 $T=T_M$。由 (8)，两测度卷积后的密度相差一致至多 $C M^{-3/4}$，因而均至多 $C/\sigma_w$。由 $K$ 在原点附近的下界，每个长 $1/T$ 的区间在两测度下的质量都至多 $C/(\sigma_w T)$，只需固定个数的小区间覆盖。于是对任意区间 $J$，
$$
|\mu(J)-(\mu*K_T)(J)|
\le \int K_T(y)\,\mu(J\triangle(J-y))\,dy
\le C/(\sigma_w T).
$$
因为对称差可用 $C(1+T|y|)$ 个长 $1/T$ 的区间覆盖。$\gamma$ 同理。取 $J=[x,x+a]$，对平滑后的差用 (8)，对高斯密度在区间内取左端值的误差至多 $C_A/\sigma_w^2$，即得 (1)。

还可在任一 $\eta=\eta_M>0$、$\eta T_M\to\infty$、$\eta/\sigma_w\to0$ 的窗口上得到
$$
\sigma_w\left\langle w,\frac{\eta}{\eta^2+(H-x)^2}w\right\rangle
=\sqrt{\frac\pi2}\exp\left(-\frac{x^2}{2\sigma_w^2}\right)+o(1)
$$
一致于 $x$。确实，上述区间去平滑误差对所有区间成立，将正 Abel 核按超水平区间积分，代价至多 $C/(\sigma_w\eta T_M)$。平滑密度的差乘 Abel 核积分至多 $C M^{-3/4}$。高斯卷积的结论由重标后 Poisson 核为一致近似恒等算子得到。

本篇是高权重、任意实动量下的缓慢收缩窗结论。将此处的 $\eta$ 取成 $k^2 z$ 时，适用的 $M$ 极大，且输入仍是高权重单字。原题电流只有权重二。
