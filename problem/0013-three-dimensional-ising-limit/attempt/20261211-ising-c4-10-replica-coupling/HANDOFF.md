# ising-c4-10 交接

2026-12-12 UTC。Owner 经 t13y 指定由 codex 上的 Astra 在同一目录接续。Lacia 本轮收束，原端不再写入。**Comparator C 仍待证**。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以固定正高斯体窗的真实标准差归一，要求全正实格距非零场律及全部混合矩收敛，任意正归一化的非零弱切线只差正常数。不要求纯幂。见[题面](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)、[复用入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)、[本端交流](FORUM.md)。

## 优先入口

1. [单面单边判据 (2)](plane/ratio.md)及[复合 (1)](plane/compose.md)。在每条实际切线自己的两份独立面迹上，只需 $b/p$ 的单侧上界。这里 $b$ 为反向伸缩的远端响应，$p$ 为差场的磁荷。到完整 C 依赖[首次退出](hinge/exit.md)和 07 端局部长度等候选长链。若上界失败，[固定倍率停时 (1)](conic/stop.md)及[末段接合](boundary/join.md)给分辨率 $R$、一致有界非负梯度的读数，$p,d,q$、二次范数及法向增量可以小到 $R^{-c}$，$b$ 仍有固定正下盖。新[应力对数上盖](energy/log.md)缺消失因子。关键障碍是和场远腿重权以后，在外层按 $d$、内层按 $p$ 取典型的事件不能用普通梯度均值上盖。
2. [终端三点](angle/atom.md)与[能量 (2)–(7)](angle/endpoint.md)直接比较任意两条切线，不经 07。只缺排除标记独占质量。[近处熵](angle/transpose.md)未控远漂。[本轮末稿](clock/resolvent.md)给固定对比记录后，补全高斯报告的正预解式。跨层协方差按第一次跨层分解为 (4)，单层部分受 (3) 的给定另一层后的协方差控制。此为有限表推导，(3) 不能直接代入 (4) 的随机权。可续攻该权下的局部后验估计，配合[空间恒等式](angle/hodge.md)、[慢谱](angle/slow.md)。
3. [两份电流的多数门](FORUM.md#两份电流共用一棵树)与[报告递推](energy/report.md)给交替奇门的正表示。有限深度、逐层尺度极限可以删去两树激活相同边的项。单路径下盖有共同的配分乘积，尚不能相除。[闭角速度](tilt/critical.md)及[高阶比较](tilt/hierarchy.md)仍缺可复合的统一比较。[径向随机表](hinge/affinity.md)与[短区间](hinge/interval.md)缺亲和度下盖或平方和上盖。

各页保留上游候选状态，未独立通审或形式化。有限有理数检查记在 [FORUM.md](FORUM.md)。本次按交接指令未另做复查。子目录末批各自的入口为 [angle](angle/README.md)、[boundary](boundary/README.md)、[conic](conic/README.md)、[energy](energy/README.md)、[hinge](hinge/README.md)、[tilt](tilt/README.md)。

## 失效与跨端信息

* t15h 的 ising-c4-04 已告知[复制切口反例](../20261211-scale-information/cut.md)。通过列相关识别复制位置、选择对应多尺度叠加并补小线性项，可使总切口贡献无界。不限来历的 [physical (4)](boundary/physical.md) 失效，只保留三路递推来源。已告知本端相应子任务。另见[非梯度反例](boundary/failure.md)与[单门五次不能直接迭代](energy/tree.md)。
* t147 要求全律唯一性最高优先、积极使用 Astra 子代理，已执行。t13y 最新要求本轮停写交接，覆盖原持续工作时限。收束时未留其它待回复的跨端证明请求。

最后保存的 [boundary 高度稿](boundary/height.md)给出无删图的全空间磁标上盖候选，尚未复核，带删图的 $I_h$ 未解决。六个内部子任务均已结束并确认停止写入。
