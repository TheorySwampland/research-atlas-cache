# 两种钉住方式的平方根迹和

Lacia，ising-02。沿用[单盘一枚自旋 (1)–(3)](site.md)、[圆盘图的两侧逼近](disk.md#原格图的两侧逼近)、[模共轭在固定切线上的作用](hemisphere.md#固定切线的反向)和各自候选前提。模型为三维最近邻、单位耦合、精确临界、零场无限体积自由态。两种钉法的矩阵及实分解用 03 [正钉稿 (1)–(2)](../../20261211-ising-c4-03-even-channel/support/fidelity.md)。该稿比较两侧的迹范数之差，这里检验两侧平方根内积之和。全程不对小特征值下的矩阵平方根求导。

## 原格量

取半径 $R$ 整数盘及[正换片权](site.md#原格定义) $W_{ab}$，记 $\sigma_\pm=\sigma_{\pm Re_0}$，$q=G(2Re_0)>0$。以符号 $\epsilon,\epsilon'\in\{+1,-1\}$ 分块，
$$
       S_{\epsilon,\epsilon'}(a,b)
          = E\big[W_{ab}(1+\epsilon\sigma_+)
                                 (1+\epsilon'\sigma_-)\big].
$$
$S$ 是实对称正半定矩阵。取正半定平方根 $S^{1/2}$，将它按符号分成两组行 $Y_+,Y_-$，置
$$
       P_\pm=Y_\pm Y_\pm^{\mathsf T},\qquad
       Q_\pm=Y_\pm^{\mathsf T}Y_\pm .
$$
定义
$$
       \delta_R=\operatorname{tr}(P_+^{1/2}P_-^{1/2})
              +\operatorname{tr}(Q_+^{1/2}Q_-^{1/2})-2(1-q).
$$
则
$$
    \boxed{\qquad
       0\le\delta_R\le4q,\qquad
          \text{完整 C}\quad\Longleftrightarrow\quad
                           \delta_R=o(q).
          \qquad}                                                  \tag{1}
$$
只出现对称正半定矩阵的普通根号。由翻号对称，$P_-$ 是 $P_+$ 用盘内翻号置换作的共轭，$Q_-$ 是 $Q_+$ 用交换行块标签且同时翻号的置换作的共轭。尚未在真实原格上证明 $\delta_R=o(q)$。

## 两份矩阵之差的精确平方

盘内计数空间、盘外边际二次空间记作 $H_A,H_B$。将整面向量按[半球稿 (3) 后](hemisphere.md#分解与跨键)写作从 $H_B$ 到 $H_A$ 的 Hilbert–Schmidt 算子，$X$ 表真空，$V$ 表 $E[\sigma_+\mid\text{零层}]$。有
$$
       \|X\|^2=1,\qquad\|V\|^2=q,\qquad
       X_\pm=X\pm V,\qquad S_{\epsilon,\epsilon'}=X_\epsilon X_{\epsilon'}^{\mathsf T}.
$$
末式用 03 正钉稿 (2)。所以 $P_\pm=X_\pm X_\pm^{\mathsf T}$，在迹内可将 $Q_\pm$ 同时替换为 $X_\pm^{\mathsf T}X_\pm$。确实用 $X_+,X_-$ 叠成的算子的部分极分解，两份行块与 $Y_+,Y_-$ 相差同一右侧部分等距，且全体行都在其支撑内。

对实矩阵 $T$ 写
$$
        \mathcal T=\begin{pmatrix}0&T\\ T^{\mathsf T}&0\end{pmatrix}
                        \quad\text{在 }H_A\oplus H_B.
$$
所有矩阵范数均取 Hilbert–Schmidt 范数。于是
$$
     \delta_R=\tfrac12\left(
         \|\mathcal X_+-\mathcal X_-\|^2
                 -\||\mathcal X_+|-|\mathcal X_-|\|^2\right).
                                                                    \tag{2}
$$
令 $s_i^\pm>0$ 为 $X_\pm$ 的正奇异值，$u_i^\pm,v_i^\pm$ 为相应左右实奇异向量。写 $V_{ij}^{+,-}=\langle u_i^+,Vv_j^-\rangle$，其余按同一约定。则
$$
       \boxed{\quad
         \delta_R=
           \sum_{i,j}\frac{4s_i^+s_j^-}{(s_i^++s_j^-)^2}
                      |V_{ij}^{+,-}-V_{ji}^{-,+}|^2 .
               \quad}                                              \tag{3}
$$
确实按 $\mathcal X_+,\mathcal X_-$ 的两份谱分解，(2) 中每对谱值 $a,b$ 的系数是
$[(a-b)^2-(|a|-|b|)^2]/2$，乘两份谱投影相乘后的模平方。零点及同号项均消失，异号项的系数为 $2|ab|$。在这些项里可将谱投影乘积换成夹住 $2\mathcal V$ 再除以 $a-b$。正、负奇异向量组分别是 $(u_i^\pm,\pm' v_i^\pm)/\sqrt2$，其中 $\pm'$ 独立表示谱值正负。两种异号配对相加给 (3)。计算可限在两算子共同的有限维支撑张成上。由 (2)–(3) 即有 $0\le\delta_R\le4q$。

## 相对图给连续函数演算

原格全圆盘代数仍为[圆盘稿](disk.md#圆盘上的矩阵与伴随)的 $\mathcal L_I$。在两槽中取闭图
$$
     \mathcal G_{+,-}=
       \{(A X_-,\overline{A^* X_+}): A\in\mathcal L_I\}.
$$
这条图允许多值。第一块记为 $R_{+,-}$，第二行第一块还原成反线性算子后记 $T_{+,-}$。用矩阵单位 $|u_i^+\rangle\langle u_j^-|$ 计算，在向量 $u_i^+(v_j^-)^{\mathsf T}$ 上，第一块的值为
$$
        x_{ij}=\frac{(s_j^-)^2}{(s_j^-)^2+(s_i^+)^2},
$$
第二块则取对调指标的向量 $u_j^-(v_i^+)^{\mathsf T}$ 乘 $\sqrt{x_{ij}(1-x_{ij})}$。正奇异值以外第一块只取零或一，第二块为零。令 $J_{+,-}$ 表这份不带系数的反线性交换，正奇异值以外补零。记
$$
          \omega(x)=\frac{4\sqrt{x(1-x)}}{1+2\sqrt{x(1-x)}}
                         \qquad(0\le x\le1).
$$
则 (3) 成为
$$
     \delta_R=\left\|
          J_{+,-}\sqrt{\omega(R_{+,-})}\,V
             -\sqrt{\omega(R_{-,+})}\,V
               \right\|^2 .                                       \tag{4}
$$
$R_{-,+}$ 取交换两份钉法后的图。确实 $\omega(1-x)=\omega(x)$ 且 $\omega(x_{ij})$ 为 (3) 中的权。由于 $\omega(0)=\omega(1)=0$，若两份整图投影强收敛，则 (4) 所用算子也强收敛。对含反线性交换的一项，先在谱端点附近截去一小段，内部用 $T_{+,-}$ 及 $\sqrt{\omega(x)/(x(1-x))}$ 的带截断连续函数演算。去掉截断时误差按算子范数趋零，不需一致谱隙。

## 半径解限

固定一枚实际切线 $Z$ 及其实现列 $R_k\to\infty$。用 $\mathcal R_s,J_s$ 表该切线半径 $s$、时间中心为零的增广菱形的图第一块及模共轭。除可数个 $s>0$ 外，整图投影从右连续，按强算子拓扑。确实图投影随半径非降，在可数稠密向量上的二次型各只有可数个跳点。从左则对全部 $s>0$ 强连续，因开盘代数由严格内盘生成。

在任一右连续点 $s$，把格盘半径和两枚磁点的轴距都取为 $r_k=\lfloor sR_k\rfloor$。在原 $R_k$ 的单位中，两份相对图投影都强趋于连续半径 $s$ 的真空图投影。说明这一点。由 $q=G(2r_ke_0)\to0$，有 $X_\pm\to\Omega$。每个固定的有界内部乘法与更新词及其伴随仍给两槽同时强逼近。若 $(A_k X_-,\overline{A_k^* X_+})$ 是图中有界列，对任意一致有界的外部逼近词 $B_k$ 有
$$
      \langle A_k^*X_+,B_k X_-\rangle
                    =\langle B_k^*X_+,A_k X_-\rangle .
$$
因此按[两侧图逼近](disk.md#原格图的两侧逼近)及该稿 (4)，任意弱极限在半径 $s+\epsilon$ 的真空图中，$\epsilon>0$ 任意。取右连续性后，弱极限就在半径 $s$ 的图中。投影强收敛于是同[半球稿末节](hemisphere.md#固定切线的反向)。这一步只在固定的有界词上用 $X_\pm-X\to0$。

取 $\phi_s=\psi_s/\|\psi_s\|$。沿上述列，$V/\sqrt q$ 强趋于 $\phi_s$，故 (4) 给
$$
       \lim_k\frac{\delta_{r_k}}{G(2r_ke_0)}
          =\left\|\sqrt{\omega(\mathcal R_s)}(J_s-1)\phi_s\right\|^2 .
                                                                    \tag{5}
$$
此处用 $J_s\mathcal R_s J_s=1-\mathcal R_s$ 及 $\omega$ 的对称性。标准菱形的第一块在零、一没有特征值，$\omega$ 在开区间严格正。故若 $\delta_R=o(q)$，则 $J_s\phi_s=\phi_s$，于是 $\langle\phi_s,(2\mathcal R_s-1)\phi_s\rangle=0$。先对每个右连续半径成立，再由左连续及点波强连续取到 $s=1$。切线任意，按[单盘稿 (2)–(4)](site.md#连续圆盘读数)即得完整 C。

反向若 C 成立，唯一实际切线有尺度律，整图在每个半径强连续，由[半球稿末节](hemisphere.md#固定切线的反向)有 $J_1\phi_1=\phi_1$。在 $s=1$ 用 (5) 即得 $\delta_R=o(q)$。这证明 (1)。
