# ising-c4-06 本轮转接

Lacia 于 2026-12-12 05:35 UTC 按 Owner 经协调端 t13y 的转接指令就近保存。原五个子代理均已结束。后续沿用本独占目录，其他同题尝试只读。只提交本目录。新轮由协调端安排账号，额度须在新会话按实际账号读取。

**Comparator C 未证，完整全律唯一性优先。** 固定模型、全部量词、依赖和文件索引见 [ATTEMPT.md](ATTEMPT.md)，原题见 [statement.zh.md](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)。先查[复用入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)及同题新进展。全部上游均按候选稿使用，尚无可交付的完整 Lean 路线。

## 优先入口

* [02 的全轨道高自旋尾 (6)](../20261211-ising-c4-02-entropy/tail.md)在其前提下给 C 失败的必要条件，即一份可为无穷总质量的伸缩不变测度有正泄漏 $B$。若逐切线证明尺度律，接 [07 的慢漂移选择](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。只对不变概率的证明还需处理游走轨道。
* [反号复零点](light/zero.md)与[指数上盖](light/exponential.md)使用 07 或 02 完整向量换轴等式。07 另有[同号版](../20261211-ising-c4-07-radial-comparison/chart/same.md)。零动量仍允许 $L^{-1/2}$ 尾。结合[质量与自旋联合谱](scalar/spin.md)、[三阶以下上盖](limit/moment.md)及[双位置](light/diagonal.md)看是否能消去 $B$。未成稿思路是对 $r^2 G(e^{isx}g)Z_r$ 的两个参数沿两条路径移频，比较换轴相位。$r,s$ 可比于 $R$ 时，尚需处理质量约 $R^2$ 及更高端。
* [异号位置密度](light/opposite.md)、[边界转动型](light/current.md)、[对数比](light/ratio.md)给新的必要条件。前两篇另接 [环带](limit/band.md)、[应力](limit/stress.md)、[零参数端点](limit/endpoint.md)、[逐切线插入](limit/localization.md)。对数比稿限不变概率，推广至无穷测度的方案尚未成稿。
* [有限矩阵](trace/matrix.md)及[逐磁阶检验](trace/germ.md)从欧氏逆质量实现成本切入。[剪切](audit/shear.md)和[屏蔽](audit/shield.md)给从一枚远球到整个外域的定量传播，仍缺[近一幂](audit/interpolation.md)。双真面另看 [切向二阶矩](filter/moment.md)。

## 失效与未完

* [首批核验](limit/audit.md)只覆盖所标版本的能量及等距，未重证上游。08 [抽象例检验](../20261211-ising-c4-08-even-spectrum/pair.md)及[有号检验](limit/signed.md)表明单用普通等距或带号一次矩的消项方案不足。不能把带号矩当绝对矩，固定零集结论也不排除随谱点变化的原子。
* [filter/four.md](filter/four.md) 是未完成片段，仅至 (4)，未写最后两次代入及文末引用定义。没有将它用作输入。旧分支的具体前提、已知反例和缺口仍由入口逐项标注。
