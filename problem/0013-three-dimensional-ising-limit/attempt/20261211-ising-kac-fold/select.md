# 允许每张表自主选择方向的伸缩比较

本页用于[完整 Comparator C][target]。使用三维立方最近邻单位耦合、精确临界、零场、无限体积自由态。取固定正高斯探针方差一的切线紧集 $\mathcal K$，对数伸缩 $T_t X$ 是把 $X(e^t\,\cdot)$ 恢复同一方差单位。$\mathcal F$ 是全伸缩流的固定点集。沿用[格胞换元][mesh]，任意实半径列均可使用。

以下为条件推导。只用 10 端[首次退出][exit]中关于原格极限的一项结论。它依赖 07 端[有限阶共轭][formal]、[局部长度][length]、[停留段和图表][stay]等工作稿。此处不需要非固定轨道的见证测度，不预设它们都有固定的端点。

## 一族标量

令 $H_j\in C(\mathcal K,\mathbb R)$ 为可数族，要求
$$
   H_j(T_tX)=H_j(X)\quad(\forall t\in\mathbb R,\ \forall j)
                       \quad\Longrightarrow\quad X\in\mathcal F.     \tag{1}
$$
例如下文的正钉增量和外点响应都满足更强的分离性。对每一项，可各选非零紧支实有号测度 $\kappa_j$，要求总质量零，且 Fourier 变换在实轴除零外处处非零。结论为
$$
 \boxed{\quad
    \text{若}\quad\int H_j(T_tX)\,\kappa_j(dt)\ge0
                   \qquad(X\in\mathcal K,\ \forall j),
             \qquad \text{则 C 成立。}
   \quad}                                                          \tag{2}
$$
反之 C 成立时左端全为零。若用原格半径 $R$ 上的读数 $H_{j,R}$，只要 $X_{R_n}\to X$ 时它们趋于 $H_j(X)$，便可将 (2) 的积分换成原格读数 $H_{j,e^tR}$ 对同一测度的积分的下极限。紧性及固定倍率换元给出一致有界性和紧时间段上的一致逼近。

特别可在每一项各自选符号 $\pm$ 和 $0<\lambda<1$，要求
$$
   \liminf_{R\to\infty}\ \pm
       \left[\lambda H_{j,2R}+(1-\lambda)H_{j,3R}-H_{j,R}\right]
                                                          \ge0.   \tag{3}
$$
系数与符号可依赖整张表，须独立于 $R$ 和切线。因为单位圆上两个数的严格加权平均等于一时，两数都为一，而 $\log 2,\log 3$ 不可公度。也允许连续混合、对称双向或高阶差分，只须满足上述 Fourier 条件。这里没有证明这些原格符号。

## 将比较变成单调实量

令
$$
   J_j(X)=\int\kappa_j(dt)\int_0^t H_j(T_s X)\,ds .
$$
连续性和紧支保证这是连续有界函数。沿流求导，
$$
        \frac{d}{du}J_j(T_u X)
            =\int H_j(T_{t+u}X)\,\kappa_j(dt)\ge0.
$$
选严格正权 $w_j$ 使 $\sum w_j(1+\|J_j\|_\infty)<\infty$，令 $J=\sum w_j J_j$。则 $J$ 非减，且只要沿某条双向完整轨道恒定，该轨道便是固定点。确实每项沿该轨道都恒定，故每个有界连续函数 $s\mapsto H_j(T_s X)$ 与反向 $\kappa_j$ 的卷积恒零。对温和分布取 Fourier 变换，在避开零的任一紧区间上可除以相应乘子，故谱只支于原点。因而函数是有界多项式，必为常数。使用 (1) 即可。

这一论证也能分开用到同一 $H_j$ 上的多份测度，假设只需它们的实零点集交于零。不同 $j$ 的乘子无须共用一张表。若不想用分布，(3) 的谐和情形还可在 $n$ 次平均后把一个 $\log 2$ 移位改为 $\log 3$，两份二项分布的全变差趋零，故该差为周期，再由一次平均和连续性完成。

## 固定点附近与完整量词

对任意 $X$，沿每个正、负端聚点的整条轨道，$J$ 恒等于对应单调极限。故两端只含固定点。若 $X$ 非固定，则正端的 $J$ 严格大于负端的 $J$。由[首次退出 (1)][exit]，取 $d_0=J|_{\mathcal F}$，得 $\mathcal K$ 为单点。为明确这里的强输入，若仍有另一枚聚点，从 $J$ 最大的固定点 $P$ 的小邻域取原格首次退出段，末端给出非固定切线，其负端只能是 $P$。后者是[局部长度 (6)][length]对两次逼近固定点的应用，不能仅靠紧性推断。正端的值将超过所有固定点的最大值。

由[原格紧性和换单位][units]，单点性给全部正实格距的弱极限，矩界给所有混合矩收敛。归一化探针上的二阶矩为一，故场非零。若其它确定正单位下某列有非零弱极限，单位之比既不能沿子列趋零，也不能沿子列无穷大，后一项由归一探针四阶矩至多三及 Paley–Zygmund 得到。取比值收敛子列，得到的律只能是同一极限乘正常数。这一步使用同一临界自由态，不对纯幂振幅作断言。

## 全正硬钉的增量

