# 整个低谱带在波长球外的线性转移

将[有序切片](slice.md) 的残差估计改为**算符之间的差**。本节取未伸缩变量 $x$，$0<q\le1$，$\Pi_q=\mathbf1_{[0,q^2]}(h_N)$。不要求 $Q_\alpha$ 在谱带上近似一个固定的带符号数。包含零模，也没有半径矩假设。

## 命题

取 $H\ge(CN)^C$，$L=H/q$，取实径向截断 $\chi$，在 $r\le L$ 为零，$0\le\chi\le1$，导数至多 $C/L$。有从 $\operatorname{Ran}\Pi_q$ 到真分拆产品直和的压缩映射 $G$，像包含于 $\mathbf1_{[0,4q^2]}(h_s)$，满足
\[
 \begin{aligned}
 &\|Q_\alpha^s G-G Q_\alpha|_{\operatorname{Ran}\Pi_q}\|
               \le C N^C H^{-1/3}q ,\\
 &\boxed{\quad
  |\mathfrak m_\alpha[\chi f,\chi g]
       -\mathfrak m_\alpha^s[Gf,Gg]|
       \le C N^C H^{-1/3}q \|f\|\|g\|,
       \qquad f,g\in\operatorname{Ran}\Pi_q .\quad}
 \end{aligned} \tag{1}
\]
$C N^C$ 只表示绝对的秩多项式上界。$G$ 与超荷标签无关。证明用到有序快线在**对易**背景下为共同快真空。在非对易背景下先只用一个超荷的快线，再估计其它快超荷作用到这条线上的大小。

## 预备估计

