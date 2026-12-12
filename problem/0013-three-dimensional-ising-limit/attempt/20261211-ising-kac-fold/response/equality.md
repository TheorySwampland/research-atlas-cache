# 饱和立方根的同探针等式

本端 Lacia。接[选择性摊开 (1)](switch.md)、[外场斜率 (1)–(11)](price.md)、10 端的[完整压缩 (1)][main]和 09 端的[极限变分 (1)–(8)][station]、[饱和根 (1)–(14)][root]。另用该端的[原质量计费 (1)][pay]。以下保留上述长链的候选状态。本页要在 $X$ 上将选中胞的剂量再增加一个小比例，读出同探针的反向不等式。

## 条件和结论

$X$ 是题定最近邻三维临界自由态的实际磁切线的一份固定正单位，$Y=X(k\,\cdot)$，$k=2$ 或 $3$。采用[完整压缩 (1)][main]的全部价格和量词，取 $\lambda_1,\lambda_2,\epsilon,\delta,\zeta>0$，$\beta_j=(1+j)^{-p}$，$0<p<1/3$，$q=3$，慢增权的相邻比按[选择性摊开 (4)](switch.md)选择，不含额外平方奖励或磁化费用。假设已在一列联合近极值上得到[饱和根稿][root]引入的非零极限测度 $\mu$ 及该稿结论，含 $Y$ 侧源上梯度固定正下盖、$S$ 和三次能量的联合尾紧。特别 $H_n=\mu_n/t_n$ 满足[外场斜率](price.md)所用的实际弱球及 $T_j$ 缓增。记
$$
        A_\mu=\lim_{s\to\infty}A(s\mu),\qquad
        P'_\mu=\delta+w_\infty+\zeta S'_\mu,\qquad c=c_* .
$$
$L=L_0+\sum_{l\in\mathbb Z}L_l^*$ 是[外场斜率](price.md)的全部非负价格，$Z$ 是 $s b_X(s\mu)^{1/3}$ 的弱 $L^3(\mu)$ 极限。由[饱和根 (14)][root]，在 $\{Z>0\}$ 上 $L$ 有限且 $Z^3 L\le cP'_\mu$，并且 $\int Z\,d\mu>0$。在上述条件下，
$$
     \boxed{\qquad
          \{L<\infty\}=\{Z>0\},\qquad
          Z^3 L=cP'_\mu\quad\text{在 }\{L<\infty\}
                           \quad(\mu\text{ 几乎处处}).
     \qquad}                                                       \tag{1}
