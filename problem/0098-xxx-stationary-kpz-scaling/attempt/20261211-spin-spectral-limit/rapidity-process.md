# 宏观快度过程的联合谱极限

2026-12-11，端名 `atlas-98`，Lacia。纸面推导，待独立复核。本文证明实际全迹联合谱中，以 $\sqrt N$ 为快度单位时，各个基本相位乘以 $N$ 后的有限维分布收敛。极限的计算只需固定数目的球面换序及另一次小标签极限。所得过程的导数与物理时间谱之间仍有极限交换问题。

## 记号和结论

沿 [载体共谱](cayley.md) 的约定。$N$ 为趋于无穷的尺度参数，始终在热力学极限之后引入。记 $A=(\alpha,\beta)$，$\alpha>0$，$\beta\in\mathbb R$，并令
\[
 b_N(\alpha)=\lceil\alpha\sqrt N\rceil,\qquad
 A_N=(b_N(\alpha),\sqrt N\,\beta),\qquad
 v_b=(4b^2-1)/3,\qquad V_\alpha=4\alpha^2/3 .
\]
微观标签 $(b,\lambda)$ 的真实自旋为 $b-1/2$。$U_{(b,\lambda)}$ 是相应可交换变换的谱函数，$U_{(1,0)}=T$ 为右移。共同旋转下任取 $z$ 分量，记 $q=2S_0^z$，$Q_{(b,\lambda)}=2 B^z_{(b,\lambda),0}$。在 $q$ 的联合谱概率 $\mu_0$ 中置
\[
 d\rho=\frac{d\mu_0}{|1-T|^2},\qquad
 d\mu_{A_N}=\frac{|1-U_{A_N}|^2}{v_{b_N(\alpha)}}\,d\rho,\qquad
 \rho_N=\rho/N .
\]
$\mu_{A_N}$ 是 $Q_{A_N}/\sqrt{v_{b_N(\alpha)}}$ 的谱概率。全部变换的同切口实现与因子换序见 [单侧检验](one-sided-test.md) 式 (2)、(15)。定义
\[
 p_y^{(N)}=N\operatorname{Arg}U_{(1,\sqrt N y)},\qquad
 Z_{\xi,y}^{(N)}=U_{(b_N(\xi),\sqrt N y)},\qquad
 -\pi<\operatorname{Arg}\le\pi .
 \tag{1}
\]

**定理。** 存在联合过程 $(p_y,Z_{\xi,y})_{y\in\mathbb R,\xi>0}$ 的 $\sigma$ 有限律 $\mathfrak m$，其中 $p_y$ 为实数，$Z_{\xi,y}$ 在单位圆上。任意有限个坐标均有以下收敛。

* 在概率 $\mu_{A_N}$ 下，(1) 依分布收敛到概率
\[
 d\mathbb P_A=V_\alpha^{-1}|1-Z_{\alpha,\beta}|^2d\mathfrak m .
 \tag{2}
\]
* 在 $\rho_N$ 下，先用任一坐标 $p_{y_0}^{(N)}$ 重加权，权重 $w$ 为有界连续函数且在零点为 $O(p^2)$，得到的有限测度弱收敛到 $w(p_{y_0})\,d\mathfrak m$。也允许复权，按有界连续测试理解。各 $p_y$ 的 $\mathfrak m$ 边缘是 $dp/(2\pi p^2)$，没有零点原子。
* 对物理动量 $k=\operatorname{Arg}T$，若 $\psi$ 为 Schwartz 函数，$G$ 为有限坐标的有界连续函数，则
\[
 \lim_{N\to\infty}\int N\psi(Nk)G(p^{(N)},Z^{(N)})\,d\mu_0
 =\int p_0^2\psi(p_0)G(p,Z)\,d\mathfrak m .
 \tag{3}
\]
故动量包的联合谱局部化无需对单个动量取条件极限。

