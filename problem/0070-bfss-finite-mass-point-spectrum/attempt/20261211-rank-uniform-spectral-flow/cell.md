# 一块有序区域上的两级图估计

这是改进[球外转移](outer.md) 的局部版本。关键是让壳及方向的截断留在**输入列**中。只在这一局部问题内提取快线，之后通过[二阶截断估计](jet.md) 处理原截断。这里不使用真分层的递归核心半径，也不要求 $qR$ 大。

## 结论

在秩 $N$ 上取 $R\ge(CN)^C$，固定一个空间轴 $e$ 及一个有序真分拆。设 $u$ 为支撑在
\[
 R/4\le r\le 4R,\qquad
 \text{沿 }X_e\text{ 的有序块间相邻谱隙}\ \ge g=R/(C_0N^{3/2})
 \tag{1}
\]
内的物理向量，$C_0$ 是固定足够大的绝对数。未要求块内部隙或矩阵范数更小。以下 $P_N$ 表示可增大的 $C N^C$。以 $B_u=\|h_N^{1/2}u\|+R^{-1}\|u\|$ 记形式尺度。

采用[有序快线](slice.md#一个快投影) 的等距列 $J$，平直化后的输入为 $U$，定义 $F u=J^* U$，在有序域外延零。$F$ 是到该真分拆完整产品物理空间的压缩映射。对任一形式域输入有
\[
 \boxed{\quad
 \|h_s^{1/2} F u\|+\sqrt R\,\|(1-JJ^*)U\|\le P_N B_u .
 \quad} \tag{2}
\]
设 $R^{-1}\le b\le 1$，再要求
\[
 \|u\|\le m_u,\quad
 \|h_N^{1/2}u\|\le b m_u,\quad
 \|h_N u\|\le b^2 m_u . \tag{3}
\]
例如可用三个左端分别除以 $1,b,b^2$ 的和作 $m_u$。$m_u$ 未要求与 $\|u\|$ 可比。则
\[
 \boxed{\begin{aligned}
 \|Q_\alpha^s F u-F Q_\alpha u\|
          &\le P_N R^{-1/4} b m_u ,\\
 \|\mathbf1_{\{\sqrt{h_s}>l\}}Q_\alpha^s F u\|
          &\le P_N(b^2/l+R^{-1/4} b)m_u,\quad l>0 ,\\
 |\mathfrak m_\alpha[u,v]-\mathfrak m_\alpha^s[F u,F v]|
          &\le P_N R^{-1/4} b m_u m_v .
 \end{aligned}} \tag{4}
\]
最后一行对同一胞及尺度内两列成立。$F Q_\alpha u$ 用原切片同一提取映射，没有重新选择快线。第二行不是未截尾的 $h_s$ 图估计。

## 不截去任何快坐标

按[有序切片的精确坐标](slice.md#完整一阶分解) 写 $x=y+z$，慢变量改记 $y$ 以免与尺度 $b$ 混淆，$z_e=0$。以下先在胞内的光滑紧支撑核心上计算，域可稍加宽至隙 $g/2$ 及 $|x|\le 5R$。$\pi$、$K_i$ 和 $E_\alpha$ 取该处记号。把 $e$ 转到第九轴，$n_A$ 遍历跨块实颜色正交基，$w_A=-K_e^{-1}n_A$，$\operatorname{ad}$ 使用实颜色括号。精确式是
\[
 \begin{aligned}
 Q_\alpha&=Q_\alpha^s+E_\alpha+\mathcal R_\alpha,\\
 \mathcal R_\alpha={}& M_\alpha(z)
   +\sum_A\theta_f^A(\gamma^e e_\alpha)
       \big(G(w_A)-[w_A,z]\cdot p_{y,z}\big)
   +\tfrac i2\sum_a\theta_s^a(\gamma^e e_\alpha)
                      \partial_{y_e^a}\log|\det K_e|,\qquad
 G(w)=-\tfrac i2\theta^t\operatorname{ad}(w)\theta . \tag{5}
 \end{aligned}
\]
$[w_A,z]$ 按慢、快两部分分别与动量收缩。式 (5) 直接来自缺失动量的反解。沿 $n_A$ 改变 $x_e$ 时的规范速度为 $w_A$，其它分量的体坐标改变为 $K_i w_A-[w_A,z_i]$，第一项给 $\pi_e$。沿慢方向的半密度只在 $y_e$ 有导数，其它分量的体坐标改变不再作用到行列式。块数多于二时，$[w_A,z]$ 的快部分及 $G(w_A)$ 的纯快部分都保留。

令 $m=\|u\|,\ l_1=\|h_N^{1/2}u\|$。由环境中原势的下界和 $[y_e,z_i]=[x_e,x_i]_{\rm off}$，有
\[
 \|\nabla_{y,z}U\|+\|\sqrt{V_B}U\|
       \le P_N(l_1+\sqrt R\,m),\qquad
 \||z|U\|\le P_N(l_1/R+m/\sqrt R). \tag{6}
\]
用 $\nabla\log|\det K_e|$ 的 $P_N/R$ 界处理密度导数。$|z|$ 的物理梯度界为 $P_N$，因改变规范的速度至多 $C/g$，与其它矩阵的对易子范数至多 $C R/g$。$|z|\le 5R$，在物理空间对 $|z|u$ 应用 (6)，其超荷范数至多 $P_N(m+R l_1)$，列范数由 (6) 给出，故
\[
 \||z|\nabla_{y,z}U\|+R\||z|^2U\|\le P_N(m+R l_1).
\]
因此在 (5) 中 $\|\mathcal R_\alpha U\|\le P_N B_u$。这里没有使用快截断，因而也没有在限制 $|z|$ 处引入新的量子态。

与[混合项估计](scale.md#奇偶性在混合项中的第二次应用) 一样，有
\[
 \|\{Q^s_\alpha,E_\alpha\}U\|
       \le P_N(R^{-1}l_1+R^{-1/2}m).
\]
只需微分快算符在慢变量上的系数，界为 $P_N/R$ 乘快动量，加 $P_N$ 乘快位置，使用 (6) 即得。快宇称的偶部分在该式中有同样界。$J$ 取一个固定垂直于切片轴的选定超荷的快偶核线。设 $X^2=\operatorname{av}_\alpha\|E_\alpha U\|^2$，快隙给
$\|U_-\|\le\|(1-JJ^*)U\|\le P_N R^{-1/2} X$。展开 $(Q^s_\alpha+E_\alpha)U$ 的均方范数，混合项期望至多 $P_N B_u X$，吸收后得到
\[
 \max_\alpha(\|Q_\alpha^sU\|+\|E_\alpha U\|)\le P_N B_u,\qquad
 \|(1-JJ^*)U\|\le P_N R^{-1/2}B_u . \tag{7}
\]
由 $\|\partial_y J\|\le P_N/R$，与 $J^*$ 交换得 (2)。在此之前没有把 $U$ 当成慢单态。

还有一个只在快奇部分使用的估计，
\[
 \|\nabla_y U_-\|\le P_N B_u . \tag{8}
\]
$Q_\alpha^s$ 保持快宇称，对十六行平方取平均，去掉慢规范项。慢势的负部至多 $P_N R$，故左边至多 $P_N(B_u+\sqrt R\|U_-\|)$，由 (7) 即得。这里 $\nabla_y$ 是平直有序坐标内的慢导数。快横面 $z_e=0$ 固定，不需要额外的曲率项。

## 快核行与对角项

令 $P=JJ^*$。从 (5) 分离出含慢导数的部分，记为 $\mathcal R_{\alpha,y}$，它带快奇 Clifford 系数，线性于 $z$，尺寸至多 $P_N |z|/R$。核列的 $|z|$ 一阶矩至多 $P_N/\sqrt R$。故由 (8)，
\[
 \|J^*\mathcal R_{\alpha,y}U\|
       \le P_N R^{-3/2}B_u. \tag{9}
\]
这一步若使用完整 $U$ 的动能界，会留下 $R^{-1}$ 而失去改进。其余余项记为 $\mathcal R_{\alpha,0}$，逐慢纤维有
\[
 \|J^*\mathcal R_{\alpha,0}\|\le P_N/R .
\]
对 $z p_z$ 项先在快空间分部积分，其余只需真空的固定阶矩。具体地，在无量纲快坐标 $\sqrt R z$ 和 $y/R$ 中，$E_\alpha$ 提出 $\sqrt R$，$\mathcal R_{\alpha,0}$ 提出 $1/R$，后者至多为快坐标及动量的二次式。系数及其固定阶导数在有序隙条件下均为秩多项式。选定超荷的系数矩阵可逆且它和逆矩阵的范数至多 $P_N$，见[快线构造](slice.md#一个快投影)。以下使用无量纲核列两次参数微分及固定阶振子矩的 $P_N$ 界。为完整起见给出理由。

* 无量纲快系数矩阵 $L_f$ 的 $L_f J_{\rm symp} L_f^t$ 可正交化为二维斜块。频率和频率倒数至多 $P_N$，因正则辛矩阵及其逆均为等距。相应辛基变换为 $L_f^{-1}$ 乘正交矩阵和分块频率平方根，及其逆都有 $P_N$ 界。核列在此基中为各模式真空。任意固定激发数的子空间上，固定次数的坐标和动量乘积的作用范数由 $P_N$ 控制。
* 对选定超荷的平方和孤立零投影在一点微分。平方的每阶系数导数仍是次数至多二的振子多项式加有界费米二次项。在该点选取上段的基，零空间的约化逆保持总激发数且范数至多 $P_N$。一次、二次投影导数由乘这些多项式及约化逆给出，作用于核列时每次至多增加两个激发。可由固定轮廓预解式微分验证，局部各平方的振子二阶图域相同。由[平行相位公式](slice.md#一个快投影)，沿参考点到端点的直线传输，其连接为投影曲率的一次路径积分，导数至多再用两阶投影导数。参考点取块标量，第 $e$ 轴有序间距为 $2g$，整个路径的模至多 $C R$，有序域凸。故核列及前两阶导数的相同固定阶振子矩均有 $P_N$ 界。

在当前旋转下的慢 Clifford 系数记为 $\sigma_\mu^s$。考虑有限维慢费米乘子
\[
 W_\alpha(y)=J^*\mathcal R_{\alpha,0}J
                      -i\sum_\mu \sigma_\mu^s J^*\partial_{y_\mu}J .
\]
有
\[
 \|W_\alpha\|\le P_N/R,\quad
 \|\partial_y W_\alpha\|\le P_N/R^2,\quad
 W_\alpha(y)=0\ \text{若所有 }y_i\text{ 两两对易}. \tag{10}
\]
前两式由上述振子界。最后一式是[有序二块对角消去](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-finite-mass-point-spectrum/work/block-line-row.md#commuting-cancellation) 的多块版本。下面核对多出的项。

在块内同时对角化。由[对易时的核列](outer.md#其它快超荷在选定线上的作用)，这是每根的横高斯与半填充费米线之积，横动量经实线性变换且有正半密度。$M_\alpha(z)$ 中的慢部分因每根位置协方差的颜色因子是单位矩阵而均值为零；快部分因奇性为零。$z p_z$ 项和 $G(w_A)$ 的纯快费米部分都再乘一个快费米子，快宇称为奇。只剩 $G(w_A)$ 的混合部分和半密度导数。完全如[内禀首项抵消](tube.md#首项抵消)，混合部分中快协方差的对称项给
$\frac i2\sum_{a,A}(K_a w_A)_A\theta_s^a(\gamma^e e_\alpha)$，
其中 $K_a=[t^a,\cdot]$。$\partial_{y_e^a}\log|\det K_e|=-\sum_A(K_a w_A)_A$，故二者抵消。快协方差的斜部在每根的颜色因子为正交复结构，乘该根上 $-K_e^{-1}$ 后是标量，故余下的是实斜矩阵 $K_a$ 的对角根块的迹，为零。

沿对角背景变化，所选相位的参考路径全部在对角组中，逐根旋转等变的真空相位和实正高斯给零连接。两种单位置相位从参考点出发都平行，故在整个对角组只差常相位。非对角的块内方向有非零环面权，等变连接在对角点必须在这些方向消失。该论证允许同一内部块中有联合重根，因为固定的对角环面仍然作用。这证明 (10)。

## 曲率的第二个矩

现在假设 (3)。有
\[
 \|\Delta_y^2 U\|\le P_N R m_u,\qquad
 \Delta_y^2=\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2. \tag{11}
\]
先对环境坐标证明。$K=-\Delta_x/2$，在 (1) 上 $\|(K+V_B)u\|\le P_N R m_u$，来自 $h_N$ 的图界和 Yukawa 项。分部积分给
\[
 \|(K+V_B)u\|^2\ge
  \|V_Bu\|^2-\tfrac12\int(\Delta_x V_B)|u|^2
  \ge \|V_Bu\|^2-P_N R^2 m_u^2 .
\]
二阶导数是二次多项式，显式四次势的系数及项数均至多多项式。还要估计从完整括号到压缩括号的差，其范数至多 $C|z|^2$。由 $g^2|z|^2\le C V_B$，$\||z|^2U\|\le P_N R^{-1}m_u$，再用 $|z|\le4R$ 给 $\||z|^4 U\|\le P_N R m_u$。这就证明 (11)。

定义好区 $\Delta_y\le R^{11/8}$。按[近对易构造](reduction.md#九维联合的版本)，逐块找到两两对易的 $\widetilde y$，保持各块迹且 $|y-\widetilde y|\le P_N R^{11/16}$。$R\ge(CN)^C$ 足以保持线段上跨块有序隙至少 $g/2$。由 (10)、[球外式 (4)–(5)](outer.md#其它快超荷在选定线上的作用) 有
\[
 \begin{aligned}
 &\mathbf1_{\rm good}\left(R\|W_\alpha\|
   +R^{-1/2}\|E_\alpha J\|+|J^* S_{ij}^f J|\right)
                \le P_N R^{-5/16},\\
 &\|\mathbf1_{\rm bad} U\|\le P_N R^{-7/4} m_u .
 \end{aligned} \tag{12}
\]
第二式用 (11) 除以 $R^{11/4}$。好区界只涉及纤维算符。没有对好坏区的指标函数求导。

## 合成

将 $Q_\alpha^s F u-F Q_\alpha u$ 展开。含 $Q_\alpha^s$ 的慢导数只剩 $-i\sigma_\mu^s(\partial_{y_\mu}J^*) U$。与 $-J^*\mathcal R_{\alpha,0}U$ 在 $PU$ 上合为 $-W_\alpha F u$，在 $(1-P)U$ 上合计至多 $P_N R^{-1}\|(1-P)U\|$。按 (7)、(9)、(12)，这些量和 $J^*\mathcal R_{\alpha,y}U$ 均至多 $P_N R^{-1/4} b m_u$。快超荷项 $J^* E_\alpha U$ 在好区用 $J^*E_\alpha J=0$，再用 (7)、(12)，至多
$P_N R^{-5/16} b m_u$。在坏区直接用 (12) 和 $P_N\sqrt R$ 的行范数，至多 $P_N R^{-5/4}m_u$。因 $b\ge R^{-1}$，第一条 (4) 成立。

对 $Q_\alpha u$ 再用 (2)，它有相同支撑、列范数至多 $b m_u$，能量半范数至多 $b^2m_u$。所以 $\|h_s^{1/2} F Q_\alpha u\|\le P_N b^2 m_u$。由第一条 (4) 即得第二条。

最后在[自旋恒等式 (2)](spin.md#直接恒等式) 中比较 $\langle Q_\alpha u,S_{ij}v\rangle$ 等内积。对两边同时提取，(2)、(7) 对 $Q_\alpha u$、$v$ 分别给快补误差至多 $P_N R^{-1/2}b^2 m_u$、$P_N R^{-1/2} b m_v$。剩余快自旋由 (12) 对 $v$ 的投影列估计，代价至多 $P_N R^{-5/16} b m_u m_v$。同理普通内积也可比较。用第一条 (4) 把 $F Q_\alpha u$ 换成 $Q^s_\alpha F u$，得到 (4) 最后一条。

(2) 的一般输入由形式核逼近。对 (3) 的一般输入，在稍宽胞内图核逼近，也可用局部椭圆正则性后卷积并取规范平均。$Q_\alpha u$ 只需形式图逼近。所有估计允许胞的边界裕量固定倍数改变，最终由闭性保留。整个论证只处理给定有序区域中的输入，不设该区域自身的边界条件。
