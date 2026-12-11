# 任意实际切线的应力与迹判据

仍取[镜像奇稿](vector.md)的核类，包括均匀格边距离球、欧氏球和立方盒。沿用三份工作手稿，分别是 t13h 的[长环带][corridor]与[有号图样][signed]、[后验屏蔽][mismatch]和共形端的[局部应力][stress]。这里只说明有限程模型的适配与由此得到的判据，不把尚未证明的消失条件当作结果。

取任一[实际磁切线](field.md)，用单位分离二点为一的场单位。目的是在 (i) 不要求场已满足尺度协变、(ii) 不要求原格的转移谱时，仍可调用应力手稿。这给一项与单位选择无关的非负标量
$$
                   b_X(t)=\langle\Theta(0)\Theta(te_1)\rangle,
                   \qquad \Theta=\operatorname{tr}T,\quad t>0 .
$$
$T$ 由局部观测的对数密度响应构造。$b_X(t)\lesssim t^{-6}$，非增、实解析，且 $b_X(1)=0$ 等价于这条切线有尺度律，也等价于[共形接口](conformal.md)的全阶 Möbius 协变。只要在某条切线上证明零值，就能得到子列 CFT。

## 不等温度与不等单位的边界

以下只处理每个固定核的临界零场自由态。$g(r)=\sqrt{k(r e_1)}$，$k$ 为切线协方差，$g(1)=1$。由[镜像奇稿](vector.md)及[双侧幂](field.md)，
$$
     g_{\lfloor rR\rfloor}/g_{\lfloor R\rfloor}\to g(r),
     \qquad c(r/s)^\gamma\le g(s)/g(r)\le C(r/s)^\alpha,\quad
                         0<r\le s .
$$
用于换单位的场是 $X(r\cdot)/g(r)$，其观测噪声乘子为 $r^{3/2}g(r)$。由对角抽取，这一族仍是同一原格的切线。故[共形接口](conformal.md)中除假设尺度协变才使用的等式外，所有固定几何的条件矩碰撞估计、分离增益和错配屏蔽仍成立，只须把尺度因子 $t^{-\Delta}$ 换为 $g(t)$。各相对盒估计对整族一致。特别地，振幅比较要求的 $2\alpha>1$ 和 $4\gamma<3$ 仍有严格余量。

[局部似然微分][local]中给定分隔面资料后比较两份条件核的 (3) 替成宽度 $m$ 的厚壳，两个条件核在壳内完全相同。对其差作[物理差商](conformal.md)时，先固定位置分离紧集和步长，再取格距极限，最后去步长。被积核的共同上盖可逐记录乘同一相对误差 $D_L$，因为 (3) 的积分变量是根本不随插入位置移动的一整块边界记录。故差分时无须求 $D_L$ 的导数。强 $L^2$ 矩核收敛及重叠指数矩给[列读数比较][column]的投影逼近。给定开壳的条件独立按[开壳稿][markov]，其中格上后验估计改用[共形接口](conformal.md)已适配的任意幂版本，宏观壳厚固定时，原格的有限跨度只在选择分隔面时占去固定格数。

于是[一阶响应][local]、[单元][cell]、[双列交换][exchange]、[条件极限][limit]和[接触公式][contact]的连续推导所需输入均保持。按[分离多插入][sep]可在外部测试中以有界的壳上读数替代 $T$ 的局部平滑，反射正性适用，守恒在分离处成立。按[核稿][kernel]有各阶分离实解析性与无迹应力的正反射读数。若作[同列原自旋实现][lattice]，单站补偿改为
$$
 m_x=\tanh\!\left(\sum_z K(z)\sigma_{x+z}\right),\qquad
 U_x=(\sigma_x-m_x)/(1-m_x^2).
$$
$U_x$ 的支撑只增加 $m$ 格，绝对值至多 $2\cosh^2(\sum K)$，逐站条件分部积分原式保持。这里不要求应力在原概率空间有无截断的同点二阶矩。

## 奇磁方向的秩一

还需[迹判据 (6)][trace]，其来源是 t13h 的有号图样比较。下面给出相接的误差尺度。

1. 先有全格的相对 Hölder 估计。若 $|u-v|\asymp D,\ |h|\le cD$，则
   $$
        |G(u+h-v)-G(u-v)|\lesssim q(D)(|h|/D)^\alpha.              \tag{1}
   $$
   沿三个坐标逐步移动，对两侧分别选取相隔的完整盒。在给定盒外记录下独立，移动端的条件磁化差由[镜像奇 (2)](vector.md)首式控制，另一端至多 $C g_D$。这一界适用于所有大于零的格点位移，包括奇数步。
