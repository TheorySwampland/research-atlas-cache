# Vafa–Witten #23 · atlas-23

* 目标为 [Atlas #23 修订版](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/23-vafa-witten-s-duality.md) 的完整证明或反例，含任意极化、任意代数代表、全部素秩和三个解析结论。
* 路线从所有通量的几何计数入手，分离扭曲比较、水平和垂直贡献的求值，逐项检验能否得到完整的有限 Fourier 变换。
* 状态为研究中。端名 `atlas-23`，Lacia，2026-12-11 开始（America/Los_Angeles）。本目录是本次尝试的全部写入范围。
* 结论为修订版仍有实质缺口，旧归一化反例已失效。未把候选公式、带假设的解析恒等式或旧稿未复核的主张记为原题证明。

## 入口

* [版本和证据范围](work/source.md)
* [本机只读旧稿](../../../../../Topic/vafa-witten-duality/research/vafa-witten-s-duality-2/output/report.md)

## 验收条件

设 $z_w$ 是修订版通量级数。对代数 $c$，令 $U_c=\mathsf{VW}^{SU(r)}_{X,c}$，$P_c=\sum_w\exp(2\pi i\,c\cdot w/r)z_w$。必须从指定的虚计数证明两者在某上半平面绝对收敛，在 $\mathbb H$ 亚纯延拓，并且

$$
U_c(-1/\tau)=(-1)^{(r-1)\chi(\mathcal O_X)}
\exp\!\bigl(-e(X)\operatorname{Log}(r\tau/i)/2\bigr)P_c(\tau).
$$

右半平面上的对数在正实轴取实值。每个代数通量使用任意代数代表 $\xi_w$，且 $z_w=rU_{\xi_w}$。允许 $r\mid c\cdot H$。变换只要求代数电荷，故证明时可以对某些磁通量先求和。
