# 一枚原格站到有限个接线立方

Lacia，ising-09。采用[停留段及独立取向](table.md)、[有号投影 (1)][signed]、[固定硬盒外律 (1)][hard]、[分离磁矩][point]和[稀疏立方 (3)–(4)](sparse.md)的候选输入。单站硬盒的容斥首项已有 [10 端单柱稿 (2)][column]，以下核对二点根单位，接入同一行的双侧差。**原模型所需符号见 (2)，仍未证。**

## 单站检验

任给整数 $H\ge4$。存在有限正整数 $N$ 和有限非空行表 $(k_i,J_i)$，$k_i\in\{2,3\}$，各 $J_i$ 是 $H\mathbb Z^3$ 内 $N$ 个互异非零位置。令 $R$ 为正整数，记
$$
 \begin{aligned}
   A_R(J)&=\bigcup_{z\in J}\big(Rz+([0,R)^3\cap\mathbb Z^3)\big),\\
   g_R^2&=G(0,Re_1)=\Pr^{\rm FK}(0\longleftrightarrow Re_1),\\
   M_R(J)&=\Pr^{\rm FK,\,wire(A_R(J))}
                             (0\longleftrightarrow A_R(J)),\\
   D_i(R)&=\frac{M_{k_iR}(J_i)}{g_{k_iR}}-\frac{M_R(J_i)}{g_R}.
 \end{aligned}                                                      \tag{1}
$$
两处均取最近邻三维精确临界 Ising 的 FK 自由耗尽。分子先把 $A_R(J)$ 的全部站合接为**同一个**顶点，分母没有接线。由 Edwards–Sokal，在有限自由盒先给这一顶点正号，再取自由耗尽，有
$$
             M_R(J)=E[\sigma_0\mid \sigma_{A_R(J)}\equiv+1].
$$
不把它当作原自由 FK 中命中该集合的概率。

若 C 成立，全部 $D_i(R)\to0$。若 C 失败，有固定 $c>0$ 使
$$
       \max_i\min\left(\limsup_R D_i(R),-\liminf_R D_i(R)\right)
                     \ge c .
$$
所以只须证明
$$
 \boxed{\qquad
      \text{每行分别有 }\quad \limsup_R D_i(R)\le0
                     \quad\text{或}\quad \liminf_R D_i(R)\ge0 .
 \qquad}                                                           \tag{2}
$$
方向可逐行选。无需再检验其它背景或读第二个探针。固定余量在 $M_R/g_R$ 的单位中，若该比值每次近似的绝对误差上极限不超过 $c/8$，则每个倍率差误差不超过 $c/4$。未给出表或 $c$ 的数值。

## 传递与稀疏展开

用[稀疏立方](sparse.md)的单位立方 $p$、方差一规范和伸缩 $T_r$。令 $v_R$ 为单立方自旋平均的标准差，$v_R\asymp g_R$。沿格宽给出 $X$ 时，$g_R/v_R\to k_X=\sqrt{K_X(e_1)}$，由[逐点二点][point]。$k_X$ 连续且有严格正的共同下界。记 $F_J(X)$ 为 $M_R(J)/g_R$ 的切线读数。其存在和连续性如下。将原点放在固定倍 $R$ 的空盒内，给定边界后 $\sigma_0/g_R$ 的条件均值绝对值至多 $C$。按[有号投影 (1)][signed]，换成半径 $\varepsilon R$ 内的自旋平均除以 $g_R$，该条件均值改动至多 $C\varepsilon^\eta$。具体地，先将单站投到半径 $\varepsilon R/2$ 的边界，保留远端配对后再比较。这样单站代表与内平均在未除之前的格磁荷同为一，一次绝对矩都至多 $C g_{\varepsilon R}$。此界对外部任意正权保留。固定有限剂量时先传递小平均，再送 $\varepsilon\downarrow0$。按[硬盒外律 (1)][hard]逐个将外部正立方由大有限剂量换成全正，作用于上述有界的条件均值，误差一致趋零。这就给出 $F_J$，且 $F_\varnothing=0$。

