# 在原格面上接起两份磁场，再把四窗传回一份

以临界最近邻原自由盒的两份独立拷贝为起点，记自旋为 $\sigma,\tau$。四枚预先固定的正窗仍读第一份，权重各和为一、逐站至多 $C/L^3$。$L$ 是窗的空间尺度，宿主为边长与 $L$ 成固定比例的自由盒，$V$ 为原单份四个窗的平均方差。取内部坐标站面 $\Gamma$ 或固定数目面片的并，$n=|\Gamma|\asymp L^2$，与各窗支撑有正比例间距。给每对相应面站加相同的实际铁磁二体键 $j\sigma_x\tau_x$，得到模型 $P_j$。在每一步都能将一块中的已接键计入当前两份真实块的有效作用，再把带原窗源和其余端口的块交给下一层，最终总对数权为 $j\sum_{x\in\Gamma}\sigma_x\tau_x$。以下结论也允许分批撤回这张面的实际桥键。

## 同一组四窗的有限格费用

写 $G$ 为未调原自由盒二点，$G_\Gamma=(G(x,y))_{x,y\in\Gamma}$，$S=\max_{x\in\Gamma}\sum_{y\in\Gamma}G(x,y)$。将 $g_i(x)=G(M_i,\sigma_x)$ 看作面向量，有 $0\le g_i(x)\le C V$。这是由窗权上盖、无限格正二点及 $V\asymp\chi_L/L^3$ 得到。第一复制的原窗信号为 $w_j=-\kappa_{P_j}(M_1^\sigma,M_2^\sigma,M_3^\sigma,M_4^\sigma)/V^2$。在 $r=jS<1$ 时有
$$
 0\le w_j-w_0\le C(d+d^2),\qquad d=\frac{j^2 n S V}{1-r^2}.                 \tag{1}
$$
确实，二点的正耦合输运以未扰二点组成的几何级数上盖真实二点。每次过桥都换一份复制，因此同份二点的新增量至多为
$$
 j^2 g_i^\top G_\Gamma (I-j^2G_\Gamma^2)^{-1}g_k\le C Vd .
