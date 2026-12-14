# 一条固定直缝的半面预测与原格应力

## 1　一个有界原格观测

取[单站稿 (1)、(7)–(8)](solverange.md)的原格符号，采用该稿、[逐层稿](instant.md)、[局部预算](localbudget.md)、[清洁点传递](signrule.md)第 5 节及各自的候选前提。取
$$
 W_i=\sum_{n\ge2}n\sum_{z\in\mathbb Z^2}
            \Gamma_\eta(\sigma_{(i,1)},D(z,n)),\qquad W=W_0 .
$$
这里的 $W_i$ 不表示旧稿用半径编号的正振幅。它对整张面表存在，**一致有界**，奇，均值零。只看这一个平移族，不再选高度。用 $P_E$ 表已知格面区域 $E$ 自旋后的条件期望。定义
$$
 \begin{split}
     L(d)&=\|(1-P_{\{i_1<d\}})W\|_2^2,\qquad
     G(d)=\|(1-P_{Q_d})W\|_2^2,\qquad Q_d=\{|i|_\infty<d\},
           \qquad d=1,2,\ldots
 \end{split}
$$
均在未重权的真面律下。本文证明以下纸面候选。
$$
 \boxed{\begin{gathered}
  0\le L(d)\le G(d)\le C/d,\qquad
     G(2d)\le C_\epsilon\sum_{k\ge0}2^{\epsilon k}L(2^k d)
                                    \quad (0<\epsilon<1),\\
  \text{Comparator C}\quad\Longleftrightarrow\quad
        \lim_{d\to\infty} d L(d)=0
    \quad\Longleftrightarrow\quad\sum_{d\ge1}d^{p-1}L(d)^p<\infty .
 \end{gathered}}                                                    \tag{1}
$$
末行对每个充分大的固定 $p$ 成立，第 6 节给出一个可用门槛。而 $\sum_d L(d)$ 是半面上直缝**每单位长度**预测误差的总平方。例如给出 $i_1\le0$ 的全部自旋，预测 $W_{(-j,0)}$，$j=0,1,\ldots$，误差平方之和取期望即为该项。等价地，依次多揭晓一条无限直线，设 $P_j=P_{\{i_1<j\}}$，则
$$
          \sum_{d\ge1}L(d)
               =\sum_{j\ge1}j\,\|(P_{j+1}-P_j)W\|_2^2 .             \tag{2}
$$
因而固定空间鞅差的**一阶矩**有限已足够 C，尚未证明其必要性。平方增量无权和自动有限。式 (2) 由正交性和单调收敛。

更具体地，设 $X$ 为任一非固定实际切线，$R$ 为其实现场列的长度。则存在 $c_X>0$ 和 $a_X>0$，使沿此列
$$
          \liminf R L(\lfloor a_X R\rfloor)\ge c_X .               \tag{3}
$$
故失败轨道的每次宏观偏离都给一条固定朝向的真直缝贡献一个非消失的平方份额。证明使用一次、二次测度同时传递的局部预算，直接对有号的全部高度和作预测。单层在单根上非零并不能排除高度间相消，也不能排除单靠半面的读数就足以确定该和。

## 2　统一的空间尾

本节用 $B_r$ 表[单站稿 (7)](solverange.md)中的半壁正振幅，平移后也用同一记号。把 $W$ 按 $r\le n+|z|_\infty<2r$、$t\le n<2t$ 分档，二幂 $t\le r$。记一档为 $W_{r,t}$。由该稿 (8) 去掉 $n^{1/2}$ 得
$$
       |W_{r,t}|\le C r^{-1/2}(t/r)^\kappa B_{c r},
        \qquad \|B_{c r}\|_2\le C,\qquad B_{c r}\le C r^{1/2-\kappa}.
                                                                    \tag{4}
$$
可缩小 $\kappa>0$。对档内任意删项仍成立。双和一致绝对收敛，得有界性。若所给资料 $E$ 包含 $Q_d$，则
$$
 \|(1-P_E)W_{r,t}\|_2
    \le C r^{-1/2}(t/r)^\kappa\min(1,(r/d)^{1+\kappa}).           \tag{5}
