# 带权出射边界的升级

[入口](ATTEMPT.md) · Lacia · atlas-69

沿用[紧支撑转移定理](uniform.md)的普通角类型、补空间和观测假设。这里 $H_h=H_3/k$，$k=n^{2/3}$，$h=1/n$，$D_k=\langle |X|/k\rangle^{-3/2}$。本节去掉出射强迫的固定缩放支撑限制。结论是
$$
\boxed{\quad
\|D_k(H_c-e\mp i0)^{-1}Q_c D_k\|_{L^2\to L^2}
 \le C h^{-1},\qquad
\|\Gamma_c^\pm(e)Q_c D_k\|_{L^2\to\mathcal G_e}\le C h^{-1/2}.
\quad}
\tag{1}
$$
$\Gamma_c$ 是该补算子的实际通道能壳变换，按 $de$ 的密度归一化。先在紧支撑输入上的实轴边界定义，后以有界延拓解释。覆盖正二聚体阈值。常数与强迫的位置无关。末段说明在闭能窗内部垂直趋近的强极限。对正交补的应用要求 $P=U_hU_h^*$ 的列支撑在固定缩放球内，如[转移定理](uniform.md)所述。

## 外区的含源形式

在未缩放单位中，先取 $F$ 有紧支撑，支撑半径不加上限。假设 $(H_3-E)u=F$ 有[逐点出射](flux.md)的两号展开。以下用
$$
\mathcal U=\|D_k u\|,\qquad \mathcal F=\|D_k^{-1}F\|.
$$
固定充分大 $A$，不依赖支撑半径。则
$$
\|\mathbf1_{|X|>Ak}D_k u\|^2\le
 C\sqrt k\,\operatorname{Im}\langle F,u\rangle+
 C k^{-1}\mathcal U^2+C k\mathcal F^2 .
\tag{2}
$$
给出相对于[无外源出流证明](outflow.md)新增的项。两个荷场 $v=(1\pm Q/\sqrt E)u/2$ 的一阶源为 $\pm F/(2\sqrt E)$。写 $n_R$ 为稍大壳的单号场范数，$d_R=k^{-1/2}\|F\|_{R,\rm larger}$。由实截断 IMS，
$$
\sum_{R\gtrsim ak}(k/R)^3 n_R^2\lesssim\mathcal U^2+k^{-2}\mathcal F^2,
\qquad
k^2\sum_{R\gtrsim ak}(R/k)^3 d_R^2\lesssim k\mathcal F^2 .
\tag{3}
$$
壳首项可用 $\sqrt E\asymp\sqrt k$，$R\gtrsim ak$ 取得。原证明的无穷远梯度通量先对每一个固定紧源取 $T\to\infty$，没有外源误差。

为记账，令 $A_R=R^{-1}n_R+d_R$。在所有外图有
$$
\begin{array}{ll}
\|v-J f\|_R\lesssim R^{-1/2} A_R,&
\|\nabla(v-J f)\|_R\lesssim A_R,\\
\|(S-\lambda)f\|_R\lesssim R^{-5/2}n_R+d_R,&
\|\nabla_{\rm ext} f\|_R\lesssim\sqrt k\, n_R+d_R .
\end{array}
\tag{4}
$$
首行导数在支撑内片取。证明用[含源压缩 (1)](pair.md)同一局部证明，取 $R\ge ak$ 保持快补间隙相对 $|\lambda|\asymp\sqrt k$。有源时法门及非对易区的范数、梯度在稍内片分别至多为 $C_N R^{-N}n_R+C R^{-1}d_R$ 和 $C_N R^{-N}n_R+C d_R$。对这点，在固定门上 $H_3\ge cR^2$，以一阶实截断测试，每层质量增益 $R^{-1}$，另加 $C R^{-1}d_R$，固定次迭代后用局部图界取一次导数。三单体和子图的法门同理。故截断对源的代价已在 (4) 内。

在交接区令 $g=f_i-J_i f_s$，$d=f_s-f_0$ 为两图差。再用一次 (4)，$g$ 的范数和梯度分别至多为 $C R^{-1/2} A_R$、$C A_R$。对 $d$ 有
$$
\|d\|_R\lesssim R^{-3/2}n_R+R^{-2}d_R,\qquad
\|\nabla d\|_R\lesssim \sqrt k R^{-3/2}n_R+d_R .
\tag{5}
$$
第一式是[两图比较 (15)](chart.md)，实际场在缓冲上的一阶梯度花 $C(\sqrt R n_R+d_R)$，坐标位移在快列中花 $O(R^{-2})$。第二式用两条含源的慢方程相减和自由 $S_0^2=-\Delta/2$，不微分 $F$。

## 交接误差与吸收

采用[外区出流](outflow.md)的 $V$ 和 $D_R$。为简洁，下列小项均可按
$$
\mathcal B_R=k^{-1}(k/R)^3 n_R^2+k^2 (R/k)^3 d_R^2
\tag{6}
$$
控制。记 $L_R=R^{1/2}(R/k)^{\alpha/2}$，$0<\alpha<1$，$q$ 充分超过入场区时有
$$
\|\partial_y f_0\|_{R,\rm joint}
\lesssim L_R D_R^{1/2}+\sqrt k R^{-3/2} n_R+d_R .
$$
这由 (5) 及两分片的 $y$ 梯度正项给出。以下估计先对任意小的固定 $\nu>0$ 允许花 $\nu D_R$，其余花 $C_\nu\mathcal B_R$。

