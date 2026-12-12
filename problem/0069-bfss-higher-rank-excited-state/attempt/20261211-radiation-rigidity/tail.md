# 全物理 SU(3) 的临界尾界

[入口](ATTEMPT.md) · atlas-69 · 2026-12-11

## 定理

对原题 $SU(3)$ 相对 Hamiltonian 的任一归一化本征向量 $H_3 u=E u$，存在统一有限常数 $C$ 使

$$
\boxed{\qquad
\int_{|X|>L}|u(X)|^2\,dX\le
\min\left\{1,C\left(\frac{1+E}{L}\right)^5\right\}
\quad (L>0).
\qquad}
\tag{1}
$$

没有角标签、宇称、子能带或阈值距离的限制。因而对每个 $0\le a<5/2$，

$$
\|\langle X\rangle^a u\|_2\le C_a(1+E)^a .
\tag{2}
$$

临界断言为 (1)，不主张 $a=5/2$ 时 (2) 成立。这份纸面证明与[分离图](chart.md)、[临界乘子](multiplier.md)合读。用到的是完整物理算子的一阶估计，未用第五阶力、散射完备性或预先的本征态矩界。

## 记号与局部化

先证 $Q u=\lambda u$，$\lambda^2=E$ 的情形。$E>0$ 时在同一能量子空间对 $Q$ 的正负号正交分解，最后用平方和的两倍估计即可。$E=0$ 时 $Q u=0$。以下令 $P=1+E$，$S$ 为外区起点，充分大于 $P$ 的固定倍数。$R$ 为二进环带尺度，$n_R$ 为稍大物理环带上的 $u$ 范数。所有下文的环带均满足 $R\gtrsim S$，起点的倍数最后一次性选定。

记 $g=g_{S,L}$，$v=\nabla g$，$H_v=Dv$，在三单体图使用[所构造的函数](multiplier.md)，二分图使用其宏观限制 $q=c_0 |y|$。取

$$
F_R=R^5(1+R/L)^{-7},\qquad \epsilon_R=\sqrt{P/R}.
$$

单个图的慢算子记作 $K=\mathcal S^2$。在三单体图 $K=-(\Delta_x+\Delta_y)/2$，在二分图 $K=H_2-\Delta_y/2$。$v$ 在二分图只有 $y$ 分量。相应真空收缩为 $f$，在有效区域内

$$
(\mathcal S-\lambda)f=e,\qquad \|e\|_R\lesssim R^{-5/2} n_R .
\tag{3}
$$

将二分与三体的交接支撑置于 $q=c_0 r$、$W=s^{-9/2}W_y$ 的严格内部，$r=|y|,s=|x|$。每条二分选由一降到零的光滑 $\theta(s/r)$，交接比值介于两个固定正数之间。三体权为 $1-\sum\theta$。各权均非负，且 $|\nabla\theta_i|\le C\sqrt{\theta_i}/R$，二阶以上导数有通常的 $R^{-j}$ 界。例如用正弦余弦平方截断即可。二分图中 $s$ 取子主轴长度。在交接范围内远离可对角化子元组的地方，可将 $s$ 平滑接到 $|B|$，保持上述界。具体可按 $|B|$ 归一，在主奇异值分离的固定角域内插值；只有子法宽大于固定常数的区域出现差异，因[分离图 (4)](chart.md)可按任意次小量处理。深二分处权恒为一，子原点附近无需定义主轴。

为每个图使用对称算子

$$
A_{\theta v}=\tfrac12\big((\theta v)\cdot p+p\cdot(\theta v)\big),
\qquad p=-i\nabla.
$$

入场的截断已写入 $v$。它没有作用在 $u$ 上，因而无须将 $O(S^{-1})$ 的内截断源乘以增长的电流。分片也放在向量场内，下面保留其全部导数。

## 正量

在每个环带记

$$
D_R=\sum_i\int_R\theta_i
  |\nabla f_i-f_i\nabla\log W_i|_{H_{v_i}}^2 .
\tag{4}
$$

下标 $R$ 代表以非负光滑二进单位分解计入积分，$W_i$ 在二分取 $W_y$。二分的梯度在该式中只用 $y$，对完整子空间积分。$\widetilde D_R$ 表示有限个相邻环带之和，允许固定尺度比较引入的有限扩展，故 $\sum\widetilde D_R\le C\sum D_R$。以下局部估计中必要时将 $n_R$ 也取在更大的固定物理环带。由 $|\nabla\log W|\lesssim R^{-1}$（三体图只到固定正比例交接），以及[乘子 (11)](multiplier.md)，

