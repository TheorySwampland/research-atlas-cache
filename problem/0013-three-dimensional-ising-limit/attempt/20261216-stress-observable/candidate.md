# 另有独立证明路线的物理命题

本页只定位本机原稿。这里的“实际磁切线”指固定三维临界最近邻 Ising 模型在相应磁场归一化下取得的非零子列极限。下述命题保留原文的对象和前提。未经独立复核的手稿也列在这里。它们的证明需要 [主表](ATTEMPT.md#命题与依赖) 之外的材料。

## 应力能否生成整个偶部

[全偶重构](../20261211-ising-c4-03-even-channel/seam/even.md#定理) 和 [另一份恢复证明](../20261212-ising-trace-ward/recover.md#定理) 的主张是，在单条实际磁切线上，

$$
\overline{\operatorname{span}_{\mathbb{C}}
 \{T(f_1)\cdots T(f_n)\Omega:n\ge0\}}
=\mathcal{H}^{+},\qquad
\mathcal{T}(W)=\mathcal{W}(W)^{\mathbb{Z}_2}.
$$

左式用实时间测试的有限乘积，含真空，$\mathcal{H}^{+}$ 为全局翻号偶子空间。右式对每个楔形区域 $W$ 成立，应力代数由楔内应力测试闭包的有界极截断生成。这里的强处在于所有翻号偶的磁场态都可由应力多项式逼近。只由 [磁点对恢复应力](fusion.md) 会得到相反方向的包含。

同一组稿件还主张，两个实际磁切线的全部分离应力矩相同，就能恢复相同的归一磁场律。[两楔稿](../20261211-ising-c4-03-even-channel/seam/lift.md#定理) 指定了两枚有序楔，要求同一个保真空酉同时交织两者的偶代数，提升到全网后仅余整体翻号的选择。对象是整个偶代数或全阶数据，单独 $C_T$ 没有这样的结论。

两条证明用到 [第四片定位](../20261211-ising-c4-03-even-channel/seam/fourth.md) 及楔上的提升。第二条还用 [双端缩点](../20261212-ising-trace-ward/pair.md) 和 [局域投影](../20261212-ising-trace-ward/projection.md)。若已经固定唯一磁极限，最有独立内容的是单个理论内 $\mathcal{H}^{+}$ 和楔代数的等式。

## 实时间局域应力

[三维 Ising 结果索引][index] 指向 [实时间原稿](../20261211-ising-c4-08-even-spectrum/operator.md#结论)。其主张是原磁 Hilbert 空间上存在守恒的局域对称张量算子值温和分布，和磁场有全部联合 Wightman 真空函数，满足谱条件和 Poincaré 协变。在严格欧氏时间序处回到原来的分离核。对开菱形内的实测试，算子闭包从属于该区域代数。

这条结论用到 [欧氏局部点代表](../20261211-conformal-locality/local/point.md)、[锐时磁场](../20261211-ising-kac-fold/modular/energy.md) 和 [楔对偶](../20261211-ising-kac-fold/modular/wedge.md)。它与普通概率空间上的 [涨落发散](fluctuation.md) 相容。原稿未主张本质自伴性。若要把它接到固定一圈模板，需要识别两份欧氏应力的分离核。

## 应力以外的守恒流

[高自旋稿](../20261211-conformal-locality/escape/current.md#结论) 主张在磁径向空间的翻号偶部，对每个整数 $\ell\ge3$，不存在自旋 $\ell$、维数 $\ell+1$ 的非零初级态，普通张量和赝张量都在排除范围内。连同其列明的标量及自旋一排除，普通张量自旋 $\ell\ge2$、维数 $\ell+1$ 的态完全来自应力的 $\ell-2$ 阶最高自旋后裔。

原稿用到尺度律、$1/2<\Delta<3/4$、有限能级上的共形生成元、可微的分离展开和荷作用。磁指数区间已有 [独立的本机入口][exponent]。高自旋荷的排除还需该稿自己的论证，不能只由自旋二重数推出。其翻号偶限制不能省略。

## 不预设初级场的守恒张量唯一性

[单磁对定标稿](../20261212-ising-trace-ward/single.md#结论) 考察中心化、翻号偶、平移协变、中心反演偶、分离处守恒的对称张量 $S$。若同一外部磁场资料上的局部代表满足 [刚体稿](../20261212-ising-trace-ward/rigid.md) 的 $C r^{-3}$ 上界，对所有 $r>0$ 成立，则主张 $S=bT$ 于分离插入意义成立。若还在有号坐标置换下按张量变换，上界只需 $0<r\le1$。一次相对平移响应即固定 $b$。

这个结果无需假定 $S$ 是共形初级场，但有明确的局部代表增长条件。它可用于比较两份构造，不能把这个条件从陈述中删去。

## 逐格守恒为何不能给出平移荷

[有限矩阵命题](../20261212-ising-trace-ward/charge.md#模型及命题) 和 [原格应用](../20261212-ising-trace-ward/local.md#有限区域的平移检验) 给出另一路线。若平移协变有限程流的离散散度与固定接触盒外的**全部**自旋多项式配对都为零，则其相对平移响应为零。原稿允许模板与接触盒半径随宏观尺度 $R$ 增长到 $o(R)$，使用文中统一的前、后或中心差分。证明把流分解成常量、离散旋度和接触项。

这限制了逐格成立的精确恒等式。现有 [平移 Ward](charge.md) 只要求相应的连续极限，故没有冲突。

[index]: https://github.com/TheorySwampland/three-dimensional-ising/blob/main/result/RESULT.out.md#L8152
[exponent]: https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/unique-cft-lean/output/UniqueCFT/Model/Exponent.lean#L21