$$
这里用[单站稿 (8)](solverange.md)证明中同样的两张壁。$r\ll d$ 时，端点的两份预测函数和振幅在任意两份共同 $Q_d$ 的面表上相同。联合壁律随更外面表的变化在全变差中至多 $C(r/d)^{1+\kappa}$，即[涨落稿 (6)–(7)](axisdet.md)所用的贴壁比较，亦见[局部预算 (6)](localbudget.md)。先各减常数再比较协方差，便多出此因子。其余用 (4)。因此 $G(d)\le C/d$。

在 $d\ge c_0 R$，$0<a<1<b$ 时，先撤掉 $n$ 在 $[aR,bR]$ 以外的项，其对投影残差的影响乘 $\sqrt R$ 至多
$$
                     C_{c_0}(a^\kappa+b^{-1/2})                    \tag{6}
$$
于二次范数。高端直接用 (4)。低端先求 $t$，付 $\min(1,(aR/r)^\kappa)$，再对 $r$ 乘 (5) 中的距离衰减求和。取整的小档仍适用。

## 3　方片预测与一个方向的比较

本节不必先取连续极限。给定 $Q_{2d}$，记
$$
 I=Q_{4d}\setminus Q_{2d},\qquad O=Q_{2Md}^c
$$
其中整数 $M>4$ 待选。由[条件赔率 (3)][post]，$I,O$ 联合条件律对条件边际乘积的密度与一之差至多 $C M^{-\alpha}$，$\alpha>0$。只因已知面表可作任意实场处理。无界区域逐有限表穷尽即可。于是若 $Z=W-P_{Q_{2d}}W$，
$$
 \begin{split}
 \sqrt{G(2d)-G(4d)}
    &=\|P_{Q_{4d}}Z\|_2\\
    &\le C M^{-\alpha}\sqrt{G(2d)}
                 +\|(1-P_{Q_{2d}\cup O}) W\|_2 .                     \tag{7}
 \end{split}
$$
确实先投到 $Q_{2d}\cup O$，再投到 $Q_{4d}$，对关于内表中心化的部分用密度差和条件 Cauchy–Schwarz。

最后一项的平方至多 $C_M L(d)$。给出分解以避免假设一般的有条件谱隙。记 $R(A)=E\operatorname{Var}(W\mid A^c)$，$A$ 是未揭晓的站集。若 $A,B$ 的并有限且 $A\setminus B,B\setminus A$ 互隔并满足固定直径间距比，则
$$
                      R(A\cup B)\le C[R(A)+R(B)] .                   \tag{8}
$$
给定 $(A\cup B)^c$，两块独有区域的联合表相对乘积有下界 $\theta>0$。故两份中心化子空间的夹角余弦至多 $1-\theta$，因为可去掉 $\theta$ 份乘积，余下仍按原边际归一。对任意中心化 $Z$ 和投影 $P,Q$，若两份投影空间夹角余弦至多 $1-\theta$，则
$\|PZ\|^2+\|QZ\|^2\le (2-\theta)\|Z\|^2$，用 $PZ+QZ$ 与 $Z$ 配对即得。积分证 (8)。

在 $Q_{2Md}\setminus Q_{2d}$ 内先按左右分成 $i_1<d/2$ 及 $i_1>-d/2$ 的两个重叠部分，再在各部分按上下同样切。每个余块至多只能接触两个相邻外边，例如右上块满足 $i_1,i_2>-d/2$。该块按 $i_1\ge d$ 或 $i_2\ge d$ 分成两瓣。两片各自的独有区域此时相隔至少 $d$，每一瓣都在某个距原点 $d$ 的半面之内。由三次 (8) 和平方误差对未知区域的单调性，得
$$
           R(Q_{2Md}\setminus Q_{2d})\le C_M L(d).
$$
综上对给定 $0<\epsilon<1$，取 $M$ 足够大，得到
$$
        G(2d)\le C_\epsilon L(d)+2^\epsilon G(4d).
$$
迭代后尾项由 $G(s)\le C/s$ 消失。把 $2d$ 换成普通整数距离，得到
$$
       G(d)\le C_\epsilon\sum_{k\ge0}2^{\epsilon k}
                   L(2^k\max(1,\lfloor d/2\rfloor))                \tag{9}
$$
对 $d\ge2$ 成立。下一节只用此式。

## 4　原格的局部预测误差有连续下盖