2. 任意外图延拓的短腿误差仍为 $O(q_R)$，上下界分别由[厚板 (5)](fold.md)和钉正厚外边界后 GHS 加磁化积给出。内点 Harnack、单盒至远端及任意删图双无源命中上盖按[全尺度稿 (6)](bubble.md)和[任意外图][extension]，外图与完整内部的接口加宽至 $m$。由此在[内点连续模][mod]的 (4)–(5) 把 $O(D^{-1})$ 改为 $O(D^{-\alpha})$，$D$ 是相邻壳的倍率。粗下尾只要误差可小，二、三访的壳均值论证只要其随 $D$ 一致趋零。标点分量越过内区的求和用 $q_t/q_s\lesssim s/t$ 于 $t\ge s$，这由 $2\alpha>1$ 得到。
3. 在[完整环带][corridor]中，内外任意有限铁磁图分别接到厚度 $m$ 的边界，不允许捷径。固定比例完整小盒的 Harnack 链覆盖整壳。因为正键位移生成全格，在完整区留固定格数余量后每条单位步均可由固定正键路径实现。将两端任意图吸收入稍厚边界。式 (5) 的孔误差不变，跨壳短移改用 (1)，故相对误差 $O(D^{-\alpha})$；(6) 已有一致连续模。(8)–(11) 的删簇与壳均值提升只取固定大 $D$，其余为有限图换源和同壳平方行和。尤其[幂分离][power]每段标点的 Wick 乘积成本中，来自梯度的 $1+C/D$ 换成 $1+C/D^\alpha$，按此前固定收缩量再选足够大的 $D$ 即可。求两侧系数时，将 $r/s+s/t+t/R$ 型短移误差换成相应的 $\alpha$ 次幂，取对数距离的三等分后仍有统一正幂余量。
4. [有号图样][signed]的两次换色、删簇和事件概率分母均是有限图步骤。在分量比 (10) 处，所撤键涉及的两个邻域从一格换为 $m$ 格，完整长环带仍在。两端任意图样比较来自[场稿 (2)](field.md)，各正事件或正函数的相对误差一致。以此得到同一结论，允许减小余项的正幂。对四个内外翻号奇读数，行列式中的单磁方向相消，故有某个 $\zeta>0$ 使
   $$
   |E[AG]E[BF]-E[AF]E[BG]|
      \le C (h/d)^\zeta\,\frac{g(d)^2}{g(h)^2}
                              E|A|\,E|B|\,E|G|\,E|F| .               \tag{2}
   $$
   内 $A,B$ 读 $h$ 盒，外 $G,F$ 读 $d$ 盒之外，$d\ge C_0h$。传切线只需先对有界柱函数取极限，再用相对密度上盖推广。(2) 只保留行列式，无须指定无穷远磁腿的单位。

## 一项标量及其尺度列

由[迹判据][trace]，$b_X(1)=0$ 先以半群和解析性推出全部分离迹插入为零，再用 (2) 把收缩小球上的伸缩通量变为同一个磁系数。二点固定它的极限，继而全部阶数齐次；反向在尺度律下取匹配单位，则单元响应的迹为零。共形结论接[特殊共形提升](conformal.md)。

进一步，若对某条实际切线有 $\inf_{s>0}s^6 b_X(s)=0$，就有一条实际 CFT 切线。这里需要对切线列的连续性，证明如下。写 $Y=X(s\cdot)/g(s)$。[分离稿 (3)][sep]给 $b_Y(t)=s^6 b_X(st)$。取实现下确界的 $s_j$，由紧性和对角抽取得归一后的极限场 $Z$，其本身是原格切线。对两枚固定分离的光滑迹测试，双插入配对关于切线列连续。先由[条件极限][limit]的一致截断误差及[分离替换][sep]逐个还原到两个固定观测长度的局部读数，误差可先取任意小。对固定正观测长度，有限报告域的密度和相应仿射导数由 Wiener 级数给出，有限阶矩核和导数在分离处局部一致收敛，由[分离解析界][kernel]、分布收敛及 (2) 前的单位比较。近碰撞用[局部微分][local]的可积包络及一致级数尾。正分母和统一各阶矩给对数微分读数的收敛，局部化尾由同稿的任意幂界控制。故两枚分离插入的期望收敛。最后用[核稿 (1)][kernel]的统一导数界收回点值，得到 $b_Z(1)=0$。

特别地，任何排除 CFT 切线的情形，都必须有统一 $c>0$ 使每条切线、每个 $s>0$ 有 $s^6 b_X(s)\ge c$。同样的紧致性论证用于任意切线列即可。因而哪怕只证明一条切线的一组长对数区间上 $s^6 b_X(s)$ 的平均趋零，也已足够。目前没有证明这种平均消失。

[stress]: ../20261211-conformal-locality/ATTEMPT.md
[local]: ../20261211-conformal-locality/stress/local.md
[column]: ../20261211-conformal-locality/stress/column.md
[cell]: ../20261211-conformal-locality/stress/cell.md
[exchange]: ../20261211-conformal-locality/stress/exchange.md
[limit]: ../20261211-conformal-locality/stress/limit.md
[contact]: ../20261211-conformal-locality/stress/contact.md
[sep]: ../20261211-conformal-locality/stress/separated.md
[kernel]: ../20261211-conformal-locality/stress/kernel.md
[lattice]: ../20261211-conformal-locality/stress/lattice.md
[trace]: ../20261211-conformal-locality/stress/trace.md
[mismatch]: ../20261211-tangent-uniqueness/box/mismatch.md
[markov]: ../20261211-tangent-uniqueness/box/markov.md
[extension]: ../20261211-tangent-uniqueness/harnack/extension.md
[mod]: ../20261211-tangent-uniqueness/harnack/modulus.md
[corridor]: ../20261211-tangent-uniqueness/higher/corridor.md
[signed]: ../20261211-tangent-uniqueness/higher/signed.md
[power]: ../20261211-tangent-uniqueness/higher/power-fusion.md
