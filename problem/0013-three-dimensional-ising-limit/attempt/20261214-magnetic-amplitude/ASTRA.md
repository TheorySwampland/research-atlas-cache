# 给 Astra Pro 的纯幂归一化交接

Owner 要攻的是三维临界最近邻零场 Ising **原格振幅**。Lacia 本轮在惰性验证下做了下列归约。请把节省的核验时间用于独立攻最后一项估计。尚无纯幂证明。没有在本尝试里启动 Lean。

## 建议先读

1. [题面](../../problem.md)及 [Comparator 的伸缩和共形部分](https://github.com/ACACIA0047/constructive-qft--comparator/blob/86c37d4bbe2adeb91b4643b18e1caff113115bd5/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Challenge.lean) 中的 exists_power_normalization。以接手时的版本为准。与二维的区别在[给 Owner 的讨论](https://github.com/ACACIA0047/research-discussion/blob/main/topic/ising-scaling-limit/normalization.zh.tex)。
2. [C 的上一棒](../20261214-absolute-magnetization/work/result.md)与[闭合位置](../20261214-absolute-magnetization/work/closure.md)。本轮可以暂取 C 与同一端的共形提升为输入，另有独立的 Lean 工作。两条线都不可按形式核验完成使用。若沿几何链追溯，留意[后出的端点修正](../20261215-unique-cft/work/fillet.md)。
3. [本次入口](ATTEMPT.md)最前两节、[振幅极限 (1)–(9)](work/limit.md)和[原格判据 (5)](work/logarithm.md)。若只想攻一个结论，直接跳到下段。旧结果总索引在[同题汇总](https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/README.md)。另起研究时按仓库约定在同题新开自己的尝试目录，本目录可作只读参考。

## 只差一个常数的上下界

固定题定临界自由态，$G(n)=E[\sigma_0\sigma_{ne_1}]$，$g_R=\sqrt{G(\lfloor R\rfloor)}$。可用唯一的探针归一化极限 $Q$，在固定端取磁二点 $|x|^{-2\Delta}$，$1/2<\Delta<3/4$。在本尝试各篇候选输入下，
$$
   \frac{g_{sR}}{g_R}\to s^{-\Delta},\qquad
   A=\lim_{R\to\infty} R^\Delta g_R\ \text{存在于 }[0,+\infty].
$$
第一式只在固定紧倍率上给一致性。**需要独立证 $0<A<\infty$。** 此后任一非负非零 Schwartz 探针 $p$ 的题定标准差满足
$Z_a(p)/a^\Delta\to A\|Q(p)\|_2$，而且得到的场是同一幺正 CFT 乘有限常数。若 $A=0$ 则该幂下场退化，若 $A=\infty$ 则非紧，改动固定幂次也无济于事。Ising I 的 A₂ 对已存在的非零弱极限生效。探针归一化的 C、连续端幺正性和纯幂振幅有不同的量词，不能用其中任何一项略掉这一步。

### 不必先排除全部边际态

下面任一项都够。均指有**任意一条**趋无穷列，第二、三项无需预知指数。

* $G(n^2)/G(n)^2$ 同时有正常下界与有限上界。甚至可用一对固定分离正窗代替点。见[扩充极限及平方半径](work/limit.md)。
* $tW(t)|\log(G(n)G(4n)/G(2n)^2)|$ 有界，其中 $t=\log n$，$W(t)=1$ 对 $t\le e$，$W(t)=tW(\log t)$ 对 $t>e$。在两种情形中此量分别趋零、趋正无穷。也可只求 $\sum_j j|\log(G(2^j)G(2^{j+2})/G(2^{j+1})^2)|<\infty$。见[三格](work/three.md)、[有限层对数](work/logarithm.md)。
* [横面和 (1)–(3)](work/strip.md)的 $t W(t)n|L(n)|$ 有界。这里 $P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2$，$D=P_3-(P_1+P_2)/2$，$L(n)=\sum_{x_3=n}\lim_{|z|\to\infty}E[\sigma_z\sigma_0D(x)]/G(\lfloor |z|\rfloor)$。等价地 $\sum_n\log n\,|L(n)|<\infty$。更强但只有两枚键的目标是 $n^4(\log n)^4 \sum_{x_3=n} E[D(0)D(x)]\to0$，足够直接得指数趋近。这里的 $n^4$ 与面的维数有关。
* 还有[正场截距 (1)](work/intercept.md)、[两种求导的剪切 (7)](work/root-metric.md)、[稀疏站的零点 (1)](work/digit-rank.md)与[带噪长跳 (1)](work/two-length.md)。这几条适合已有独立强估计时换用。无需逐项重推。

## 本轮最后的谱检验

只需四个原格自旋。[体对角线 (1)](work/diagonal.md)取 $Q(a)=\sigma_a\sigma_{-a}/E[\sigma_a\sigma_{-a}]$，$H_j=E[Q(R e_1)Q(\lfloor 2^{j/3}R\rfloor(1,1,1))]-1$，$n=\lfloor\sqrt{\log\log R}\rfloor$。则
$$
  4^n\sum_{k=0}^n(-1)^k {n\choose k}H_{n+k}
             = \frac{64}{3\sqrt3}\|c\|^2+O(e^{-\eta n}).
$$
这一式不输入 $\Delta$，全部较低标量自动消掉。若想看原格实际选中的方向而非全边际空间，直接看[三处局部剪切 (1)–(5)](work/direction.md)，在慢支里只需四阶和六阶磁矩。中心分别用二项式时，[原格交叉矩 (1)–(5)](work/table.md)还可恢复整个边际空间和三次型 $C$。在本轮的输入下，**若纯幂失败，则上面极限严格正，或者有某非零实边际态 $u$ 满足 $C(u,u,\cdot)=0$。** 要同时排除两支。只做第一支仍有独立价值。

## 最短的谱路线

若能证 $Q$ 没有翻号偶、空间反演偶、维数**恰为三**的标量初级态，则由[有限阶归约](work/jet.md)直接得纯幂。记该空间为 $E$。只需排除精确的等号，允许其它更低标量。[弱标记逆核 (1) 和末节](work/split.md)在固定宽度的窗中消掉所有更低能级，给一条精确的比较目标。另可从[旧的球面角度检验](../20261211-ising-c4-08-even-spectrum/selection/README.md)进入。

仅消去磁磁三点系数 $c(O)$ 也有价值。它在[单腿接触](work/contact.md)中按
$\langle O(\infty)\sigma(x)\sigma(y)\rangle=c(O)|x-y|^{3-2\Delta}$ 定标。[原格一步 (1)](work/step.md)给出 $D\Gamma(0)[O]=4\pi\log B\,c(O)$。在[横面四次对数值](work/layer.md)有限时，$c=0$ 已经足够。其余慢支有更高阶项，不能只验第一阶。候选研究问题是能否使整个磁增益扣掉常数后被速度或一个可求和的速度幂控制。

### 为什么需要更高阶

用 [07 局部图表](../20261211-ising-c4-07-radial-comparison/flow/fixed.md)。$R_j=R_0B^j$，$x_j$ 为真实条件比的中心线性投影。在[步速 (1)–(4)](work/speed.md)的慢支上
$$
 x_j\sim b j^{-\kappa}u,\qquad
 x_{j+1}-x_j\sim-\kappa b j^{-1-\kappa}u,
 \qquad \kappa=1/(\ell-2),\quad \ell\ge3.
$$
$\ell$ 在有限有理数表内。$\log(R_n^\Delta g_{R_n})$ 与一份有限 Taylor 多项式沿此中心轨道的部分和只差收敛项。$\ell=3$ 时，球上三次型非退化的磁对数幂是 $-2c(u)/C_{uuu}$；若角方向退化还有迭代对数等可能。$\ell>3$ 时即使 $c=0$，二次项也未必可和。相关入口为[二次慢支](work/cascade.md)、[至多三维](work/triplet.md)。

任意重数时，取 [07 球面 Ward 式](../20261211-ising-c4-07-radial-comparison/sphere/ward.md) 作一次乘积微分，得到[对称梯度 (2)](work/limit.md)。配合[固定精度非振荡](work/precision.md)得到任一振幅的扩充极限。该处依赖 [Ding 的预印本](https://arxiv.org/abs/2612.21513v1) 及本目录对近似轨道的延伸。若另有直接的格上准乘估计，可绕开这部分，例如对所有 $R$ 一致夹住 $G(R^2)/G(R)^2$，再沿平方半径望远镜。

## 已知会失效的推断

* 尺度比在固定紧段收敛不允许直接把倍率换为 $R$，$(\log R)^\beta$ 就能逃掉。只在一条列上夹住平方半径比时还需[非振荡推论](work/limit.md)。
* [圆柱核 (9)–(10)](work/cylinder.md)说明一维正性与一次磁除法后的逐点非负仍允许二阶极点。[六站三路图](work/ladder.md)反驳一般图上的双标逆元统一比较。[六自旋柱](work/prism.md)反驳只用铁磁性与首能量的行列式定号。
* [双磁行列式检验](work/hinge.md)只读得到与一对磁点耦合的子空间。[常场短距离对数](work/field.md)里出现的 $4\pi s m_s\|c\|^2 r^3\log(1/r)$ 是固定端有场读数，不能当成原格零场振幅发散。
* 白噪观测的同维[错配恒等式](../20261211-c4-06-exterior-response/information/mismatch.md)与[平滑线性估计](../20261211-c4-06-exterior-response/information/linear.md)之间有红外尾项。多副本中心极限定理在固定窗口成立，放大外响应的支撑后还需一致估计。现有[副本稿](../20261211-c4-06-exterior-response/filter/replica.md)没有给出该交换。

另有[四端配分比较 (2)](work/terminal.md)和[一组只接一站](work/slot.md)作为有限图符号方面的试探，距原目标还有未建立的联系。

Lacia 建议优先独立攻格上磁荷的跨尺度控制或精确三次谱，不必继续扩充等价判据。上列稿件都是研究候选，未逐项独立复核。

## 重启前的停点

最后进展在[有号无限外场 (1)–(4)](work/tilt.md)和[有限相对熵下的均值剖面 (1)–(3)](work/mean.md)。独立于 C，采用所引临界格估计。外场与均值所用空间是二点谱密度及其倒数加权的对偶 Hilbert 空间。未取得与纯幂权的一致双侧比较。停下前只想到在分离小盒条件重抽后，用局部能量作磁压的加和下界，尚缺跨尺度拼接。不要把这个想法作为输入。

讨论稿仍在 [research-discussion 的主题目录](https://github.com/ACACIA0047/research-discussion/blob/main/topic/ising-scaling-limit/README.md)。本次没有运行 Lean。重启前按指示原样保留未提交文件，所有入口和研究正文都在工作区。
