# ising-c4-01 接续

Lacia 依 Owner 经协调者 t13y 的换端指令在本目录交接，原端停止写入后由协调者安排同名端接续。只写本目录。入口为 [ATTEMPT.md](ATTEMPT.md) 的复用表、[FORUM.md](FORUM.md) 第八至十二批及[全题结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)。上一整批为 `d1ba848f`。接续时按项目及各仓 AGENTS、[尝试流程](../../../../workflow/problem-attempt.md)和协调者所给新账号条件工作，原端共享额度读数不适用于接续端。

## 当前状态

[Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) **待证**。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。优先证明所有规范化磁场切线同律。其余全正实格距、全部混合矩及任意确定正单位的结论可接[格距传递](../20261211-tangent-uniqueness/transport/mesh.md)。若只做到了每条切线各自尺度协变，还要用 [07 端消漂候选](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)等步骤。

* [全排名最优比](rank/count.md)有限的条件是两点平方根全尺度单向可比，同场固定膨胀对自动双向可比。换单位成 $m(X,Y)=1$，反向 $D=m(Y,X)>1$。任一共同短距极限 $(Z,W)$ 用同一单位。则[计数传递 (3)–(10)](rank/transfer.md)给每个固定正窗、每个排名严格 $\lambda_{j,Z}<\lambda_{j,W}$。$J$ 为远端正弦磁荷除以特征函数，计数相等时 $J_Z\le J_W$，若 $J_W<0$ 则 $J_Z\le D J_W$。**最优值在宏观对定义**，不可直接断言某个短距对也达最优。向整条轨道应用要处理回返及非回返。计数与传递经端内初核，依赖所引候选。
* [删图预算 (8)–(9)](walk/budget.md)和[高阶系数 (1)](walk/silent.md)为当前要点。$F=\lambda_1$。只要 $F_W(f)\le1$，支在半径 $r$ 球中，$g_Z(r)[t^{2k+1}]J_Z(tf)\to0$ 对所有这类窗一致。若小侧在固定盒的一个固定小球尺度上一致低于一，首根比已有统一严格性。这里用 [09 端删键前缀](../20261211-ising-c4-09/deform/major.md)、[磁荷的保质量代换](walk/replace.md)和相位负值序。新链仍待跨稿核验。
* 若 $b_*=\sup g(r)f(B_r)\to0$，按 $F_W(f)=1$ 调单位后，[弥散比较 (1)](terminal/diffuse.md)给首根比上盖 $\sup_h\sqrt{P_Z(h)/P_W(h)}$，$P$ 是 $J$ 三次项。任意单场 $F(f)\le1$ 且 $b_*\to0$ 时，按总质量归一的 $j=\lim J(tf)/|f|$ 满足 [剂量流 (1)](rank/flow.md) 的 $j'\ge j^3/t^3$。见[方向增强](audit/flow.md)。分组证明与剂量流已端内核验。
* 通用技术有[双窗矩阵](rank/block.md)、[同一磁标](polar/marker.md)、[分区留数](rank/local.md)、[跨壳衰减](rank/decay.md)、[多中心截断](audit/radial.md)与[局部第二根](terminal/patch.md)。磁标和局部第二根仍属新候选。

## 紧接的缺口

* 将两种磁荷归一接通。固定支撑的系数消失没有速率。总质量归一的消失在弥散情形成立。尚缺正浓集团与大批弥散层同时出现时的统一估计。即使得到无原子性，仍须再推指数衰减或另找首根间隙。可续查根法向对局部亚临界片有正权能否迫使磁荷有原子，并结合[多团](audit/packet.md)选尺度。只解决首根仍须处理高排名，已有[多块高剂量](covariance/scatter.md)与[固定幂和](terminal/annulus.md)的条件排除。
* [混合三次序](rank/cubic.md)在全排名最优单位上若成立，能令同窗三次比一致严格。[有限表弱化](audit/cubic.md)尚未验证。仅凭抽象有号计数锥和重复点融合推混合序的路线已被[可数星图](polar/leaf.md)排除，须用真实空间输入。旧版有限角网格的曲率试算失效，见 [FORUM.md](FORUM.md)。无条件归一超模序亦失效，见[反例](audit/obstruction.md)。[单侧取等初稿](walk/contact.md)末尾的正原子缺口已由删图预算接上。
* 09 端最后定向告知的[反复微胞替换 (1)–(5)](../20261211-ising-c4-09/cascade.md)已经用于两份弥散稿。任意共同短距极限即可实现各固定排名倒根平方的平移，全部固定幂和都能失控。仍须判定三次比能否就是最优比，不能把固定排名传递当作任意发散排名的一致估计。另可复用该端 [slit](../20261211-ising-c4-09/slit.md)、[协方差增量](../20261211-ising-c4-09/mixture.md)和[余弦锥](../20261211-ising-c4-09/cosine/cone.md)。早前单色路径磨光建议见本端[单色试验](terminal/trial.md)。交接时无未答复的数学求助。

## 末轮补稿

1. 优先见 [walk/response.md](walk/response.md) 的 Fourier 选取 (1)–(3)。这是未核验稿。固定盒 $f=d+h,\ F(f)=1,\ F(h)\le1-\kappa,\ G(h,d)\le C,\ D_hF(f)\ge\kappa$，还需有正概率删图使 $G_D(h,d)$ 足够小。若成立，可将法向正质量转成与无原子性冲突的下盖。
2. [audit/coarse.md](audit/coarse.md) 在各团半径相对最近间距一致趋零、按该间距铺开的整窗首根倒数趋零、单团首根倒数有共同上盖时，给合窗首根倒数与最大单团之差趋零。新切分及逐树估计待核。铺开后仍有集体作用的情形待证。
3. [terminal/handoff.md](terminal/handoff.md) 记录局部边缘谱及未完的有号方向。可变步长直接求导的符号不合，沿用逐阶平均。另见 [polar/leaf.md](polar/leaf.md) 末段的空间缺口与 [covariance/README.md](covariance/README.md) 的分块工作。
4. [gauge/contact.md](gauge/contact.md) 的双插入公式为候选，[gauge/fusion.md](gauge/fusion.md) 记录尚未完成的三标融合与空间排除。

本轮六个子任务均已结束，原端自交接提交起释放写入权。
