# 较小倍率的外腿可以按任意较大倍率再分一次

ising-max-03，Lacia。题定实际磁切线列及 $z=[z_i]\in\mathcal E$ 单位。用[整圈 (1)](annulus.md)、[分腿 (1)–(2)](column.md)、[偏迹 (3)–(5)](../shell/reset.md)、[外腿 (1)](zero.md)、t16w [宏观零旋转 (2)–(3)][tilt]（`84de1b03`）、07 [热时紧性 (1)][compact]及各自候选前件。取
$$
          1\ll R_i\le S_i ,
$$
不要求比值趋无穷。记 $\sigma_{R,i},\sigma_{S,i}$ 为同一原波 $z_i$ 在两种面上分别取出的外腿，均搬到原 Hilbert 空间，归一化到迹一。用 $p_i$ 表真空投影。下文的 $a,b$ 无撇时指原单位，令
$$
           E_S=(a+S^2 b)/\sqrt2 .
$$

## 结论

任一固定 $K>0$ 及 $\delta>0$ 下，有
$$
  \boxed{\begin{aligned}
       &\operatorname{Tr}\sigma_{R,i}\mathbf1_{\{\delta\le E_{S_i}\le K\}}
                                                    \to_\omega0,\\
       &\operatorname{Tr}\sigma_{R,i}
           \mathbf1_{\{E_{S_i}\le K,\ S_i^2 b>\delta a\}}
                                                    \to_\omega0,\\
       &\left\|\left(
          e_{S_i,K}\sigma_{R,i}e_{S_i,K}-\sigma_{S,i}
                          \right)_+\right\|_1\to_\omega0 ,
         \qquad e_{S,K}=\mathbf1_{E_S\le K}.
     \end{aligned}}                                                  \tag{1}
$$
此外在有界的非真空段，
$$
        \boxed{\quad
    \lim_\omega\operatorname{Tr}\sigma_{R,i}
                  (1-p_i)\mathbf1_{\{E_{S_i}\le K\}}
        \le \lim_\omega\operatorname{Tr}\sigma_{S,i}(1-p_i).
          \quad}                                                    \tag{2}
$$
(1) 首行说明单枚外腿的 $b$ 对数分布在每个变化的固定宽度段都消失。第二行比对数定宽更强，其作用域允许 $E_{S_i}\to0$，比较的两份动量可以同时趋零。第三行给出正部意义的支配，适用任意正收缩。

## 交织的传递

