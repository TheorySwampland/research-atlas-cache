# Vafa–Witten #23 · atlas-23

* 目标为 [Atlas #23 修订版](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/23-vafa-witten-s-duality.md) 的完整证明或反例，含任意极化、任意代数代表、全部素秩和三个解析结论。
* 路线从所有通量的几何计数入手，分离扭曲比较、水平和垂直贡献的求值，逐项检验能否得到完整的有限 Fourier 变换。
* 状态为研究中。端名 `atlas-23`，Lacia，2026-12-11 开始（America/Los_Angeles）。本目录是本次尝试的全部写入范围。
* 阶段结论为无多重纤维的属一曲面（$\chi\ge3$）已给出全部素秩证明，允许无截面和任意奇异纤维。另给出全部指定曲面上的秩二证明，含不可形变至代数的扭曲扇区。两项包括严格半稳定、全部极化与代表以及相应点吹起。秩二主链已做分段交叉检查，仍待外部复核。修订原题尚未完整解决。

## 范围

* [属一曲面全部素秩的合成证明](work/elliptic.md)使用[无截面曲面的极化形变](work/torsor.md)及下列通量比较和消失结论。
* [秩二三项解析结论](work/rank-two.md)对每个非代数通量均满足[逐系数比较](work/comparison.md)的曲面成立。例子包括射影三维空间内所有次数至少四的光滑曲面。不可达通量的充分必要条件见该文式 (5)。
* [秩二一般情形](work/transfer.md)通过[点修改、吹起矩和规范理论比较](work/twisted.md)取得扭曲 Donaldson 数据，并用四条直线的完全交曲面和例外类 Fourier 反演证明所需的通用多项式恒等式。取代秩二的形变条件。
* 一般型曲面的高素秩和多重纤维情形仍在推进。不可达通量在高素秩仍有实质缺口。

## 入口

* [版本和证据范围](work/source.md)
* [双截面换壁与任意秩半稳定水平计数](work/horizontal-pair.md)
* [秩二水平公式的 Laurent 系数证明](work/strong-mochizuki.md)
* [内在虚 Chern 类公式及证明](work/projective-cone.md)
* [全部素秩扭曲零纤维度扇区](work/twisted-elliptic.md)
* [奇素秩几何垂直函数、解析延拓及 S 端候选](work/vertical.md)
* [各秩点运算和例外类交数](work/point.md)
* [K3 点类、Hilbert 概形与吹起留数](work/k3-point.md)
* [辛群积分及标记矩求值](work/symplectic.md)与[相位计算](work/one-body.md)
* [本机只读旧稿](../../../../../Topic/vafa-witten-duality/research/vafa-witten-s-duality-2/output/report.md)

## 正在复核的高秩推导

奇素秩的垂直通量已有从几何定义出发的求值推导。其 S 像给出明确的水平候选。K3 吹起带标记矩的各项已与 S 像权重对上。还需证明一般曲面的真实水平计数由这些矩决定，并处理不能沿射影形变传到代数类的非代数磁通量。不得以解析补全替代几何识别。

## 验收条件

设 $z_w$ 是修订版通量级数。对代数 $c$，令 $U_c=\mathsf{VW}^{SU(r)}_{X,c}$，$P_c=\sum_w\exp(2\pi i\,c\cdot w/r)z_w$。必须从指定的虚计数证明两者在某上半平面绝对收敛，在 $\mathbb H$ 亚纯延拓，并且

$$
U_c(-1/\tau)=(-1)^{(r-1)\chi(\mathcal O_X)}
\exp\!\bigl(-e(X)\operatorname{Log}(r\tau/i)/2\bigr)P_c(\tau).
$$

右半平面上的对数在正实轴取实值。每个代数通量使用任意代数代表 $\xi_w$，且 $z_w=rU_{\xi_w}$。允许 $r\mid c\cdot H$。变换只要求代数电荷，故证明时可以对某些磁通量先求和。
