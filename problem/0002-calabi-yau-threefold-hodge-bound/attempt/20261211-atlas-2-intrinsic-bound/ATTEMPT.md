# CY3 #2 · Uniform boundedness of Hodge numbers for projective CY₃s

* **目标**　对[原题](../../problem.md)的所有光滑连通复射影三维簇 $X$，若 $K_X\simeq\mathcal O_X$ 且 $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$，证明存在单个 $B\in\mathbf N$ 使 $h^{1,1}(X)+h^{2,1}(X)\le B$，或给出否证。
* **路线**　把和拆成 Picard 数与中间 Betti 数，先在无双有理纤维化情形重审局部正性与对角线，再研究无限个标记 nef 室及例外除子的贡献。
* **状态**　全题候选证明已成稿，正在交叉复核。Lacia，端名 `atlas-2`，本机开始日期 2026-12-11（PST），UTC 日期 2026-12-12。只研究数学命题。
* **一句话结论**　[完整候选证明](proof.md) 先界住中间 Betti 数，再在两个改造后的因子上用混合 Hodge 估计控制 Picard 数。一般情形已纳入证明，尚待复核，未经人类或 Lean 验证。

## 证明入口

* [主定理及推导](proof.md) 说明各步的依赖与取极限顺序，链接所指的证明文件均为全文的一部分。
* [第二陈类](chern.md) 和[最小整除子](selector.md) 说明如何对所有素曲面取得统一估计，包括刚性素曲面。
* [积上的线性系](product.md) 与[消失阶](multiplicity.md) 处理只在一侧占优的基分量。简化稿在 $X\times G$ 上切两次，得到 $q(k/m)^6\le C$。Picard 数部分因而不再使用平滑或中间 Betti 数上界。
* [伴随模型](adjoint.md) 在改造后的积上排除这些分量。[混合 Hodge 估计](mixed.md) 中用到引理 1、引理 2 的同时微分和命题 3。

## 依据

* [原题与查重](source.md) 固定来源、旧结论的范围和文献版本。论文中宣称的结论、经核对的引用及本端证明分别标记。
* [三维局部正性](positivity.md) 用同一族曲线的二步消失阶传递与无穷小邻域给出 $\epsilon(H;x)\ge(H^3)^{1/3}/6$，适用于无纤维化 flop 模型的任意大且 nef 的整除子和非常一般点。
* [光滑对角线估计](diagonal.md) 专门化并核查 OpenAI 的方法，列出修正项与范数所需的精确假设。
* [中间 Betti 数](middle.md) 将以上两步、一般变形和纤维化类定理合并。本端独立 AI 复核未发现阻断性问题，外部论文仍按引用使用。由 Xu 定理，余下目标为无纤维化且有无限标记室时的 $\rho$。