$$
原二点均为 $O(V)$。普通四点随正键增加，故负累积量的增量至多为三个二点配对乘积的增量；左端由四阶增键单调性。桥强取 $[0,j]$ 内不同值时，增键比较将同份四点夹在这两个端点之间。[二点与四阶正耦合输运](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/positive-coupling-transport.md) · [四阶单调性的订正](https://arxiv.org/abs/2611.09151) · [原窗方差](scale-allocation.md)

在 $p_*=3/2$ 分支，$V=L^{-3/2+o(1)}$ 且 $S\le L^{1/2+o(1)}$，后式用 MMS 上盖和二维面上的壳数。因而真正面剂量 $j=t/L$ 在固定 $t$ 下的 (1) 费用至多 $t^2L^{-1+o(1)}$。甚至 $j=L^{-1/2-\epsilon}$，任意固定 $0<\epsilon<1/2$，仍有 $w_j-w_0=O(L^{-2\epsilon+o(1)})$。这时原、改联合构形可以用一个实际可观测量以趋一概率区分。令 $Q=\sum_{x\in\Gamma}\sigma_x\tau_x$。在原律中 $EQ=0$ 且 $\operatorname{Var}Q=\sum_{xy\in\Gamma}G(x,y)^2\le C n$，因为平方二点在二维面上可和。另一方面
$$
 E_0e^{jQ}\ge(\cosh j)^n,\qquad
 P_j(Q\le jn/4)\le e^{j^2n/4}/(\cosh j)^n\le e^{-c j^2 n}
$$
对小 $j$ 成立。第一式逐边展开，每个面归属的乘积期望都是原磁矩的平方。于是 $j\sqrt n\to\infty$ 时，真面归属 $Q/\sqrt n$ 在改后以趋一概率大于 $j\sqrt n/4$，原、改联合律的总变差趋一，同时 (1) 仍可给出消失的四窗误差。

## 两域的真实反排斥也能传回

记 $U_i=M_i/\sqrt V$，$B_i=(U_i^\sigma-U_i^\tau)/2$，$A_i=(U_i^\sigma+U_i^\tau)/2$，$h_j=-8\operatorname{Cov}_{P_j}(B_1B_4,A_2A_3)$。由于 $P_0$ 为两份独立同律的真实原格，有 $h_0=w_0$。在 $P_j$ 中两域由 $q_x=\sigma_x\tau_x$ 分开。给定全部 $q$，两域仍是各自在诱导图上取 $2\beta_c$ 的独立零场铁磁模型。$jQ$ 只给面归属加外场，归属律仍满足 FKG 格条件，故 $h_j\ge0$。对 $jS\le1/2$、$jnV\le1$，有
$$
 |h_j-w_0|\le C j n V .                                                       \tag{2}
$$
对整个 $0\le s\le j$，输运给任何一条从归一原窗到相应面站的磁腿至多 $C\sqrt V$，任意两窗的归一二点至多 $C$。将 $E_s B_1B_4 A_2A_3$ 关于 $s$ 求导，展开为实际两份格上的带号磁矩。四站集 $D$ 与桥端 $x,y$ 不交时，换源给
$$
 0\le \operatorname{Cov}_s(\sigma_D,\sigma_x\sigma_y)
 \le \sum_{a\in D}G_s(x,a)\,E_s[\sigma_y\sigma_{D\setminus\{a\}}].
$$
在源 $D\cup\{x,y\}$ 与一份无源电流的并图中，协方差对应 $x,y$ 不通。此时 $x$ 的分量中必有某个 $a\in D$；按 $a$ 取并集，交换 $x,a$，再去掉事件便得该式。右侧剩余四点用 Wick 的三个配对上盖。对窗权积分，每个求和项含两条通到面站的磁腿和一项窗二点。故每枚面键的四次导数贡献至多 $CV$。对两窗导数用通常 Lebowitz 界也得 $CV$。最后积分并对配对的两个因子用其统一上界，即得 (2)。[原四窗的双副本恒等式及分域](overlap-allocation.md) · [换源引理及四点式](https://arxiv.org/html/1912.07973v4#S3.SS2)

## 固定剂量能使两份宏观磁场相通

旧的实际平面迹定理提供一条无界 $L$ 列，使 $v=\chi_L/L^3$，$G(0,x)/v\le C[(1+|x|)/L]^{-3/2}$ 于内尺度，且宏观分离的二点沿进一步子列局部一致趋于非零、处处正的径向核（按 $v$ 归一）。在此列上取固定内窗和面，$V\asymp v$、$S\le C L^2 V$。可选边长 $ML$ 的固定大比例原自由宿主，使每个原窗在一个固定正面积份额的内部面片上都有 $g_i(x)\ge c V$。具体地，先在全格取该面片至各窗的固定分离范围，用极限核的正性取下界。在自由盒内扣除六个面镜像，费用至多 $C\chi_{ML}/(ML)^3\le C'v/M$；选足够大的固定 $M$。这里不要求任意以前选好的格长都满足这份迹控制。[真实微观平面迹与选尺](../../20261202-comparator-b-d/work/actual-plane-trace.md) · [自由盒镜像误差](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md)

取 $j=\theta/(S+nV)$。对所有充分小的固定 $\theta>0$，两份原来独立的场在任意两枚指定原窗之间满足
$$
 c\theta V\le E_j[M_i^\sigma M_k^\tau]\le C\theta V .                          \tag{3}
$$
上盖仍由正二点输运。证明下盖时，对中间强度 $s$ 求导。每枚新键 $(x^\sigma,x^\tau)$ 给出的贡献是同份的两个窗至面二点之积加上跨份的两个窗至面二点之积，再减去四者的负连通四点。由换源，最后一项至多为该**跨份配对**乘积的两倍。原来的同份腿在指定面片上都至少为 $cV$，加键使其增大。跨份腿则由奇数次过桥的级数上盖为 $CVsS/(1-s^2 S^2)$。因此在该面片上每键导数至少为 $c'V^2$；其它键的导数由 GKS 非负。积分给 $c'jnV^2$，结合 $S\le CnV$ 得 (3)。还能只从未加桥的两条腿算出领先项。当 $r\le1/2$，同份窗至面腿比其原值多至多 $C V (sS)^2$，跨份的乘积及四端换源扣项各至多 $C V^2(sS)^2$。故导数中留下的误差至多 $C n V^2(sS)^2$，积分给
$$
 \left|E_j[M_i^\sigma M_k^\tau]-j\sum_{x\in\Gamma}g_i(x)g_k(x)\right|
 \le C j nV^2 (jS)^2 .
$$
因此这份宏观磁读数在小的固定 $\theta$ 有可由原二点预估的首项。

在同一条实际迹列上，对任意固定 $0<\theta<1$，若原无限格磁化场子列全高斯，则
$$
 w_j\longrightarrow0,\qquad h_j\longrightarrow0 .                             \tag{4}
$$
若修改模型在这样的剂量保有上述任一固定正下界，原场就有非高斯子列。证明使用真正四阶的正耦合输运。每条非负体窗源传回成原体窗加两份复制上的面源，每个面站新增的站权至多 $CjV/(1-jS)\le C_\theta/n$。可见，四条腿都被固定的非负体窗加有限组固定的光滑平面窗上盖，面窗用实际的 $L^{-2}$ 权重。在未耦合的两份原格上，只有同一份复制内的四阶能非零。由负四阶逐站正性，再用增域将这些上盖的四阶移到无限格。旧平面迹定理在所选尺度给全部体窗及面窗的联合矩收敛，假如体场高斯，迹与体场也联合高斯。以 $V^2$ 归一，上述四阶均趋零。对于 $h_j$，交换两份复制给 $E_s B_i A_k=0$，所以 $h_j$ 是带号四阶的 $-8$ 倍。把带号系数取绝对值，逐点负四阶的正性让同一上盖仍适用。该证明只用真实原二点配定面剂量。式 (3) 严格证明二点传过该面，(4) 的逆否给四阶证明目标；(3) 自身尚未给修改端的四点正下界。[有限图四阶输运](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/positive-coupling-transport.md)

## 每层根据已有磁化分布更换桥的端点

对于第一份复制中相同的四窗，可把两份格之间的桥一般化为 $s\sum_{x,y\in\Gamma}P_{xy}\sigma_x\tau_y$，其中 $P$ 非负对称、每行和至多一，$0\le s\le j$。式 (1) 及 (4) 对 $w_j$ 的结论原样适用。每次过桥的矩阵改为 $sP$，同份二点仍需偶数次过桥；行列和界给完全相同的估计。若 $P$ 支持于上述有磁腿下界的区域，且 $\sum P_{xy}\ge c n$，则 (3) 的真实二点磁响应也保留。在真正的导数中逐边用对应的 $x,y$ 代替同一个面站，跨份磁腿的统一上界照用，最后对 $P_{xy}$ 求和。上述领先项同时换成 $j\sum_{x,y}g_i(x)P_{xy}g_k(y)$，误差上盖相同。不同面站之间的跨桥不套用同站归属下的独立双域公式 (2)。

例如在面上使用二幂方块。每块保留两份面的磁和、仍接外部的原键端口和同一组窗的源。在第 $k$ 层的每个面块 $D$ 中加
$$
 j\lambda_k b_D |D|^{-1}
       \left(\sum_{x\in D}\sigma_x\right)\left(\sum_{y\in D}\tau_y\right),
 \qquad \lambda_k\ge0,\quad \sum_k\lambda_k=1 .
$$
可由刚合并的有效块核，在零外部场下算两份块磁和的相关系数 $r_D$，取 $b_D=1-r_D/2$。铁磁相关和 Cauchy–Schwarz 给 $1/2\le b_D\le1$。这是在前层实际改过的图中计算系数。每次再将子块的非端口自旋求和，携带生成的核和新块磁和。任一层对每个面站只花至多 $j\lambda_k$ 的行和，所有层的可用桥量相加至少为 $jn/2$。层数可以随 $L$ 增长。这样形成的具体新模型既有严格的跨份宏观磁腿，又可以在式 (4) 的剂量把第一份四窗判据严格传回；它在无界尺度的四点下界仍须另外证明。上述所有参数在读窗之前由零源核冻结。
