# CY3 #2 · Uniform boundedness of Hodge numbers for projective CY₃s

* **目标**　对[原题](../../problem.md)的所有光滑连通复射影三维簇 $X$，若 $K_X\simeq\mathcal O_X$ 且 $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$，证明存在单个 $B\in\mathbf N$ 使 $h^{1,1}(X)+h^{2,1}(X)\le B$，或给出否证。
* **路线**　把和拆成 Picard 数与中间 Betti 数，先在无双有理纤维化情形重审局部正性与对角线，再研究无限个标记 nef 室及例外除子的贡献。
* **状态**　研究中。Lacia，端名 `atlas-2`，本机开始日期 2026-12-11（PST），UTC 日期 2026-12-12。只研究数学命题。
* **一句话结论**　已写出不依赖一般秩定理的中间 Betti 数一致界证明，经独立 AI 复核，未作人工或 Lean 验证。全题仍缺无限标记室、无纤维化 flop 模型时的 Picard 界。

## 记录

* [原题与查重](source.md) 固定来源、旧结论的范围和文献版本。论文中宣称的结论、经核对的引用及本端证明分别标记。
* [三维局部正性](positivity.md) 用同一族曲线的二步消失阶传递与无穷小邻域给出 $\epsilon(H;x)\ge(H^3)^{1/3}/6$，适用于无纤维化 flop 模型的任意大且 nef 的整除子和非常一般点。
* [光滑对角线估计](diagonal.md) 专门化并核查 OpenAI 的方法，列出修正项与范数所需的精确假设。
* [中间 Betti 数](middle.md) 将以上两步、一般变形和纤维化类定理合并。本端独立 AI 复核未发现阻断性问题，外部论文仍按引用使用。由 Xu 定理，余下目标为无纤维化且有无限标记室时的 $\rho$。
