# Vafa–Witten #23 · atlas-23

* 目标为 [Atlas #23 修订版](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/23-vafa-witten-s-duality.md) 的完整证明或反例，含任意极化、任意代数代表、全部素秩和三个解析结论。
* 路线从所有通量的几何计数入手，分离扭曲比较、水平和垂直贡献的求值，逐项检验能否得到完整的有限 Fourier 变换。
* 状态为研究中。端名 `atlas-23`，Lacia，2026-12-11 开始（America/Los_Angeles）。本目录是本次尝试的全部写入范围。
* 一句话结论为修订原题现有覆盖全部指定曲面、素秩、通量、极化及代数代表的完整候选证明，包含收敛、延拓与变换三项。新推导正在内部复核，尚无外部验收或 Lean 证明。

## 范围

* [属一曲面全部素秩的合成证明](work/elliptic.md)使用[无截面曲面的极化形变](work/torsor.md)及下列通量比较和消失结论。
* [秩二三项解析结论](work/rank-two.md)对每个非代数通量均满足[逐系数比较](work/comparison.md)的曲面成立。例子包括射影三维空间内所有次数至少四的光滑曲面。不可达通量的充分必要条件见该文式 (5)。
* [秩二一般情形](work/transfer.md)通过[点修改、吹起矩和规范理论比较](work/twisted.md)取得扭曲 Donaldson 数据，并用四条直线的完全交曲面和例外类 Fourier 反演证明所需的通用多项式恒等式。取代秩二的形变条件。
* [奇素秩合成证明](work/odd.md)给出代数通量与解析变换。该文末节接入下述无形变假设的论证，式 (4) 的余项逐个为零。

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
* [奇素秩标记矩重建](work/marked-reconstruction.md)及[秩三预备稿](work/interpolation-prime.md)
* [带点类的属一退化核对](work/elliptic-point.md)
* [任意极化半稳定点修改](work/semistable-hecke.md)及[从互素例外类降至任意底面行列式](work/semistable-blowup.md)
* [本机只读旧稿](../../../../../Topic/vafa-witten-duality/research/vafa-witten-s-duality-2/output/report.md)

## 非代数通量的候选解

以最小扭曲秩的局部自由源映入目标层。所有非零映射都是单射，故可转到曲线上一维余核的稳定对。通过[秩零扭曲的解析运输](work/rank-zero.md)、[带旗换壁](work/frame-wall.md)和[源的拓扑直和分离](work/source-splitting.md)，把积分化为秩一项之和。[全纯二形式的高次插入](work/brauer-pair.md)选出唯一需要去迹的项。[两行列式的通用表达](work/brauer-monomial.md)与[两组例外系数的标记矩重建](work/two-charge.md)随即给出实际扭曲虚 Euler 数。

[高次数曲面族的变动周期](work/variable-period.md)是另一条路线的阶段材料，没有作为当前候选解的前提。

## 验收条件

设 $z_w$ 是修订版通量级数。对代数 $c$，令 $U_c=\mathsf{VW}^{SU(r)}_{X,c}$，$P_c=\sum_w\exp(2\pi i\,c\cdot w/r)z_w$。必须从指定的虚计数证明两者在某上半平面绝对收敛，在 $\mathbb H$ 亚纯延拓，并且

$$
U_c(-1/\tau)=(-1)^{(r-1)\chi(\mathcal O_X)}
\exp\!\bigl(-e(X)\operatorname{Log}(r\tau/i)/2\bigr)P_c(\tau).
$$

右半平面上的对数在正实轴取实值。每个代数通量使用任意代数代表 $\xi_w$，且 $z_w=rU_{\xi_w}$。允许 $r\mid c\cdot H$。变换只要求代数电荷，故证明时可以对某些磁通量先求和。
