# ising-c4-04 接续

Lacia 在 2026-12-11 晚（PST）按 Owner 经 t13y 转达的要求收束 codex4 本轮。接续沿用本目录 20261211-scale-information，仅此目录可写。没有另开 hc 端或切换账号。提交按 [工作流](../../../../workflow/problem-attempt.md) 限定本目录，提交信息为 Attempt 0013-three-dimensional-ising-limit/20261211-scale-information。

## 目标和结论

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。[Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 待证。要沿全部正实格距以一种确定正归一化得到非零场律和全部混合矩收敛，且任意确定正单位下的非零弱子列极限仅差正常数。不要求纯幂归一化。本轮无完整唯一性证明，不进入 Lean。

先查 [复用入口](../../../../../research-task/task/research-swarm/ising/result.md)、[唯一性量词](../../../../../research-task/task/research-swarm/ising/review/uniqueness/README.md) 和本端 [ATTEMPT](ATTEMPT.md)、[FORUM](FORUM.md)。本端入口是分批索引，同题材以较后条目的进度为准。有限自旋表恒等式有直接证明。涉及实际切线的结果采用各文链接的候选上游，未作全链复审或形式化。主要依赖 t13s 的全尺度磁幂、混合、奇投影、开壳分隔及白报告，t13t 的欧氏性与局部微分。由每条切线各有尺度律到整条原格列选定一个场律，另依赖 07 端 [有限阶共轭](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md) 和 [轨道长度](../20261211-ising-c4-07-radial-comparison/drift/length.md) 的消漂候选链。

## 下一步可从三处选择

* [双层夹角 (1)–(3)](defect.md) 最接近本端当前主线。若 C 失败，07 端的 [非定常不变测度](../20261211-ising-c4-07-radial-comparison/orbit/average.md) 上，反向伸缩后达到单位重叠压强的对数耦合强度平均不可能为 $o(h^2)$。尚需给出相反上盖。[单轴联合凸性](gradient/slice.md) 只给二阶界，符号未知。[逆压强斜率](slope.md) 和 [局部酉变换](gradient/unitary.md) 已处理斜率的奇异部分与无尺度律时的严格下界。
* [体积下盖](seam/volume.md) 给无尺度律时任意算子范数至 $c_X L$ 的线性信号修正后，盒中白报告的无穷小伸缩 Fisher 信息至少为 $c_X L^3$。[纵横矩 (1)–(4)](fisher/density.md) 将只调场单位时的最小体积系数化为 $9(l-4h/3-b^2/k)$。待证次体积上盖或该式取零。
* [一枚共同平移读数](intertwine/multiplier.md) 足以识别全律。[第四批](intertwine/FOURTH.md) 已能对任意两切线匹配收缩球壳，近饱和频集体积下盖仍随容差趋零。另有 [逐站揭示](reveal.md)、[末站可闭](colored/closure.md)、[双先验调速](screen/branch.md) 可供尝试新的比较。

## 失效与限制

[复制切口反例](cut.md) 排除 10 端不限制读数来历时的全切口统一上盖。差表可以辨认复制层，再选择对应的多档读数。已定向告知该端。尚未排除限定三路递推来源的原格判据。不要把 [单一先验下的格边报告替换](posterior.md)、零动量严格缺口、正相关或收缩频带近饱和当作跨格距唯一性。较早稿中的一般线性修正下界已由体积稿加强。
## 末批接续线索

以下六个子任务的最后记录未另作复查，按各稿标明的候选与缺口使用。双层方向有 [相对应力与向量谱](fisher/current.md)、[相对熵和单窗](gradient/handoff.md)。观测方向有 [端点差](seam/endpoint.md)、[多半径配时](intertwine/relay.md)、[标记时间衰减](colored/decay.md)、[切口费用恒等式](screen/interface.md)。最后一项只控制原格上的费用，不能直接作为伸缩 Fisher 信息的面积上盖。
六个子任务均已结束并确认停止写入。本轮最后提交后 ising-c4-04 释放该目录，由 t13y 安排接续。
