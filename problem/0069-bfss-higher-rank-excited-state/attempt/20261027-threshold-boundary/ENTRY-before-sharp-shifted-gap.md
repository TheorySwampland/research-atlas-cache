# BFSS threshold and core continuation

**目标：** 判定[第 69 题](../../problem.md)：每个固定 N>=3 的未形变、去质心、规范单态 BFSS Hamiltonian 是否有无界正点谱。

**状态：** 最新编号批次仍为 batch 018；其后有阈值刚性、主颜色超额、内禀块局域化及本次能量平移快模间隙续篇。原问题仍未解决，没有新的高秩正能本征态或全局点谱排除区间。

**本次结论：** 在明确的 SU(2)+1 局部管与快基态正交条件下，得到原始完整物理算子的下界，完整带荷子 Hamiltonian 的系数保持为一，另保留正的快模占据项。不再先用零代替子系统能量，但任意给定激发能量仍需单独控制较低子能通道。

## Current continuation

报告：[能量平移后的快模间隙](output/continuation-energy-shifted-fast-gap.md)。证明：[标量法向坐标及完整子能量](work/su3-scalar-normal-kinetic-split.md)、[角动量分配与快模间隙](work/su3-angular-fast-gap.md)。来源：[固定版本记录](input/source-energy-shifted-fast-gap.json)。

对 X_i=C_i H_p+B_i+Y_i、C dot Y=0 的标量中心法向坐标，R=|C|>2^20、|B|<2^-12 R、|Y|<1，显式推导包含 Y 依赖的准确测度密度。完整规范动能通过正平方分解保留全部子系统和横向导数，密度代价不超过 512/R^2。该坐标不等同于前一续篇的协方差投影或源单元的完整慢流形真法向坐标。

对真实平测度拉回 phi，若每个 C,B 纤维均与标量中心快基态正交，则

\[
q_3[\Psi]\ge\langle\phi,h_2^{amb}\phi\rangle+
\frac34\langle\omega\mathcal N_f\rangle-2^{15}\langle R^{-2}\rangle,
\qquad\omega=\sqrt{3/2}R.
\]

这里保留全部快模及全部 128 个 Majorana。h_2^amb 包括带 SU(2) 颜色荷的子态；快激发可能携带颜色荷，不能错误地只保留规范单态子系统。子系统非负性来自全部十六个超荷平方的平均，不是带荷空间上单个超荷的平方恒等式。中心中性使非零快模总占据至少为二。

普通 Spin(9) 父标签 rho 与快占据 j 强制子标签满足 mu_2>=rho_3-j-2。设

\[
t=(\rho_3-16\sqrt2)_+,\qquad
E_\rho=3^{4/3}t^{4/3}/4,\qquad v_\rho=(3t)^{1/3},
\]

得到同一原始物理形式上的

\[
q_3[\Psi]\ge E_\rho\|\Psi\|^2+
\langle(3\omega/4-v_\rho)\mathcal N_f\rangle-2^{15}\langle R^{-2}\rangle.
\]

在明确半径条件下，局部快补空间高于 E_rho 的间隙至少为 sqrt(3/2)R_0/2。半径随角动量的幂为三分之一；同时保留固定几何入口半径。

**严格边界：** E_rho 是显式下比较能量，不是精确子本征值或尖锐解离阈值。在任意实际激发能量 e 处仍须支付 e-E_rho，不能把上述自然尺度结论冒充在任意 e 处成立的 Feshbach 间隙。局部快基态正交形式不构成全 Hamiltonian 的约化子空间；截断、投影尾部、边界流、相互作用快基态及较低子能回流仍须处理。尚未确定快基态通道的有符号束缚修正。

## Research direction

优先控制随高能窗增长的带荷子系统向下跃迁，以及与实际校正快图之间的比较。已有固定有限子能窗的五阶 normal form 和响应不重复构造；新局部形式下界为它们提供保留完整子能量的补空间接口，尚未完成全局拼接。

SU(3) 的领先经典紧核心路线已由任意角动量全局定理覆盖，不再通过改变颜色形状或位置秩重复搜索相同机制。次领先量子相互作用、不同非紧尺度及嵌入点谱仍是原始问题的动力学缺口。

## Preserved history

此前入口逐字归档为[本次续篇前的完整入口](ENTRY-before-energy-shifted-fast-gap.md)，Git blob 为 `b749f87ebd813b5d46e0e2f01946bcb67e603425`。其中保留全部早期报告与证明的索引。下列原文件均未改写：

[内禀块局域化](output/continuation-intrinsic-block-localization.md)、[主颜色超额](output/continuation-dominant-color-excess.md)、[阈值定量刚性](output/continuation-threshold-rigidity.md)，以及[第十八批](output/batch-018.md)、[第十七批](output/batch-017.md)、[第十六批](output/batch-016.md)、[第十五批](output/batch-015.md)和更早批次。

归档入口保留在同一目录，原有相对链接及全部文件索引继续有效。

## Source and maintenance

源仓库只读固定于 `TheorySwampland/bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5`，本轮核对 main 未变。本次接续 `af25b8c402fe12d8b5dd1e74718458ae5aa9d911`，只写本尝试目录，按 main 预期 SHA 快进发布并保留并发修改。

本次为解析推导，仅作必要的内部系数、测度、完整颜色空间与定义域检查。没有数值算例、新研究脚本、独立复核或子智能体执行记录。未新增临时分支，旧分支清理仍未执行；原有待清单与清理脚本不变。
