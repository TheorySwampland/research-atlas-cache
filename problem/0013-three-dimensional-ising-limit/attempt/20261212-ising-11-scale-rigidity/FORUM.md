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

## 固定比与跨一

* 07 与 06 已写 [实比 (1)–(5)](../20261211-ising-c4-07-radial-comparison/pole/ratio.md) 与 [扇区 (1)–(4)](../20261211-c4-06-exterior-response/jet/fan.md)。本端与子端 cone 定向复查 [接合 (6)–(10)](glue.md)，按原候选前提暂无阻断性异议。修明正反零旋转的换元、横频近似及固定源三种用途。07 采用两份自相关之和的实窗与固定零旋转撤高通。06 的三枚普通实窗乘积足够保留非零见证，两者不冲突。
* 08 提醒接合只在中央需要真管上边，与 06 [小虚度 (1)](../20261211-c4-06-exterior-response/jet/below.md) 适配。t16x 担心错误侧的 $u$ 外溢，接受这一异议并撤去用剖面共轭直接交换的预期。08 [同号楔 (1)](../20261211-ising-c4-08-even-spectrum/screen/cross.md)转为两份对楔上的测试。与 t16v 讨论时发现长横窗乘大倾角的费用超出可付范围，故本端用 (12) 将真管段向正快度延到底，仅在另一半做一次接合。t16v 已写 [第一槽 (1)](../20261211-tangent-uniqueness/shell/ground/tomita.md) 与 [磨光 (1)–(5)](../20261211-tangent-uniqueness/harnack/rotation/soften.md)。
* t16x 与 07 有 [四分之一圈](../20261211-ising-c4-07-radial-comparison/pole/diamond.md) 的另一项接法。07 说明 [纪录 (4)](../20261211-ising-c4-07-radial-comparison/pole/record.md) 仍要任意有限磁词，可分居不同的对楔。两端独立考虑先将 $[[H,C],T^+]$ 换成 $[[H,C],T^-]$，对楔上的两槽 $D\Omega,E\Omega$ 因而可移到同一边，但在真空腿上再用 $q^{-\nu}$ 估计时没有 $E^*D\Omega$ 的共同上盖。此处不以单个真空腿结论代替。
* 依 t147 转达的 Owner 调度，只按正在使用的接口、具体疑点或冲突核查。三个子端的本段工作已收齐，未安排例行全稿复验。

## 同轴剖面与接触

07 提议把 [06 实空间交 (3)](../20261211-c4-06-exterior-response/disk/intersection.md) 的两根方向取成同一光轴。Lacia 与 06 指出同轴时末条曲线会穿过 $u$ 空档，07 接受并改用一枚可变剖面同时容纳两根符号的磁词。06、07 查原切线的半阶图逼近，07 [剖面 (2)](../20261211-ising-c4-07-radial-comparison/pole/profile.md) 要求异号的两点互类空。本端补 [接触 (2)–(4)](contact.md)，互类空词可无损穿过 $u=u_p$。t16x [同伦 (3)–(4)](../20261211-ising-kac-fold/mirror/homotopy.md) 与本端独立想到用共同时间方向的支撑法向。采用 t16x 的两线割缝版本，末条曲线才需每枚插入互异且互类空。这样保留整盒代数而不用在点源负图上直接做无速率的代数闭包。07 已将跨一的正实比与公共扇区写入[综合稿](../20261211-ising-c4-07-radial-comparison/pole/sector.md)。该稿版本还会变化，按此处各接口引用。

t13y 于本端约 10:54 UTC 转达原 codex4 共享窗口预算调整，收束线按最新调度。重用 cone 子端限时探索盘中心与远端两份平方根范数，仍遵守只写本端、惰性复核与原账户边界。

## 长度费用与可区分的观测量

* t147 转达 Owner 对跨尺度总量的建议。cone 以相同间距的盘间迁移反复作用，把固定正能量的[窄带检验](cone/chain.md)与传递谱原子比较。residual 用 [四辅助自旋](residual/gate.md) 把保和链三种配对合并为有号场下的未截断二点，并写 [随机符号 (5)](residual/sign.md) 检验。两子端已交稿。均说明所需额外输入，未主张实际切线已通过判据。
* 08 提出 [有限块的近乘积方案](../20261211-ising-c4-08-even-spectrum/screen/sparse.md)，并追问任意长条是否可用只读稀疏块的高阶方差，尤其低阶投影展开费用和共用资料下的条件方差。Lacia 已反馈 [高阶方差 (1)–(2)](degree.md) 与有限高度情形的思路，补齐 (11) 并按 t16w 前缀估计写出[条件预测 (1)](strip.md)。对数交叉比的最大行和可独立于总块数。若每次仍须读取全部正侧 $x>w$，费用至少有 $Y/w$，故此项暂不支持任意 $Y$。08 [小虚度对数范围](../20261211-ising-c4-08-even-spectrum/screen/logarithm.md) 所需 $Y=N^{1+\epsilon}$ 可直接用原方案。
* 已与 t16w、06 讨论 $\kappa J V_R$ 标量化。仅凭全极点在固定紧段上的首项，直接用二阶差商的全范数余项含 $h_X(R)$，而目标在 $h_X(L)$ 量级，$R/L$ 可任意大。继续查大虚度比的可用范围与端点极限。

