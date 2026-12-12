# 无位置矩假设的有界费米插入

给定任意秩的正点能量 $E$，取[完整超多重态](rotation.md#算符与空间) $W$。固定一条轴为第九轴，记 $S_\pm$ 为 $\gamma^9$ 的正、负手性空间，$K_\pm$ 为[八超荷算符](adjoint.md#八超荷实现)。设
\[
 N_w=(\theta^a(w)W)_a,\qquad
 \xi_+(d\lambda)=\tau\big(N_w^*\mathbf1_{d\lambda}(K_+)N_w\big),
 \qquad w\in S_-,\quad |w|=1 .
\]
$\xi_+$ 与实单位 $w$ 的选择无关，由横向 $\operatorname{Spin}(8)$ 不变性即得。其质量为 $d_N/2=(N^2-1)/2$，每个分量插入都是有界算符。$\xi_-$ 用 $K_-$ 并取 $w\in S_+$。本节的结论为
\[
 \boxed{\quad
 \xi_\pm\big([0,3d_N^{1/3} E]\setminus\{E\}\big)
       \ \ge\ \frac7{108}.\quad} \tag{1}
\]
更具体地，存在实符号测度 $\kappa$，使
\[
 \int d\kappa=\frac1{12},\qquad \kappa\{E\}=0,\qquad
 0\le d\kappa\le d\xi_+\ (\lambda<E),\qquad
 |d\kappa|\le(E/\lambda)^3 d\xi_+\ (\lambda>E).
 \tag{2}
\]
反轴亦然。这里只使用固定秩弱维里公式，其证明见[阈值推导 (10)–(11)](threshold.md#弱形式)，即使用了所列 Qi 的局部形式输入。假设本征态有指数矩时也可直接在全空间做维里计算。没有要求任一谱带包含第二个物理原子，也未在 $N$ 之间识别态。

## 输入自旋的校准

写 $S_I=i\theta^t\gamma^I\theta/4$（对颜色求和），$R_I=i\Gamma^t\gamma^I\Gamma/8$，$I$ 为二或三元有序空间指标集。$\Gamma$ 是 16 个输入 Clifford 矩阵。用
\[
 S^-_{12}=\tfrac12(S_{12}-S_{129}),\qquad
 R^+_{12}=\tfrac12(R_{12}+R_{129})
\]
表示对应的手性限制，分别只用 $S_-$ 上的物理费米子和 $S_+$ 上的归一化超荷。则
\[
 \tau\big(R^+_{12}[S^-_{12}]_W\big)=\frac1{12}. \tag{3}
\]

这里复用[旧单元的有界自旋计算](https://github.com/ACACIA0047/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-finite-mass-point-spectrum/work/point-bounded-spin-source.md)，下面给出在本次域条件下的核对。写 $Q_\alpha=D_\alpha+M_\alpha$ 分别为动量和二次项，$q=\sqrt E$。同能矩阵元用实径向紧截断取极限。由弱维里公式和两个超荷符号间交叉项的迹消去，
\[
 \frac1{16}\sum_\alpha\tau([M_\alpha]_W\Gamma_\alpha)=q/3,
 \qquad \frac1{16}\sum_\alpha\tau([D_\alpha]_W\Gamma_\alpha)=2q/3 .
\]
前者用带符号的弱形式解释，后者按差定义。$[Q_\alpha,S_I]$ 的截断矩阵元趋向 $q[\Gamma_\alpha,[S_I]_W]$，因为 $S_I$ 固定秩有界，截断的超荷交换子为 $O(1/R)$。在核心上令
$B_a=\sum_i\gamma^ip_i^a-\sum_{i<j}\gamma^{ij}[x_i,x_j]^a_{\mathfrak k}$，则
$[Q_\alpha,S_I]=-\frac i2\sum_a(\theta^a)^t\gamma^I B_a e_\alpha$。将交换子乘 $\gamma^I_{\alpha\beta}\Gamma_\beta$ 求和取迹，得到
\[
 2q\,\tau(R_I[S_I]_W)
 =-\frac1{16}\sum_{a,\beta}\tau\Big(
 [(\theta^a)^t\gamma^I B_a\gamma^I e_\beta]_W\Gamma_\beta\Big).
\]
右边先在同样截断下按 $I$ 求和。$\sum_{|I|=k}\gamma^I(\cdot)\gamma^I$ 对一、二伽马项的系数分别为 $(-20,-8)$（$k=2$）及 $(28,0)$（$k=3$），由指标交集奇偶计数得出。因此两个 $k$ 的 $\sum_I\tau(R_I[S_I]_W)$ 依次为 $8$ 和 $-28/3$。旋转平均使各自分量相等，二、三形式之间的配对为零。于是 (3) 为 $(8/36+28/(3\cdot84))/4=1/12$。

## 八超荷谱分量

定义
\[
 d\kappa=\tau\left(R^+_{12}\frac i4
     \sum_{a,b=1}^8 (\gamma^{12}|_{S_-})_{ab}
         N_{w_a}^* \mathbf1_{d\lambda}(K_+)N_{w_b}\right),
\]
其中 $w_a$ 为 $S_-$ 的实正交归一基。因为插入有界且 $W$ 有限维，$\kappa$ 是有限实符号测度，(3) 即其总质量。

在 $K_+$ 的输出能量上仍写 $N_w$ 表示对应纤维。对 $w^tw=0$、$v\in S_+^{\mathbb C}$ 且 $w^t\gamma^i v=0$（所有横向 $i$），有
\[
 \sqrt\lambda\,\Gamma(v)N_w+q N_w\Gamma(v)=0 . \tag{4}
\]
事实上此时 $\{Q(v),\theta^a(w)\}=0$，其一伽马、二伽马项要么保持手性，要么含 $w^t\gamma^i v$。可以先截断再投影至有界能量带，误差由常数乘 $R^{-1}$ 控制。这里没有 $X_i W$ 的全局定义域问题。

八维 Clifford 模取[伴随表示推导](adjoint.md#八超荷实现) 的 $F=8_v\oplus S_-^{\mathbb C}$，$P$ 在 $8_v$ 上为正。这次由 $w$ 确定的 $v$ 空间为四维最大全迷向空间。直接验证如下。对实单位 $w$，从 $v$ 到 $(w^t\gamma^i v)_i$ 的矩阵 $D(w)$ 正交，因为 $\gamma^i w$ 正交归一。故 $D(w)^t D(w)=D(w)D(w)^t=(w^tw)I$ 对复 $w$ 恒成立。对非零迷向 $w$，像空间迷向，故秩至多为四。再对 $w'$ 满足 $2w^tw'=1$ 极化得 $D(w)^t D(w')+D(w')^t D(w)=I$，故秩至少为四，核为 $\operatorname{im}D(w)^t$。这些 $\Gamma(v)$ 在 $F$ 中的共同核正是 $w$ 张成的线。

因此不同能量时可用[伴随表示推导中的变换](adjoint.md#其它能量)，将 $e_i$ 改为 $w$，因反对易而把 $s$ 改成 $-s$。$X=x_0 I+x_8 P$ 是对应矩形系数的正 Gram 矩阵。以 $t=\min(E,\lambda)/\max(E,\lambda)$ 记能量比，仍有 $|x_8|\le x_0$。按[谱矩阵元展开 (5)](transition.md#乘数空间消去) 即得
\[
 \frac{d\xi_+}{d\nu}=x_0-t^4 x_8,\qquad
 \frac{d\kappa}{d\nu}=
 \begin{cases}
 (1-t)x_0,&0\le\lambda<E,\\
 t^3(1-t)x_8,&\lambda>E.
 \end{cases} \tag{5}
\]
具体地，旋转插入 $\frac i4\sum(\gamma^{12}|_{S_-})_{ab}|w_a\rangle\langle w_b|$ 在 $F$ 上等于 $(1-P)R^+_{12}/4$。其二级为 $R^+_{12}/4$，六级为 $-PR^+_{12}/4$。低侧以 $16(1-t)x_0$ 乘二级，高侧以 $-16t^3(1-t)x_8 P$ 乘六级，最后 $\tau_F((R^+_{12})^2)=1/4$。负 $s$ 对偶次系数无影响。标量项则因 $Pw=-w$ 而有负号。零能时按 $t=0$ 的极限公式直接算即可。因 $(1-t)|x_8|\le(1-t)x_0\le x_0-t^4 x_8$，得 (2) 的两侧界。

## 同能层的去除

即使没有二阶半径矩，仍可在同能输出上使用八列 $M_i^{(R)}=\Pi_{\{E\}}(K_+)\chi(r/R)X_iW$。对实 $v\in S_+$ 和横向 $i$，
\[
 q(\Gamma(v)M_i^{(R)}-M_i^{(R)}\Gamma(v))
   =-i\Pi_{\{E\}}(K_+)N_{\gamma^iv}+o(1).
\]
误差由壳层上 $|x_i||\nabla\chi(r/R)|\le C$ 及 $W$ 的尾概率趋零控制。取 $\gamma(z)v=0$ 的复迷向测试，得到[同能层](adjoint.md#同能层) 的全部交换约束，误差趋零。它们是有限维 Clifford 系数上的线性约束张量一个乘数空间恒等算符。选出生成约束的有限个测试，有限维映射在其核的正交补上有正的最小奇异值。故八列到精确核的距离趋零，即便八列自身不有界。核中只有普通零级和七级，它们与 $\Gamma(v)$ 的交换子只有八级。取任一实单位 $v$，$\gamma^i v$ 张成 $S_-$，因而同能层上所有 $N_w$ 仅有八级。它们的 Gram 矩阵仅有零级，与 $R^+_{12}$ 的配对为零。

由此 (2) 完证。在 $\lambda>3d_N^{1/3}E$ 上，总绝对贡献至多为 $d_N/(2\cdot27d_N)=1/54$，所以 (1) 来自 $1/12-1/54=7/108$。

## 与原题的距离

质量窗中的原态必在上述每个轴、每个符号的辅助算符上产生 $O(N^{-1/3})$ 以内的有界插入响应，且可去掉同能层。这里的平方响应以未归一化的颜色和计，若除以完整插入的 $d_N/2$ 范数平方，所保下界只有 $7/(54d_N)$。所需的反向估计必须达到这个精度。辅助能量低不等于原算符额外正点谱。