令 $D$ 是有理坐标、轴平行、两两相隔正距的有限枚同边长立方的并，$E$ 为相同边长的另一枚分离立方。原格上以 $a_R(D)$ 记将 $D$ 内相应格站全钉正的磁荷，不除以磁单位。用
$$
          H_R(D,E)=\frac{a_R(D\cup E)-a_R(D)}{a_R(E)}.               \tag{4}
$$
这是 $[0,1]$ 中的数，因远站磁化的 FKG 和 GHS。按[硬钉磁荷 (1)–(2)][hard]，每个固定表的切线极限存在且连续，分母换到切线单位后有正下界。连续性也可直接用实现列对角化。将立方按任意固定顺序逐个添上，(4) 的和（首项取一）给该模板的磁荷除以一枚立方的磁荷。因而只须对每张表的**一种**添入顺序的各步有 (2)，便由[同尺寸磁荷恢复][hard]得到 (1)。这里正钉覆盖整个实际立方，半径换成 $2R,3R$ 时也覆盖全部新格胞。

## 仅保留一枚外站

另一组可选读数只取原点。将同类 $D$ 放在远离原点的位置，置
$$
           H_R(D)=b_0(+D_R)
              =\lim_{|z|\to\infty}
                 \frac{\operatorname{Cov}_{+D_R}(\sigma_0,\sigma_z)}
                      {G(0,z)}.                                    \tag{5}
$$
这也是 $[0,1]$ 中的数。以下证明这一族满足 (1)。

先证切线读数存在。以 $E_\delta$ 为原点附近一枚边长 $\delta$ 的有理立方，使其到 $D$ 的距离为固定 $l>0$ 以上。令 $A$ 为该立方全正事件除以其原格概率。在给定 $D_R$ 后再插入 $A$，由[相对投影 (1)][order]及[相对混合][mix]，
$$
    \frac{a_R(D\cup E_\delta)-a_R(D)}{a_R(E_\delta)}
           =b_0(+D_R)\left[1+O((\delta/l)^\gamma)\right].            \tag{6}
$$
具体地，分子在取远端前是 $\operatorname{Cov}_{+D_R}(A,\sigma_z)/E_{+D_R}A$ 再除以 $G(0,z)$。条件于远端两种符号时，对半径 $lR/2$ 界面作有序耦合，内盒无场。相对投影给协方差等于 $\operatorname{Cov}_{+D_R}(\sigma_0,\sigma_z)$ 乘 $\ell(A)+O((\delta/l)^\gamma/g_{\delta R})$。由[单立方估计 (2)][hard]，$\ell(A)\asymp1/g_{\delta R}$；归一项 $E_{+D_R}A$ 距一至多 $C g_{lR}/g_{\delta R}$。取 $R$ 充分大再任意减小 $\delta$ 得 (6)。左端允许不同边长，极限由[硬钉外律][fixed]逐块替换，正距固定即可。因此 (5) 的切线极限 $H_X(D)$ 存在且连续。

现将 $D$ 再平移 $n e_1$，$n$ 趋于无穷。按[实际振幅 (1)](amplitude.md)，对每个固定的非空 $D$，
$$
        1-H_X(D+n e_1)
                 = K_X(ne_1)\mathcal C_X(D)^2(1+O_D(n^{-\gamma})), \tag{7}
$$
其中 $K_X$ 为该切线二点，$\mathcal C_X$ 为硬钉磁荷。先在固定 $n$ 取格极限，再让 $n$ 变大。对单个等边立方 $B$ 作同样平移，将缺额相除并开方就得到 $\mathcal C_X(D)/\mathcal C_X(B)$。由[同尺寸磁荷恢复][hard]证明 (1)。因此即使只对每张图样**充分远的全部整数平移**检验 (3)，也足够 C。更弱地，可逐图样任选无穷多个共用平移，配对的 $D,B$ 在这些平移上都保留即可。

## 更短的光滑版本

若用 $H_X(f)=L_X(f)$，$f$ 在非负光滑紧支小源的一份可数稠密表中，分离性直接由[磁荷稿 (1)–(5)][charge]得到。原格用各自的高斯方差单位，仍有 (2)。该版本也可以取每个 $f$ 的 $D L_X(f)[v]$ 对可数稠密的非负光滑 $v$，沿射线积分恢复 $L_X$。这两种读数与 (4)、(5) 的不同在于须先计算磁单位。

本页证明 (2) 足以给 C，未证明任何一组能分离实际切线的读数确实满足 (2)。与[同源交叉](crossing.md)相比，(3) 避免在单张表上控制两个观测位置的乘积，代价是使用首次退出稿和 07 端的候选链。

[target]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md
[mesh]: ../20261211-tangent-uniqueness/transport/mesh.md
[exit]: ../20261211-ising-c4-10-replica-coupling/hinge/exit.md
[formal]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[length]: ../20261211-ising-c4-07-radial-comparison/drift/length.md
[stay]: ../20261211-ising-c4-07-radial-comparison/orbit/length.md
[units]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md
[hard]: extremal/capacity.md
[order]: extremal/order.md
[mix]: ../20261211-tangent-uniqueness/fk/mixing.md
[fixed]: ../20261211-tangent-uniqueness/box/fixed.md
[charge]: ../20261211-tangent-uniqueness/transport/charge.md
