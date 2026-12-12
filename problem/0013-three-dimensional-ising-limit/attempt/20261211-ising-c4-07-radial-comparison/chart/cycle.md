# 二原子层跨三个窗的反向收缩

沿用[逐格收缩 (1)](pinch.md)、[互补位置乘法 (1)](factor.md)、[计数系数 (1)](../commutator/degree.md)和[最高项的分割](../commutator/highest.md#各分割上的等距映射)。只在纯有限原子约化标准楔 $(\mathcal N,\mathcal N',\Omega)$ 内，本页的两原子指全轴恰好两枚，不带非原子部分。所有结论均以这些候选输入为前提。

对两两不交的有界区间 $X,Y,Z$，$E_F$ 为所有原子位置均在 $F$ 的投影，含真空；$\mathcal N_F,\mathcal N'_F$ 是其条件期望的像。记 $P_{IJ}$ 为恰在不交的 $I,J$ 内各有一枚且没有别的原子的投影，$\mathcal H_{IJ}=P_{IJ}\mathcal H$。令 $S$ 为 $\mathcal N$ 的闭 Tomita 算子，$S'$ 为对楔的闭 Tomita 算子。上述各投影与它们交换，因为只按位置及枚数分割，模共轭和推进均保持。

## 结论

取 $B\in\mathcal N'_{Y\cup Z}$，$D\in\mathcal N'_{X\cup Z}$，令
$$
          b_0=P_{YZ}B\Omega,\qquad d_0=P_{XZ}D\Omega .
$$
对任意 $a\in\mathcal H_{XZ}$，$c\in\mathcal H_{YZ}\cap\operatorname{Dom}S$，有
$$
   \boxed{\quad
         |\langle P_{XY} B a,\ P_{XY}D c\rangle|
                          \le\|a\|\|S'b_0\|\|Sc\|\|d_0\| .
        \quad}                                                      \tag{1}
$$
另有对称的右侧上盖 $\|Sa\|\|b_0\|\|c\|\|S'd_0\|$，此时要求 $a\in\operatorname{Dom}S$，不要求 $c\in\operatorname{Dom}S$。注意第一份输入 $a$ 的外端在 $X$，第二份输入 $c$ 的外端在 $Y$。两边输出都是 $\mathcal H_{XY}$ 中的向量，但使用了两种相反的次序。没有把 (1) 读成单个 $P_{XY}B a$ 的范数上盖。

## 四个不同窗

将 $Z$ 有限分割，$P,Q$ 表两枚不同的格。记 $a_P=P_{XP}a,\ c_Q=P_{YQ}c$。用 $B_P,D_Q$ 表 $B,D$ 经对楔条件期望分别压到 $Y\cup P,X\cup Q$ 的算子，不是单独的谱压缩。则
$$
         P_{XY} B a_P=P_{XY} B_P a_P,\qquad
         P_{XY} D c_Q=P_{XY} D_Q c_Q .
$$
第一式可先以 $E_{X\cup Y\cup P}$ 双侧压缩 $B$，由条件期望的双模性等于其像在该投影上的作用。因为 $B$ 已在 $Y\cup Z$ 支撑，期望可再取交，得 $B_P$。第二式同理。$B_P a_P$ 的支撑在 $X\cup Y\cup P$ 且 $X$ 内恰有一枚，$D_Q c_Q$ 相应在 $X\cup Y\cup Q$ 且 $Y$ 内恰有一枚。这里各自保留一个严格计数，因另一算子与该窗的所有剖面交换。因此
$$
        \langle P_{XY} B a_P,P_{XY}D c_Q\rangle
                                    = \langle B_P a_P,D_Q c_Q\rangle .
                                                                    \tag{2}
$$

写 $V_F$ 为 $F$ 端先取 $\mathcal N_F$、$F^c$ 端取 $\mathcal N'_{F^c}$ 的等距乘法。对任意 $A\in\mathcal N_{X\cup P},\ C\in\mathcal N_{Y\cup Q}$ 有
$$
 \begin{aligned}
       \langle B_P A\Omega,D_Q C\Omega\rangle
          &=\langle C^*A\Omega,B_P^* D_Q\Omega\rangle\\
          &=\left\langle
             V_{Y\cup Q}(C^*\Omega\otimes A\Omega),\
             V_{X\cup Q}(D_Q\Omega\otimes B_P^*\Omega)
                \right\rangle .                                    \tag{3}
 \end{aligned}
$$
首式只用两楔对易，未交换 $A,C$ 的次序，也未交换 $B_P,D_Q$。次式左槽用两个同侧支撑不交的输入，按[最高项的结合律证明](../commutator/highest.md#结合律及模共轭)以相反侧的固定代数在第二个窗作真空逼近即可。右槽在第一窗作相同逼近。该步骤不要求位置块有序。

在 (3) 用 $A\Omega\to a_P$，另以 $C\Omega\to c_Q$ 且 $C^*\Omega\to Sc_Q$。后者可在整个 Tomita 核上先逼近，再用 $Y\cup Q$ 的条件期望，其与伴随相容，投影约化 $S$。左槽落在四个窗各有一枚的谱层。因此在右槽只保留 $P_{XQ}d_0$ 和 $P_{YP} S'b_0$，由位置谱的逐块交织即可。结合 (2)，得到
$$
   |\langle P_{XY} B a_P,P_{XY}D c_Q\rangle|
             \le\|a_P\|\|P_{YP}S'b_0\|\,
                               \|P_{YQ}Sc\|\|P_{XQ}d_0\| .         \tag{4}
$$

## 同一格的消失

在递增细分的有限分割中对 (4) 求和，按两份独立的格指标分别用 Cauchy，全部不同格的和已受 (1) 右侧控制。相同格的绝对值和至多
$$
               \left(\sum_P\|P_{XY}B a_P\|^2\right)^{1/2}
               \left(\sum_P\|P_{XY}D c_P\|^2\right)^{1/2} .
$$
两个因子都趋于零，由[逐格收缩 (1)](pinch.md#结论)知，因为 $P_{XY}\le\mathbf1_{\{N_Z=0\}}$，而 $a_P,c_P$ 的格投影在各自输入上等于格奇偶差 $R_P$。故 (1) 成立。互换两份输入以及 $X,Y$，再取共轭给对称版本。

## 三窗的运算

对固定 $B$，$P_{XY}B a$ 只依赖 $a,b_0$，可记为 $m_{X,Z,Y}(a,b_0)$。只需证 $b_0=0$ 时结果为零。先取 $a=P_{XZ}A\Omega$，$A\in\mathcal N_{X\cup Z}$。对 $Z$ 的两端计数收缩参数记为 $\Phi_s,\Phi'_t$。按[计数系数 (1)](../commutator/degree.md)，在
$$
             P_{XY}\Phi_s(A)\Phi'_t(B)\Omega
$$
的原点双展开中，$Z$ 的输出计数为零，故只有两输入次数相等的对角项。固定小实 $s$ 后，$t$ 的一次系数为
$$
             P_{XY}\Phi_s(A)\mathbf1_{\{N_Z=1\}} B\Omega=0,
$$
因为 $\Phi_s(A)$ 与 $Y$ 的计数读数交换，而 $B\Omega$ 在 $Y,Z$ 各一枚的投影为零。故整个双展开中的 $s$ 一次系数均为零。固定小实 $t$ 并交换两算子后，得到
$$
               P_{XY}\Phi'_t(B)\mathbf1_{\{N_Z=1\}} A\Omega
                         =P_{XY}\Phi'_t(B)a=0 .
$$
这里 $\Phi'_t(B)$ 与 $X$ 读数交换，故可取 $X$ 一枚的输入投影。在每个实 $0<t<1$ 的邻域仍可对 $s,t$ 作[共同 Chebyshev 展开](../commutator/degree.md#共同全纯与系数的稳定性)，只需把第二个椭圆改成以该点为心且留在单位盘内的较小椭圆。因此 $s$ 一次系数沿此实区间解析，故处处为零。令 $t\uparrow1$，有强收敛到 $B$，再用 $P_{XZ}A\Omega$ 的稠密性即可。

于是 (1) 给两份反序 $m_{X,Z,Y}(a,b_0)$ 与 $m_{Y,Z,X}(c,d_0)$ 的混合上盖。四个不同窗时出现的两种等距乘法也都以指定次序取值。此处未取得两种收缩的等同或任何一个收缩在全部 Hilbert 张量上的有界性。