取[有序切片](slice.md#分解和局部量) 的外壳平方分割，略去内项，在 $r\ge L$ 使壳分割平方和为一。可使首壳支撑在 $L/2\le r\le 2L$。在每壳 $r\asymp R$ 取分量长度至少 $r/4$ 的轴，取 $a=3/2$，间隙下限 $g=R N^{-3/2}/100$。每个非零项都真分裂。记 $U$ 为乘 $\chi$、上述掩码及[快截断](scale.md#带一个快坐标的估计)，转入有序平直切片后的列。取 $f$ 为 $\Pi_q$ 内单位列。以下 $U$ 及其范数指所有壳和所有列表的直和，指定一个 $R$ 时只取该壳的全部标号。用 $P_N$ 表示可增大的 $C N^C$。

使用[改进误差证明 (3)–(6)](scale.md#带一个快坐标的估计)，其中带符号右乘项取零，得到
\[
 \begin{aligned}
 &\left|\|U\|^2-\|\chi f\|^2\right|\le P_N/L^2,\qquad
 \|\mathcal R_\alpha U\|\le P_N/L,\\
 &\left(\sum_R\|(1+\Delta_b)U_R\|^2/R^2\right)^{1/2}
       \le P_N/\sqrt L,\qquad
       \Delta_b^2=\sum_{i<j}\|[b_i,b_j]\|_{\rm HS}^2,\\
 &\max_\alpha\left(\|Q_\alpha^s U\|+\|E_\alpha U\|\right)
                  \le P_N(q+L^{-1}).
 \tag{2}
 \end{aligned}
\]
为核对参数，原输入的十六超荷范数均至多 $q$。全部标量分割及快截断的交换子在直和上至多 $P_N/L$，$\chi$ 的成本至多 $C/L$。与[混合项估计](scale.md#奇偶性在混合项中的第二次应用) 一样，$\{Q_\alpha^s,E_\alpha\}$ 改变快宇称，乘奇部分的快隙界后给每壳 $P_N R^{-1}$ 乘均方快超荷范数，可以平方吸收。这给出末行。第二行用 $\|\sqrt{V_B}\,U_R\|\le P_N\sqrt R$，因为块内对易子与完整对易子的压缩只差 $[z,z]$ 的块内部分，$|z|\le2$。这些估计没有将 $Q^s$ 的单态平方公式用在 $U$ 上。

在每个有序胞取[选定快线](slice.md#一个快投影) $J$，$P=JJ^*$。由快隙，
\[
  \sum_R R\|(1-P)U_R\|^2\le P_N q^2 . \tag{3}
\]
选定的快超荷可随标号改变，逐项用所有十六行的平方和即可。以下记 $F f=J^*U$。它是压缩映射，含全部掩码、$\chi$ 及快截断的乘法，像在各产品的物理空间。

## 其它快超荷在选定线上的作用

取壳尺度 $R$，$|b|\le3R$、有序隙至少 $g/2$。对每个单位方向 $\partial_b$ 及任意实单位超荷标签，有
\[
 \begin{aligned}
 &\|E_\alpha J\|\le P_N\sqrt R,\qquad
  \|\partial_b(E_\alpha J)\|\le P_N/\sqrt R ,\\
 & |J^* S_{ij}^f J|\le P_N,\qquad
    |\partial_b(J^* S_{ij}^f J)|\le P_N/R .
 \tag{4}
 \end{aligned}
\]
$S_{ij}^f$ 是快费米自旋。以上是快变量列的范数。可在加宽有序域内重选[径向平行相位](slice.md#一个快投影)，仍有 $\|\partial_bJ\|\le P_N/R$。将 $b$ 除以 $R$，快坐标换成 $\sqrt R z$，快超荷提出 $\sqrt R$ 后各系数及其一阶导数至多 $P_N$。选定超荷的系数矩阵有 $P_N$ 界的逆矩阵。将其平方展开为正的玻色二次型和范数至多 $P_N$ 的费米矩阵，得到
\[
  \|(p',z')u\|\le P_N(\|\widehat E_* u\|+\|u\|).
\]
这里 $\widehat E_*$ 是无量纲的选定快超荷。先用于核列，再对 $\widehat E_* J=0$ 求导，用于核列导数，得到 (4)。固定秩可先在共同振子图域上用孤立谱投影微分，该图域与上式的振子一阶图域等价。

在 $b$ 各分量对易时，
\[
 E_\alpha J=0\quad(\text{全部 }\alpha),\qquad J^* S_{ij}^f J=0 . \tag{5}
\]
确实，在块内同时对角化后，写 $d$ 为跨块根的中心差，$e$ 为切片轴。$d_e\ne0$，故从 $z_e=0$ 到 $d^\perp$ 的正交投影限制是可逆线性变换。按体积平方根相应酉变换，切片的 $\pi$ 正是横动量，因为它在 $e^\perp$ 的投影为原切片动量，并满足 $d\cdot\pi=0$。$d\wedge z$ 不受投影影响。[快平方 (7)](tube.md#中心处) 的逐根半填充真空在该根自身的电荷为零，给出公共快核列。选定线是一维，必为这条线。快协方差的斜部含无迹的颜色复结构，给出自旋均值零。

## 近对易与坏集

取 $0<\nu\le c N^{-C}$。在 $\Delta_b\le\nu R^2$ 区域，逐块使用[近对易构造](reduction.md#九维联合的版本)，另得同时对角化组 $\widetilde b$，且 $|b-\widetilde b|\le P_N\sqrt\nu\, R$。块中心不变。取 $\nu$ 足够小，线段保持各隙至少 $g/2$，因为块内压缩的每个有序本征值对 Hilbert–Schmidt 范数是 1-Lipschitz。于是 (4)、(5) 使 (4) 的两个零阶界均多一个 $\sqrt\nu$。在其余区域，由 (2) 的逐壳估计，
\[
 \|\mathbf1_{\{\Delta_b>\nu R^2\}} U_R\|
           \le P_N\nu^{-1} R^{-3/2} . \tag{6}
\]
关键是对 $J^*E_\alpha U_R$，即使在好区也要使用快正交补。因为 $E_\alpha$ 改变快宇称，$J^*E_\alpha J=0$。由 (3)、(4)、(6)，先以 $P_N\sqrt{\nu R}$ 乘好区正交补范数，再以 $P_N\sqrt R$ 乘坏区的范数，对所有壳平方求和，得
\[
 \|J^*E_\alpha U\|\le P_N\left(\sqrt\nu\,q+\nu^{-1}/L\right). \tag{7}
\]
相同的好坏区分解使快自旋标量对 $F f$ 的作用范数至多 $P_N(\sqrt\nu+\nu^{-1}L^{-3/2})$。

## 图与自旋的比较

在 $F Q_\alpha f$ 中将超荷移过标量掩码、$\chi$ 和快截断，误差至多 $P_N/L$。转入切片后按[完整一阶分解](slice.md#完整一阶分解) 使用 (2) 及 (7)。$J$ 的慢导数再付 $P_N/L$。取 $\nu=H^{-2/3}$，$H$ 足够大，得
\[
 \|(Q_\alpha^sF-FQ_\alpha)\Pi_q\|\le P_N H^{-1/3}q .
\]
令 $G=\mathbf1_{[0,4q^2]}(h_s)F|_{\operatorname{Ran}\Pi_q}$。以 $q$ 为单位用[球内式 (4)](inner.md#真分拆目标) 同一补空间论证，得 $\|G-F|_{\operatorname{Ran}\Pi_q}\|\le P_N H^{-1/3}$ 及 (1) 的第一行。

由 (2)、(3) 及上面的快自旋界，对 $\Pi_q$ 内的两列有
\[
 \left|\langle\chi u,S_{ij}\chi v\rangle
          -\langle G u,S_{ij}^s G v\rangle\right|
            \le P_N H^{-1/3}\|u\|\|v\| .
\]
把两边的自旋换成恒等算符也成立。掩码的平方和覆盖外区，慢、快自旋相加给原自旋，正交补的交叉项用 (3)，其余正是已估计的快自旋均值。最后在[自旋式 (2)](spin.md#直接恒等式) 中将超荷移过 $\chi$、比较自旋内积并用已经证明的超荷差，得到 (1) 第二行。这些计算可从图核逼近开始，各估计按 $\|f\|+q^{-1}\|h_N^{1/2}f\|$ 齐次延拓，最后只对低谱带内的输入及其超荷像使用算符范数界。
