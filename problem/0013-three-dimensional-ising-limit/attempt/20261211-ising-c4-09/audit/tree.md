# 分离树上的任意强度径向导数

沿用[弱荷稿](power.md)的 $p_i=\tanh h_i$、$M=\sum_i p_i$、$Q$、$E_i=p_i\partial_{p_i}Q$ 及 $E=\sum_i E_i$。使用[相对传递 (1)、(3)](../cosine/relative.md)、[真实振幅 (2)–(3)](../../20261211-ising-kac-fold/amplitude.md)、[清洁路径 (2)](../../20261211-ising-c4-05/relay.md)与[合并损失 (1)](../../20261211-scale-rigidity/capacity/loss.md)的原格候选输入。本页只要求分离几何，容许局部荷大以及硬钉。

## 树及结论

所有盒用最大范数。固定充分大的模型常数 $L_0$，再固定 $B>L_0$。取一棵有限树，父盒半径 $R$，孩子各支在半径 $s\ge1$ 的子盒，满足 $R/s\le B$，子盒包含在父盒内，子盒两两距离至少 $L_0s$。各层的 $s,R$ 可变。末胞各至多一站，子盒收全父盒的源。其中任一非空子表仍属同一类。有常数 $a=a(B)<\infty$ 使所有这些正场满足
$$
        \boxed{\qquad E/M\ \ge\ (Q/M)^a .\qquad}                  \tag{1}
$$
站数、层数、各剂量和正源的分布不进常数。若没有源则不作比。此类点表可取[临界支撑](../polar/skeleton.md)中的树，只需等分倍率先取得充分大，保留子盒时多隔开固定倍的子边长。单层所需子盒数至多 $C B^{2\beta}$，$2\beta<3$，故仍放得下。取整可先预留两倍余量。

## 子胞的传递费用

只在一个父盒内工作，子胞场 $u_j$，子胞荷 $q_j=Q(u_j)$，$S=\sum_j q_j$。记 $g=g(R)$。子胞数有上盖 $C_B$，$g S\le C_B$，由[局部磁荷界](../../20261211-tangent-uniqueness/higher/signed.md)。固定一枚子胞，记其场为 $u$，荷为 $q$，其余场为 $w$，$q_*=S-q$。对该胞中的任意站 $i$ 有
$$
   b_i(u+w)\ \ge\
         \exp(-C_B g^2 q_* S)\,b_i(u),\qquad b_i=\partial_{h_i}Q .   \tag{2}
$$
以下先证有限剂量。用[相对传递 (1)](../cosine/relative.md)，参考点为当前胞心 $x$，内测 $\sigma_i$，外测 $\sigma_z$ 后送远，得
$$
                 b_i(u+w)\ge\tfrac12 b_i(u)b_x(w).
$$
$L_0$ 先选到能用此式。这里 $b_x(w)\ge c_B>0$。确实在距父盒充分大固定倍 $R$ 的站 $y$，由 GKS 与[远处磁化](../../20261211-ising-kac-fold/series.md)有 $1-b_y(w)\le m_y(w)Q(w)\le1/2$，因整父盒的荷至多 $C/g$。从 $x$ 至 $y$ 可沿避开其余子盒的清洁路径，离这些盒始终至少 $c s$。可先取格点折线，在碰到半径放大为两倍的其余子盒时沿扩大盒的侧面绕过；扩大盒仍两两分离。路径总长至多 $C_B s$。按清洁盒中转的局部可比性，比较沿途站与远站 $z$ 的协方差再送远，仅用 $C_B$ 步。$s$ 有界时也可在无场的相邻站用条件 FKG 和有限能量逐步比较。

还需损失在 $q_*$ 很小时保留它的因子。写 $W_v=e^{\sigma(v)}/E_0 e^{\sigma(v)}$，
$$
        F=W_u(\sigma_i-m_i(u)),\qquad Z=E_0[W_u W_w]\ge1.
$$
用 $\ell$ 表原格远腿，$E_0 F=0$，$\ell(F)=b_i(u)$。在每个子盒的同心固定大倍界面上投影本胞的归一权，$L_0$ 取到各界面及内部互不接触。以下引用的界面倍数只依模型，允许预先选同一充分大倍数。无需在含其它胞的背景下作条件估计。按零场分隔性，涉及不同胞的乘积在均值和远腿中都可这样投影，写帽表示投影后的量。于是
$$
 \|\widehat F\|_\infty\le C_B g b_i(u),\quad
 \|\widehat W_u-1\|_\infty\le C_B g q,\quad
 \|\widehat W_w-1\|_\infty\le C_B g q_*,\quad
 \|\widehat W_w^{\,\mathrm e}-1\|_\infty\le C_B g^2 q_*^2 .         \tag{3}
$$
第一项为[相对传递 (3)](../cosine/relative.md)，第二项为[振幅 (3)](../../20261211-ising-kac-fold/amplitude.md)。后两项将其余各胞的投影权相乘，再除以乘积均值。该均值由 FKG 至少为一。各因子的奇部至多 $C_B g q_j$，偶部偏一至多 $C_B g^2 q_j^2$，故乘积的偶部偏一至多 $C_B g^2 q_*^2$，其均值偏一同样如此。此处用 $g(s)\asymp_B g$ 且胞数有界。

由 (3) 有 $Z-1\le C_B g^2 q q_*$，且
$|E_0[F W_w]|\le C_B g^2 b_i(u)q_*$。另外
$$
       \ell(F W_w^{\mathrm o})\ge0,\qquad
       |\ell(F(W_w^{\mathrm e}-1))|
                           \le C_B g^2 b_i(u)q_*^2 .
$$
第一式在远站 $z$ 有限时先展开 $W_w^{\mathrm o}$，它是正系数的奇自旋积之和。各项乘 $\sigma_z$ 后在 $u$ 下沿 $i$ 求导，由 GKS 非负。第二式用 (3) 和半径 $C_B R$ 内的 $\ell$ 一次范数上盖 $C_B/g$。因而
$$
    b_i(u+w)
       =\frac{\ell(F W_w)-E_0[F W_w]Q(u+w)}{Z}
       \ \ge\ (1-C_B g^2 q_* S)b_i(u).
$$
合并先前的固定比例下盖，得 (2)。两边乘 $p_i/(1-p_i^2)$ 后再送硬钉极限，故同式适用于 $E_i$。

## 逐层合并

将非空子胞依次合并，采用[同胞损失的树式 (4)](../../20261211-scale-rigidity/capacity/energy.md)的相同证明，得
$$
 S-Q\ \ge\ c_B g^2(S^3-\sum_j q_j^3)
         \ \ge\ c_B g^2 S\sum_j q_j(S-q_j).
$$
固定 $a>1$ 足够大，使 $C_B/a\le c_B$，其中 $C_B$ 用 (2) 的常数。记 $t_j=\exp(-C_B g^2(S-q_j)S)$。由 $1-e^{-x}\le x$，
$$
                       \sum_j t_j^{1/a}q_j\ge Q .                 \tag{4}
$$
末胞有 $M=Q=E$。若各非空孩子有 (1)，以 $E^{(j)},M_j$ 表分别在子胞内单独读出的量，则按 (2)、Hölder 及 (4)，
$$
       E\ge\sum_j t_j E^{(j)}
        \ge\sum_j t_j q_j^a M_j^{1-a}
        \ge\left(\sum_j t_j^{1/a}q_j\right)^a M^{1-a}
        \ge Q^a M^{1-a}.
$$
这就证明 (1)。这里只得到依赖固定几何的指数，不能将其直接取成三。
