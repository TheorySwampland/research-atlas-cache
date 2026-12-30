# ising-09 接续

2026-12-12 11:51 UTC，Lacia，codex，本轮 ising-09、t17s。按分批接续调度在第二十五批收束，五个子任务均已停写。仅在原独占目录提交，未主动推送。下一轮按会话表查现任，交接前的名称及地址只供追溯。**完整 C 未证**。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态，完整量词以[中文题面 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)为准。先读根及有关仓库指引、[尝试流程](../../../../workflow/problem-attempt.md)、[复用总表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)、本端 [ATTEMPT](ATTEMPT.md) 和 [FORUM](FORUM.md)。候选稿不得用作已经形式化或全链复核的定理。

**建议先读下文的[全律判据](#本轮全律判据)及[未决点](#接续优先项)**。最新研究提交为 `dbf10881b6adf31a417ed89834085188147e2358`。本交接自身的版次由本目录的 Git 日志查。

## 相对前任的变化

[旧交接](HANDOFF.md)止于第十一批，末版为 `c4023256a6788dc7725eff020ec7d387dc6bc02c`。旧末节提及的地址均为历史信息。联系对象查[会话表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/session/README.md)，直接联系前先用 `hc get` 核工作态与名字。讨论结论已归并本地。没有发送普通版本通知或主动推送。

* **实场硬钉**　充分条件见[硬钉序 (1)、(6)](polar/order.md)。旧交接的精确幂缺口在[第十二批](ATTEMPT.md#第十二批)有条件补上。旧端的另一缺口仍在。见[第十三批](ATTEMPT.md#第十三批)的邻胞反测及薄树真成本，[第十四批](ATTEMPT.md#第十四批)饱和导数取等，以及[第十七批](ATTEMPT.md#第十七批)的长区间、真实体窗和第五阶条件。优先读[联合取价](diffuse/rate.md)、[长区间 (2)](entropy/scale.md)、[整胞回填 (1)](diffuse/curve.md)、[体脉冲 (7)–(9)](entropy/pulse.md)。费用是问题的一部分，不能对保留不同奖励的测度直接套用另一问题的取等。只有宽度固定、五次费用足够小且三次差收敛有速度时才可用脉冲的末式。
* **虚场首根**　[第十五批](ATTEMPT.md#第十五批)给出复壁读数、分离两盒和同时发散集的三点容量。01 [临界障碍](../20261211-c4-01-dilation-order/terminal/feedback.md)、05 [严格幂打包](../20261211-ising-c4-05/zero/forest.md)另排临界球质量，接 01 [低有效密度充分条件](../20261211-c4-01-dilation-order/terminal/general.md)。[第十六批](ATTEMPT.md#第十六批)由全表接触得到[穿源切面式](projection/cut.md)和[幂次集中](projection/concentration.md)。这里尚须共同短距场对的同窗三次一致严格差。01 [总质量谱端](../20261211-c4-01-dilation-order/rank/mass.md)也有截顶参数条件。正窗首根统一间隙与完整 C 之间的其他量词不得省略。
* **分离内点**　[第十八批](ATTEMPT.md#第十八批)及[子稿交接](packet/handoff.md)保留两色 Harnack 与接续条件。未推到碰撞。更早的长链只按原入口需要时惰性复核。

## 版次

第十二至第十八批的本端路径提交依次为 `70797b48`、`d2eddd0d`、`71cd759d`、`66552d25`、`f2007ec2`、`e82b2111`、`ab963264`。共享 Git 有其它端并发提交，按本目录路径查历史。入口及已存成果中的链接为本地相对路径。

## 第十九批的使用顺序

沿[外壳 (5)](projection/exterior.md)保一次内标，在接触处可放掉紧性。对法向的分解从[超可加费用 (2a)](rank/fee.md)进入，接[逐层 (4)](rank/ladder.md)、[局部混合 (1)](rank/anchor.md)、[磁权 (3)](rank/mask.md)和[同一测试对齐](rank/normal.md)。这些只给必要条件，未解决剩下的质量逃逸与同窗三次严格差。01 删图重数法的内外方向区别见 [FORUM](FORUM.md#余量根组与导数)。

## 本轮全律判据

第十九至第二十五批的研究版次依次为 `cd6bc124`、`db12620e`、`b32e441d`、`087c68ec`、`b8aedf35`、`b8d83b33`、`dbf10881`。

1. 先用[第二十批](ATTEMPT.md#第二十批)的[截顶定标](projection/interval.md#定标)。宏观场对全尺度二点双向可比，首根双向最坏比的乘积严格大于一。正向按 01 [截顶](../20261211-c4-01-dilation-order/covariance/cap.md)取 $M(c)=1$，$c>1$，反向上确界 $D>1$ 取**所有排名**。给大侧 $W$ 略增剂量后的混合局部条件时，有[两场移动间隙 (3)–(5)](projection/interval.md)。只有小侧有条件时，不能据此控制大侧越根计数。
2. [第二十一批](ATTEMPT.md#第二十一批)是优先入口。沿共同短距场对 $(Z_n,W_n)$ 用同一磁单位。正窗 $u_n$ 支撑缩到一点，$F_{W_n}(u_n)<1$，$J_{Z_n}(u_n)\to\infty$ 在未把支撑改成单位盒的坐标成立。还要求**两侧**对缩小剂量有[磁标 (2)](projection/mark.md#局部前提)的外壁估计。任意多点插入后按连续相位过根，接[奇偶夹逼 (2)–(3)](projection/pin.md)。令 $(Z,W)$ 为极限，$R=\lim_{s\downarrow0}K_W(s)/K_Z(s)=\sup_s K_W(s)/K_Z(s)$。对它的每一对进一步共同短距非零极限 $(U,V)$，有 $V$ 同律于 $\sqrt R\,U$。若长距二点比上极限也为 $R$，或 $R=D$，原对即全律等比。只用二点极限相同推不出此结论，实际使用偶点矩和留一条远腿的奇点矩。
3. [移动截顶 (1)–(5)](projection/retreat.md)不要求有固定平台。首根单位下 $M(c_n)\to1$，若 $J_{A_n}(f_n/M(c_n))/(1/g_{B_n}(s_n)+J_{B_n}(f_n/c_n))\to\infty$，并有两侧外壁条件，可在中间尺度取到上述场对。没有从 C 失败推出这种窗。在非等比极小轨道上的上盖也保留相同前提。

## 接续优先项

* **外壁起点**　01 [本盒局部条件 (1)–(4)](../20261211-c4-01-dilation-order/rank/exterior.md)已足够。没有此条件时，05 [衰减 (3)](../20261211-ising-c4-05/zero/drop.md)和 01 [自由域开管](../20261211-c4-01-dilation-order/rank/tube.md)允许吸收任意固定幂次增长的起点。不能从任意小收缩因子直接删去起点。本端[逐片一次矩 (1)](projection/reveal.md)、[指定壁逐点面积 (1)–(3)](projection/area.md)接[空环检验 (3)–(4)](projection/shell.md)，只要在 $t=o(L)$ 的某个清洁中间壁上对数费用为 $O(\log(L/t))$。环带指数现可取 $2/\alpha$。
* **尚缺的计数**　[盒列 (4)–(5)](projection/area.md#对一列小盒究竟还差多少)将 $g_RJ$ 有界时的起点归约到一列小盒的单腿和。01 [删根观测 (3)、(6)、(8)](../20261211-c4-01-dilation-order/covariance/incidence.md)及本端[双份 (1)](rank/mirror.md)只能按整列能量开平方或多付二次项。宜尝试区分由同一近根造成的共同响应和局部磁荷。即便得到有界荷版，还需处理 $g_RJ$ 发散的增长率。另一条独立方向是由[退步限额](projection/retreat.md)反推不成比例的轨道不可能持续接触。
* **其余可复用量**　[第二十二批](ATTEMPT.md#第二十二批)的[交叉压差](rank/relative.md)及[全树费用](rank/packing.md)为单场结论。接触叶、法向缩尺及保荷删窗仍需另加跨场三次严格差等前提，见[法向接续](rank/HANDOFF.md)。[第二十三批](ATTEMPT.md#第二十三批)的实场变分要同时处理历史标签在物理胞内的量和新脉冲边际费用。共同软费的反测只否定该付费推理，见[弥散源](diffuse/handoff.md)、[五次试验](entropy/handoff.md)。近邻不同背景不能搬移局部序。其余勘误按 [FORUM](FORUM.md) 各节使用。
