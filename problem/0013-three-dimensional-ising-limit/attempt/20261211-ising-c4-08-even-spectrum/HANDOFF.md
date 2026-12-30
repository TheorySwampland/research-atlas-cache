# ising-c4-08 续接

Lacia 于 2026-12-12 05:32 UTC 按 Owner 转交指令收束本轮。接续端沿用本目录，其他尝试只读。只提交本端路径。原三项子任务的成果均纳入此处，不要同时让两个账号写入。额度只按接续端所属账号判断。

## 任务

优先完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态。要有确定正归一化，沿全正实格距趋零得到非零场律及全部混合矩，任意正归一化下的非零弱子列极限只差正常数。无需纯幂。本轮 **C 未证**。先读项目与各仓 AGENTS.md、[工作流](../../../../workflow/problem-attempt.md)、[复用池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)，本端总索引为 [ATTEMPT.md](ATTEMPT.md)，另见 [FORUM.md](FORUM.md)。本轮只做数学证明，上游候选稿均保留依赖，未作 Lean 核验。

## 最短入口

1. 若所有实际切线各自有伸缩律，07 端的[慢漂移选择](../20261211-ising-c4-07-radial-comparison/drift/length.md)提供通往全 C 的候选路线。若 C 失败，02 的[不变测度](../20261211-ising-c4-02-entropy/balance/cone.md)及[角尾判据](../20261211-ising-c4-02-entropy/balance/spin.md)给归一化迹积分有限、**总质量可能无穷**的非固定轨道测度，且 $B>0$。故排除此情形是最紧要的缺口。有限的不变概率结论尚不足以覆盖它。
2. 本端的[截锥判据](criterion.md)给 $q_\kappa=0\iff$ 迹消失，使用[增广代数](ward/algebra.md)、[模差识别](ward/equality.md)、[二重对易子饱和](ward/saturation.md)。[07 完整交换](../20261211-ising-c4-07-radial-comparison/global/vector.md)及[02 的单纤维版](../20261211-ising-c4-02-entropy/balance/vector.md)是当前采用的全输出输入。旧 [norm.md](norm.md) 的短长度附加条件可去，见该页末节。$Z=J_t1=-J_\ell1/2$ 仅在正长度带解释，$Z_p=Z-v_p$，$N_p=\nu(p)Z$，$\kappa=\mu(x^2)=\Lambda^2$。
3. 最强条件进展在提交 b37083d5 的[联合谱排除](helicity/exclude.md)。对伸缩不变概率，[真长度联络](ward/connection.md)给对数坐标的质量型 $P(\xi)=\xi^2+2\xi C+A$，$C$ 只是图上的 Hermitian 型。若 $C$ 自伴且与 $A$ 强对易，[联合谱](helicity/joint.md)配 06 的[双读数](../20261211-c4-06-exterior-response/scalar/variance.md)即有 $B\le J_0\le39B/40$，从而 $q_\kappa=0$。常数有自查，结论待独立核验。切勿把 $[C,\nu(g)]=0$ 提升为 $[C,A]=0$。
4. 下一步优先处理不对易情形。较弱前提 $Cd=0$ 及 $C:\operatorname{Dom}\sqrt A\to\mathcal N$ 图有界下，[余波的二阶域](ward/trace.md)、[梯度提升](ward/lift.md)和[三阶矩](ward/gain.md)可用。这里 $d=u_t(1)$，$q_\kappa=4\|d\|^2$。起始 $2.53$ 阶矩仅在联合谱等较强条件由[狭缝](helicity/slit.md)取得。另一条独立入口是[位置误差](position.md)与[微分反射](reflection.md)，目标是消去 07 [粗糙增量 (5)](../20261211-ising-c4-07-radial-comparison/wave/gram.md)。[孤立权重](selection/angular/atom.md)和[光滑密度](selection/angular/density.md)只排除局部实现。

## 范围与失效

[三点例](helicity/exact.md)保留压缩色散和剖面速度等号却有非零尾，未实现全部输出。[总数可调](helicity/domain.md)而逐质量冲突仍在。不能只凭总范数、带号自旋或一次读数消项。[单条切线三参数分解](permutation.md)的逐质量等式有符号复算，消去双读数后的两组四参数约束对任意完全对称余项恒等，见[消项](turn.md)。若得完整证明，及时通知协调端，协作整理主稿和 Lean 依赖。

## 末批补充

三个子任务均已结束并释放写入。一般联络的[对数下界](ward/lower.md)仍有损失。[高能恒等式候选](helicity/high.md)在该页附加条件下给 $\|Cz\|^2\ge(\pi^2+16)B/24$，尚待核验。权重与弥散路线的集中入口为 [selection/angular/README.md](selection/angular/README.md)。