沿实际长度列 $R$，取连续开方片 $U$ 及正面积内片 $K\Subset U$，用 $U_R$ 表原格内片。证明
$$
 \liminf\frac{1}{R^2}\sum_{i/R\in K}
            R\,E|(1-P_{U_R})W_i|^2
                          \ \ge\ c_{U,K}\,B_X(U;K) .               \tag{10}
$$
$B_X$ 是[局部预算 (1)–(2)](localbudget.md)的同一量。只需要双向比较，不用原格平方重权的精确比例。

先在[逐层稿 (1)](instant.md)把共同远端换成[局部预算](localbudget.md)的光滑窗 $H=A_1^0$ 的格版本 $H_R$，仍记
$$
 C_{R,i}=R^{3/2}\Gamma_\eta(\sigma_{(i,1)},H_R),\qquad
 \Lambda_R=R^{-2}\sum_i C_{R,i}^2\delta_{i/R}.
$$
在 $K$ 上两版 $C$ 一致双向可比，按固定倍率分段和清洁 Harnack。读数比的空间等度连续沿用[逐层稿第 2 节](instant.md)，只将固定外端在清洁壳内平均。$\Lambda_R$ 的局部总质量二次一致有界。以下取任一联合极限。

**一次均值的比较。** 在内片上有随机测度双向界
$$
          c\,\lambda\le E[\Lambda\mid \xi]\le C\,\lambda,
               \qquad \lambda=M^H.                                \tag{11}
$$
证明用非负确定连续位置权乘非负有界 Lipschitz 磁柱 $Z(\xi)$。取小固定 $r>0$。在 $i$ 为心的内端按[单站稿 (7)](solverange.md)证明的分段，得
$$
  C_{R,i}^2\asymp r^{-3} B_{c rR}^2
            \Gamma_\eta(A_{r,R}^{i/R},H_R)^2 ,
$$
$B$ 仍为本文 (4) 的局部振幅，$A_{r,R}^y$ 为高度 $r/2$ 的归一磁窗格版本。末尾协方差可换成只读 $Q_{2crR}(i)$ 外部的替身，保持统一双向常数，见[一阶响应稿第 3 节](firstsign.md)的分段。$c$ 预先取足够小。若 $Z$ 的支撑避开中心半径 $3cr$ 的片，由[固定比分离赔率][bare]，可去掉 $B_{c rR}^2$ 仅付常数，因为 $EB_{c rR}^2\asymp1$。

对一般 $Z$，先把 $K$ 分为边长 $r$ 的网格，在各格的测试中将磁柱窗乘上截断，删去该格外扩 $r$ 的区域。此次替换的积分误差随 $r\downarrow0$ 趋零，说明如下。每格删掉的磁窗二次范数至多 $Cr^2g_X(r)$（格上先取上极限），任意固定高矩范数亦有同一上盖，取非负磁窗上盖再用 Wick 矩。故对全部 $O_K(r^{-2})$ 格取最大，二次范数仍趋零。乘上总质量再用 Cauchy，对 $\Lambda_R$ 由前述局部二次矩，在比较的另一侧则由 [05 随机测度 (1)–(5)][measure] 的近似密度二次积分界。后者可先固定 $r$ 传到切线，使用清洁窗、整面条件收敛与 Riemann 逼近。固定网格边界不带均值质量。最后 $r^{-3}\Gamma_\xi(A_r^y,H)^2d^2y$ 的极限与 $\lambda$ 双向可比，因为平方标定 $d(r)\asymp r^{-3}$。因此原先两份非负配对的双向常数与 $Z,r$ 无关。由柱函数测度的比较即得 (11)。

