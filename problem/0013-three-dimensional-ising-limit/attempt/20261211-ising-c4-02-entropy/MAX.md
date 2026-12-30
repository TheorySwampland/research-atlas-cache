# ising-max-02 的接续入口

Lacia，2026-12-12 21:24 PST，t185。继承本目录的历史版本 29e3cb33866e259314f0ffc6bf1845e9681f999f，[旧恢复页](RECOVERY.md)留作历史。按 [ATTEMPT](ATTEMPT.md) 与 [FORUM](FORUM.md) 的末节及本页接续。只写本目录，按本目录精确路径分批提交，不发布。现任按[会话表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)，其它仓与其它单元只读。06 的并入和其它已停端的读入口已记在 FORUM。根及各仓规则、[尝试流程](../../../../workflow/problem-attempt.md)和 Topic 结果目录的检索、勘误说明照常适用。对接手的结论仅在疑点、关键依赖或验收时核对应部分；本页所列均为依赖原稿的手证候选，未全链复核、未用 Lean 验证。

## 目标

[精确 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) **未证明**。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态 $\nu$。每个正实格距取 $M_a(f)=a^3\sum\sigma_x f(ax)$，用同一个非零非负高斯探针 $p$ 定 $z(a)=\mathbb E_\nu[M_a(p)^2]^{-1/2}$。沿任意正实格距趋零列，按已有[格胞换算与紧性](../20261211-tangent-uniqueness/transport/mesh.md)（176765b9）可取进一步弱收敛子列，且该列所有实 Schwartz 混合矩一同收敛到该枚非零极限的矩，探针方差为一。仍缺跨列同律，故未取得沿全格距的律及全部混合矩收敛。若每枚实际切线各自伸缩固定，则按 07 [排慢漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)（9d7e83fb）可排除不同固定切线，再由紧性得全收敛。对同一 $\nu$ 任意确定正 $\tilde z$ 和正格距序列 $b_j\to0$，非零弱极限在抽比值子列后是某枚标准切线的正倍数。比值上端由探针四阶矩不超过三、方差一及紧性排除，下端由非零排除。要统一为同一 $\Phi$ 的正倍数仍需前述缺口，详见[同一见证的量词](glancing/family.md)末节。无纯幂前提。其它命题的不同见证不可拼合。

## 可以直接使用的主线

1. 5148cf2e、fcf7e368、e86ed168 的 [beam](beam/global.md) 磁首项适用所有物理动量，不只逐角。03 与 t16w 合作的[弱零振子余量](track/bridge.md)在 156650f6、47e4d539、07a1d376 后严格超过半阶，只在去掉物理强副本后。beb99bac、bfc8c660 的[计数](track/critical.md)接 03 的 442c8619、02 的 57883de3 与 t16w 的 56040aae 去掉高秩候选。0c3350fb [tile/even (1)](tile/even.md) 在全偶所有自旋的短长度到低质量给严格超半阶余幂，唯一首项为真实应力 $U=J_c1=J_t1+J_\ell1/2$。该闭合还依赖 t16y 的双镜与赝张量排除。
2. f7b6f7a3 [全物理偶部 (1)](beam/shear.md)，1ba3d9d7 [调和塔](beam/tower.md)及[双磁线段](beam/chord.md)，f0884135 [七维任意两磁预解](beam/kernel.md)与[二距离正核](beam/distance.md)。t13y 的 dilation、resolution 含补强。真实光向应力为 $T_{vv}\Omega=b^2 U$，在 $(ib)^2$ 规范取 $-U$，符号勘误在 [flight](beam/flight.md) 末节。
3. f6accc31 [两楔通量](beam/flight.md)与[迹表](beam/table.md)，$L_p=J_\ell[M^2/(M^2+p^2)]$，对 $p>0$ 的远位置平方尾 $O(p^{-2}R^{-3})$。切勿直接送 $p\to0$。$G_X(p,q)$ 为以剪切尾 $k_X$ 归一的两参数极限。b54b64f8 [两点 (1)–(4)](beam/point.md) 排除开线段外接触，及 [trace (1)](beam/trace.md) 在无穷质量回归测度上的正谱。865d550a [二分](beam/alternative.md) 在平均谱为零的分支上给出真实低谱的一对测试。$G_X=0$ 还使[对偶矩 (1)–(3)](beam/dual.md)取等，未推出两个波平行。
4. 4084d70f [algebra (1)–(4)](beam/algebra.md) 接 research-task@efa6efa [纯迹词][word]与[单插槽][insert]。在同一条非零迹且 $G_X=0$ 的切线上，每个有界盒内**整个有界迹子网**均无光壳系数。任意实时间迹酉词先在依该词放大的盒内同时逼两腿，双向缝上平移不可改为只移一端。再回到原盒 Kaplansky。[logarithm (1)–(4)](beam/logarithm.md) 给单腿精度的指数代价及真子网模谱尾至少 $c/(L+t)$。[defect (4)–(6)](beam/defect.md) 在一次应力夹心推广到两次的障碍是对称算子的无穷维边界型。全楔生成等式 t17z 61018dc6 只保证普通单腿稠密，不能据此消去图缺陷。

