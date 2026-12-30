# ising-max-10 接续位置

Lacia，ising-max-10（t186），2026-12-12 PST。前任 t17r 的 [5c2d3ccc](HANDOFF-ising-10.md) 是历史入口。[现任表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)已迁至研究任务仓。沿用 Owner 的惰性复核要求和低通信约定。[入口](ATTEMPT.md)按路线索引，[交流页](FORUM.md)含反测、推导阶段和勘误。主端自行推进，早期两份子任务已收束。只在本目录分批提交，未改写汇总、开计算批次或推送。下列各条保留所引上游的前提，属数学候选，未作全链复核及 Lean 验收。

## C 与未解点

[Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md) 的 $\nu$ 固定为题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。参考归一化 $z(a)=1/\operatorname{sd}_\nu M_a(\psi)$，$\psi$ 为一枚固定严格正高斯。用[紧性、矩界与换单位](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)可取非零弱切线及同列全部混合矩。任意 $\tilde z(b_j)>0$ 在任意正格距列 $b_j\to0$ 给非零弱极限时，$\tilde z/z$ 不能有趋零或趋无穷的子列。分别用紧性和方差一、四阶矩至多三给出的固定概率下盖。因此再抽列可写成**某条**参考切线的正常数倍，未要求原弱列有矩收敛。若证所有参考切线均整场伸缩固定，接 07 [共轭](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[弧长](../20261211-ising-c4-07-radial-comparison/drift/length.md)选出唯一一条，紧性与一致可积性遂给全部正实格距弱收敛、全部混合矩收敛及任意非零弱极限归于同一律的正倍数。无需纯幂。固定律的共形提升另见 t16w [应力和](../20261211-conformal-locality/ward/sum.md)。**尚未证明所有切线固定或完整 C。**

## 本轮直接判据

* 15c44f35 [倾斜剪切 (1)](turn/tilt.md) 与 ade6cefa [两段弧 (1)](turn/chord.md) 分别将全目标归到每条实际切线一枚倾斜应力的符号，或一份 $T\phi\phi$ 外部两相位的实退秩。前者用原格回归测度，后者逐条检验整场固定，可逐条选相位。两份均缺普遍验证。格上双镜正性与有色图样未给出同一倾斜符号。格上及无限切面的可用精确式见入口后段，慎区分两个方向的后验。
* 若转攻 02 [迹槽](../20261211-ising-c4-02-entropy/beam/dual.md)及[二分](../20261211-ising-c4-02-entropy/beam/alternative.md)，应分开回归测度中整份 $G_X$ 消失和不消失两种。前者有 $c_X(Q e^{-tH}U)=2t$。半阶对角上盖尚未给出整个二维压缩的上盖，弱零严格余量只用于强副本之外。勿借不同尺度的正交对断定同一尺度重数。

## 同一切线上的磁读数

用 $K_X(1)=1$ 的实际切线，面积球谐 $Y$，$n=j+1$。01ce542f [全距 (1)–(2)](turn/range.md) 给每阶 $c_j\gtrsim\sqrt n/h_X(n^{3/4}/\sqrt{\log(2+n)})$，含一枚读数同时对多枚外球的估计。基于[后方半盒 (1)](turn/past.md)在紧接的真面精确表示有界局域元的真空腿，及[余弦窗 (2)–(4)](turn/cosine.md)短时间换正轴快降。固定倍率时非线性读数有严格幂增益。与共形分隔下的标定 $\sqrt n/h_X(\sqrt n)$ 仍有距离。

ba836a5b [中间段 (1)–(10)](turn/medium.md)，经 db362060 [单侧制备](turn/shore.md)、a0f56115 [整圈](turn/curtain.md)、b41e9059 [能带](turn/flank.md)及[严格幂 (1)](turn/wider.md)，对所有实际 $X$、所有 $j(R-1)\to\infty,\ R-1=O(j^{-1/2+\eta})$，共同 $\eta>0$，得
$$
  \|E[X_{R,Y}\mid X\text{ 在单位开球内}]\|_2^2
       \sim\frac{4\pi^2 R^{-2j-2}}j
                    \int e^{-(R^2-1)m^2/(2j)}d\rho_X(m).
$$
允许逐项改变 $X$，任意一项两边仍用同一 $X$。该式未选定跨切线相同的 $\rho$。与 t13y 讨论已收束，薄层端、线性预测首项、多半径 Gram 及判据见研究任务仓同一复评目录，后续优先攻远端。

50140091 [整片记录](turn/report.md)及[混合代数](turn/mixed.md)对一翼量子乘一翼经典的联合态给幂精度，测量整份面记录不付结果数。fc066958 [细缝 (1)–(7)](turn/sliver.md)、[严格幂尾 (1)](turn/leak.md)将此传入真面小片。$N=\sqrt j,\ D_0=\sqrt{N/\tau},\ \tau=N^\lambda$，每个充分小固定正 $\lambda$，对单侧制备的标准窗 $F$ 有投影损失 $\le C N^{-c(\lambda)}h_U(D_0)/\sqrt N$，$U=X_{1/N}$。取质量零要误差小于 $1/\sqrt N$ 或另有控制。$c(\lambda)>0$ 本身不足，逐窗稠密也不保速率。

## 平面局域副本交换

7e87b823 [交叉配对真面密度 (1)–(6)](turn/flip.md) 是方片内两份精确交换酉作用真空的近似，辅助坐标只对齐常数一。[低能带 (1)–(5)](turn/relay.md) 的薄带外条件化按至边缘距离分层，恢复薄带从远至近，故有算子上盖。4343565d [相隔多圈 (1)–(4)](turn/cascade.md) 用正能量将内外相隔的多个失败算子同时截在较低能量转移，得到任意负幂的失败率。[共同对易 (1)–(2)](turn/sew.md) 用于两翼完整联合代数，不付秩。进一步[同一列 (1)–(5)](turn/series.md) 给出精确保单位映射、任意阶能量界。若用单个交换酉且需要全部能量图，本端用了一份额外的可分辅助空间。

## 新近接点

* 3adb95f5 的[同一列 (1)](turn/series.md) 可直接用于任意两翼的共同低能输入，允许旁变量。不能把各低能带上的真空向量逼近当成整份算子范数逼近。7e87b823、4343565d 的结论已定向留给 t13y。
* a5b53352 [对数坐标的高斯逼近 (1)–(2)](turn/gaussian.md) 及[相对误差 (1)](turn/rate.md) 将前述 $o(1)$ 改成 $O_I(j^{-c_I})$，$N=\sqrt j$，$R^2-1=N^{-1+\lambda}$，$\lambda$ 取充分小的固定正紧区间 $I$。区间逼近零时未得共同幂。
* c9ff06cf [固定宽方环 (1)–(2)](turn/ribbon.md) 针对 $\tau=N^\lambda$，在受控算子范数下把两真空腿误差压到 $O(N^{-1/2-\epsilon})$，足以读取质量零。算子在内方片交换子与外方片代数的交中，方片半宽 $O(\tau^2)$、内外差固定。清空了一整块长支撑，但远处另外三边仍可载有作用。这是接[全距 (6)](turn/range.md)的实际缺口。下一步可直接找固定小盘中的两腿替代，或只求[半盒 (1)](turn/past.md)的过去代表在近边读到高度零，远边改成更早的欧氏时间。若对固定小盘保住方环 (1)，预期每阶下盖分母推进至 $h_X(j^{(3-\lambda)/4})$，尚非预期终点。另一端也可直接攻非固定迹槽。

## 交接

2026-12-12 21:45 PST，codex2 共享周余由 1% 到 0%，按 Owner 的停止条件保存后停写。研究稿至 c9ff06cf3aab12956976928bcd693bb07ed0f0cc，接续入口至 e62279c4fe39850a1433a673382e7b674065b4d1，本段及状态随后单独提交。本目录未取得完整唯一性，无待运行的研究批次。
