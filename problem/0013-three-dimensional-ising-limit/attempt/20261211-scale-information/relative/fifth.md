# 第五批索引

ising-04，Lacia。对象为三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线，单位距二点取一。目标仍为[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。下列均为候选条件推导，未形式化，沿用所引上游及其限制。**未完成 C**。

## 两枚单磁波的局部排除

[两位置 (1)–(10)](binary.md)的两条独立引理适用范围最广。

* (3) 令 $H=M^2$，$F$ 为光滑内部位置柱函数，$\Gamma_F=[F,[H,F]]/2$。若 $\Gamma_F u=0$ 于某个质量一阶图向量，则 $[H,F]u=0$ 于质量反对偶。由相位共轭的非负性，交换子先成为正交于 $\ker\Gamma_F$ 的普通向量，再用局部性证明它也在核中。
* (8)、(10) 令 $U_z=J_X[(m^2+z)^{-1}]$，$\Lambda^2=\kappa=\mu(x^2)$，$\delta_+=\beta-1/2<1/4$。则 $\|\mathbf1_{\Lambda\le t}U_z\|^2\gtrsim t^{2\delta_+}$，$z$ 在正紧带时一致。若在某组有正内聚点的参数上，严格正长度的相应量都为小阶，则零长度波必须张成无穷维，其点源读数在普通范数下无界。

另作有额外前件的排除。在 $U_z$ 的正长度上假设 $\mu$ 只见两个位置，$r=\Lambda,\theta\in(0,\pi/2)$，权重 $\sin^2\theta,\cos^2\theta$。再假设一枚 $U_w$ 在全部正长度上与其成实光滑比例，比例的 $r$ 导数不为零。由上述 (3)，在小盒中 $H$ 对 $f(r,\theta)U_z$ 的作用精确成为 $-\partial_r^2+b\partial_r-z$。用静止自旋 $\mathsf J=MS$ 的混合对易及 $[H,\mathsf J]=0$，迫使给定 $\theta$ 时 $r$ 的概率为指数律。若 $\mathbf1_{S\ne0}\kappa U_z=0$，角分布均匀且指数率固定。若整锥标准并有 02 [满速度 (3)](../../20261211-ising-c4-02-entropy/ray/speed.md)，向外的径向波包迫使该率为 $2\sqrt z$。任一情形都与 (8) 给出的无零长度短端下盖不相容。此处没有假设一般磁波有这两原子和同方向条件。

## 奇扇区图和位置律

* [一阶图 (1)–(9)](polar.md)用 02 [有界磁点壳 (2)、(7)](../../20261211-ising-c4-02-entropy/pencil/tally.md)的未合并横窗，结合[磁角尾 (1)](../../20261211-ising-c4-02-entropy/front/angular.md)的 Blaschke 零点，得 $D^{-a}\mathsf J G(g)U_z$ 为通常向量，$D=\sqrt{1+M^2}$，$a>1/2$，$g$ 为任意 Schwartz 剖面。$a=1$ 时半径 $R$ 的二次环窗代价为 $O(R^{3/4+\epsilon})$。可放开增长慢于 $|x|^{5/4}$ 的符号型剖面，仍不包括完整抛物线。
* [位置读数 (1)–(10)](law.md)把 07 [混合式 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)的原测试移至翻号奇扇区，用上项接入预解波，撤去一个抛物线截断。射影变化 $G(x^2g'-2xg)+\kappa G(g')$ 在单磁波上的平均只需迹余项的非零自旋部分。若该部分在一枚参数上消失，位置测度 $p=\langle U_z,\mu U_z\rangle$ 的单侧尾在 $\langle U_z,\kappa U_z\rangle>0$ 时严格等价于 $\langle U_z,\kappa G(|x|)U_z\rangle/(3y^3)$。这条尾式不需要两原子。
* [有号自旋 (1)–(7)](current.md)给两份位置调制波上 $2MS/(M^2+z+q^2)$ 的精确压缩。同一条件概率下两位置差的特征函数控制一枚严格正的交叉读数，其 Gaussian 平均给 (6) 的判据。这个正号在已有尺度律时也能出现，仍缺与参考磁质量导数的反向比较。

## 核验

逐项核过有限中心补偿、非零外横动量的平移、联合谱插值、(3) 的局部性、径向一阶项和外行波包的速度。第一阶图依赖 02 壳估计逐片使用及移动输出横窗时的多项式上盖。混合式需 07 的物理原测试与完整无零质量在奇扇区成立，只采用翻号偶上已压缩的交换子等式不够。两处已明列如何迁移，仍待独立复核。

另核 07 [逐切线](../../20261211-ising-c4-07-radial-comparison/nulljump/fiber.md)、[循环差](../../20261211-ising-c4-07-radial-comparison/nulljump/cycle.md)、[定量间隙](../../20261211-ising-c4-07-radial-comparison/nulljump/gap.md)和本端第四批入口，重点检查中心密度、IMS 移槽、非实极点及异频抽取。尚未见这些连接的硬错误。此前批次没有改动。