$$
\left(\sum_i\int_R\theta_i|\nabla f_i|_{H_{v_i}}^2\right)^{1/2}
\lesssim \widetilde D_R^{1/2}+F_R^{1/2} n_R=:\mathcal L_R .
\tag{5}
$$

在交接处把三体图的 $y$ 动能去掉分片权也有

$$
R\sqrt{F_R}\|\sqrt{\zeta}\,\partial_y f_0\|_{R,\rm joint}
\lesssim\mathcal L_R .
\tag{6}
$$

确实 $D_yv\ge c R^2 F_R\zeta I$，$\zeta=\zeta(q/S)$。对三体权那部分用 (5)，对二分权那部分用 $f_0=f_s-d$，其中 $f_s=J^*f_b$，$J$ 是与 $y$ 无关的子真空嵌入，$\|\partial_y d\|_R\lesssim \epsilon_R R^{-1}n_R$。$J$ 的法支撑上二分权为同一 $\theta$，于是也由 (5) 控制。这一步不要求交接处的内变量动能严格为正。

## 电流上界

对于每个紧支撑测试向量场，$K-\lambda^2=(\mathcal S+\lambda)(\mathcal S-\lambda)$ 给出

$$
|\langle f,i[K,A_{\theta v}]f\rangle|
\le 2\|e\|\big(2|\lambda|\|A_{\theta v} f\|
 +\|[\mathcal S,A_{\theta v}]f\|\big).
\tag{7}
$$

更准确地说，右边可取同一积分中两因子的点态范数乘积再积分。先将 $\mathcal S+\lambda$ 移到测试场一侧，$\langle e,A_{\theta v}e\rangle$ 实，因而该项整体消失；余下项再按环带分开估计。所有计算先对有限外截断成立，局部光滑性足以分部积分。子势和子 Yukawa 在二分图中与 $A_{\theta v}$ 对易，慢超荷的乘法部分亦然。

由 (11) 的 $vv^{\mathsf T}\le C R^4F_R H_v$、$H_v^2\le C R^2 F_R H_v$ 及分片导数界，

$$
\begin{aligned}
\|A_{\theta v} f\|_R&\lesssim R^2\sqrt{F_R}\,\mathcal L_R+R^2 F_R n_R,\\
\|[\mathcal S,A_{\theta v}] f\|_R&\lesssim
R\sqrt{F_R}\,\mathcal L_R+R F_R n_R .
\end{aligned}
\tag{8}
$$

这里 $\partial\theta$ 乘在 $v\cdot\nabla f$ 上，只需其本来方向的一阶导数。零阶部分由至二阶向量场导数界给出。故用 (3)、(5)、(7)，电流绝对值总和对任意 $\nu>0$ 满足

$$
\sum_i|\langle f_i,i[K_i,A_{\theta_i v_i}]f_i\rangle|
\le \nu\sum_R\widetilde D_R+
C_\nu\sum_{R\gtrsim S} F_R\epsilon_R n_R^2 .
\tag{9}
$$

这里 $R\gtrsim S$ 且 $S\gg P$，所以 $\epsilon_R\le1$。注意 (8) 中没有把所有导数都以 $\sqrt E$ 粗估。

## 电流下界与交接

每个图上精确分解如下，内积取第一项反线性。$K$ 的内部乘法势虽不一定为标量，但与实分片对易。

$$
\begin{aligned}
\langle f,i[K,A_{\theta v}] f\rangle
={}&\int\theta\left(|\nabla f|_{H_v}^2
        -\tfrac14\Delta\operatorname{div}v\,|f|^2\right)\\
&-\tfrac12\int\operatorname{div}(H_v\nabla\theta)|f|^2
+\Re\langle i[K,\theta] f,A_v f\rangle .
\end{aligned}
\tag{10}
$$

这是 $A_{\theta v}=\{\theta,A_v\}/2$ 及对称动能乘积法则。第一行用[乘子 (12)](multiplier.md)配方，给出 (4)、标量余量和另一个分片项 $-\nabla\theta\cdot H_v\nabla\log W$。所有分片项只在严格平坦区出现，故 $v=v_y$ 且 $H_v$ 只有外块。接下来证明每条交接区的全部额外项合计至多为

