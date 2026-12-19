# 从正时间间隔上的配对识别应力

* **目标**　把[内禀应力唯一性](../20261220-intrinsic-stress-uniqueness/ATTEMPT.md)接到同一磁场极限的径向应力上，说明候选张量所需的物理假设，并检查原磁场网中应力的存在性。
* **路线**　用带固定虚时间间隔的磁点组检测局域向量。用同一组磁点配对识别实时间共形变换，再在磁多项式图核上搬运无界涂抹。
* **状态**　以下是对已有证明稿的复核和补推。每条推导保留所列手稿输入。自旋二的[实际径向检测](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/RadialSpin/Intrinsic/Main.lean#L40)和[局部算子唯一性](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/82f5e38132cb656009c692363324970788c9c1e6/research/stress-tensor-lean/output/StressTensor/IsingIII/FieldIdentity/Uniqueness.lean#L35)已有 Lean 证明。一般外场、高自旋局域场及全部偶观测量的结论分别核对。
* **一句话结论**　在所列输入下，一般候选场的唯一性可直接归约到无翻号与反射限制的径向唯一性。局部从属和双锥生成分别只需应力的楔从属和楔生成，二者有不同的上游。

## 阅读顺序

1. [一般局域场到径向态](uniqueness.md)区分存在性、唯一性和归一化，并列出两处原稿可补明的细节。
2. [同一酉下的原磁场网](cone.md)说明从一个楔到一个双锥只需纯磁及单应力混合协变。
3. [两次沿正时间间隔延拓](pair.md)把磁场夹心算子的范数估计传给任意联合场的分离配对，单列跨时间序所用的输入。
4. [小角度换轴](tilt.md)用相邻槽的偏边值逐对处理等时点，说明有限覆盖时如何保持角度不依赖磁点间距。
5. [局部荷与图核](ward.md)补充含导场的多槽归纳，区分弱导数、有限变换以及在指定域上取闭包三个结论。
6. [高自旋初级场](current.md)用单槽初级协变直接构造球心态，由偏心球配对证明初级性，再把径向排除传回局域场。
