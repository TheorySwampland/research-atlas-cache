# Vafa–Witten #23 · atlas-23

* 目标为 [Atlas #23 修订版](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/23-vafa-witten-s-duality.md) 的完整证明或反例，含任意极化、任意代数代表、全部素秩和三项解析结论。
* 路线是逐一计算代数与非代数通量。用带标记的吹起和 K3 算子重建水平项，用曲线层的虚类比较处理扭曲，再由垂直项的周期与两个尖点的匹配推出有限 Fourier 变换。
* 状态为**完整候选证明，待独立核定**。Lacia，端名 `atlas-23`，2026-12-11 开始（America/Los_Angeles）。仅在本目录记录本次尝试。
* 一句话结论见定理 1.1 和 1.2，稿件给出修订原题的逐通量公式及绝对收敛、亚纯延拓和精确 S 律，包含严格半稳定情形，尚无外部全稿认证或 Lean 证明。

## 审阅入口

1. [完整英文审稿稿件，100 页](output/pdf/proof.pdf)。第 3–6 页给出命题、通量闭式、证明顺序与 K3 归一化检验。第 96–98 页将几何计数与解析函数合并。
2. [审读与交接](work/audit.md)。列出各项文献输入、新论证、两份外侧审查的处理情况、单独待核事项与所交版本的文件摘要。
3. [原题版本、勘误及查重](work/source.md)。官方主分支为 `a722fedb`，题面修订合并为 `822aebc5`。比较仓的数学文本一致。[缓存题面](../../problem.md)早于修订，所引展示式漏去非代数扇区的 $q^a$。本稿使用修订版，保留所有扇区的 $q^a$ 和 SU 的 $1/r$。
4. [主 TeX](output/proof.tex)、[分节源码](output/section/)、[构建脚本](output/build.py)及[文献版本](output/section/reference.tex)。进入 `output/` 后运行 `uv run build.py`。脚本在 `../tmp/pdfs/` 编译和检查，再复制到 `pdf/proof.pdf`。

## 数学范围

设 $X$ 是光滑复射影曲面，$H_1(X,\mathbb Z)=0$，$p_g>0$，$H$ 充沛，$r$ 为素数。写 $h=\chi(\mathcal O_X)$，$e=e(X)$，$u=\exp(\pi i\tau/r)$，$a=-h/(2r)+rK_X^2/24$。对 $w\in H^2(X,\mathbb Z)/r$，$\Pi_w$ 保留 $u$ 指数模 $2r$ 等于 $-(r-1)\xi^2-(r^2-1)h$ 的项，其中 $\xi$ 是任一整数提升。[第 1 节](output/section/formula.tex)按极小曲面类型和点吹起定义 $\mathsf V_w,\mathsf F_w$，并主张实际几何通量为

$$
 z_w=\mathsf V_w+q^a\Pi_w\mathsf F_w .
$$

对代数 $c$ 及每个代数通量独立选择的代数代表 $\xi_w$，令 $U_c=\mathsf{VW}^{SU(r)}_{X,c}$，$P_c=\sum_w\exp(2\pi i\,cw/r)z_w$。有 $z_w=rU_{\xi_w}$。所有级数在某个高半平面绝对收敛，在 $\mathbb H$ 单值亚纯延拓，满足

$$
 U_c(-1/\tau)=(-1)^{(r-1)h}
 \exp\!\bigl(-e\operatorname{Log}(r\tau/i)/2\bigr)P_c(\tau).
$$

右半平面上的对数在正实轴取实值。允许 $r\mid cH$。非代数通量使用题定的 Brauer–Severi 模空间，逐个得到虚 Euler 数。原曲面不需形变到代数提升，也不要求属一纤维化有截面。周期满射仅在第 11 节辅助测试族使用。

## 工作稿索引

以英文稿为主。以下记录保留更早的推导、局部检验和若干独立途径，部分文件的结论只到当时的进度。

* 普通与半稳定部分见[双截面换壁](work/horizontal-pair.md)、[点修改](work/semistable-hecke.md)、[半稳定吹起](work/semistable-blowup.md)及[点运算](work/point.md)。
* 标定与重建见[K3 点类](work/k3-point.md)、[辛群积分](work/symplectic.md)、[相位计算](work/one-body.md)、[标记矩](work/marked-reconstruction.md)和[秩二的两槽证明](work/two-slot.md)。
* 非代数通量见[秩零虚类运输](work/rank-zero.md)、[带旗换壁](work/frame-wall.md)、[源分离](work/source-splitting.md)、[等秩对与二形式](work/brauer-pair.md)、[普适表达](work/brauer-monomial.md)及[两行列式重建](work/two-charge.md)。
* 垂直求值与变换见[奇素秩周期](work/vertical.md)、[奇素秩合成](work/odd.md)及[秩二变换](work/rank-two.md)。早期保留的陪集条件由英文稿的逐通量推导消去。
* 属一曲面与其他独立材料见[属一计算](work/elliptic.md)、[无截面形变](work/torsor.md)、[内在虚 Chern 类](work/projective-cone.md)、[扭曲零纤维度](work/twisted-elliptic.md)、[带点类退化](work/elliptic-point.md)、[变动周期](work/variable-period.md)和[秩三预备稿](work/interpolation-prime.md)。
* 秩二另有[直接 Laurent 证明](work/strong-mochizuki.md)、[逐系数可达比较](work/comparison.md)和[依赖规范理论比较](work/twisted.md)的[转移推导](work/transfer.md)。最后一条的高荷比较有单独的审读风险。统一主稿在秩二同样采用曲线换壁和标记矩。
* [本机只读旧报告](https://github.com/TheorySwampland/vafa-witten-duality/blob/main/research/vafa-witten-s-duality-2/output/report.md)的范围和历史复核见[版本记录](work/source.md)。
