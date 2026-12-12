# 外壁一次范数经过一层的估计

ising-05 · Lacia。候选条件推论，接[一次项 (1)–(7)](escape.md)、[内域 (1)](domain.md)、01 的[通断还原 (1)–(6) 及末节][tube]与 t13s 的[整张核 (1)][kernel]。以下仍是题定三维临界零场自由原格上的格表估计。01 端给出从嵌套自由域零读数到全部外部磁标消失的步骤，本页只补回从外标到原格全部图样的量词。

固定 $0<a<b<c$。$v\ge0$ 为支在 $Q_{aR}$ 的有限格表，严格在首根以前。格盒以共同原点为心，按半宽向下取整。记
$$
 \begin{aligned}
     Y&=\sigma(v),\qquad M=E_0 e^{\mathrm iY},\qquad
                H=\ell(\sin Y),\qquad P_R=M+g_R H,\\
     D(l)&=E_0\big|E_0[e^{\mathrm iY}\mid\partial Q_l]\big|,\qquad
     A(l)=\big\|E_0[e^{\mathrm iY}\mid\partial Q_l]\big\|_\infty .
 \end{aligned}
$$
给定 $\delta>0$，存在 $C_\delta,R_\delta$，只读上述形状、模型及 $\delta$，使 $R\ge R_\delta$ 时
$$
             \boxed{\quad A(cR)\le \delta D(bR)+C_\delta P_R.\quad} \tag{1}
$$
$D(cR)\le A(cR)$。半径的实际取整不影响结论。本式允许 $H/M$ 任意大，亦允许 $M$ 极小。这里没有给出 $C_\delta$ 随 $\delta$ 的变化率。

## 从所有磁标到全记录

若 (1) 失败，可取 $R\to\infty$ 使 $A(cR)>\delta D(bR)+n P_R$，$n\to\infty$。任意 $b<u<c$ 上，由最近邻性及正距[图样比较][posterior]，
$$
                 A(uR)\le C_u D(bR),\qquad
                 A(cR)\le C'_u D(uR).                              \tag{2}
$$
于是 $d_R=D(bR)$ 满足[一次项稿 (1)–(2)](escape.md)，其 $F_R$ 可以在一条磁切线上抽出全部外磁测试的共同正规极限。若该极限不为零，取原点最小非零阶 $m$。一次项稿迫使 $m\ge2$。[内域 (1)](domain.md)连同 [01 通断还原末节][tube]排除了此情形。那里先按半径将两枚最外标留下，内区其余的 $m-2$ 标先固定为光滑测试。因此任意 $\operatorname{supp} f\Subset Q_b^c$ 都有 $F_R(f)\to0$，沿所抽列成立。只需 $f$ 在可数稠密的实测试表中，允许有限个有理线性组合。

取 $b<u_1<u_2<c$。将
$$
                 W_R=E_0[e^{\mathrm iY}\mid\partial Q_{u_1R}]/d_R
$$
看成内盒函数，按 (2) 一致有界。投到从 $\partial Q_{u_2R}$ 开始的外部整张记录 $\eta$ 后，所得函数是内外密度核作用于 $W_R$。按[整张核 (1)][kernel]在磁切线上两端边际分别耦合。核的二次误差趋零，极限算子为 Hilbert–Schmidt，故这些投影在外端二次范数下相对紧，极限只读开外域的磁场。对每一枚支在该开外域内的 $f$，投影乘 $e^{\mathrm i X_R(f)}$ 的均值正是 $F_R(f)$，因零场全体翻号对称。有限维 Fourier 唯一性遂使每份投影极限为零。外域可用可数紧支测试生成，既不需控制无穷远尾部的收敛率，也不需假定任何一张极限几何壁上的迹生成全部记录。

最近邻性使该投影的一次范数恰为 $D(u_2R)/d_R$，故此比趋零，按 (2) 与反设矛盾。这里保留了 $u_1$ 与 $u_2$ 两个不同半径，以免把一次范数控制误当成核作用前的二次范数控制。

## 尺度迭代的限度

例如 $v$ 支在 $Q_r$，$r$ 充分大，给定任意 $p>0$。对 $L\ge 2r$，(1) 跨二倍半径迭代给
$$
 \boxed{\quad
 D(L)\ \le\ C_p\big[(r/L)^p D(2r)+M+g_LH\big].
 \quad}                                                             \tag{3}
$$
取 $(a,b,c)=(1/2,1,2)$，$\delta=2^{-p-\beta-1}$，从 $2r$ 起步。在抵达 $L$ 前最后一枚二幂半径处停下，再用 $D$ 随半径非增及 $g_s/g_L\lesssim(L/s)^\beta$ 将费用求和。对 $L\ge4r$，按 (2) 可将 (3) 左边换为 $A(L)$，只改常数。

因此若沿一列 $L/r\to\infty$，已有 $D(2r)/(M+g_rH)\le C(L/r)^K$，任一固定 $K$ 便足以在 $L$ 尺度使用线性上盖，取 $p>K+\beta$。若还想在 $L$ 使用 [01 远投影 (4)][exterior]的相对误差，可先在 $\sqrt{Lr}$ 处用 (3)，取 $p>2K+\beta$，再从该处投向 $L$，损失的指数只需相应减半。小荷区仍沿用[清环](barrier.md)。对于不满足任何此类上盖的移动试验，目前未能消掉 (3) 的起点项。仅凭 $D(2r)\le1$ 不够。

[tube]: ../../20261211-c4-01-dilation-order/rank/tube.md
[kernel]: ../../20261211-tangent-uniqueness/box/kernel.md
[posterior]: ../../20261211-tangent-uniqueness/box/posterior.md
[exterior]: ../../20261211-c4-01-dilation-order/rank/exterior.md
