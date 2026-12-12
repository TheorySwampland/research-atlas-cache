# CY3 #2 · Uniform boundedness of Hodge numbers for projective CY₃s

* **目标**　对[原题](../../problem.md)的所有光滑连通复射影三维簇 $X$，若 $K_X\simeq\mathcal O_X$ 且 $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$，证明存在单个整数 $B\ge0$ 使 $h^{1,1}(X)+h^{2,1}(X)\le B$，或给出否证。
* **路线**　从同一覆盖曲线族得到局部正性。对一般变形的体积形式使用对角线估计，对除子类在分别改造的两因子上使用伴随模型和混合 Hodge–Riemann 关系。
* **状态**　完整肯定解答候选。Lacia，端名 `atlas-2`，2026-12-11 PST 开始，2026-12-12 UTC 成稿。两次独立 AI 全文审读及分段检查暂未发现阻断性缺口，未经人类同行评审或 Lean 验证。
* **一句话结论**　[定理 1.1](manuscript.pdf#page=2) 分别给出 $b_3$ 和 $\rho$ 的绝对上界，从而在原题全部假设下得到所求统一和界，无需指定极化、基本群或纤维化。

## 阅读入口

* [论文稿 PDF](manuscript.pdf) 共 24 页，[TeX 源码](manuscript.tex) 与 PDF 对应提交 `9ebdbad`。首选连续全文。[证明提纲](proof.md) 另按依赖链接到分篇证明。
* [原题与查重](source.md) 固定官方、Comparator、旧单元和主要文献版本。本仓题面与官方 `a722fedb` 逐字节相同。Comparator 和旧输入的差异只在链接。
* [复核与版本](review.md) 记录各次检查的范围、条件、版本和文件指纹。当前稿未使用数值半丰沛性猜想、有限标记室假设或一般的外部全秩定理，也未给出有效常数或变形类型有限性。

## 中间 Betti 数

* [三维局部正性](positivity.md) 在没有纤维化光滑射影 flop 模型时，对任意大且 nef 的整除子给出非常一般点上 $\epsilon(H;x)\ge(H^3)^{1/3}/6$。
* [光滑对角线估计](diagonal.md) 专门化 OpenAI 的对角线方法。[中间 Betti 数](middle.md) 用一般变形、最高型 Hodge 子结构与纤维化情形合并得到 $b_3$ 界。旧单元已有假设 OpenAI 一般秩定理的条件推论，归属见该文开头。

## Picard 数

* [第二陈类](chern.md) 和[最小体积极化](selector.md) 给出适用于每个素曲面的统一估计，包括刚性素曲面。
* [两因子微分](product.md) 与[消失阶](multiplicity.md) 处理只在一侧占优的基分量。例外情形在 $X\times G$ 上切两次得 $q(k/m)^6\le C$。该步替换了首稿的局部平滑与根格论证，Picard 数部分独立于中间 Betti 数界。
* [伴随模型](adjoint.md) 通过几何泛纤维上的截面转移去掉单侧占优分量。[混合 Hodge 估计](mixed.md) 按剩余例外除子的曲面像分组求和。[最后一步](proof.md#the-error-and-the-fixed-intersection) 先固定拉伸参数再令秩增长，排除 $\rho\to\infty$。
