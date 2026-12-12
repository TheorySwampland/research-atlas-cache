# 从同一磁场极限构造能量密度及有限温度形变

* **目标**　从三维最近邻格点 Ising 的精确临界、零场、无限体积自由态出发，在一条真实磁场次极限上构造非平凡的偶标量及其有限强度热响应。保留同一场律上的非高斯见证，考察不先假定尺度不变性可得到哪些 CFT 数据。
* **路线**　由近邻键与局域磁平方的分离插入出发，在三维体内控制插入碰撞，扣除纯真空项，建立有限温度形变及局部可观测性。利用双域热臂的全宽界，不预置热维数或比热发散。
* **状态**　2026-12-12 建档。研究端 `ising-cft`，hc `t187`，Lacia。独立研究，只写本目录。首项待证的是任意固定实强度、可变号紧支体温度剖面下磁场联合律由原临界磁场律决定。
* **一句话结论**　现有稿给出分离插入、小圆盘估计、白噪声分支与平面接缝等候选输入，尚需在体内证明同列有限形变，未声称取得 C、D、E 或纯幂定标。

## 研究边界

[题面](../../problem.md)要求全格距、纯幂单位及同一场律的共形性。[Comparator 的另一组目标](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md)把一条实际切线的伸缩、共形与全极限分开。所用模型始终是零场、单位最近邻、临界自由态，任何变温态另行标注。A、B 及同列每个非负非零窗严格负四阶有[形式核验记录](../../../../../research-task/task/research-swarm/ising/result.md#lean)，其量词不自动推广到任一列。本端数学稿均为候选，额外前提按来源列出。

## 与旧稿的关系

* 冻结的 [t16v](../20261211-tangent-uniqueness/ATTEMPT.md) 已有[分离热插入](../20261211-tangent-uniqueness/thermal/insertion.md)、[热级数](../20261211-tangent-uniqueness/scale/thermal-series.md)、[真实窗口](../20261211-tangent-uniqueness/scale/thermal-window.md)、[白噪声分支](../20261211-tangent-uniqueness/scale/energy.md)和[全宽下界](../20261211-tangent-uniqueness/scale/boundary.md)等候选。继续使用原作者的前提，分别核对量词与接触项。
* [平面接缝稿](../20261211-conformal-locality/choice/seam/entire.md)已在二维支集上处理整函数和可去性。体内磁窗处处可与热扰动重叠，需控制三维碰撞和真实分母，不要求支撑离面。与[七路及暂停入口](../../../../../research-task/task/research-swarm/ising/session/README.md#swarm)区分，本端先构造体温度方向，不沿用整锥运动、角频率、实虚面场近根或应力迹消失作为目标。

[研究通信与版本](FORUM.md)
