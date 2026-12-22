# 历史最低能量、子块阈值与普通膨胀

`atlas-70` 本次纸面推导，待独立复核。结论按下列论文输入成立。最重要的两个尺度是历史最低能量与所有正子块阈值的间距，以及能保证正交换子估计的谱窗宽度。前者有显式下界，后者目前只有固定秩控制。二者不能混用。

## 结论

写 $P_n=\sigma_{\rm p}(h_n)\cap(0,\infty)$，$e_n=\inf P_n$，空集取 $+\infty$。秩一的内部能量为零。下文称精确 $L^2$ 本征值为原子，至少含两个非空块的分拆为真分拆。若[原题](../../problem.md)有正答，则对每个 $0<\kappa<1$ 都能取出无穷多个新秩 $n$ 满足

\[
 0<e_n\in P_n,\qquad ne_n=O(1),\qquad
 e_m\ge(n/m)^\kappa e_n\quad(1\le m<n).
 \tag{1}
\]

这里的新秩可以不同于原证据秩。$ne_n$ 允许趋零。若 $\liminf ne_n>0$，可在 (1) 取到原题要求的正极限子列。若 $\liminf ne_n=0$，可取 $\kappa=1$ 的下降记录，其质量平方趋零。

在 (1) 的秩上，令 $E=e_n$，$q=\sqrt E$。任一真分拆 $\pi$ 的最大块为 $m_*$，则每个正内部原子和 $t$ 满足

\[
 t-E\ \ge\ E[(n/m_*)^\kappa-1]
 \ \ge\ \kappa (n-m_*)E/n.
 \tag{2}
\]

对每个真分拆，考虑保留完整内部空间与自由相对中心的产品算符 $h_\pi=\sum_{b\in\pi}h_{|b|}-\Delta_z/2$，取它的一个超荷 $Q_\pi$。中心坐标采用迹度量的正交 Jacobi 坐标。$r$ 是产品全部物理坐标的欧氏范数，$A=-i(X\cdot\nabla+\dim(X)/2)$ 是普通膨胀生成元。则能量 $E$ 附近

\[
 \lim_{\Delta\downarrow0}
 \big\|P_{\pi,\Delta}
 \left(i[h_\pi,A]-2E\right)P_{\pi,\Delta}\big\|=0,\qquad
 P_{\pi,\Delta}=\mathbf1_{\{|h_\pi-E|\le\Delta\}} .
 \tag{3}
\]

这是压缩后的弱交换子。对任意 $\epsilon>0$，存在 $0<\delta_n(q,\epsilon)<q$，使全部真分拆、两种符号和 $f=(Q_\pi\mp q)u$ 均满足

\[
 \boxed{\ \|u\|\ \le\ (2\sqrt2+\epsilon)\|r f\|
       +C_\epsilon\delta_n(q,\epsilon)^{-1}\|f\|,\quad
       u\in D(Q_\pi),\ \ rf\in L^2.\ }
 \tag{4}
\]

$C_\epsilon$ 与秩无关。把全部真分拆一起考虑时，首项的常数渐近最优。式 (3)–(4) 对单个原算符在 $E$ 的整个本征空间的正交补也成立，其中 $P_{\pi,\Delta}$ 相应去掉整个本征空间。这里必须保持原半径乘子的位置，不能在 $r$ 与 $f$ 之间插入非局域投影。若把实际母态变换到产品空间，则 (4) 的 $f$ 必须包含变换产生的所有余项。

## 所用输入