省去下标 $i$。用 $\mathcal M_h^{S}$ 记 $S$ 单位中中心半径 $h$ 的菱形代数。对 $R$ 单位的空环内外半径记作 $l_R\to0,\ L_R\to\infty$；$S$ 单位的记作 $l_S,L_S$。有
$$
       \|(\sigma_R-\omega_z)|_{(\mathcal M_h^S)'}\|\to_\omega0
           \quad\text{只要}\quad l_R\ll h,\quad
                                    l_R\ll L_R .                    \tag{3}
$$
确实 $S$ 单位的中心 $h$ 菱形包含 $R$ 单位同半径菱形。两者的过去、未来顶点在原单位的 $u$ 坐标相同，$v$ 坐标的绝对值在 $S$ 单位更大，移动沿因果方向。取 $l_R\ll d_R\ll\min(h,L_R)$，用 $R$ 单位的偏迹稿 (3)。同理，$\sigma_S$ 和 $\omega_z$ 在此交换子上接近只需 $l_S\ll h$。非单位迹误差已吸收。

在 $S$ 单位中取两枚分腿列 $C_>,C_<$。第一枚用趋于无穷且远小于 $L_S$ 的交织半径。第二枚所有中间半径均趋零且远大于 $l_R+l_S$。两枚都按[分腿稿 (1)](column.md)取，对 $z$ 的像距同一个 $\zeta_S$ 趋零。对任意一致有界的宏观平移列 $U$（按 $S$ 单位），有
$$
   \boxed{\begin{aligned}
      \|(C_>-C_<)\sigma_R^{1/2}\|_2 &\to_\omega0 ,\\
      \|(C_> U-(U\otimes U) C_>)\sigma_R^{1/2}\|_2 &\to_\omega0 ,\\
      \operatorname{Tr}_1(C_>\sigma_R C_>^*)&=\sigma_S+o_1(1),
                    &\operatorname{Tr}(C_>\sigma_R C_>^*)&=1+o(1).
   \end{aligned}}                                                   \tag{4}
$$
下标二为 Hilbert–Schmidt 范数，$o_1$ 按迹范数。首行用差列平方在小半径盘的交换子，按 (3) 换回 $z$。第二行用分腿稿 (2)，该差列平方在缩小一固定倍的大半径盘交换子内，故仍可用 (3)。末行对任意第二腿收缩 $T$ 用 $C_>^*(1\otimes T)C_>$，它属于交织半径盘交换子，故按 (3) 及 $C_>z\simeq\zeta_S$ 得证。只在这些有界测试上换回原波，没有对 $\sigma_R$ 预设第二次空环。

写 $\Xi=C_>\sigma_R^{1/2}$ 为带辅助列的向量。则
$$
        \|((1-I_{h}^{S})\otimes1)\Xi\|_2=o(1)
                                  \quad\text{某 }h\to_\omega0 ,
                                                                    \tag{5}
$$
其中 $I_h^S$ 是只读 $S$ 面 $D_h$ 内记录的投影。确实换用 $C_<$。回看其逐纤维定义，输出第一腿恒为只读 $w,f$ 的向量乘上撤销纤维坐标所用的 $p^{-1/2}=1+o(1)$。去掉这个乘子对整个算子付 $o(1)$ 范数。中间圈半径趋零，故有 (5)。

## 低能下内腿只能是真空

在换元后的实际切线族上对每个 $K<\infty$，
$$
          \|\mathbf1_{E_S\le K}(1-p_i) I_h^S\|\to_\omega0
                                   \quad(h\to_\omega0).             \tag{6}
$$
若否，取只读缩小盘内的面单位波，去掉其均值后仍只读此盘。其在换元后强收敛真空副本上弱趋零。确实对固定外部有界柱测试，由 [片迹条件比较][trace]，缩小盘与任一固定正距离外的记录联合密度对乘积一致趋一，故中心化配对趋零。可用不读中心点邻域的测试作稠密表，因为单点的缩小邻域对固定光滑面窗的二次误差趋零。由 07 热时紧性，任意固定正热时间后强趋零；输入实虚部分各自是局域自伴乘法真空腿的二次极限。共同低能带上撤热即证 (6)。

由 (4) 的第二行，对 $E_S$ 作连续光滑紧窗 $f$ 得
$$
 \begin{split}
 \|C_> f(E_S)\sigma_R^{1/2}
     -f(E_S\otimes1+1\otimes E_S)\Xi\|_2&\to_\omega0,\\
 \|f(E_S)\sigma_R^{1/2}\|_2^2
      -\|f(E_S\otimes1+1\otimes E_S)\Xi\|_2^2&\to_\omega0 .
 \end{split}                                                        \tag{7}
$$
首行按 Fourier 积分。次行只需 (4) 的末式，$\|(1-C_>^*C_>)\sigma_R^{1/2}\|_2=o(1)$，将 $|f|^2$ 作用在一槽后用首行。第一腿的非真空低能由 (5)–(6) 消失，第二腿按 (4) 和 t16w 宏观零旋转稿在 $E_S$ 上趋于零能。所以 (7) 给 (1) 首行。没有把原 $R$ 单位的能量紧性直接换成 $S$ 单位下的能量紧性。

## 同时分辨任意小动量

记 $\lambda=e_{S,K}\sigma_R^{1/2}$。由 (1) 首行，$\lambda$ 在 $S$ 单位上只有趋零的能量。这里和下文对 Hilbert–Schmidt 列用平方范数作谱量。由 (5)–(7) 和第二腿零能性，
$$
          \|C_>\lambda-(p_i\otimes1)\Xi\|_2=o(1).                    \tag{8}
$$
确实在 (7) 取 $f$ 于零附近恒一、支在 $[0,K)$ 的光滑窗。在输入上与 $e_{S,K}$ 的差只见有界正能段。在输出上先去掉第一腿非真空项，只需 (5)–(6)，再在第一腿真空上用第二腿的零能性。

还要将 (8) 左边的 $C_>\lambda$ 还原为 $\Omega_i\otimes\lambda$。这里给一条不需要依次比较许多尺度的估计。若 $\epsilon_i\downarrow_\omega0$，$d_i\epsilon_i\to_\omega0$，则
$$
        \boxed{\quad
          \|(1-P_{d_i}^{S_i})\mathbf1_{E_{S_i}\le\epsilon_i}\|
                                              \to_\omega0 .
                \quad}                                               \tag{9}
$$
$P_d^S$ 是只读 $D_d^c$ 的面投影。用 07 [不变态稿 (4)–(5)][ground]（`f89a2caa`）**单片**的证明。取 $d_i\ll T_i\ll1/\epsilon_i$，$w=e^{-T_i E_S}b_*$，$\|b_*\|\le2$。低能单位向量都有这种表示。用内圈 $u=D_d$、直到 $T_i$ 的中带 $m$ 和整张余面 $v$，把给定 $(m,v)$ 的 $u$ 条件律写为 $\nu$。高面 $G$ 在高度 $T_i$，给定 $(m,v,G)$ 的 $u$ 条件律对 $\nu$ 的密度 $r_*$ 在一致范数为 $1+o(1)$，用该稿共同条件比较及[双面核][kernel]的传递，或在其 (4) 同时使用 $r$ 与 $r_*$ 的单片式。于是
$$
    w(u,m,v)=\int b_*(G)r_*(u;m,v,G)\,d\pi(G\mid m,v)
$$
距只读 $(m,v)$ 的函数至多 $\|r_*-1\|_\infty\|b_*\|$，由条件 Cauchy–Schwarz。用方片时取稍大内方片，只读较大内片以外的向量当然也只读较小内片以外的记录。所有切线均为换元后的实际切线。这样得到 (9)。

将 $\epsilon_i$ 取得足够慢，使 $\|(1-\mathbf1_{E_S\le\epsilon_i})\lambda\|_2=o(1)$。从头取 $C_>$ 的整列半径趋于无穷但远小于 $\min(L_S,1/\epsilon_i)$。这不影响 (4)–(8)，因为 (1) 首行的结论不含该列的选择。按 (9) 和[分腿稿 (1)](column.md)对 $P_d^S$ 的算子范数估计，
$$
        \boxed{\quad
          \|\,|\Omega_i\rangle\otimes\lambda
                       -(p_i\otimes1)\Xi\|_2=o(1).
                    \quad}                                          \tag{10}
$$
特别地，若 $\rho=\operatorname{Tr}_1[((1-p_i)\otimes1)
                    \Xi\Xi^*((1-p_i)\otimes1)]$，则 $\rho\ge0$，并且
$$
             \|\sigma_S-e_{S,K}\sigma_R e_{S,K}-\rho\|_1=o(1).
                                                                    \tag{11}
$$
因为在第一腿取偏迹时两个正交部分的交叉项为零，用 (4) 末行即可。由 (11) 得 (1) 第三行，再以 $S^2 b>\delta a$ 或 $1-p_i$ 测试，结合 t16w 宏观零旋转稿得 (1) 第二行和 (2)。

## 动量与倍率的共同限制

若 $N^{\rm rot}_i/S_i$ 在 $z_i$ 上谱紧，则[反向角频 (2)](angle.md)和 (2) 给出
$$
      \operatorname{Tr}\sigma_{R,i}(1-p_i)
                         \mathbf1_{\{S_i^2 b_i\le K\}}\to_\omega0
                    \qquad (K<\infty).                              \tag{12}
$$
这里只需外腿的 $a_i$ 趋零，把 $E_{S_i}$ 上盖相应调大即可。相反在每条充分慢的 $R_i$ 上若 $z_i$ 在强副本中弱零，则 $\sigma_{R,i}$ 的非真空质量趋一。由 (1)，对任一 $S_i\ge R_i$，
$$
       \Pr_{\sigma_R}\{\delta a_i\le S_i^2b_i\le K,\ b_i>0\}
                                                    \to_\omega0 .   \tag{13}
$$
取 $\delta/2$ 的严格比较即可。这是整个变化长段的限制，不能将 $S_i$ 在每个谱点分别取为 $\sqrt{a_i/b_i}$。例如作为纯标量的可能性，$\log(1/a)=j,\ \log(1/b)$ 在 $[j^2,2j^2]$ 上均匀，任何 (13) 的窗口至多占 $O(1/j)$，即使 $S$ 依赖 $j$。此例没有构造真实网的密度算子。

[tilt]: ../../20261211-conformal-locality/marginal/tilt.md
[trace]: ../../20261211-tangent-uniqueness/fk/subplane.md
[compact]: ../../20261211-ising-c4-07-radial-comparison/massless/transfer.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[kernel]: ../../20261211-ising-c4-07-radial-comparison/massless/kernel.md
