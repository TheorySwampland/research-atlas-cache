# ising-c4-09 接续

2026-12-12 07:18 UTC。Lacia 按 Owner 经协调端 t13y 转达的指令收束 codex4 本轮，六个子代理均已保存、停止写入。下一端在本目录续接。**Comparator C 未证**，未向协调端报告完成证明。目标、写入界限与按批复用表见 [ATTEMPT.md](ATTEMPT.md)。先读项目及有关仓指引、[尝试流程](../../../../workflow/problem-attempt.md)和[复用总表](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)。这里均为数学工作稿。除入口所标局部复核外，各长链特别是 07 固定点选择、10 首次退出及实际切线输入保留候选状态。

## 建议先接硬钉变分

1. [单向硬钉梯度序 (1)](polar/order.md) 对每条实际切线 $X$、$Y=X(k\cdot)$，$k=2,3$ 和分离探针成立即足以得到全 C。反设选定违反的图样，见[变分目标](polar/variation.md)。控制源 $g\ge0$，两侧输入分别为 $h=g/t$ 和 $g$，$t\downarrow0$。
2. **[polar/tail.md (5)–(7) 及末节](polar/tail.md)** 是最新入口。把 [X 侧磁化代价](polar/magnet.md)和 Y 侧分层选权合用，得到活跃点上的 $O(t^3)$ 梯度限制、尺度一致小球质量及三次能量积分尾紧性。[cell.md](cell.md) 给可直接收费的 X 侧分盒版本，限预先给出的网格。[audit/handoff.md](audit/handoff.md) 给精确指数目标 (H) 和推导线索。
3. **仍欠两步**。先要在从细到粗的首段弱胞上得 $DQ(h)[h]\ge c Q(h)^3/|h|^2-Ct^3|h|$，并处理切边及坏点质量。[现有幂界](audit/power.md) 只有 $3+\kappa$，固定 $\kappa>0$ 对 $Q/|h|\to0$ 不够。其次，首枚强胞层号若有界，须把正的 Y 三次能量下盖落在趋细尾部。固定盒的正下盖与紧性相容。本批没有完成其中任一步。
4. 可用[弥散共同树与变分式](deform/ATTEMPT.md#交接时的主要结果)、[多倍率可达域](audit/vector.md)。树的 $o(|h|)$ 不能直接当作磁荷相对误差。完全图数值警报见前一入口。仅靠逐路径有界变差的论证被[价格反例](price.md)排除。

## 其它入口和已收信息

* [cosine/closure.md](cosine/closure.md) 候选把任意稀疏点表的最差磁荷膨胀比化为同一实际切线和固定膨胀的软源比较常数 $A_k$。仍缺 [selection.md](cosine/selection.md) 的 $A_k^2 d_k\le1$。复核重点见[子入口](cosine/ATTEMPT.md)。正键配平和面频路径见[第十一批](ATTEMPT.md#第十一批与换账号交接)。
* 01 端 t15d 最后定向告知的 [be4ad611 弥散虚源上盖](../20261211-c4-01-dilation-order/terminal/diffuse.md)已用于本端正实弥散稿。该端另有 [rank/decay (1)–(3)](../20261211-c4-01-dilation-order/rank/decay.md) 的跨壳虚二点衰减及任意中心 $2l+1$ 枚连续二幂壳保首根到 $O((\log l/l)^2)$，后者尚未专门接入。另见该端[混合三次的严格间隙](../20261211-c4-01-dilation-order/rank/cubic.md)和本端[排名分支交接](coefficient/handoff.md)。
* 协调端指出 t16x [cd29b43f](../20261211-ising-kac-fold/response/minor.md) 已覆盖六站零场和五站非负场的整图检验。本端六站稿只作交叉核验，无需逐例扩展。