$$
\nu\sum_R\widetilde D_R+
C_\nu\sum_{R\gtrsim S} F_R\epsilon_R n_R^2
\tag{11}
$$

的绝对值。关键在于先对相反符号求和。

### 内快补场

用 $B_\theta=i[K_b,\theta]$，$B_\theta^0=i[K_0,\theta]$。在内法管上有精确的径向公式

$$
B_\theta J=J B_\theta^0-i\theta_s\,\partial_s J,\qquad
J^*(\partial_s J)=0,\qquad \|\theta_s\partial_s J\|\lesssim R^{-2}.
\tag{12}
$$

这里 $\partial_s J$ 只微分法向纤维单位截面。证明如下。主轴长度 $s$ 是 $9\times3$ 实矩阵的最大奇异值，其 Cartesian 梯度等于左右主奇异向量的外积。子规范代表中写 $B=xT+Z$，$Z$ 的两条实根向量都垂直 $x$，$T$ 为单位主色。沿 $s$ 改变 $x=s\hat x$，法标架和规范标架均可固定，速度 $\hat x T$ 正是该梯度。将 Lie 导数连同半散度一起平展，便得到平测度 $dx\,dz$ 上速度 $\theta_s\partial_s+\nabla_y\theta\cdot\nabla_y$ 的对称一阶算子，没有额外密度漂移。快 Gaussian 归一且实，快费米线仅依赖 $\hat x$，故有 (12)。不在该管内的交接误差用 (4) 的例外集估计，支持处理如上。

以 $f_b=Jf_s+g$ 展开 (10)。$A_v$ 在交接处与 $J$ 及其投影对易。零阶分片项在 $J$ 上等于三体的同一项，$g$ 部分至多 $C F_R R^{-3}n_R^2$。在最后一项，两个保留输入由 (12) 给出精确的 $B_\theta^0$ 表达式。对于补场，

$$
\begin{aligned}
\|B_\theta g\|_R&\lesssim R^{-2}n_R,&
\|A_vg\|_R&\lesssim F_R R^{3/2}\sqrt P\,n_R,\\
\|J^* B_\theta g\|_R&\lesssim R^{-2}\|g\|_R,&
\|A_v f_s\|_R&\lesssim F_R R^3\sqrt P\,n_R .
\end{aligned}
$$

第三式由 (12) 取伴随，利用正交性。第二式使用[分离图 (13)](chart.md) 对 $y$ 导数的加强。于是补场自配对及两个交叉项都至多 $C F_R\epsilon_R n_R^2$。完整子空间尚在，未切除任何激发或连续子态。

### 同一三体坐标上的差

三体权与二分权的导数互为相反数，零阶分片项中 $H_v\nabla\log W$ 也完全相同。若把 $f_s$ 换成 $f_0$，全部分片项相消。下面估计实际差 $d=f_s-f_0$。零阶项、任一只含一个导数的项及 $d$ 与自身的项由[分离图 (1)–(2)](chart.md)直接给出 $C F_R\epsilon_R n_R^2$，因为有 $k=0,1,2$ 个导数的项系数相应为 $O(F_R R^k)$。

双导数交叉项中，若 $f_0$ 上是宏观 $y$ 导数，用 (6) 及 $\|\nabla d\|\lesssim\epsilon_R R^{-1}n_R$。所得上界为 $C\epsilon_R\sqrt{F_R}\,\mathcal L_R n_R$。唯一需要换序的类型是

$$
\int c_{ij}(\partial_{x_i} f_0)^*(\partial_{y_j}d),
\qquad
|c_{ij}|\le C R^2F_R\,\zeta,\quad |\nabla c_{ij}|\le C RF_R .
$$

将 $y_j$ 分部积分，再将 $x_i$ 分部积分。两导数项变成 $\int c_{ij}(\partial_{y_j}f_0)^*(\partial_{x_i}d)$，已被前述估计覆盖。任一导数落在系数上时，只须用 $C R F_R\sqrt P\,n_R\|d\|\lesssim F_R\epsilon_R n_R^2$。可先插光滑环带及局部角片的单位分解，其导数也满足同一预算。这样处理了退化 Hessian 上的交接，不需要在此处另加一个正的内部动能。用 Young 不等式即得 (11)。

## 外截断极限