固定互异非零有理点 $x_1,\ldots,x_m$，其中 $m$ 为任意正奇数。取 $r$ 为正整数阶乘的倒数，$z_i=x_i/r$ 最终均在指定网格内，$J_A=\{z_i:i\in A\}$。写 $a=d_X(r)$，$Z=T_r X$，$\xi=\chi_Z(\infty)$ 为饱和的单位盒磁荷。则
$$
    \sum_{A\subseteq[m]}(-1)^{m-|A|}F_{J_A}(T_r X)
      =\frac{a(a\xi)^m}{k_Z}
           \left(\kappa_{m+1,X}(0,x_1,\dots,x_m)+o(1)\right),       \tag{3}
$$
其中 $\kappa$ 是普通连通磁矩密度，$0<c_0\le \xi\le C_0$。

为核对单站的单位，先沿实现 $X$ 的原格宽 $n$ 取 $rn$ 为整数。在边长 $rn$ 的小盒上沿用[稀疏立方稿 (4)](sparse.md#每枚小盒只留一个中心化读数)的中心化权 $V_i$，先用每枚相同的有限剂量 $s\ge1$。原点位改为 $V_0=\sigma_0/v_{rn}$。这个变量的一次范数不一致有界，但在半径 $\rho n$ 的分离界面上，其条件均值直接由单站磁化上盖控制为 $C g_n/v_{rn}=O(g_n/g_{rn})$。故该稿普通期望的乘积估计仍成立，原点始终保留，不作权替换。换好后的小盒平均和原点单站的混合磁矩用[分离逐点极限][point]传递。

具体地，在
$$
      \frac{E[V_0\prod_{i=1}^m(1+t_i V_i)]}
           {E\prod_{i=1}^m(1+t_i V_i)}
$$
对 $t_i\in\{0,1\}$ 作交错和。分子次数 $l$ 的系数为 $O((g_n/g_{rn})^{l+1})$，分母次数 $l$ 的系数为 $O((g_n/g_{rn})^l)$。如[稀疏立方稿 (5)](sparse.md#子集差的首项)，含重复标签的总和多得 $g_n/g_{rn}$ 一次。只用每个标签一次的系数为普通联合累积量。源位换成单盒磁荷乘小盒磁平均，误差多得 $r^\eta$。原点和全部源位各有因子 $v_n/v_{rn}\to a$，只有源位再各乘一次单盒磁荷。最后按 $g_{rn}$ 归一而非 $v_{rn}$，须再除以 $k_Z$。误差一致于 $s\ge1$，先取格极限再送 $s\to\infty$，最后让 $r\downarrow0$，得 (3)。

## 单站识别及选表

若所有这些 $F_J$ 在 $X$ 的伸缩轨道上恒定，取 $Y=T_u X$。对 $X,Y$ 的 (3) 沿同一阶乘子列比较，令
$$
    \frac{d_X(r)/k_{T_r X}}{d_Y(r)/k_{T_rY}}\to b,\qquad
    \frac{d_X(r)\chi_{T_rX}(\infty)}
         {d_Y(r)\chi_{T_rY}(\infty)}\to e .
$$
两个极限均严格正且有限，用同轨道定倍二点比较及饱和荷上下盖。于是 $\kappa_{m+1,Y}=b e^m\kappa_{m+1,X}$。由分离连续性和 Wick 可积上盖，等式传到所有光滑窗。先用 $m=1$，立方方差一迫使 $be=1$，二点核完全相同。故 $d_X(r)=d_Y(r)$ 和 $k_{T_rX}=k_{T_rY}$ 对每个 $r$ 成立，即 $b=1$，从而 $e=1$。所有连通磁矩相同，得 $X=Y$。

按[无符号选表](table.md#无符号选表)，在固定点隔离邻域的紧补集上，选有限多个 $F_J$、倍率和辅助时间，使某个绝对差有共同正下界。将各行补到同一最大块数，只需在足够远处添互相远离的相同立方。确实，先将 $\sigma_0/g_R$ 换成上述空盒界面上的有界条件均值。原立方给定全正后，此有界读数的期望在再给定远立方全正时只改动 $O(D^{-\gamma})$，$D$ 为远盒距离的立方边长倍数。由[相对混合 (4)][mix]对包含界面和原立方的整盒与远记录先作对数密度比较，再在原立方全正事件内归一即可。故保留无符号检出余量。用[逐项独立取向 (5)](table.md#逐行逐阶独立取向)的单阶论证得到同一行的两侧严格差，按原格传递即得 (2) 前的结论。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[hard]: ../../20261211-tangent-uniqueness/box/fixed.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[column]: ../../20261211-ising-c4-10-replica-coupling/hinge/geometry.md