**同片耦合。** 给定 $U_R$ 内全部自旋另抽 $\eta'$，并用撇号标示相应读数。由[片迹强收敛 (2)][patch]，$\xi,\xi'$ 是同一内片的条件独立拷贝。还可将 (11) 的中项写为 $E[\Lambda\mid \xi,\xi']$ 而不改变它。事实上对撇号面柱先取 $U_R$ 条件期望，所得强收敛于仅依赖 $\xi|_U$ 的预测，误差以 $\Lambda_R$ 总质量二次范数支付。极限中用内片连续柱逼近该预测即可。

对 $0<a<b<\infty$ 固定，用 $[a,b]$ 下标表示仅取 $aR\le n\le bR$。有下列两个联合收敛，在 $K$ 上取局部一致拓扑，格点间可作线性插值，
$$
 \begin{split}
          C'_{R,i}/C_{R,i}&\ \longrightarrow\ D'(\xi',y)/D(\xi,y),\\
 \sqrt R\, W_{i,[a,b]}/C_{R,i}&\ \longrightarrow\
     q_{a,b}(\xi,y)=\frac{l_D}2\int_a^b s\int_{\mathbb R^2}
                         k_{\Theta(z,s)}(\xi,y)\,d^2z\,ds .
 \end{split}                                                       \tag{12}
$$
此处 $D,D'$ 表[局部预算 (3)](localbudget.md)按 $U_0=U$ 的两份连续密度，和原格剪切读数 $D(z,n)$ 无关。$k_J=dU^J/dU^H$。

说明 (12) 所需的识别。第一行按局部预算第 2 节在两张内表相同的格面之间比较，先把最内端换成半径 $\rho R$ 的清洁窗，再送 $\rho\downarrow0$。具体地，以半径 $4\rho R$ 的共同半壁截断，原格单根和清洁窗各自的内振幅虽不同，均在两份面上相同。按[逐图样分解 (2)、(6)–(7)][ann]，除去振幅后两组外端之比误差 $O(\rho^\eta)$，适用于 $\rho$ 小于内片间距固定小倍时。于是第一行用清洁窗比值的一致收敛即可。第二行是将[逐层稿 (1)](instant.md)的 $F_R$ 按权 $(n/R)/R$ 求和。用[正源稿第 5 节](signrule.md)的清洁点传递，先截水平位置，在高度参数正紧段上换根为小固定磁窗，误差一致随窗宽趋零。清洁商的极限即相应的条件协方差之比。按[层距稿 (7)](spacing.md)中的定标，$R^3D$ 对应 $l_D(\Theta-3T_{33})/2$。所以再由[共同梯度 (1)][rank]和逐层稿 (6) 的水平尾传到无穷位置，先得到含 $\Theta-3T_{33}$ 的同式。对 $T_{33}$ 项，由[法向势 (4)][pot]其全水平积分在单点能量空间为零，即在 $L^2(\pi(d\xi)\lambda(dy)|_K)$ 为零。连续系数与满支撑遂给出所写的版本。两行右侧各自只读相应面，故可与两份面及控制测度联合收敛。

在 (10) 的左侧先用高度截断，条件方差换成两份差的平方期望除以二。由 (12) 及非负下极限，所得下极限至少为
$$
 \begin{split}
   \tfrac12 E\int_K
        |q_{a,b}-D'q'_{a,b}/D|^2\,d\Lambda
       &\ge c\, E\int_K |D q_{a,b}-D'q'_{a,b}|^2\,d\lambda_0\\
       &=2c\,\|(1-P_U)D q_{a,b}\|_{\mathfrak H}^2 .
 \end{split}                                                       \tag{13}
$$
第一个不等式用加强的 (11) 以及 $\lambda=D^2\lambda_0$，$\mathfrak H$ 沿用局部预算第 5 节。第二个等号用 $\lambda_0$ 内表可测。所有比较常数与 $a,b$ 无关。$a\downarrow0,b\uparrow\infty$ 时，末行由[局部预算 (5)–(8)](localbudget.md)趋于 $2c(l_D/4)^2 B_X(U;K)$。左边撤高度截断的二次误差由 (6) 一致趋零。这证 (10)。使用平方比较是必要的，直接把一根 $W$ 的二次误差用 Cauchy 换成磁一次误差会损失 $1/(\sqrt R\,g_R)$。

## 5　半面结论

取 $X$ 非固定且 $U$ 足够小，由[局部预算第 4 节](localbudget.md)，(10) 严格为正。取 $d_R=\lfloor c_0 R\rfloor$，使对各 $i/R\in K$ 有 $i+Q_{d_R}\subset U_R$。由平移性得 $\liminf R G(d_R)>0$。按 (9) 与 $L(d)\le C/d$，乘 $R$ 后可一致舍去充分大的 $k$。其余有限项都至多为 $L(\lfloor d_R/2\rfloor)$ 乘固定常数。取 $a_X=c_0/3$ 就有 (3)。由单调性，向下半个倍率的区间对 $\sum L(d)$ 贡献统一正量，沿互离子列即得发散。

反之若 C 成立，每条实际切线均固定。在 (6) 中用 $d=R$，固定 $a,b$ 后，$R E|W_{[a,b]}|^2\to0$。确实 [逐层稿 (2)、(9)](instant.md) 给每个正紧高度段上 $E Y_R(0,n)^2\to0$ 一致，因任何违例列都可再取固定切线及正高度极限。故由 (6) 去掉截断即有 $dG(d)\to0$。这一步还不足以求和。求和改用[单站稿 (3)–(4)](solverange.md)的 $H(\infty)<\infty$ 和下一节的估计。

## 6　向直缝转移的可和指数

用 (4) 的任一 $\kappa>0$，令 $p_*=1+1/(2\kappa)$。给出无条件的定量上盖
$$
          \sum_{d\ge1} d^{p_*-1}G(d)^{p_*}
                 \ \le\ C[1+H(\infty)] ,                           \tag{14}
$$
容许右边无穷。$H$ 如[单站稿 (3)](solverange.md)。取 $t=2^j,\ j\ge1$，$Z_j$ 为 $W$ 在 $t\le n<2t$ 的和，
$e_j=t\|Z_j\|_2^2$，由 (4) 一致有界。用[逐层稿 (9)](instant.md)所用的热浴比较，系数换为这一段的 $n$，得
$$
 \begin{split}
  e_j&\le C t\int_0^1(1-x^2)
          \left(\sum_{n=t}^{2t-1}n x^{n-2}\right)^2 d\tau(x),\\
    \sum_j e_j &\le C[1+H(\infty)] .
 \end{split}
$$
确实 $t\ge4$ 时被积核含前面的 $t$ 在内至多 $Ct^4 x^{t/2}$，按[层距 (4)](spacing.md)积分后为 $Ct^4 S(t/2+2)$，由 $S$ 非增可按不交的较小二幂段求和。

令 $d=2^l$，把 (5) 对 $r\ge t$ 求和，得
$$
 \sqrt{2^l G(2^l)}
  \ \le\ C\sum_j \min\left(
          2^{(l-j)/2} e_j^{1/2},\ 2^{-\kappa(l-j)}
                                     \right).                     \tag{15}
$$
对 $l<j$ 只用第一项，调大常数不影响该式。将 $e_j$ 除以共同上界以取 $0\le e_j\le1$。删掉 $e_j=0$ 的指数，记
$$
       k_j=j+\left\lceil \frac{\log_2(1/e_j)}{1+2\kappa}\right\rceil .
$$
第 $j$ 项至多为 $C 2^{-\kappa(k_j-j)}2^{-c|l-k_j|}$，$c=\min(\kappa,1/2)$。对 $k_j=k$ 的所有 $j$ 先求和，因 $k-j$ 互异，这些系数之和的 $2p_*$ 次幂至多
$$
           C\sum_{j:k_j=k}2^{-2p_*\kappa(k-j)}
                      \le C\sum_{j:k_j=k}e_j .
$$
对 $k$ 再用几何卷积在 $\ell^{2p_*}$ 下有界，得到 (14) 的二幂形式。对全整数用 $G$ 单调即可。因 $d G(d)$ 有界，(14) 左边的有限性可传到任何 $p\ge p_*$。反向由 (3) 和互离的半倍率区间，或直接由 $L$ 的单调性。证 (1)。

**剩余问题。** (2) 的好处在于 $W$ 已经是原面上的有界函数，目标是其对外部自旋的依赖能否按直线方向早一点消退。仅有贴壁上盖 (5) 时，深度可比于揭晓距离的部分仍留下 $1/d$。反过来，由 (10) 即使允许读取整张半面，非固定切线仍强迫同阶损耗。尚无先验的带权有限性或小于该阶的上盖，故 C 未解决。

[post]: ../../20261211-tangent-uniqueness/box/posterior.md
[bare]: ../../20261211-tangent-uniqueness/fk/mixing.md
[patch]: ../../20261211-tangent-uniqueness/fk/subplane.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[ann]: ../../20261211-ising-c4-03-even-channel/annealed.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
[pot]: ../../20261211-ising-c4-05/energy/potential.md