$$
因此等式至少在正质量集合上成立。若还用[极限变分 (8)][station]，右侧为 $c(\ell_Y(\mu)+\sum_j v_jR'_j(\mu))$，$\ell_Y=-D(b_Y[f])$。没有在 $Z=0,L=\infty$ 时规定两者的乘积。

## 逐胞可以节省的质量

记 $M_C^*=\mu(C)$，$y_C^*=Q_Y(\mu|_C)$，$x_C^*=Q_X(\infty\mu|_C)$，$\rho_C$ 仍表摊开密度。对几乎每一份摊开平移和每个 $J$ 层非空胞，若 $y_C^*/x_C^*$ 充分小，有
$$
      M_C^*-y_C^*\ge
                  (1-o_J(1))\frac{c(y_C^*)^3}{2(x_C^*)^2}.        \tag{2}
$$
事实上[原质量计费 (1)][pay]可对每枚 $J$ 层胞单独使用，沿 $h=s\mu_n$、$u=\mu_n$、剂量比 $1/s$。先固定 $s$，最终 $h\le H_n$，弱荷包络同一。$Y$ 侧源上梯度下盖使每个后代胞的独算荷至少为质量的固定比例，故[逐胞能量尾 (4)][energy]给出
$$
       F(x_C,y_C)\le M_C/\sqrt{1-c/s^2}
                                 +o_J(1)(M_C-y_C),
$$
其中 $F$ 采用该稿的统一截断。费用只用同一胞的后代。先取 $n\to\infty$，按[有限三次能量传递 (6)][station]，再令 $s\to\infty$。小比值时 $F(x,y)=y/\sqrt{1-c(y/x)^2}\ge y+c y^3/(2x^2)$，得到 (2)。

对小的固定 $0<d<1$，把有效 $X$ 荷改为 $(1+d)x_C^*$，保持 $Y$ 有效荷 $y_C^*$，所得收费 $m_C^*$ 按[摊开稿](switch.md)定义。若在所选胞上一致有 $M_C^*/x_C^*\to0$、$y_C^*/M_C^*\to1$，则
$$
  a_C^*:=M_C^*-m_C^*
       \ge \left(\frac c2[1-(1+d)^{-2}]-o_J(1)\right)
                          \frac{(M_C^*)^3}{(x_C^*)^2}>0.          \tag{3}
$$
这是 (2) 和 $m_C^*$ 的 Taylor 展开。还同时有 $a_C^*/M_C^*\to0$，以及 $M_C^*-y_C^*\le C_d a_C^*$，后式用 $m_C^*-y_C^*\le C(M_C^*)^3/(x_C^*)^2$。故压缩目标里按 $W_J$ 计的奖励尾至多 $o_J(1)a_C^*$。这里逐胞用 (2)，没有把全表 $o(D_J)$ 误差与选中胞的小量强行相除。

## 选中胞有正质量

反设在 $L<\infty$ 的正测度部分有 $Z^3L<cP'_\mu$。用有理数分割值域，取实数 $z_0,z_1,L_*,P_*>0$ 和正测度集合 $E$，使
$$
      Z\le z_0<z_1,\qquad L\le L_*,\qquad
          cP_*>z_1^3 L_* ,\qquad P'_\mu>P_* \quad\text{在 }E .    \tag{4}
$$
这里允许 $Z=0$。可进一步要求 $P_*$ 由某固定有限层截断的 $P'_\mu$ 严格超过，且有固定正余量，因为各项非负。该截断是连续函数，单层核是同胞概率。再取正测度子集使[尾一致 (1)](price.md)成立。先选 $d$ 充分小，再取 $M$ 充分大，使
$$
        \frac{c P_*}{2}[1-(1+d)^{-2}]
                        >d(1+C M^{-\gamma}) z_1^3 L_* .           \tag{5}
$$

以 $M_C^*$ 为权并对摊开平移平均时，
$$
        y_C^*/M_C^*\to1,\qquad
        M_C^*/x_C^*\to0                                         \tag{6}
$$
均依测度收敛。首项由 $Y$ 侧质量损失尾紧。第二项对任意固定 $s$ 先用 $x_C^*\ge Q_X(s\mu|_C)$，后者与 $sM_C^*$ 的差在全部胞上合计趋零，因三次能量有限和[真实损失上盖 (6) 后][station]。再令 $s$ 大。故可选一列 $\theta_J\downarrow0$，使 $1-y_C^*/M_C^*+M_C^*/x_C^*\le\theta_J$ 所漏的平均质量趋零。

记 $B_C^*$ 如[外场斜率](price.md)。[饱和根 (10)][root]给
$$
  \mathbb E_\sigma\sum_C
     \left|(B_C^*)^{1/3} x_C^*-\int_C Z\,d\mu\right|
                    \le C M^{-\gamma'}+o_{M,J}(1) .               \tag{7}
$$
实际先在该稿 (10) 固定 $J,M$，取 $s\to\infty$。每个胞的积分按弱 $L^3$ 收敛，非负和用 Fatou 即足够。又随机格上 $\int_C Z/M_C^*$ 的分片函数在 $L^1(\mu)$ 中趋于 $Z$，对平移一致。此处积分指 $M_C^{*-1}\int_C Z\,d\mu$。先逼近连续函数，再用条件平均的 $L^1$ 收缩即可。由 (4)、(6)、(7)，增大 $M$ 后，对所有充分大 $J$，下列三条同时成立的胞可选为 $\mathcal I$，
$$
    \mu(E\cap C)>0,\qquad
    1-y_C^*/M_C^*+M_C^*/x_C^*\le\theta_J,\qquad
             (B_C^*)^{1/3}x_C^*\le z_1 M_C^* .                    \tag{8}
$$
平均选中质量至少 $\mu(E)/2$。各条件都是平移的可测条件，由分片逼近或固定胞极限得到。特别有
$$
  \sum_{C\in\mathcal I} x_C^* B_C^*\le z_1^3\theta_J^2 |\mu|,
  \qquad
  N_J:=\mathbb E_\sigma\sum_{C\in\mathcal I}
                   \frac{(M_C^*)^3}{(x_C^*)^2}
                   \ge c_E (1+J)^{-2p}.                           \tag{9}
$$
首项给[外场斜率 (2)](price.md)，次项用 Hölder 以及 $\mathbb E_\sigma\sum_C x_C^*\le C(1+J)^p$。总荷上盖由 $s\mu_n\le H_n$ 先对固定 $s$ 传至极限。

## 价格比较

在[选择性摊开 (1)](switch.md)用 $u=\mu_n,h=s\mu_n$，先令 $n\to\infty$ 再令 $s\to\infty$。每份平移只有有限枚相关胞，对 (8) 的候选胞在前两步暂只使用符合该稿条件的部分。由 (3) 的严格号，最终逐胞恢复。$M_0=A_\mu+G(\mu)$ 由[极限变分 (2)][station]，故 (1) 第一行的差消失。对价格差 $P(u)-P(u^-)$，先只保留 (4) 所选有限层，按同胞概率核的连续性传至 $\mu$。此时 $u^-$ 的极限是按 $a_C^*/M_C^*$ 从选中胞等比例扣下后的 $\mu^-$。因 $\mu^-\ge(1-\theta_J)\mu$，所留非负多项式的导数在两者间至少为在 $\mu$ 时的 $(1-\theta_J)^q$ 倍。所留有限层导数的连续模和 $\mu(E\cap C)>0$ 使该段价格差至少 $P_*\sum_{C\in\mathcal I}a_C^*$。奖励尾按 (3) 之后的估计。对 $X$ 侧用[外场斜率 (3)](price.md)，故
$$
 \begin{aligned}
     \left(\frac{cP_*}{2}[1-(1+d)^{-2}]-o_{M,J}(1)\right)N_J
        &\le d(1+C M^{-\gamma})(L_*+o_{M,J}(1))z_1^3 N_J\\
        &\quad+C(H_J^*+H_J^S(\mu)).
 \end{aligned}                                                     \tag{10}
$$
此处 $H_J^*$ 是[摊开稿](switch.md)的 $H_J$ 以各 $E_l^*$ 代入，已含 $E_J^*$。对这些量的传递只需固定层和几何权，$\sum_l\beta_l E_l(H_n)$ 一致有界保证细尾可去，$S$ 的固定层由核连续性。$J$ 先固定，所有正余量均先在原格或体源阶段核实再作极限。

最后在 $n_0\le J\le 2n_0$ 平均，$H_J^*$ 的均值为 $O(n_0^{p-1})$，因 $\sum_l\beta_l E_l^*<\infty$。$H_J^S(\mu)$ 的均值为 $O(1/n_0)$，因 $S(\mu)<\infty$。两项皆是 (9) 的下盖的小量，使用 $p<1/3$。这与 (5)、(10) 矛盾，遂有 (1)。特别，若 $Z=0$ 但 $L<\infty$ 在正测度集上成立，因 $P'_\mu\ge\delta$，同一反证仍给矛盾。

本页没有排除 $L$ 在正测度部分无穷。即使等式处处成立，它仍然是极限源支撑上的变分约束，没有给出所有真实硬钉表的响应序，未解 Comparator C。

[main]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
[root]: ../../20261211-ising-c4-09/entropy/root.md
[trace]: ../../20261211-ising-c4-09/entropy/trace.md
[pay]: ../../20261211-ising-c4-09/packet/transfer.md
[energy]: ../../20261211-ising-c4-09/audit/compact.md