在 $\mathbb P_A$ 下，$p_y$ 为中心 Cauchy 变量，尺度为 $1/D_A(y)$，其中 $D_A(y)=\alpha^2+(y-\beta)^2$。正锥特征函数为
\[
 \mathbb E_A \exp\left(i\sum_j t_j p_{y_j}\right)
 =\exp\left(-\sum_j t_j/D_A(y_j)\right),\qquad t_j\ge0.
 \tag{4}
\]
另外 $-2/p_y$ 的正锥公式将右端的 $1/D_A(y_j)$ 换为 $2D_A(y_j)$。含正负两种系数的矩和特征函数由下述有限列球面积分及极限给出，不能从 (4) 直接分拆。

## 固定正标签的有符号矩

先只处理 $Z_{\xi,y}^{(N)}$。对任意有限个标签和整数幂，把正幂及负幂的绝对值分别写成正向序列 $W_+,W_-$，空序列允许。在 $\mu_{A_N}$ 下有
\[
 \mathbb E_{\mu_{A_N}}\!\prod_j (Z_{\xi_j,y_j}^{(N)})^{n_j}
 =v_{b_N(\alpha)}^{-1}
   \langle W_- Q_{A_N},W_+ Q_{A_N}\rangle .
 \tag{5}
\]
每个序列中的标签可有重复。取带有独立编号的列表 $(W_-,A_N,W_+)$，在中间专留一个标记槽。即使某个标签等于 $A_N$，也不能与标记槽合并。第一向量正是该槽的二倍自旋分量。将列表换序为 $(W_+,A_N,W_-)$，跟踪同一标记槽，第二向量是换序后的二倍自旋分量。两者均在第一张量积坐标下计算。若交换次序为 $R_1,\ldots,R_m$，在原坐标下换序后的生成元由 $R_1\cdots R_m$ 左共轭得到。理由是第 $j$ 次交换门本身也须用当前坐标表示，因此在用原槽表示的乘积右端追加 $R_j$。每步都使用 [单侧检验](one-sided-test.md) 式 (15)，未将逆变换作为独立的新输入。

