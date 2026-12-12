# 三维零面上的推进荷与能流

本目录属于 ising-c4-08。结论均为**候选推导**，以上游的 [operator](../operator.md)、[net](../net.md)、[average](../average.md)、[parabola](../parabola.md)、t13t 的[平移接触式](../../20261211-conformal-locality/stress/contact.md)和 t13v 的[实时间网](../../20261211-ising-kac-fold/modular/energy.md)等成立为条件。全程可用任意伸缩不变概率。尺度协变只在直积分上的应力及相应真空矩中使用。没有将不同纤维的磁场单位或尺度指数认作相同。

## 基本链条

* [algebra (1)–(6)](algebra.md) 先将开区的实空间取为内菱形楔交代数的自伴真空闭包。楔不变，截锥比较适用于新空间。其 $h$ 贯穿本文。未把原 [net](../net.md) 对一般开区的闭实张成当成代数。
* [charge (1)–(6)](charge.md) 从欧氏单磁插槽的平移接触式得到锐时推进荷和有界对楔混合公式。只取时间分布的伴随配对。
* [flux (1)–(8)](flux.md) 对有界光滑剖面证明线性和应力流公式，法向面误差 $O_R(\delta^{3/4})$，远盖 $O_g(R^{-1})$。[measure (1)–(2)](measure.md) 得交换正算子值测度、一阶矩零及 $\kappa\le h$。这已够 [cut (1)](../cut.md)。
* [causal](causal.md) 以类时输出、非零横向传递作因果限制，保留法向测试。[dispersion (1)–(4)](dispersion.md) 给 [detector (4)](../detector.md) 两条交换式，允许沿任一横轴的多项式减项。

上述链条借用 [OpenAI 四维稿第 2–4 节](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections) 的模包含、变分和因果色散方法。链接固定于本轮核对的源码。三维质量测度是 $dM$，输出取标量和自旋二行，按本目录各式另作计算。特别是 $\chi_{\rm reg}=8r^3(rt-Nw)/(N^2+r^2)$ 可直接在全部输入质量上使用。

## 额外结论

* [domain (1)–(7)](domain.md) 给紧局域推进光滑向量的抛物线幂域和差的法向半阶界。[moment (1)–(2)](moment.md) 只取该页 (3)，得横向绝对二阶矩。
* 若再使用 [screen (5)](../screen.md) 的严格偶投影指数 $p'>1$，[cap (1)–(7)](cap.md) 和 [equality (1)–(3)](equality.md) 给 $Q=Q_*$、$h=\kappa$。关键是输入法向和零向带 $A,B$ 上的权 $(1+B)^{1/2-N}(B/A)^{1/4}$ 可和，而输出能量带 $J$ 上用固定向量半阶尾和转动角窗。没有要求 $h$ 保持质量。
* [profile (1)–(4)](profile.md) 因而给二次增长的连续有符号剖面的代数及对偶公式，凸剖面可用外楔交，菱形可用各方向截锥的代数交。

## 二阶饱和与一阶输运

* [semigroup](semigroup.md) 给两个对易非负生成元有序时的包含结论。[saturation](saturation.md) 用 02 的二阶型与薄层耗尽消去 $R_g$，得到有界剖面的二阶速度等号。[radial](radial.md) 延至二次剖面，保留径向一阶型。
* [pencil](pencil.md) 给实参数自伴逼近、全纯收缩和交叉式。[transport](transport.md) 证明虚参数的剖面输运估计，[edge](edge.md) 给实参数在推进谱缓增部分的交织。尚未得到实参数的完整酉极限。

## 真长度联络

* [connection](connection.md) 给开半轴的闭质量型分解、角向联络及精确递推。[cyclic](cyclic.md) 证明泄漏方向的乘子循环压缩和三阶矩障碍。未证联络在垂直方向消失。
* [trace](trace.md) 在 $Cd=0$ 且联络从角型域有界到角空间时给出径向约化及余项的质量平方域。[lift](lift.md) 用角梯度作三半阶变换的加权收缩，[gain](gain.md) 将 $2.53$ 阶矩提升到三阶矩。若已知联络和角算子强对易，[helicity 排除稿](../helicity/exclude.md) 有更直接的联合谱排除。
* [lower](lower.md) 仅用低阶范数式与径向支撑，在任意联络时给 $B$ 相对于 $\|d\|^2$ 的对数下界。尚未消去该损失。

## 核验范围

公式号、Wick 号、标架换基、两跳的共同 Jacobian、半阶型域、三维质量端点和远盖各次求和已作本轮自查。标架换基和正则化另作有限数值点检。未独立复证全部上游，也没有形式化。基本链条不使用额外结论。未得偏振曲线的 $F_2+G_2=0$，亦未证明 Comparator C。
