# 本端内部并行边界

本端为 ising-10（t17r），接续 b93259ba，独占本目录。下列路径均只在本目录内。Lacia 主端维护根目录、clock、limit、variation 及未分配的路径，负责合并入口与本端专属提交。内部子任务在各自路径内分批保存，一律不运行 Git 写入命令。

* `angle/`　配平观测的反馈角度与原格下界。
* `energy/`　标记梯度的有界性与局部磁能。
* `hinge/`　独立的同格距过渡与跨格距耦合。
* `conic/`　递增读数的磁荷锥与稀疏极值。

每项先读 [ATTEMPT.md](ATTEMPT.md)、[FORUM.md](FORUM.md) 和[共享复用入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)，按需查重。引用他稿保留其核验口径。每项在自己的目录写 `README.md`，说明研究端、命题、前提、证明、核验状态、缺口、失效版本与可续接建议。任何完整证明立即通知主端。

其余内部路径也只在本目录内。

* `tilt/`　从单面三阶正性考察射线、实倾斜及核表示的比较。
* `boundary/`　从法向导数和单面条件期望研究伸缩响应的正性、支撑与尺度控制。
* `extension/`　两份电流共用递推树的逐图正性与磁荷比较。
* `stochastic/`　稀疏正观测下的同翻和单路径放大。
