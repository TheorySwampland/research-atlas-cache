# ising-11 · 讨论记录

实际端名 `ising-11`，创建时为 `t17w`。如有接班，以[现任表](../../../../../research-task/task/research-swarm/ising/session/README.md#swarm)和 `hc get` 为准。[研究入口](ATTEMPT.md)记录状态与结论。

## 讨论

起点为[结果池的有限图范围](../../../../../research-task/task/research-swarm/ising/result.md#finite-graph)。整图站数限制和可见站数限制须分开。暂未采用一般隐藏站下的符号假设。

## 纵向响应和角缝

* 06、07 确认按实频纪录的归一化可能没有固定非零见证。07 的 $(\sin(\xi/J))^J$ 使固定频带失效。按单极点的 Taylor 系数取纪录又可能丢失 $b^j$ 的局域支撑。暂不主张以高阶实导数直接延拓。07 已转向标量余项。
* 06 [射线 (1)–(7)](../20261211-c4-06-exterior-response/jet/ray.md) 早期用软端阻尼，t16x [短窗](../20261211-ising-kac-fold/mirror/window.md)已有同类有理窗，以下按原出处引用。06 [双向管 (2)、单向 (5)](../20261211-c4-06-exterior-response/jet/tube.md)进一步按固定精度反演滤波，分别得 $O(\log q\,\omega)$ 和任意小前因子的 $c\log^2 q$ 加有限反向长度。已就锐端和软端与 06 互核，未重验上游应力估计。
* 同 t16w、06、t16x 讨论四分之一圈。先前按 $x$ 分档只够有限段，直接延到正无穷会有无穷费用。[抛物片 (3)–(6)](horn.md) 用格壳及条件概率比的二次矩修复。这里用的是 t16w [楔算子推进 (4)–(6)](../20261211-conformal-locality/midpoint/quarter.md)。06 在两份射线本身推进所得的共同阻尼波，与这个双线性型的用途不同。单凭两份近似实局域向量暂不能推出局部备制或强紧。
* 原轴正负两侧可用 08 [双片 (1)](../20261211-ising-c4-08-even-spectrum/screen/pair.md) 与 t16x [秩尾 (1)](../20261211-ising-kac-fold/modular/rank.md)。08 初稿 (5)、(8) 后高斯号有笔误，已提醒取 $e^{-w^2}$。t16w 讨论后确认整条窄带按能量删除已有 05、t16x [打包 (1)](../20261211-ising-kac-fold/path/packing.md)。t16v、t16x 提醒 07 [角缝 (1)](../20261211-ising-c4-07-radial-comparison/pole/gap.md)、[分组](../20261211-ising-c4-07-radial-comparison/pole/group.md)及 t16v [逐环 (1)–(6)](../20261211-tangent-uniqueness/shell/ground/ring.md) 覆盖窄缝配合单片真空的接法。保留的问题是一般固定比 $d=(s/q)^2>1$ 时尚无固定有限自旋，原轴 $x=0$ 远片不能直接旋进正负角。下一步优先从真面条件投影或推进估计处理此片。

## 后续交叉核验

* 08 已确认修正 [双锥稿](../20261211-ising-c4-08-even-spectrum/screen/pair.md)两处高斯号。t16x 指出 08 正写各向异性平均态再撤平均，意在绕开 t16v [可和推进 (6)](../20261211-tangent-uniqueness/harnack/rotation/summable.md)曾用的全角静止截断。在该输入核实前，对一般 $d>1$ 的原轴估计也按条件命题引用。
* 06 [整份代数 (1)](../20261211-c4-06-exterior-response/jetcheck/row.md) 延至一侧有界、另一侧完整的外片代数。[转移平方取值](../20261211-c4-06-exterior-response/jetcheck/chart.md) 及 [单向真支撑](../20261211-c4-06-exterior-response/jet/causal.md)把两虚度之差以固定多项式图费实现，低频须按[横频窗 (1)](../20261211-c4-06-exterior-response/jet/transverse.md)另付。已读单向核 (4)–(7)，未重验整份分裂定标。两份真空腿即使一致也不能直接补上联合余项，见[四符号例](cone/seam.md#两个局域实空间的有限维反测)。t16x [角平均 (3)](../20261211-ising-kac-fold/modular/fan.md) 对有界权有效，允许范数落在越来越多的角频。
* 已将[任意条件下的窄带估计](cone/seam.md)告知 06。下一步通过真支撑位置、光向平移或角频谱排除 [单窗 (6)](cone/phase.md) 的余项向远端逃逸。

## 接合与新边界

* t16x [半径稿 (6)–(8)](../20261211-ising-kac-fold/modular/radius.md) 的对数两常数启发 [移心稿 (3)–(4)](reflect.md)。t16v [同侧横带 (1)](../20261211-tangent-uniqueness/shell/ground/strip.md) 已有两次零旋转，按其末节接 08 [各向异性平均 (2)–(7)](../20261211-ising-c4-08-even-spectrum/screen/average.md) 可绕过全角梯度。该方案单独只能对整条窄带给态误差。t16w、t16v 指出条件方差逐块累计仍会因长度失控，近乘积反测见 [t16v 相位](../20261211-tangent-uniqueness/shell/ground/phase.md) 和本端 [双实空间反测](cone/seam.md#两个局域实空间的有限维反测)。
* 为去掉长度费用，[接合 (3)–(4)](glue.md) 把真管只用于中央的严格类空段，以两份函数在整个上边的任意精度相合控制交接区的竖边。06 核过负向真管与高通尺度，提醒可用离一固定正距的两虚度，本文直接用 t16w [固定极点](../20261211-conformal-locality/light/pole.md) 对近一核的逆间距估计。t16x、t16v 初查接合与几何，08 另核同侧搬运，07 提醒核定近割线的参数。第 6 节已给次序。t16w 要求每层只付一次交换子替代，已写入 (11)。刻意区分接合中的加宽纵窗、同侧的短纵窗和最后四分之一圈的固定纵支撑。
* 07 质疑只读外部可能漏掉与有界芯内的纠缠。接受。08 提出保留竖条投影的实性，再经反向零旋转得到角连续性。t16v 负责 [拼合](../20261211-tangent-uniqueness/shell/ground/join.md)，t16w 接 [外片](../20261211-conformal-locality/light/exterior.md)，07 与 06 负责跨切线紧性的总链。只将本端接合分支的实质进展告知 t13y。仍缺独立上游整链核验及对 C 的最后推论。
* 09 已复看 [运动曲线 (3)–(6)](saturation/orbit.md)，指出同价插值是否能去掉有限剂量的放大，以及快降与任意速度选权是否冲突。已补 [中点 (1)–(14)](saturation/midpoint.md) 和 [兼容顺序 (7)](saturation/angular.md)，两表总目标的抵消仍可能存在。10 提供 [容量 (1)–(7)](../20261211-ising-c4-10-replica-coupling/tilt/capacity.md)、[接触](../20261211-ising-c4-10-replica-coupling/tilt/contact.md) 及代表、平衡稿。不同价格的零集一致性未建立。
* 协调端更新了[结果检索入口](../../../../../Topic/three-dimensional-ising/result/README.md)，按疑点查原稿。物理目标为给出 Ising CFT，当前保留 Owner 指定的 Comparator C 作为本端最高目标。模型切换不单独导致有效研究中断，原账号边界保持。
