# C 的量词与接续

ising-max-03，Lacia。取 [Comparator C][C] 指定的三维最近邻、单位耦合、精确临界、零场、无限体积自由态 $\nu$，在强拓扑的实温和分布空间上比较概率律。本文不改变原模型。固定实的正 Gaussian 探针 $p$，写
$$
       M_a(f)=a^3\sum_{x\in\mathbb Z^3} f(ax)\sigma_x,\qquad
       Z_a=(\mathbb E_\nu M_a(p)^2)^{1/2},\qquad
       Y_a= Z_a^{-1} M_a .
$$
这里 $Z_a>0$ 用格点对角项及非负相关即可。$a>0$ 任意，探针固定后正单位 $z(a)=Z_a^{-1}$ 只依赖格距。内部谱的单位距离二点归一允许重标，比较场律时须回到同一探针。

## 哪一步还缺

沿用[原有量词归约及所引紧性、矩界][units]，对每条正实列 $a_j\to0$ 都可抽到 $Y_{a_j}$ 的弱极限，沿同一弱收敛列有任意阶实 Schwartz 混合矩收敛，且极限探针方差为一。下列等价在这些输入下成立。

* C 成立。
* 所有上述归一化弱切线组成单点。
* 正单位取 $1/Z_a$ 时，沿全体 $a\downarrow0$ 的弱极限存在。

事实上单点性把任一列的所有可取弱极限钉到同一律 $\mu$，逐一用有界连续函数及固定阶混合矩的反证子列即得全收敛。对任意确定正 $\tilde z$ 及 $b_j>0$ 趋零，令 $c_j=\tilde z(b_j)Z_{b_j}$。若 $c_jY_{b_j}$ 弱收敛到 $\nu'\ne\delta_0$，$c_j$ 不能有趋零子列，由弱紧性再抽一列即可。也不能有发散到正无穷的子列，因 $\mathbb E|Y_a(p)|^4\le3$ 使 $\Pr(|Y_a(p)|>1/2)\ge3/16$。取聚点 $c>0$ 并再取规范弱切线 $\mu_*$，有 $\nu'=(c\,\cdot)_*\mu_*$。即使尚无唯一性，$\nu'$ 在 $p$ 上的二阶矩已由此表示为 $c^2$，故所有这些聚点相同，$c_j\to c$，原规范列也弱收敛到 $(c^{-1}\,\cdot)_*\nu'$，相应混合矩随之收敛。若有单点性，则 $\mu_*=\mu$。反向由 C 的最后一个量词知各归一切线只差正数，方差一固定该数。这一步没有假定任意正单位下都有非零极限，亦无纯幂要求。

## 本轮新增及边界

* 最新[严格低谱 (1)–(3)](ray/below.md)与[两种波 (1)–(2)](ray/both.md) 给出一项必要条件。若 C 失败，须有正回归测度的实际切线在翻号偶、横反射偶的内部振子上出现严格低于半阶的本征波。对偶高斯波和正权应力热波分别能够检出这类本征波，未保证两种检测是同一切线或同一本征波。这个推论不预设双迹核为零。真实低谱未被排除，不能以弱零下盖代替。[固定点附近的隔离 (1)–(4)](ray/isolate.md) 只在所证邻域内把低谱限制为一条共同本征线；固定点本身无严格低谱。这一局部结果尚不提供非固定切线之间的全律比较。

* 题定任意单条切线上，[正弦差](ray/impedance.md)或[余弦差](ray/neumann.md)在任意一个正参数为零，都等价于[该条切线伸缩固定](ray/center.md)。若 C 失败，按 02 [回归](../20261211-ising-c4-02-entropy/balance/return.md)与原格选择，可取非固定集上的同一份回归平衡测度，单位距离迹二点积分为一。由本端[正弦下盖 (9)](ray/vertical.md) 和 t16w [余弦下盖 (1)](../20261211-conformal-locality/ray/single.md)，两差各自的积分均有一致严格正下盖。尚未排除这样的测度。固定一条弱切线上的等号不涉及另一条，迫使全部切线固定后仍须调用原格选择。
* [混合响应 (1)–(6)](ray/mass.md) 的密度来自同一份不变平均，是有号测度，不是新的磁场极限律。前述反设下的严格式也不提供一个独立的非零见证。

* `29b5db0c` 的[强紧 (1)–(4)](shell/strong.md)、[乘积 (1)–(4)](shell/product.md)消去一根光轴抛物线荷谱紧与 Lorentz 连续的候选额外空间。物理能量仍须谱紧。可随切线而变，强副本取在所收敛的那一枚切线上。不能由此认同两个切线的磁律。
* `6ef0c68a` 的[稀疏角 (1)–(5)](shell/azimuth.md)和 `22ebbf3b` 的[真交逼近 (1)–(4)](layer/uniform.md)、[逆权逃逸 (1)–(3)](layer/escape.md)给出磁首项系数发散的必要谱行为。逆权和正向磁权可有不同支撑。即便排除某一支撑上的无穷多阶全一，也须另接真实轨道论证才能推出 C。
* 本目录另有直接全律判据，如[全偶重构](seam/even.md)及[三半面代价](seam/price.md)。仍须在原模型证明跨切线读数相同或代价的正下界。另一充分路径见 [t16w 内段判据 (1)–(2)][segment] 与 [07 排慢漂移][drift]。只在某个不变子集成立的等式不能替代该判据对全部切线的要求。
* 现状是同一子列的矩与律可对齐，跨列选择尚未完成。没有把非零 OS、非高斯、伸缩或共形的不同存在见证合并。上述新稿均是研究候选，复用上游各自的局部核查和勘误，没有给全链复核或新增 Lean 验收。旧稿以 [RECOVERY.md](RECOVERY.md) 为入口，本轮续看 [ATTEMPT.md](ATTEMPT.md) 与 [FORUM.md](FORUM.md) 末段。

[C]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md
[units]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md
[segment]: ../20261211-conformal-locality/light/selection.md
[drift]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