固定 $S,L$ 后，$|v|\le C_L R$，$|\nabla^j v|\le C_{L,j} R^{1-j}$。先将每个 $A_{\theta v}$ 的向量场乘 $q/T$ 的光滑截断，等于一到 $q=T$，在 $2T$ 外为零。$q$ 在二分图只依赖 $y$，三体图与二分图交接时也如此。固定 $E$，由 (1) 的图估计（见[分离图](chart.md)）及 $\sum n_R^2<\infty$，整个三体梯度与二分的 $y$ 梯度在使用区域平方可积。二分交接处唯一用到的内部导数是沿 $\nabla_B\theta$，除去例外集后是 $\partial_s$。它在 $Jf_s$ 上由 $\partial_s J=O(R^{-1})$ 和 $\nabla f_s$ 的界控制，在 $g$ 上用 (2) 的图估计。例外集上的导数可按任意次衰减。因此即便在二分图中，(10) 的二次型也只用局部可求和的导数。由此所有新增的外截断导数项均由 $C_{E,L}\sum_{R\asymp T} n_R^2$ 控制，趋于零。式 (7) 中零阶势与外截断对易，(8) 的导数估计在远端用同样线性增长及 (3) 直接通过极限。推导 (9)–(11) 时可以先取这个极限再配方；无需对带外截断的新 Hessian 声称非负。内端 $q\le S$ 恒无电流，慢图的所有人工侧边都在分片支撑之外。

## 闭合

取 $\nu$ 足够小吸收 (9)、(11) 中的有限个相邻环带和。由 (10)、[标量余量 (1)–(2)](multiplier.md)，起始壳的零阶损失至多为 $C S^5\|u\|^2$，其余得到

$$
\sum_i\int_{q_i\ge2S}\theta_i
  \rho_i^5 h(\rho_i)j(\rho_i)|f_i|^2
\le C S^5\|u\|^2+
 C\sum_{R\gtrsim S}F_R\epsilon_R n_R^2.
\tag{13}
$$

$\rho_i$ 是图的宏观半径。取 $L$ 为充分大于 $S$ 固定倍数的二进数。半径 $\asymp L$ 时 $h,j$ 都有正下界。[分离图 (16)](chart.md) 给出真实质量 $a_L=\|\mathbf1_{L\le |X|<2L}u\|^2$ 的估计

$$
L^5 a_L\le C S^5\|u\|^2+
 C\sum_{R\gtrsim S} F_R\epsilon_R n_R^2 .
\tag{14}
$$

补场损失 $C L^5 L^{-3} n_L^2$ 已由和式吸收。较小 $L$ 只需增大第一项的常数。

这里可以直接取临界上确界，无须调用任一次临界本征态矩定理。对 $D\ge1$ 定义

$$
X_D=\sup_{L\in2^{\mathbb Z},\,L\ge1}\frac{L^5 a_L}{(1+L/D)^6}.
$$

$X_D$ 有限。取 $S$ 使所有求和中的扩展环带下界至少为一，则 $n_R^2\le C X_D R^{-5}(1+R/D)^6$。用 $(1+R/D)/(1+L/D)\le\max(1,R/L)$，将 (14) 除以 $(1+L/D)^6$ 后得

$$
\begin{aligned}
X_D&\le C S^5\|u\|^2+
 C X_D\sup_L\sum_{R\gtrsim S}
 (1+R/L)^{-7}\max(1,R/L)^6\sqrt{P/R}\\
&\le C S^5\|u\|^2+C' X_D\sqrt{P/S}.
\end{aligned}
$$

所有和均为二进环带和，式中常数在选择 $S/P$ 前已固定。取 $S=C_* P$ 且 $C_*$ 足够大，吸收最后一项，令 $D\to\infty$，得 $a_L\le C P^5 L^{-5}\|u\|^2$。在外侧对 $L$ 作几何求和即得 (1)，再对 $2a<5$ 作分层积分得 (2)。

## 结论的边界

* 该界给出与能量无关的固定质量比例，取半径为 $C_0(1+E)$ 即可。把 $C_0$ 增大可使比例任意接近一。界适用于同能量任意线性组合，未将其提升成整个能窗的算子范数估计。
* 自由九维零动量外解 $r^{-7}$ 具有恰为 $L^{-5}$ 阶的外部平方质量。这里没有断言原题一定出现非零单极。也没有从此尾界推出高能本征向量存在或不存在。
* 上述临界构造只为三阶矩阵模型闭合。一般秩的多重碰撞交叠需要更多交接证明。
