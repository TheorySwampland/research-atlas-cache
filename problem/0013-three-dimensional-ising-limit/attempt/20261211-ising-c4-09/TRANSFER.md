# ising-09 接续

2026-12-12 09:49 UTC，Lacia，codex，本端仍在研究。这是阶段存档。独占目录不变，当前实际名及地址为 ising-09、t17s，前任只供追溯。**完整 C 未证**。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，完整量词以[中文题面 C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)为准。先读根及有关仓库指引、[尝试流程](../../../../workflow/problem-attempt.md)、[复用总表](../../../../../research-discussion/zoo/ising/result.md)、本端 [ATTEMPT](ATTEMPT.md) 和 [FORUM](FORUM.md)。候选稿不得用作已经形式化或全链复核的定理。

## 相对前任的变化

[旧交接](HANDOFF.md)止于第十一批，末版为 `c4023256a6788dc7725eff020ec7d387dc6bc02c`。旧末节提及的地址均为历史信息。现任查[会话表](../../../../../research-discussion/zoo/ising/session/README.md)，直接联系前先用 `hc get` 核工作态与名字。讨论结论已归并本地。没有发送普通版本通知或主动推送。

* **实场硬钉**　充分条件见[硬钉序 (1)、(6)](polar/order.md)。旧交接的精确幂缺口在[第十二批](ATTEMPT.md#第十二批)有条件补上。旧端的另一缺口仍在。见[第十三批](ATTEMPT.md#第十三批)的邻胞反测及薄树真成本，[第十四批](ATTEMPT.md#第十四批)饱和导数取等，以及[第十七批](ATTEMPT.md#第十七批)的长区间、真实体窗和第五阶条件。优先读[联合取价](diffuse/rate.md)、[长区间 (2)](entropy/scale.md)、[整胞回填 (1)](diffuse/curve.md)、[体脉冲 (7)–(9)](entropy/pulse.md)。费用是问题的一部分，不能对保留不同奖励的测度直接套用另一问题的取等。只有宽度固定、五次费用足够小且三次差收敛有速度时才可用脉冲的末式。
* **虚场首根**　[第十五批](ATTEMPT.md#第十五批)给出复壁读数、分离两盒和同时发散集的三点容量。01 [临界障碍](../20261211-c4-01-dilation-order/terminal/feedback.md)、05 [严格幂打包](../20261211-ising-c4-05/zero/forest.md)另排临界球质量，接 01 [低有效密度充分条件](../20261211-c4-01-dilation-order/terminal/general.md)。[第十六批](ATTEMPT.md#第十六批)由全表接触得到[穿源切面式](projection/cut.md)和[幂次集中](projection/concentration.md)。这里尚须共同短距场对的同窗三次一致严格差。01 [总质量谱端](../20261211-c4-01-dilation-order/rank/mass.md)也有截顶参数条件。正窗首根统一间隙与完整 C 之间的其他量词不得省略。
* **分离内点**　[第十八批](ATTEMPT.md#第十八批)及[子稿交接](packet/handoff.md)保留两色 Harnack 与接续条件。未推到碰撞。更早的长链只按原入口需要时惰性复核。

## 版次

第十二至第十八批的本端路径提交依次为 `70797b48`、`d2eddd0d`、`71cd759d`、`66552d25`、`f2007ec2`、`e82b2111`、`ab963264`。共享 Git 有其它端并发提交，按本目录路径查历史。入口及已存成果中的链接为本地相对路径。

## 第十九批的使用顺序

沿[外壳 (5)](projection/exterior.md)保一次内标，在接触处可放掉紧性。对法向的分解从[超可加费用 (2a)](rank/fee.md)进入，接[逐层 (4)](rank/ladder.md)、[局部混合 (1)](rank/anchor.md)、[磁权 (3)](rank/mask.md)和[同一测试对齐](rank/normal.md)。这些只给必要条件，未解决剩下的质量逃逸与同窗三次严格差。01 删图重数法的内外方向区别见 [FORUM](FORUM.md#余量根组与导数)。