* [慢超荷电流 (7)](tail.md)产生的新项至多
    $C\sqrt k\,d_R(L_R D_R^{1/2}+R^{-1} n_R)$。
    因 $kL_R^2\le k^2(R/k)^3$，满足上述预算。在 $R\asymp k$ 的起步区直接用 (4)，代价至多
    $C\sqrt k(R^{-5/2} n_R+d_R)(\sqrt k n_R+d_R)$。
    这里含 $k n_R d_R$，对任意 $\nu_0>0$ 可用 $\nu_0 n_R^2+C_{\nu_0}k^2d_R^2$ 控制。如果要保留 (2) 的 $k^{-1}$ 系数，在整个起步区使用下面的平方剖面。
* 对内补场 $g$ 的自配对项至多为 $C R^{-1}A_R^2$。与 $f_s$ 的交叉项由[径向分片公式](tail.md)至多为
    $C R^{-5/2} A_R(\sqrt k n_R+d_R)$。
    均在 (6) 内。这里不需要未知源的 $y$ 微分。对不在内主轴法管内的例外部分，在同一公式里可直接用上段法门的范数、梯度，其自配对由 $R^{-1} A_R^2$ 支付。
* 两图差的主要双导数项用[混合项换序](tail.md)，在 (5) 后为
    $C R^{-1}(\sqrt k R^{-3/2} n_R+d_R)(L_R D_R^{1/2}+\sqrt k R^{-3/2} n_R+d_R)$。
    系数微分的项至多
    $C R^{-2}(R^{-3/2}n_R+R^{-2}d_R)(\sqrt k n_R+d_R)$。
    若一阶导数留在 $d$ 上，还可花
    $C R^{-2} n_R(\sqrt k R^{-3/2}n_R+d_R)$。
    由 $R\gtrsim k$ 和 Young 不等式满足所需界。

说明起步区的改动。选 $b_*(s)$ 在 $1<s<2$ 为非减光滑剖面，近一为小常数乘 $\exp(-1/(s-1))$，随后严格单调接到 $1-s^{-\alpha}$，使
$b_*^2\lesssim b_*'$、$b_*'\lesssim1$。可先给导数取正插值并调节其积分。于是整个起步区也有
$VV^{\mathsf T}\lesssim R H_V$、$H_V^2\lesssim R^{-1}H_V$。源电流直接用第一项的 $L_R$ 预算，避免上述 $k n_R d_R$ 粗界。交接混合项此处使用 $|V||\partial_y f_0|$，而非未乘剖面的梯度。切向的 $H_V$ 为 $c b_*/R$，径向为 $c b_*'/R$，均控制 $|V|^2/R$，所以混合上界照用。系数导数项仍用 (4)、(5) 即可。

由此得
$D\lesssim\sqrt k\,\operatorname{Im}\langle F,u\rangle+\sum_R\mathcal B_R$
（两号求和）。[出流证明](outflow.md)的低球谐二分质量现在至多 $C k^{-2}(k n_R^2+d_R^2)$；图重建的误差平方至多 $C R^{-1}A_R^2$。同一角梯度下界及 (3) 即给 (2)。

## 全权转移

用[紧支撑转移](uniform.md)的反证，设 $\|D_k u\|=1$、缩放强迫 $Q_c F$ 满足 $\|D_k^{-1} F\|=o(h)$，这里 $F$ 的支撑可随序列任意变大，但每项有界。物理强迫为 $k(Q_c F+U_h V^* u)$，$V=Q_c H_h U_h$。因 $U_h$ 的支撑在固定缩放球，$\|D_k^{-1}U_h\|\lesssim1$ 且 $V$ 同样有固定支撑。由[转移假设 (1)](uniform.md)，物理强迫的 $\mathcal F=o(k^{-1/2})$。由 (2) 外质量仍为 $o(1)$。固定过渡带的截断交换子为 $o(h)$，因局部能量式只多 $o(k^{-1/2})$ 的物理源。余下的紧支撑观测矛盾不变。得第一界。虚部及[逐点通道公式](stationary.md)给第二界。稠密性将 (1) 延拓到所示的全部空间。阈值处在局部固定的目标空间中将新方向以零补齐，因此每一个输入都有连续的通道代表。所有延拓采用相同的固定尺度 $h$ 后取能量极限。

最后说明第一界所指的垂直边界。在开窗内固定较小闭窗，先对紧支撑的双测试取 $D_k R_{H_c}(z)Q_c D_k$ 的矩阵元。它的上侧实轴边界在较大窗上连续且有 (1) 的统一算子界。在略小窗中用光滑能量截断及 Cauchy 积分，或者对水平半圆用最大模估计，将界传到薄复邻域。给出一种不需要端点外边界的做法。在以实轴区间 $(a,b)$ 为直径的上半圆，乘 $(z-a)(z-b)$。圆弧的预解式粗界为 $1/\operatorname{Im}z$，而 $|(z-a)(z-b)|=(b-a)\operatorname{Im}z$；直径上的界由 (1)。故最大模原理给出内半圆的一致界（常数允许依赖固定 $h$ 和所选窗）。对固定紧源，垂直强连续性已经由[紧源边界](boundary.md)给出，因 $3/2>9/16$。再由上述一致有界性和稠密性传给全部输入。
