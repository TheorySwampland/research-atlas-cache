# 真实法向能量的大推进在原能量型图中强收敛

**第三批，候选条件定理。** 用[双交换差的极限 (1)–(7)](second.md)、[径向平方和 (1)–(5)](radial.md)、[初步估计 (4)–(5)](null.md)，另用 02 [单条切线的双交换差 (1)](../../20261211-ising-c4-02-entropy/review/local.md)及其上游，t16x [有序乘积 (1)–(3)](../../20261211-ising-kac-fold/path/product.md)。本页不用原格数值、不假定尺度律。保留各候选输入。

## 结论

固定实际切线。令 $\psi$ 为[径向稿](radial.md)指定的双楔波，具体为以下任意有限线性组合。

* 由一枚紧局域、有界算子的小光滑 Poincaré 群卷积出发作[高斯双楔表示](../boost/strong.md#双楔向量)，两表示由同一向量给出。
* [双楔磁波 (2)–(4)](../energy/packet.md)中有左右两份 Schwartz 测试表示的单磁波。

采用 $T_f=\tau B_\epsilon L_f B_\epsilon^*$，$L_f=D^* f D$，$\tau=\sqrt2\epsilon$，$A=(a+b)/\sqrt2$，$H_f=bG_{f(0,\cdot)}$。则对任意实或复 Schwartz 面窗 $f$，可另加常数，
$$
 \boxed{\quad
         \lim_{\epsilon\downarrow0}
             \|(1+A)^{1/2}(T_f-H_f)\psi\|=0 .
 \quad}                                                            \tag{1}
$$
这里 $A$ 是固定的物理正能量。特别 $\sqrt a\,T_f\psi\to\sqrt a\,H_f\psi$ 强收敛，未乘趋零的系数。没有给 $\|a T_f\psi\|$ 的一致上盖。

## 以非负型作下限

先对光滑紧支实窗。以 $P_\epsilon=P/\tau$，$P_*(f,g)=\tfrac12\langle\psi,H_{f_y g_y}\psi\rangle$，$B=P$ 加端点项，均按[上一稿](second.md)和[初始公式 (1)–(2)](defect.md)。则
$$
 \begin{aligned}
   P_\epsilon(f,f)
       &=\|\sqrt a\,T_f\psi\|^2
                   -\Re\langle T_f\psi,T_f a\psi\rangle,\\
   P_*(f,f)
       &=\|\sqrt a\,H_f\psi\|^2
                   -\Re\langle H_f\psi,H_f a\psi\rangle .
 \end{aligned}                                                       \tag{2}
$$
说明第二式。按 02 域上结论，$\mathsf L=2ab$，
$\tfrac12[G_l,[\mathsf L,G_l]]=G_{(l')^2}$，$l=f(0,\cdot)$。故在 $b$ 正紧带内，$\tfrac12[H_f,[a,H_f]]=\tfrac12 b G_{(l')^2}$。$G_l$ 保持该带上的 $a$ 型域。两侧的配对按正紧带穷尽，右端普通范数型受 $\langle b\rangle$ 上盖，端点项由 $\|b\psi\|\|b a\psi\|$ 有界且收敛，故非负的中间能量也可单调传递。$b=0$ 的真空两侧为零。这给第二式，包含 $\sqrt a H_f\psi$ 的入域。

已知 $T_f\to H_f$ 在每枚 $\operatorname{Dom}A$ 输入上普通强收敛。由 (2) 的端点项收敛和闭正型下半连续，
$$
             \liminf_{\epsilon\downarrow0}
                     \big(P_\epsilon(f,f)-P_*(f,f)\big)\ge0 .
                                                                    \tag{3}
$$
等号若为通常极限，普通强收敛及型范数收敛即给 $\sqrt a$ 强图收敛。以下先在一枚径向窗及其所有平移缩放上证明这个等号。仅用 (3) 还不够。

## 凸函数的一组共同截断

用[径向构造 (2)](radial.md)的 $\Phi,H_{j,l},R_j$，以及 $\eta_j,V_j,S_N,G_N$。记 $\mathcal A_R^\epsilon,\mathcal A_R^*$ 为[双交换差稿 (6)](second.md)的两个版本。对紧支矩阵场写
$$
         \mathscr D_\epsilon(S)=
           \sum_j(\mathcal A_{R_j}^\epsilon-\mathcal A_{R_j}^*)(\eta_j S).
$$
这里每次只先用有限组有交的环。对单份 $\operatorname{sym}\nabla V_j$，改成同一半径 $R_j$ 的截断，误差为 $O(R_j^{\delta-1})$，且固定 $j$ 时趋零。确实双交换差稿 (4) 乘以 $R_j^{1+\delta}$ 即给。于是由该稿 (5)–(6) 得
$$
 \begin{gathered}
   |\mathscr D_\epsilon(\operatorname{sym}\nabla V_j)|
           \le C\big(R_j^{1+\delta-p}+R_j^{\delta-1}\big),\\
   \mathscr D_\epsilon(\operatorname{sym}\nabla V_j)
                           \longrightarrow0 \quad(j\text{ 固定}).
 \end{gathered}                                                       \tag{4}
$$
$\delta<\min((p-1)/2,1/3)$，二幂可和。$P_*$ 此处的估计直接用横向导数的上盖。故
$\lim_{\epsilon\downarrow0}\lim_{N\to\infty}\mathscr D_\epsilon(S_N)=0$。

$G_N$ 是 $j\le N$ 的局部梯度平方和。$G_N-S_N$ 只支在半径 $\asymp R_N$ 的几圈。固定 $\epsilon$ 时，[径向稿 (5)](radial.md)的末圈估计可除以固定的 $\tau$；对 $P_*$ 只需 $O(R_N^{\delta-1})$。故两者在先 $N\to\infty$ 时有相同极限。该次序没有给出末圈对 $\epsilon$ 的统一估计。

## 负部可和

对每个 $H=H_{j,l}$，置 $dH^2=\nabla H\otimes\nabla H$。同样改用对应环的截断，再用[双交换差稿 (6)–(7)](second.md)及 $\mathfrak b\lesssim R_j^{(1+\delta)/2}$，
$$
 \begin{aligned}
    \mathscr D_\epsilon(dH^2)&\ge
             -C\left(R_j^{1+\delta-p}+R_j^{1+\delta-4/3}\right),\\
    \mathscr D_\epsilon(dH^2)
            &=P_\epsilon(H,H)-P_*(H,H)+o_H(1)
                                      \qquad(\epsilon\downarrow0).
 \end{aligned}                                                       \tag{5}
$$
首行保留了非负的 $B(H-c,H-c)/\tau$，$c$ 为内圈常数。$P_*(H,H)$ 至多 $C R_j^{\delta-1}$。次行在固定 $H$ 上还用 $P_\epsilon(1,H^2)\to0$。各行不把端点项分别视为非负。

首行右边关于 $j,l$ 可和，且每个固定输入由 (3) 有非负下限。另一方面由 (4) 和末圈比较，
$$
           \lim_{\epsilon\downarrow0}\sum_{j,l}
                       \mathscr D_\epsilon(dH_{j,l}^2)=0 .
$$
因此每个固定输入的 (5) 次行左侧均趋零。确实拿掉指定的一项，对余下项用带下盖的 Fatou，即得该项上极限至多零。由 (3) 成立等号，这些 $H_{j,l}$ 都给所需的 $\sqrt a$ 图强收敛。

## 全部测试

取 $h=H_{0,0}$，它为实光滑紧支、积分非零的径向函数。按[径向稿的最后一节](radial.md#平移和改单位)对任意固定 $0<s\le1,o\in\mathbb R^2$ 使用同一比较。两稿的末圈消去仍可逐固定 $\tau$ 作。上面 (4)、(5) 的统一界对 $\tau\le s$ 只多付 $s^{-1},1+|o|$ 的固定幂。故除了逐固定输入收敛，尚有
$$
       \|\sqrt a\,T_{h_{s,o}}\psi\|
            \le C_\psi (1+|o|)^m s^{-m},
         \qquad h_{s,o}(Y)=h((Y-o)/s).
                                                                    \tag{6}
$$
具体先从 (4) 的总和统一界减掉 (5) 的所有其它项，后者有可和负部。对剩余的 $j=0$ 径向函数用双交换差稿 (7)，其内常数取零。若 $s<\tau$，直接由[分离稿 (3)](defect.md)给 $\|\sqrt a\, T_{h_{s,o}}\psi\|^2\le C\tau s^{-3}$，也足够。

将 (6) 代入[Fourier 分解 (5)](null.md)，逐 $j,o$ 的图强收敛可按绝对可和上盖传递。得到所有 Schwartz 权的 $\sqrt a$ 强图收敛，复权按实虚部处理，常数直接计算。最后由 t16x 图估计或有序乘积，对固定光滑输入有
$\sup_\epsilon\|(b+\epsilon^2a)T_f\psi\|<\infty$，Schwartz 窗可由平移单位片求和。因 $a,b$ 强交换，故 $\|bT_f\psi\|$ 有上盖，和普通强收敛给 $\sqrt b$ 的图强收敛。两者合并证得 (1)。

**边界。** 这里的输入波仍须满足所列的双楔条件。即使 $T_f\psi$ 已有 (1)，也未将它直接作为又一次 (1) 的固定输入。下一步若只做两枚位置乘子，可在两槽间按能量型配对。对 C 仍需剖面与磁伸缩之间的一份严格比较。