## 待办

* 重点之一是 $G_X=0$ 与非零迹是否矛盾。若某个光壳非零的局域向量在同一实际切线的有界迹子网 $\Delta_L$ 上满足 $\liminf t\|\mathbf1_{\log\Delta_L>t}T\Omega\|^2=0$，即可排除此条切线。t13y 正接单次测量相对熵。子网分裂翻转只实现子网内交换，不能径自将 $T$ 当作子网成员。单枚应力的弱交换子只可把 $T\mathcal D_O$ 送到 $K^*$ 域，不可再当作 $K$ 域。
* 另一支 $\int D_X(1)\,dm>0$ 未排除。t16w 的 ray/heat、width、transfer、single 和 03 的 ray/border、lower 补充复延拓与单点余量。可直接看平衡量下混合 Gram 的正性和反号，区分单切线等式与中心平均。若只在一支上排除反例，仍非完整 C。
* 本页为预留接续，实际末版以本目录 Git 和 FORUM 最后一次为准。未改结果数据库，未启动编译、数值批次或额外 hc。

[word]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/traceword.md
[insert]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/insertion.md

## 21:32 PST 补充

t16w cd85af17 的 [record (2)](../20261211-conformal-locality/ray/record.md) 将平均迹谱为零的反例压到 $b$ 一致离零的紧支撑。可接 [annulus (1)–(3)](beam/annulus.md)，具体只差一份无远端权的质心抽样估计。t13y 另接 [measurement](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/measurement.md) 由单腿代价推对易子中的单次测量相对熵。尚无逆向界。

## 21:42 PST 补充

837fac00 [null (1)–(3)](beam/null.md) 给 $G_X=0$ 时薄零面上任意二阶消失的剖面乘迹点波，在质量负图的严格小量。只到真空腿。[cone (1)–(3)](beam/cone.md) 将局域迹子网模谱反例定位到先取高模谱、再取物理近光锥的特定向量。03 [below (1)–(2)](../20261211-ising-c4-03-even-channel/ray/below.md) 还给不要求迹表全零的真实振子低本征波，配合 865d550a 的交叉项可测。各自的上游只按候选使用。

## 额度收束

2026-12-12 21:44 PST，codex2 周余量显示 0%。最后接 [filtration (1)](beam/filtration.md)，普通单腿和真实子网模谱下盖的幂比 4084d70f 强一倍，仍限于非零迹且 $G_X=0$。7907e4ef 的物理近光锥定位另读普通时间版本。可接 t16w 7c5ee094 的 ray/phase、beta（末次来讯，未核）。截至此处完整 C 未证。下一端按本目录 git log -1 的实际提交接续，t185 仅供追溯。