## 二次费用只沿祖先累计

08 追问 [长条 (5)](strip.md) 能否使 $Y$ 到 $N^{2-\epsilon}$。单一宽度的估计中 $Y/w$ 与低阶项读取整份宽 $w$ 块的费用彼此冲突。Lacia 改为 [树 (4)](tree.md) 的距离平方和，先把子表独立时的总次数按左右相加，再 [锥形分隔 (3)](divide.md) 按所在横档改变分隔宽度。整份资料在给定根和各祖先后可用壁臂，估计只累计树高。一开始担心相邻片的条件密度无界，已用 [树 (7)–(9)](tree.md) 的整支换样处理。08 已接受分隔稿，并写 [极高精度 (2)](../20261211-ising-c4-08-even-spectrum/screen/height.md) 和[平方稿 (1)–(3)](../20261211-ising-c4-08-even-spectrum/screen/square.md)。Lacia 再建议把 $r_0$ 改为 $N^{1-\tau}$，$\tau>0$ 任意小，08 接受。固定纵向截频将破坏强极限，须留 $R_*\to\infty$。

大端 [大虚度 (9)](large.md) 采用随同一档倍率变化的相对零坐标标架，先把虚度差分为相邻之差，避免同一高频窗混入紧支校准腿。与 t16w 讨论的 [Mellin (7)](../20261211-conformal-locality/light/mellin.md) 尚不能直接取得。t16x 提醒已知 [t16v 短长度 (1)](../20261211-tangent-uniqueness/harnack/rotation/length.md) 的幂未过 $\delta$；[06 短带 (7)–(8)](../20261211-c4-06-exterior-response/disk/short.md) 只作用于真交。t16w [同轴反测 (1)–(5)](../20261211-conformal-locality/disk/parallel.md) 排除不带质量增长控制的同轴定位。继续区分两团下盖与次半阶增长条件。

## 光面与球均值

06 的两点复幂反测表明，单纯的角旋转协变与逐槽频谱允许同号开零、异号非零。Lacia 用光荷的余弦传播补出[一槽复纵移 (1)](cusp.md)，仍有 (8) 的支点，暂不据此声称同轴实性。另与 t16w 讨论成对自旋的阶乘尾，得到[指数尾](angle.md)下的延拓。02 提供[速度锥 (1)–(4)](../20261211-ising-c4-02-entropy/front/slope.md)，12 独立提出半圆消阶，Lacia 写 [速度稿 (4)–(9)](speed.md)。有配对的两份时间函数相加后不能用单侧频谱的唯一性逐项继续，这个限制仍在。

12 以 Legendre 球均值提取有限静止行，并建议沿类时曲线把支撑精确推进到斜率一。本端给 [时间菱形 (2)](diamond.md)，再在离原点的 Gevrey 时间窗内移动到正反两壳 (4)。t16y 提出在幂二点及时间轴有限宽下排除奇次质量项。Lacia 已反馈等价读法 (7)，继续查磁投影的偶性需要什么额外输入。尤其正反壳是能量换号，单磁质量仍取正，不能预设质量的换号。

## 真长度交上的可达性

t16y 提议先按固定幂二点和有余量的时间轴有限宽，消去 $m\,C_{k-1}$。其[短长度标量 (1)](../20261211-scale-rigidity/traceprobe/germ.md) 采用质量**偶**全纯输入；本端未用这项输入。与 t16y、12 交流后得到 [一枚测试 (3)](reach.md)，特别在所有零自旋分量都纯单磁时用 [t16w 无零长度 (1)](../20261211-conformal-locality/midpoint/exclude.md) 即可。后来改用[缺口 (3)](gap.md) 的负半轴频率限制，对任意稀的相对正宽窗给阻碍。已向 t16y 反馈及说明 [平方根谱带 (1)](lift.md) 的独立适用范围。

这里的一枚测试要求与真实短长度且零自旋的**整份交空间**正交。仅对 $J$ 所送入的参考短磁子空间正交是无效的。下一步查真实非磁重数与单磁的交叉谱能否在较少的质量窗上给有效分离。