* [Qi，arXiv:2611.31649v1，附录 A.1–A.3](https://arxiv.org/html/2611.31649v1#A1) 的有限秩切片、快真空及 $H$ 的局部形式估计。下文明确写出所用的不等式。这里不需要对波算子求导，也不需把散射坐标半径与物理半径等同。
* [OpenAI，阈值稿，固定版本 `231fff3d`](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/build/manuscript/sections) 第 2 节的超荷代数和域。只在趋零的论证中用第 5、6 节的修正检验提升、真分层轮廓、碰撞去除与中间尺度估计，采用其低秩假设在各有限秩成立的论文结论。以上三节的源码已与旧单元的 `adc7f124` 副本逐篇对过 SHA-256，相同。本文未独立认证这些论文。
* [旧单元](https://github.com/TheorySwampland/bfss-matrix-model/tree/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-finite-mass-point-spectrum/work) 的 `physical-virial-domain.md`、`stopped-wavelength-escape.md`、`physical-charge-form-envelope.md`、`fixed-rank-curvature-induction.md` 已有弱形式、波长逃逸、形式包络及固定秩点谱间隙的推导。下文复用这些思路，用上述论文局部估计给出所需的单层证明，不把旧稿的全低能区压缩或跨秩常数当作前提。本文的相对窄窗结论只涉及收缩到单个能量的谱窗。

## 普通膨胀的定义域

固定实单位旋量。各秩及其产品算符取 $Q=-i\sigma\cdot\nabla+M$，$Q^2=h$，$M$ 是超荷中二次的矩阵乘子，$Y=\sigma\cdot X$。所有乘积取分次张量积。归一化为 $Y^2=r^2/2$、$M^2=V$，$V$ 是玻色四次势。$\{Y,M\}=0$，因为三指标反对称实伽马乘积为斜对称，重复指标的颜色迹为零。因此物理紧支撑光滑核上有

\[
 \{Q,Y\}=A,\qquad i[h,Y]=i[Q,A]=Q-3M .
 \tag{5}
\]

下文用 $\mathfrak m$ 表示 $M$ 的带符号形式。记 $\mathfrak c[u]=\operatorname{Re}\mathfrak m[Qu,u]$，定义在 $D(h)$ 上。普通膨胀的弱哈密顿交换子按紧支撑核上的恒等式延拓为 $2h-6\mathfrak c$。以下给出延拓和所需的局部比较。

### 单壳比较

除非明确声明，以下常数可依固定秩和有限个切片的裕量。大壳层 $|X|\asymp R$ 上按 Qi (A.1)–(A.6) 作有限个有缓冲的分区，中心间隙 $\gtrsim R$，内部坐标 $U$ 和横向坐标 $W$ 的模小于小常数乘 $R$。余区 $V\gtrsim R^4$。分区取规范不变的实平方分割，一阶导数 $O(R^{-1})$，由单位球面上的有限盖缩放得到。等大块的标号先取互不相交的置换胞，再按有限群等距对称化。每个正规切片去掉雅可比半密度，取 Qi 的归一化截断快真空列 $J$。慢变量记作 $\xi=(U,z)$，对应的产品写作 $h_s,Q_s,M_s$。对支撑在切片内的 $u$ 写

\[
 u=Jv+w,\qquad J^*w=0,\quad
 a=\|Q_s v\|,\quad b^2=\|Qw\|^2+C\|w\|^2,\quad G=\|v\|+a.
\]

$v$ 延零到整个慢空间。用到的论文形式估计为

\[
\begin{aligned}
 |\|QJv\|^2-a^2|&\lesssim R^{-2}G^2,\\
 |\langle QJv,Qw\rangle|&\lesssim R^{-1}G b,\\
 \|\nabla_{\xi,W} w\|+
 \|\sqrt{V_{\rm ret}}w\|+R\||W|w\|+\sqrt R\|w\|
 &\lesssim b .
\end{aligned}
\tag{6}
\]

分别见 Qi (A.15)–(A.16)、(A.17)–(A.19) 和 (A.17) 前的补空间强制性。普通慢方向导数与横向框架的协变导数之差至多为 $C|W|R^{-1}|\partial_W w|$。慢方向有 $\|\nabla_\xi v\|\lesssim a+\sqrt R\|v\|$，因为内部费米势的负部至多为 $CR$。特别地，吸收交叉项后

\[
 a+b\lesssim \|Qu\|+R^{-1}\|u\| .
 \tag{7}
\]

还需两个一阶比较，

\[
 \|(J^*QJ-Q_s)v\|\lesssim R^{-1}G,\qquad
 |\mathfrak m[u]-\mathfrak m_s[v]|
       \lesssim R^{-1}\|v\|^2+b\|u\|.
 \tag{8}
\]

为说明第一式，把 Qi (A.5) 中的实际一阶余切分量与相应的克利福德系数相乘。$J$ 的各快费米根宇称固定，单个快费米子在该线上压缩为零。于是横向导数和纵向项 $\ell$ 中不含遗漏规范作用 $\mathsf G$ 的快分量在压缩时消失。$\ell$ 的 $\mathsf G$ 项带 $O(R^{-1})$ 逆矩阵，$\mathsf G$ 在固定秩有界。慢分量 $d_\xi$ 的真空导数、框架和半密度贡献为 $O(R^{-1})$，由 (A.6)–(A.7) 的有隙缩放与高斯矩得到。具体地 $\||W|^j J\|_{\rm fib}=O(R^{-j/2})$，换成 $\partial_W J$ 或 $\partial_\xi J$ 时分别多乘 $R^{1/2}$ 或 $R^{-1}$，规范选择如 (A.12)。慢分量中的修正 $E_{\rm sl}^{T}\ell$ 用 (A.3)–(A.5) 的 $E_{\rm sl}=O(|W|/R)$、$B=O(R)$、$C_{\rm sl}=O(W)$ 估计，范数至多为 $O(R^{-1})\|v\|+O(R^{-3})\|\nabla_\xi v\|$。二次乘子的线性横向项为快奇项，二次横向均值为 $O(R^{-1})$。最后 $\|Mw\|=\|\sqrt V w\|\lesssim b$ 来自 $\sqrt V\lesssim\sqrt{V_{\rm ret}}+R|W|$，得第二式。

对有界的实 $p$，展开 $\|(Q-p)u\|^2$。对角快真空误差由 (6)、(8) 控制在 $C(R^{-2}+|p|/R)G^2$ 内，交叉项至多为 $C(R^{-1}+|p|/\sqrt R)G b$。补空间因 $\|w\|\lesssim b/\sqrt R$ 保留固定比例的 $b^2$。用 $G\le(1+|p|)\|u\|+\|(Q_s-p)v\|$ 吸收，得到

\[
 \|(Q_s-p)v\|+b
 \lesssim \|(Q-p)u\|+(R^{-1}+\sqrt{|p|/R})\|u\|.
 \tag{9}
\]

余区直接有 $\|u\|\lesssim R^{-2}\|Qu\|$、$\|Mu\|\lesssim\|Qu\|$。这些比较先对局部紧支撑核成立，再由 (7) 与闭性延拓。对不同切片及不同壳层采用直和，未交换不同分拆的投影。

### 弱形式

按秩归纳得到以下两式，$S\ge1$，

\[
 \|A u\|\lesssim \|u\|+S\|Qu\|
       \quad (\operatorname{supp}u\subset\{r\le S\}),\qquad
 |\mathfrak m[u]|\lesssim \|Qu\|^2+\|Qu\|\|u\|.
 \tag{10}
\]

先证第一式。在切片上径向伸缩使 $\xi,W$ 同比伸缩，角框架不变。雅可比齐次，故半密度变换后的生成元是两组普通膨胀之和。高斯精度随伸缩一次齐次，所占费米投影零次齐次，截断尾指数小，故 $\|AJv-JA_s v\|\lesssim\|v\|$。由子块假设和自由中心的直接估计，$\|A_s v\|\lesssim\|v\|+Ra$。另有 $\|Aw\|\lesssim Rb$。结合 (7)，单壳代价为 $C(\|u\|+R\|Qu\|)$。在余区及固定球内可直接用动能估计。作二进壳的平方分割相加，因 $[A,\chi]=O(1)$、$[Q,\chi]=O(R^{-1})$，即得第一式。

再对单位紧支撑核向量置 $d=\|Qu\|$，选 $L=\max\{L_0,d^{-1}\}$，$L_0$ 为固定大半径。$d=0$ 可用任意大 $L$ 后取极限。对 $r\lesssim L$ 的内截断 $u_0$ 用 (5) 与第一式，得到

\[
 3|\mathfrak m[u_0]|
 \le \|Qu_0\|(\|u_0\|+2\|Au_0\|)
 \lesssim (d+L^{-1})(1+Ld).
\]

外壳按 (7)–(8) 归纳。所有局部化向量的 $Q$ 范数的平方和为 $O(d^2+L^{-2})$，故 $a,b$ 的平方和也有该界。子块的奇形式带有旁观因子的宇称算符，按此宇称分解后可用子块归纳假设，再按柯西不等式求和，给出 $O(d^2+L^{-2}+d+L^{-1})$，余区满足同一界。至此 (10) 得证。两式的秩一起点均为自由坐标或平凡内部空间。

对任意 $s\ge1$，第二式蕴含正负两侧由 $C[(1+s)\|Qu\|^2+s^{-1}\|u\|^2]$ 控制。取此正形式的柯西界，再对 $s$ 优化，得到

\[
 |\mathfrak m[u,v]|\lesssim
 \|Qu\|\|Qv\|+\|Qu\|\|v\|+\|u\|\|Qv\|.
 \tag{11}
\]

例如取 $s=\max\{1,(\|u\|\|v\|/(\|Qu\|\|Qv\|))^{1/2}\}$，分母为零时取极限。由此 $\mathfrak m$ 连续延拓到 $D(Q)$，$\mathfrak c$ 连续延拓到 $D(h)$。这不要求在图域上有 $Mu\in L^2$。乘子分区恒等式及局部的 (8) 亦可按图范数延拓，壳尾由 (7)、(11) 控制。产品的 (10)–(11) 由有限求和成立。

若 $Qu=p u$，以半径 $L$ 截断 $\chi_L$ 代入 (5) 的 $Q$ 交换子。局部椭圆性允许在紧支撑上计算。由于

\[
 \|(Q-p)\chi_Lu\|\lesssim L^{-1}\|\mathbf1_{\{r>L\}}u\|,
 \qquad
 \|A\chi_Lu\|\lesssim (1+L|p|)\|u\|,
\]

可送 $L\to\infty$ 得 $\mathfrak m[u]=p\|u\|^2/3$。因此整个能量 $e$ 的本征空间上 $\mathfrak c=e/3$ 乘恒等算符，正负超荷的交叉项相消。

## 固定正能量的阈值公式

设 $\mathcal T_m$ 是真分拆的原子能量和集合，$\mathcal F_m=\mathcal T_m\cup\{0\}\cup P_m$，$\mathcal F_1=\{0\}$。任意零能量可用若干单体补足。把一个真分拆下各块的 $\mathcal F$ 相加，再并遍分拆，恰为 $\mathcal T_m$。这只是能量集合恒等式。写

\[
 \tau_m(x)=\max(\mathcal F_m\cap[0,x]),\qquad
 \tau_m^\circ(x)=\max(\mathcal T_m\cap[0,x])\quad (m\ge2).
\]

下面同时证明集合闭性与如下断言。对任意 $x>0$，取任意趋于零的窗宽 $\Delta_j$ 和单位向量 $u_j\in\mathbf1_{\{|h_m-x|\le\Delta_j\}}\mathcal H_m$，则

\[
 0\le\liminf_j\mathfrak c_m[u_j]\le
 \limsup_j\mathfrak c_m[u_j]\le \tau_m(x)/3 .
 \tag{12}
\]

若 $u_j\rightharpoonup0$，上界改成 $\tau_m^\circ(x)/3$。在真分拆产品上，即使没有弱零条件，上界也可取 $\tau_m^\circ(x)/3$。

### 归纳

秩一平凡。假定所有子秩已得结论。非负闭集的有限和在这里是闭的，因为总和有界则每项有界。故 $\mathcal T_m$ 闭。产品上有

\[
 \mathfrak c_s=\sum_{b\in\pi}\mathfrak c_{|b|}.
 \tag{13}
\]

不同块的奇项和自由中心的交叉反对易，先在张量核上计算再按 (11) 延拓。对某一块，把其余能量谱分解，该块就处在中心 $y=x-\sum_{\rm rest} e_i$、宽度 $\Delta_j$ 的窗中。这里其余能量包括中心动能。

给定 $\eta>0$，在 $0\le y\le x$ 上，足够窄的窗统一给出子块下界 $-\eta$、上界 $\tau_{|b|}(y+\eta)/3+\eta$。否则取违例窗中心收敛子列，在极限中心用归纳假设反驳。极限中心为零时由 (11) 得 $\mathfrak c=O(y+\Delta_j)$。负中心的非空窗只需此零能估计。各子块界均为联合谱上的标量函数，虽按不同因子纤维化，仍可相加。在联合谱上 $e_b\le y+\Delta_j$ 且 $y\le e_b+\Delta_j$，故把每个 $\tau_{|b|}(\max(y,0)+\eta)$ 相加，总和属于 $\mathcal T_m$，至多为 $x+\Delta_j+|\pi|(\eta+\Delta_j)$。先送 $j\to\infty$ 再送 $\eta\downarrow0$，用闭性即得产品版 (12)。

设 $p=\pm\sqrt x$。在 $Q$ 的 $p$ 缩窗上，(11) 给 $\mathfrak c[u]=p\mathfrak m[u]+o(1)$。反之，若在两个带符号的窗上分别控制 $p\mathfrak m$，则 $h$ 窗上有同一界。因为把 $u=u_++u_-$ 按两个符号分开时，交叉项的主系数为 $p+(-p)=0$，剩余用 (11) 控制。因此产品上对 $p\mathfrak m_s$ 有 (12) 的真分拆界。这一形式结论还适用于有界向量列 $\|(Q_s-p)v_j\|\to0$，上界乘以 $\|v_j\|^2$ 并加 $o(1)$。只需投影到宽度远大于残差且趋零的窗，丢掉的部分图范数趋零。论证对同种产品任意直和不变。

现取单秩 $Q_m$ 的 $p$ 缩窗中的弱零序列。固定球内范数由局部椭圆性、Rellich 紧性趋零。故可取充分缓慢增长的内截断半径 $L_j\to\infty$ 使内截断范数趋零。内截断的 $Q$ 范数也趋零，由 (10) 其形式贡献消失。外区按二进壳和切片分割，所有新残差的平方和开根至多为原残差加 $O(L_j^{-1})$。式 (9) 给出 $b$ 及产品残差的直和范数趋零，余区范数也趋零。由 (8)，$\mathfrak m_m$ 等于所有 $\mathfrak m_s$ 之和加 $o(1)$。故得弱零上界与下界。

若有不同本征值趋向 $x\notin\mathcal T_m$，或该处本征空间无限维，可取弱零的正交本征向量并按超荷符号分解。这与本征态 $\mathfrak c\to x/3$ 和 $\tau_m^\circ(x)<x$ 矛盾。因此 $\mathcal F_m$ 闭，阈值外局部有限、重数有限。对一般序列取弱收敛子列，弱极限在 $x$ 原子中，减去后应用弱零结论。交叉项由图弱收敛消失，得到 (12)，完成归纳。若预先去掉整个 $x$ 原子，弱极限自动为零。由此已得 (3)。

### 端点

上界可由每个 $t\in\mathcal T_m\cap[0,x]$ 的分拆在原空间中实现相应的极限值 $t/3$。取该分拆内部原子，另取中心动量 $\zeta$ 使 $|\zeta|^2/2=x-t$。在各原子内部保持能量固定，把有限个选定向量及其超荷和宇称像张成的空间保留下来。产品超荷符号 $Q_s(\zeta)$ 在此分次空间上平方为 $x$，两种符号由宇称配对。取 $p=\sqrt x$ 的单位极化。由 (13) 与内部原子恒等式，这个极化的 $p\mathfrak m_s$ 值为 $t/3$。

将内部因子在超荷图范数下用紧支撑核逼近，中心用带平面波 $e^{i\zeta\cdot z}$ 的光滑单位包，宽度 $L\to\infty$，包心放在距离、各对间距均为 $R$ 量级的正则位置。即使 $\zeta=0$ 也可这样选择。固定内部逼近与 $L$，先送 $R\to\infty$，在无交的标号胞作归一化对称插入 $Jv$。由 (6)、(8) 展开平方，$\|QJv-JQ_s v\|\to0$，且 $\mathfrak m[Jv]-\mathfrak m_s[v]\to0$。再送 $L\to\infty$ 与内部逼近误差趋零，得到支撑逃逸的有符号准模。投影到缓慢收缩的超荷窗不改变极限，理由同上。取 $t=0$ 全单体给出下界端点。若 $x$ 自身是原子，全窗上界由原子实现。于是弱零数列的普通膨胀交换子下端精确为 $2(x-\tau_m^\circ(x))$，全窗为 $2(x-\tau_m(x))$。

## 趋零时的相对窄窗

固定秩，$q_j\downarrow0$，取单位向量 $u_j$ 满足

\[
 u_j\in\mathbf1_{\{|h_m-q_j^2|\le o(q_j^2)\}}\mathcal H_m .
\]

这里的记号表示任意满足 $\Delta_j/q_j^2\to0$ 的窗。则

\[
 \boxed{\ \mathfrak c_m[u_j]=o(q_j^2).\ }
 \tag{14}
\]

### 波长逃逸

先取带符号向量 $\|(Q_m-\nu q_j)u_j\|=o(q_j)$，$\nu=\pm1$。此时对每个固定 $L$，

\[
 \|\mathbf1_{\{q_jr\le L\}}u_j\|\longrightarrow0 .
 \tag{15}
\]

证明沿旧稿的波长逃逸思路，保留准模残差。任何弱极限被 $Q_m$ 消去，但核上的投影范数为 $o(1)$，故弱收敛到零。局部紧性排除固定球。置 $y=q_jX$，作酉伸缩后 $q_j^{-1}Q_m$ 即 OpenAI 第 6 节中耦合 $q_j^{-3}$ 的无质量超荷。伸缩向量的超荷图范数有界，残差为 $o(1)$。任意子列再取论文真分层轮廓子列，极限范数测度支撑在对易商空间。在每个真分层上，向修正提升的检验向量移动超荷，利用第 5 节的图收敛与第 6 节的轮廓配对，得到自由中心方程 $Q^C F_C=\nu F_C$。去除碰撞集后，$L^2$ 轮廓的傅里叶支撑在 $|\zeta|^2/2=1$，故为零。最后在伸缩变量的 $M q_j<|y|<\varepsilon$ 使用第 6 节中间尺度估计。范数至多为 $C_m(e^a\varepsilon+1/a)$，其中 $a\ge1$，$M>e^a R_m$ 固定。内球对应原来的固定球。先送 $j\to\infty$，再送 $\varepsilon\downarrow0$、$a\to\infty$，排除原点的极限质量，得到 (15)。这里未交换秩与尺度极限。

### 相对误差的归纳

仍由秩一开始。产品上若子秩均有 (14)，则用 (13) 对每个子块按其余能量纤维化。任一可能的子窗中心除以 $q_j^2$ 可取收敛子列。若极限为零，(11) 在该块给出 $o(q_j^2)$。若极限为正，子窗是子秩的相对窄窗，用归纳假设。故对所有纤维统一成立，得到产品版 (14)。固定秩的子块数有限。

对带符号窗，按 (11) 有 $\mathfrak c_s[v]=\nu q_j\mathfrak m_s[v]+o(q_j^2)$，其中 $\nu=\pm1$。因此产品上若 $\|(Q_s-\nu q_j)v_j\|=o(q_j)$、$\|v_j\|\le1$，则 $\mathfrak m_s[v_j]=o(q_j)$。事实上可取宽度为 $\eta_j q_j$ 的有符号窗，使 $\eta_j\to0$ 且残差为 $o(\eta_j q_j)$。窗外向量范数 $o(1)$、超荷范数 $o(q_j)$。用 (11) 即可去掉它。

现在回到单秩带符号准模。由 (15) 取缓慢增长的 $L_j\to\infty$，使半径 $2L_j/q_j$ 内的范数趋零。内截断有超荷范数 $o(q_j)$，由 (10) 其 $\mathfrak m$ 为 $o(q_j)$。在 $R\gtrsim L_j/q_j$ 的所有外壳，截断增加的直和残差为 $O(q_j/L_j)$。式 (9) 的附加系数 $R^{-1}+\sqrt{q_j/R}$ 为 $o(q_j)$，所以全部产品残差及 $b$ 的直和范数均为 $o(q_j)$。式 (8) 的误差和也为 $o(q_j)$，余区由 $\|Qu\|\gtrsim R^2\|u\|$ 直接处理。产品版结论给出单秩 $\mathfrak m_m[u_j]=o(q_j)$。在 $h_m$ 的相对窄窗中，分解两个符号，交叉项的主部抵消，余部由 (11) 为 $o(q_j^2)$。任一符号分量若范数趋零，可直接由 (11) 控制。故得 (14)。

若正本征值在固定秩趋零，(14) 与 $\mathfrak c=e/3$ 矛盾。因此各固定秩均有 $e_m>0$，允许为无穷。这说明了为何固定秩能排除任意逼近零的精确正点态，同时仍容许随秩缩小的谱窗。

## 跨秩选择

若有正答，则存在 $M\to\infty$ 且 $M e_M\le B<\infty$。固定 $0<\kappa<1$，在 $2\le k\le M$ 上取使 $k^\kappa e_k$ 最小的最早秩 $n$。这个最小值至多为 $B M^{\kappa-1}\to0$，由固定秩间隙必有 $n\to\infty$。取严格递增子列后

\[
 ne_n\le (n/M)^{1-\kappa}M e_M\le B,\qquad
 e_m\ge(n/m)^\kappa e_n\quad(m<n).
\]

正原子和至少包含一项正原子，故有 (2)。于是 $e_n$ 严格低于所有正阈值且本身为正。由 (12) 之后推出的局部有限性，$e_n$ 必实现为有限重原子。若 $\liminf ne_n=0$，改用使 $M e_M\to0$ 的秩和 $\kappa=1$，同一论证适用。

## 物理半径的一阶源估计

固定记录秩或任意 $E=q^2>0$ 严格低于其全部真分拆正阈值。对任一真分拆产品写 $Q=Q_\pi$。也允许 $Q$ 取母算符，要求输入 $u$ 与母算符 $E$ 的整个本征空间正交。记 $p=\pm q$。由 (12) 和带符号窗的等价性，对 $0<\eta<1/8$ 可取 $0<\delta<\eta q$，使

\[
 |\mathfrak m[v]|\le\eta q\|v\|^2,\qquad
 v\in\mathbf1_{\{|Q-p|\le\delta\}}\mathcal H .
 \tag{16}
\]

母算符情形仅在上述正交补要求 (16)。有限个分拆、两个符号可统一取宽度。

取 $0\le\chi\le1$ 光滑，支撑在 $(-1,1)$，在 $[-1/2,1/2]$ 上为一。置 $v=\chi((Q-p)/\delta)u$、$f=(Q-p)u$，$g(t)=(t+p)\chi((t-p)/\delta)$。由 (5)、(16)，

\[
\begin{aligned}
 (q-\delta-3\eta q)\|v\|^2
 &\le |\langle v,i[h,Y]v\rangle|\\
 &\le 2\|v\|\|Y(h-E)v\|
 =\sqrt2\|v\|\|r g(Q) f\|.
\end{aligned}
\tag{17}
\]

Lipschitz 常数至多为一的径向乘子与 $Q$ 的交换子范数至多为 $1/\sqrt2$。对截断半径用 Duhamel 公式和 $g$ 的傅里叶表示，再移去截断，给出

\[
 \|r g(Q) f\|\le(2q+\delta)\|r f\|+C_\chi(q/\delta)\|f\| .
\]

其中 $\int |s\widehat g(s)|\,ds\lesssim_\chi q/\delta$。结合 $\|u-v\|\le2\delta^{-1}\|f\|$，先令 $\eta$ 足够小即得 (4)。

域的处理可先对任意紧支撑光滑输入证明 (17) 的第二行。此时光滑超荷谱滤波及其任意次超荷作用均有所有多项式位置矩，由傅里叶表示和超荷有限传播得到。势是多项式，故可截断后计算 (5)。一般输入先作半径截断，再在固定紧集内用核逼近，乘 $r$ 后新增的 $[Q,\chi_L]u$ 由尾部范数控制。于是 $f$ 及 $rf$ 同时收敛，(11) 保证左侧的弱形式收敛。最后才对原输入使用 (16)，无需假定截断逼近保持原子正交性。

### 首项常数

全单体分拆即可检验锐性。在 $d=9(n-1)$ 个中心坐标中写 $Q=-i\gamma\cdot\nabla/\sqrt2$，$\gamma$ 为标准克利福德矩阵。设 $P(\omega)=(1+\gamma\cdot\omega)/2$，取光滑非零 $b=Pb$，角支撑位于无交置换胞。记 $T=\gamma\cdot\nabla_S$，则 $PTb=(d-1)b/2$。这是因为切向伽马矩阵交换 $P$ 和 $1-P$ 的像，且单位切向量 $\nu$ 给出 $\partial_\nu P=\gamma(\nu)/2$。取 $b_1=-i(1-P)Tb/(2\sqrt2 q)$，$a\in C_c^\infty(0,1)$ 非零，

\[
 u_L=e^{i\sqrt2 q r}r^{-d/2}a((\log r-L)/L)(b+r^{-1}b_1).
\]

计算 $r(Q-q)u_L$，由 $b_1$ 消去 $(1-P)Tb$，主项为 $i e^{i\sqrt2 q r}r^{-d/2}a b/(2\sqrt2)$，余项范数为 $O_q(L^{-1}+e^{-L})\|u_L\|$。故 $\|r(Q-q)u_L\|/\|u_L\|\to1/(2\sqrt2)$，而 $\|(Q-q)u_L\|/\|u_L\|\to0$。有限置换等距对称化保持这两个比值。故任何固定的无权余项系数都不能把首项常数降至 $2\sqrt2$ 以下。

## 尚缺的尺度

式 (2) 控制阈值距离。式 (16) 控制实际谱投影上的带符号二次乘子。对固定秩，(14) 甚至允许在 $q$ 足够小时取 $\delta=c_{n,\eta}q$，这是相对窄窗结论的序列反证。但开始适用的 $q$ 与 $c_{n,\eta}$ 均未知。特别地，不能把 (2) 的距离直接代成 (16) 的宽度。排除记录态还需控制真实母态向产品的转移、保留的相互作用区质量，以及 (4) 中带权和无权的全部源代价。无论母态的能量多低，(4) 在母空间都只作用于去掉该原子后的向量。

## 自由中心消去无权余项

对有 $k\ge2$ 块的真分拆可改进 (4)。外中心 $z$ 的维数为 $d=9(k-1)$，$r\ge|z|$，$Q^2\ge-\Delta_z/2$。普通 Hardy 不等式给出

\[
 \|r^{-1}w\|\le\frac{2\sqrt2}{d-2}\|Qw\|,\qquad
 \|Q^{-1} f\|\le\frac{2\sqrt2}{d-2}\|r f\|.
 \tag{18}
\]

第二式由对偶性成立。具体说，$\langle f,w\rangle$ 在 $\operatorname{Ran}Q$ 上定义关于 $Qw$ 的有界泛函，$Q$ 自伴且核为零，故 $f$ 属于 $\operatorname{Ran}Q$ 且原像有此界。以后只考虑 $rf\in L^2$ 的源。

在 (17) 中对截断半径 $r_B=\min(r,B)$ 使用

\[
 [r_B,g(Q)]Q=[r_B,(t g(t))(Q)]-g(Q)[r_B,Q].
\]

同一傅里叶估计给出右侧范数至多为 $C_\chi q^2/\delta$，一致于 $B$。作用在 $Q^{-1} f$ 上再送 $B\to\infty$，得到

\[
 \|r g(Q)f\|\le(2q+\delta+C_\chi q^2/(k\delta))\|r f\|.
\]

因 $\sup_t|t(1-\chi((t-p)/\delta))/(t-p)|\le 1+2q/\delta$，窗外向量也可用 (18) 控制。于是

\[
 \boxed{\quad \|u\|\le
 \left(2\sqrt2+\epsilon+\frac{C_\epsilon q}{k\delta}\right)
 \|r(Q-p)u\| .\quad}
 \tag{19}
\]

这一步保留实际乘子 $r$，没有引入散射坐标。式 (19) 对任意保证 (16) 且 $\delta<\eta q$ 的宽度有效，无需另加阈值分离假设。

### 所有块的秩有固定上界时

给定有限 $K$，有 $q_K>0$、$C_K<\infty$，对任意块数 $k\ge2$、每个块的秩不超过 $K$ 的真分拆，均有

\[
 \boxed{\quad \|u\|\le C_K\|r (Q_\pi\mp q)u\|
          \qquad (0<q<q_K).\quad}
 \tag{20}
\]

证明如下。由 (14) 的序列反证，对任意 $\alpha>0$ 存在 $e_0>0$、$0<\beta<1/2$，使所有 $m\le K$ 和 $0<x\le e_0$ 在 $|h_m-x|\le\beta x$ 上满足 $|\mathfrak c_m|\le\alpha x$。由 (11)，在 $0\le h_m\le y\le1$ 上另有粗界 $|\mathfrak c_m|\le B_K y$。以上形式界均乘向量范数平方。

考虑总能量窗 $|h_\pi-q^2|\le D=\lambda q^2/k$，其中 $\lambda\in(0,1)$ 待选。对每块按其余能量纤维化，窗中心为 $x_b$。若 $x_b\ge D/\beta$，用相对窄窗界 $\alpha x_b$。否则用粗界 $B_K(1+\beta^{-1})D$。这里 $q$ 已足够小，$x_b\le q^2\le e_0$ 且 $(1+\beta^{-1})D\le1$。在联合谱上 $\sum_b(x_b)_+\le q^2+D+kD$，故 (13) 给出

\[
 \|\mathbf1_{\{|h_\pi-q^2|\le D\}}\mathfrak c_s
           \mathbf1_{\{|h_\pi-q^2|\le D\}}\|
 \le [3\alpha+B_K(1+\beta^{-1})\lambda]q^2.
\]

从能量转回带符号的超荷时还要防止混合项随块数增长。(11) 按块相加，柯西不等式及 $\sum_b\|Q_b w\|^2\le\|Q_\pi w\|^2$ 给出

\[
 |\mathfrak m_s[w,v]|
 \le B'_K\left(\|Q_\pi w\|\|Q_\pi v\|
 +\sqrt k\,(\|Q_\pi w\|\|v\|+\|w\|\|Q_\pi v\|)\right).
\]

旁观宇称与相应块对易，故不改变估计。取 $\delta=\lambda q/(3k)$，则 $|Q_\pi-p|\le\delta$ 的窗包含在以上能量窗中。对该窗内单位向量 $v$，取 $w=(Q_\pi-p)v$，有 $\|w\|\le\delta$、$\|Q_\pi w\|\le2q\delta$。所以 $|\mathfrak c_s[v]-p\mathfrak m_s[v]|\le C_K'\sqrt k\,q\delta\le C_K'\lambda q^2$。先取足够小的 $\alpha$，再取足够小的 $\lambda$，即得到 (16) 及 $\delta<\eta q$，代入 (19) 得 (20)。

式 (20) 是随总秩一致的物理半径估计，适用对象包括各子块连续谱上的任意纠缠系数。它未处理含无界大块的产品，也未证明原态可以无损变换到这些产品并使 $\|r f\|$ 足够小。