给出固定列表的极限算法。初始槽取相互独立的均匀球面向量 $x_i$，半径为各自的 $\xi_i$（标记槽半径为 $\alpha$）。相邻槽标签为 $(\xi_i,y_i),(\xi_j,y_j)$ 时，令 $L=x_i+x_j$，$u=y_i-y_j$，把值更新为
\[
 x_i'=\frac{(u^2-|L|^2)x_i+2(x_i\cdot L)L+2u\,x_i\times x_j}
                 {u^2+|L|^2},\qquad
 x_j'=L-x_i' .
 \tag{6}
\]
值的下标随原标签移动。相同标签直接取 $x_i'=x_j,\ x_j'=x_i$，在对跖点亦如此。设标记槽初值与末值为 $x_*,x_*'$，则 (5) 的极限为
\[
 \boxed{\displaystyle
 \mathbb E_A\prod_j Z_{\xi_j,y_j}^{n_j}
 =\frac{3}{\alpha^2}\,\mathbb E[x_*^z(x_*')^z].}
 \tag{7}
\]
此处无 $N$ 依赖的网络长度。式 (6) 与旧单元的 [球面换序][classical] 式 (9) 相同。为说明微观平均确实趋于这个式子，下面直接证明。

设单次交换中辅助自旋矩阵为 $\boldsymbol A,\boldsymbol B$，偏移标签为 $a,b$，$c_a=a^2-1/4$，$c_b=b^2-1/4$，$\boldsymbol J=\boldsymbol A+\boldsymbol B$。令 $\mathcal M X=(\boldsymbol J^2X+X\boldsymbol J^2)/2$，$\zeta=\sqrt N\,u$。由旋转选择规则，$\boldsymbol A$ 只连相邻或相同的总自旋。式 (15) 的相邻特征值比为 $(\zeta-i(j+1))/(\zeta+i(j+1))$。结合 $[\boldsymbol J^2,\boldsymbol A]=2i\boldsymbol A\times\boldsymbol B$，得到
\[
 (\zeta^2+\mathcal M)(R\boldsymbol A R^\dagger)
 =(\zeta^2-\mathcal M)\boldsymbol A+
   (\boldsymbol J^2+c_a-c_b)\boldsymbol J
   +2\zeta\,\boldsymbol A\times\boldsymbol B .
 \tag{8}
\]
在 $j\to j+1$ 块上，$\mathcal M$ 乘 $(j+1)^2$，右端对应系数恰为 $(\zeta-i(j+1))^2$。反向块取共轭。对角块由 $\boldsymbol J\cdot\boldsymbol A=(\boldsymbol J^2+c_a-c_b)/2$ 和向量算子的重数一确定，零总自旋时对角块为零。总自旋由交换门保持。

标签相同时量子门是翻转，完全精确。不同固定标签满足 $u^2+(\xi_i-\xi_j)^2>0$。归一化 $A,B,J$ 除以 $\sqrt N$ 后，(8) 的逆由
\[
 (u^2+\mathcal M/N)^{-1}X
 =\int_0^\infty e^{-u^2 s}
      e^{-s\boldsymbol J^2/(2N)}X e^{-s\boldsymbol J^2/(2N)}ds
\]
给出。被积映射的算子范数至多为 $e^{-[u^2+(a-b)^2/N]s}$。故可先截断积分，再用一致多项式逼近，误差在所有充分大 $N$ 下一致。固定次数的初始归一矩阵的迹矩由各槽自旋交换子为 $O(N^{-1/2})$、共同旋转和单轴迹的 Riemann 和收敛至独立球面矩。逐次使用 (8)，每一步输入的算子范数因共轭不变而有界，先对固定多项式取联合矩极限再去掉逼近。经典极限中 $|L|^2+\xi_i^2-\xi_j^2=2x_i\cdot L$，故递推正是 (6)。归一化 $4N/v_{b_N(\alpha)}\to 3/\alpha^2$，得到 (7)。算法的换序路径无关性由每个有限 $N$ 的恒等式继承。所有整数矩收敛且圆周紧，给出固定正标签的联合弱收敛。

## 恢复基本相位

用 $T_y=U_{(1,\sqrt N y)}$。在 $\mu_{(1,\sqrt N y)}$ 下，$(T_y,Z_{\xi,y}^{(N)})$ 的联合律等于 $\mu_0$ 下的 $(T,Z_{\xi,0}^{(N)})$。确实计算任意整数矩时，(5) 的有限交换门只涉及快度差。这个论证对更多标签同时平移也成立。由 [Cauchy 投影](cayley.md) 式 (4)，$T_y$ 在 $\mu_0$ 下没有取一的原子，故可以用
\[
 \rho=\frac{\mu_{(1,\sqrt N y)}}{|1-T_y|^2}
 \tag{9}
\]
把共同平移的不变性传给 $\rho$。$T_y$ 在分子的概率下均匀，所以 $p_y^{(N)}$ 在 $\rho_N$ 下的边缘恰为
\[
 \frac{\mathbf1_{\{|p|\le\pi N\}}\,dp}{2\pi N^2 |1-e^{ip/N}|^2},
 \tag{10}
\]
被 $C\,dp/p^2$ 控制。

固定 $|t|\le T_*$，$0<\xi\le1$，$b=b_N(\xi)$。令 $m$ 为 $t/V_\xi$ 的最近整数，故 $m$ 可以是负数。我们主张
\[
 \boxed{\displaystyle
 \limsup_{N\to\infty}
 \big\|(Z_{\xi,y}^{(N)})^m-e^{itp_y^{(N)}}\big\|_{L^2(\rho_N)}
 \le C_{T_*}\xi^{1/7}.}
 \tag{11}
\]
在 (9) 的分子下，以 $k'=\operatorname{Arg}T_y$ 为条件。由 [平移误差](comoving.md) 式 (2) 作用于 $q=2S_0^z$ 及同快度平移不变性，
\[
 \mathbb E_{\mu_{(1,\sqrt N y)}}\!\left[
  |(Z_{\xi,y}^{(N)})^m-e^{im v_b k'}|^2\mid k'\right]
 \le C |k'|^2 b^4\big(|m|^{12/7}+m^2b^4|k'|^2\big).
\]
负幂取模后相同，零幂显然。在 $|k'|\le P/N$ 上乘 $1/(N|1-e^{ik'}|^2)$ 按 $dk'/(2\pi)$ 积分，取上极限至多
\[
 C_{T_*}\left(P\xi^{4/7}+P^3\xi^4\right).
\]
其余部分用 (10) 及有界性只付 $C/P$。取 $P=\xi^{-2/7}$。用 $|mV_\xi-t|\le V_\xi/2$ 和
$\int\min\{4,h^2p^2\}\,dp/p^2\le C|h|$
可将指数中的 $m v_b/N$ 换成 $t$，另付 $O(\xi^2)$ 的平方误差。得到 (11)。

由 $d\mu_{A_N}/d\rho_N\le4N/v_{b_N(\alpha)}$，(11) 也控制固定 $A$ 下的概率误差。给定任一混合特征函数，先把其中的每个 $e^{it_jp_{y_j}^{(N)}}$ 换成式 (11) 的整数幂，误差由望远镜和 Cauchy–Schwarz 控制。固定 $\xi$ 再用 (7) 取 $N\to\infty$，最后令 $\xi\downarrow0$，给出唯一的极限特征函数。计算 (7) 的列表可以随 $\xi\downarrow0$ 增长，先前的量子逼近并不需要对这个增长一致。

为验证实坐标的紧性，$T_y$ 在 $\mu_{A_N}$ 下为 Poisson 核，参数为 $1-[b_N(\alpha)^2+N(y-\beta)^2]^{-1}$。所以 $p_y^{(N)}$ 弱收敛于尺度 $1/D_A(y)$ 的中心 Cauchy 律。也可直接用 (10) 和 $\mu_{A_N}\le C_\alpha\rho_N$ 在无穷远控制尾部。有限个坐标由边缘紧性及特征函数唯一性得到联合弱收敛，记为 $\mathbb P_A$。只取非负 $t_j$ 时，把 $N t_j$ 取最近整数，指数误差依概率趋零，原始基本门的正向矩公式给 (4)。又由 $-\cot(p_y^{(N)}/(2N))/N\to -2/p_y$ 的联合分布收敛和 [Cauchy 投影](cayley.md) 式 (6)，得到逆变量的正锥公式。

## 同一测度上的局部化

说明为何不同 $\mathbb P_A$ 下的极限可合并。简写 $p=p_{y_0}^{(N)}$。先取 $w$ 连续紧支且离开零点。选择 $t>0$ 足够小，使在支撑上 $1-e^{itp}$ 无零点。写 $w(p)=g(p)|1-e^{itp}|^2$，其中 $g$ 连续紧支且离开零点。将绝对值平方换成 $|1-(Z_{\xi,y_0}^{(N)})^m|^2$，对任意一致有界的测试，上极限误差至多为 $C_g\xi^{1/7}$，由 (10)、(11) 和 Cauchy–Schwarz 即得。设 $m>0$，这可由 $\xi$ 小保证。置 $A'=(\xi,y_0)$，$Z'=Z_{\xi,y_0}^{(N)}$，换后的测度恰为
\[
 \frac{v_{b_N(\xi)}}{N}\,g(p)\left|\sum_{j=0}^{m-1}(Z')^j\right|^2
 \,d\mu_{A'_N}.
 \tag{12}
\]
对固定 $\xi$，权重为一致有界的连续函数，上一节已给出联合弱极限。因此原测度对各有界连续测试的积分也有极限。对非负权，这一逼近还给出紧性。具体地，对每个精度先固定 $\xi$ 使总变差的上极限误差小，再用 (12) 的紧性。每个 $p_y$ 都无零原子，因为在 (12) 的弱极限下它没有零原子，且测度误差对单位球内的连续测试一致。最后用 (10) 一致舍去零点邻域和无穷远尾部，这给出定理所列全部 $w$ 的结果。

取 $w_*(p)=p^2/(1+p^2)$ 并先选 $y_0=0$。所有有限维极限相容，归一后用乘积空间的扩张定理取得联合律，再恢复总质量 $1/2$，最后除以 $w_*(p_0)$ 得 $\mathfrak m$。使用的是坐标柱集生成的 $\sigma$ 代数。对另一锚点 $y_0$ 作同一构造，两个有限测度互乘对方的 $w_*$ 后相同，原因是有限 $N$ 时它们正是同一测度乘两权之积。两坐标均无零原子，故除掉这两个权后两种构造给出同一 $\sigma$ 有限律。由 (10) 得所称边缘。对 (2)，先在 $p_0$ 离零的紧集上以连续权验证，然后用 $\mathbb P_A$ 中 $p_0$ 的边缘为 Cauchy 律去掉权，即得等式。尤其无需用 $|1-Z_{\alpha,\beta}|^{-2}$ 作未经控制的可积除法。

式 (3) 左端相对于 $\rho_N$ 的权为 $N^2|1-e^{ip_0^{(N)}/N}|^2\psi(p_0^{(N)})$。它在紧集上一致趋于 $p^2\psi(p)$，且按 (10) 计入分母后绝对值由 $|\psi(p)|dp/(2\pi)$ 控制。因此先作紧支局部化再取极限即可。

## 对称和连续性

整个联合律满足下列协变关系，记 $\mathcal S_h,\mathcal D_c$ 为作用于样本的两个映射。
\[
 \begin{aligned}
 \mathcal S_h:\ (p_y,Z_{\xi,y})&\longmapsto(p_{y+h},Z_{\xi,y+h}),
    &(\mathcal S_h)_*\mathfrak m&=\mathfrak m,\\
 \mathcal D_c:\ (p_y,Z_{\xi,y})&\longmapsto(c^2p_{cy},Z_{c\xi,cy}),
    &(\mathcal D_c)_*\mathfrak m&=c^2\mathfrak m,\qquad c>0 .
 \end{aligned}
 \tag{13}
\]
第一式由 (9) 及换锚点得到。第二式比较 (1) 的 $N$ 和 $c^2N$，其中 $\rho_{c^2N}=c^{-2}\rho_N$，而取整按定义一致。共同取复共轭也保测度，对实变量即 $p_y\mapsto -p_y$。对每个有限 $N$，这是因为自伴源与保自伴变换的所有有符号矩均实，且基本相位无负实轴原子。

局部化后从 (11) 得
\[
 \left\|Z_{\xi,y}^m-e^{itp_y}\right\|_{L^2(\mathfrak m)}
 \le C_{T_*}\xi^{1/7}
 \qquad \big(|t|\le T_*,\ m=\operatorname{round}(t/V_\xi)\big).
 \tag{14}
\]
确实可先加不超过一且支撑离零的 $p_0$ 截断，再单调扩大。另一方面，
\[
 \int |e^{itp_y}-e^{isp_y}|^2d\mathfrak m=|t-s|
\]
由边缘密度直接积分。对 $0<|h|\le1$，还有
\[
 \boxed{\displaystyle
 \left\|e^{itp_{y+h}}-e^{itp_y}\right\|_{L^2(\mathfrak m)}
 \le C_{T_*}|h|^{1/15}\sqrt{\log(e/|h|)} .}
 \tag{15}
\]
为验证此式，两个 $Z_{\xi,y}^{(N)}$ 的差在 $\rho_N$ 下的平方积分，等于对应 $Q$ 之差在物理迹空间中的平方范数除以 $N$。这来自 $(U_A-I)q=(T-I)Q_A$。置 $b=b_N(\xi)$ 和 $s=\sqrt N\,|h|$。由 [同自旋的两体差商][secant] 式 (14) 得
\[
 \begin{aligned}
 \int |Z_{\xi,y+h}^{(N)}-Z_{\xi,y}^{(N)}|^2d\rho_N
 &= \frac{4s^2}{6Nb^2}\sum_{j=1}^{2b-1}
       \frac{j(4b^2-j^2)}{j^2+s^2}\\
 &\le C h^2\log(e+b/s).
 \end{aligned}
\]
也可直接用 (8) 的相邻块：两同自旋换序与翻转相比，相邻块上的相位差绝对值为 $2s/\sqrt{j^2+s^2}$。$\sum_\gamma P_{j-1}A^\gamma P_j A^\gamma P_{j-1}$ 在自旋 $j-1$ 上的系数为 $j(4b^2-j^2)/(4(2j-1))$，由 $P_l\boldsymbol A P_l=P_l\boldsymbol J/2$、$\boldsymbol A^2=c_b$ 和相邻正反块总迹相等的递推得到。两方向相加、除以总维数并取三分之一，最后乘二倍自旋的平方因子四，给出同一式。通过局部化，
\[
 \|Z_{\xi,y+h}-Z_{\xi,y}\|_{L^2(\mathfrak m)}
 \le C |h|\sqrt{\log(e+\xi/|h|)}.
\]
在 (14) 对两个快度使用相同整数 $m$，利用 $|z^m-w^m|\le |m|\,|z-w|$ 和 $\xi=|h|^{7/15}$ 得 (15)。积分 $0\le t\le1$ 后，
\[
 \int \min\{1,|p_{y+h}-p_y|^2\}\,d\mathfrak m
 \le C|h|^{2/15}\log(e/|h|).
 \tag{16}
\]
这里用 $2(1-\sin x/x)\asymp\min\{1,x^2\}$。因此快度过程在每个有限局部化下依概率连续。本文没有由 (16) 推断样本路径连续或可微。

## 与原题相连的切向条件

在每个有限 $N$，$\omega$ 表示实际 XXX 时间生成元的谱变量。由 [基本门导数](cayley.md) 式 (2)，
\[
 \left.\partial_y p_y^{(N)}\right|_{y=0}
 =-2N^{3/2}\omega
 \tag{17}
\]
在 $\mu_0$ 概率意义下成立，因基本相位在负实轴无原子。固定 $N$ 下换到任一绝对连续的有限局部化也成立。有限维分布结果并未交换 (17) 的导数与 $N\to\infty$。

一个可用的充分条件如下。记 $P_N$ 为将 $w_*(p_0^{(N)})\,d\rho_N$ 归一后的概率。若对每个 $r>0$，
\[
 \lim_{h\to0}\limsup_{N\to\infty}
 P_N\left\{
 \left|N^{3/2}\omega+
     \frac{p_h^{(N)}-p_0^{(N)}}{2h}\right|>r\right\}=0 ,
 \tag{18}
\]
则在 $w_*(p_0)d\mathfrak m$ 下 $-(p_h-p_0)/(2h)$ 依概率收敛到实随机变量 $\Omega$，且 $N^{3/2}\omega$ 与 (1) 在同一局部化下联合弱收敛到 $\Omega$ 与极限坐标。确实对两个非零步长先固定它们，用 (18) 和三角不等式界定差商差的偏大概率，再用有限维弱收敛对开集传下界，即知极限差商依概率为 Cauchy 族。联合弱收敛可对有界 Lipschitz 测试先换为固定差商再取两次极限。其余权重和物理包由局部化同样传递。

条件 (18) 下 (13) 使 $(p_0,\Omega)$ 对应的缩放为 $(c^2p_0,c^3\Omega)$。在 $p_0>0$ 和 $p_0<0$ 上，$\Omega/|p_0|^{3/2}$ 的条件律分别几乎处处为常数。对任一有界连续测试，其条件均值在变量 $\log|p_0|$ 下对每个平移几乎处处不变，因此卷积光滑化后为常数。取可数决定族即可。由物理源的时间与空间反射对称性，这两个常值是同一个对称概率 $\mathcal L_*$。于是 (3) 给出任意 $a>0$、Schwartz 测试 $\varphi$ 的候选极限
\[
 \lim_{t\to\infty}4\sum_x C(x,t)\varphi\left(\frac{x}{a t^{2/3}}\right)
 =\int_{\mathbb R}\widehat\varphi(p)
    \int_\mathbb R \cos\!\big(|p/a|^{3/2}v\big)d\mathcal L_*(v)
    \,\frac{dp}{2\pi}.
 \tag{19}
\]
这里取 $N=a t^{2/3}$，空间 Fourier 权折回动量圆时非主周期的误差由 Schwartz 尾和 $|F|\le1$ 控制。

尚待证明 (18) 或其他足以匹配微观时间的条件。即使 (18) 成立，仍须验证是否存在 $a>0$ 使 (19) 的乘子等于 $\widehat f_{\rm KPZ}(p)$。上述宏观快度极限单独没有作出这个识别。

[classical]: https://github.com/ACACIA0047/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/orientation-refactorization.md
[secant]: https://github.com/ACACIA0047/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/stationary-tangent-schatten-bound.md
