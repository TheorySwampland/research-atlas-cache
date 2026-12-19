# 磁点对的短距余项如何作用在一般外部场上

## 需要的输入

固定同一个三维临界 Ising 磁场极限和正平移荷定标。设 $\sigma,T,O_1,\ldots,O_n$ 是同一真空空间上的联合 Wightman 场。磁场的多项式真空域在整个空间中稠密。外部各场种类、次数和分量固定。记

$$
 P_r(e)=r^{2\Delta}\sigma(x+re/2)\sigma(x-re/2),\qquad
 b=-\frac{3\Delta}{8\pi C_T},\qquad
 B_r(e,f)=\frac{P_r(e)-P_r(f)}{r^3}-bT_{e\otimes e-f\otimes f}(x).
$$

以下把[条件投影路线](../20261219-stress-field-extension/fusion.md)末段所缺的识别分成两部分。前一部分是关于有序谱管的引理，后一部分明确使用分离欧氏片间的相容性。

* **中间带。** 在欧氏时间 $-s,t$ 切开，中心为零时，$s,t\ge d>0$。对纯磁外部词，严格时间序下的 $B_r(e,f)$ 有一个在原磁场空间上有界的夹心算子 $A_r(e,f;s,t)$ 实现。设其范数在两方向、两间隔和中心上一致趋零。所用输入可拆成[正间隔识别](../20261211-ising-c4-08-even-spectrum/operator.md#L21-L45)以及[固定间隔的差估计](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/7140766f883e8b91f0857799bc2ab284e5e277bc/research/stress-tensor-lean/output/StressTensor/IsingIII/OPE/Buffered/Main.lean)。外端仍处在间隔以外。这里的范数是原磁 Hilbert 空间上的算子范数，不能只给每对固定磁词的逐点数值极限。
* **换向。** 使用联合场在分离欧氏点上的连续 Schwinger 值，约定不同时间方向给同一组值，分量按 Wick 指标的旋转变换。这是从严格时间序推到全部分离点时所用的解析延拓输入。若只取单一谱管而尚未给出跨序相容性，则先保留该管内的结论。下文不把待证的 OPE 或外部场的共形变换律当作输入。

换向的解析依据见[联合局域场稿](../20261220-stress-local-ope/proof.md#L351-L410)。[小角度论证](tilt.md)给出只使用一次小推进和相邻交换的版本。它与下文的两次向量延拓处理不同的问题。

## 两次按向量延拓

先令所有点的时间投影严格互异，外点在两切口之外。把某个正时间切口以后的有序词 $R$ 看成 Hilbert 空间向量 $r_R$，切口以前的有序词 $L$ 给出 $\ell_L$。左侧取反序、伴随及时反射，内积对第二槽线性，含真空的空词予以保留。这里仅对正虚时有序点定义向量，实时间单点算子不需要存在。

**切口配对。** 把一整个词在任一相邻两点之间切开，有序管值恰为左右向量内积。对实时间紧支涂抹且左右均从真空出发，这就是伴随和共同域的恒等式。转到以切口为基准的坐标，左侧依次用切口至最近点的距离、其余向左的相邻差，右侧依次向右取差。两侧相邻差均有正的虚时间间隔。用平移谱投影插在中间，在紧谱上将跨切口的因子写成

$$
 e^{-(a+b)H}=e^{-aH}e^{-bH},\qquad a,b>0 .
$$

其余差变量用各自的谱管延拓。等价地，两个向量的内积对左侧反射共轭复变量和右侧复变量联合全纯，实边值是同一真空分布。两种表示在紧频上由各差变量的 Cauchy–Riemann 方程唯一。以严格正间隔给的指数衰减去掉紧频截断，即得切口配对。所需向量连续性同[阻尼点引理](../20261220-intrinsic-stress-uniqueness/proof.md#L29-L42)，对整段联合词使用相应二倍阶真空分布即可。把同一切口的剩余距离固定为正使左右向量都光滑。

**磁词总性。** 每一侧只用纯磁词就有稠密复线性张成。对每阶只取一块非空开有序盒也足够。如果一个向量对这些点值都正交，逐阶的全纯配对就在开全实片上消失，从而在连通有序管上消失。取实边值得它消去全部磁多项式真空向量。所用真空循环性指磁场在整个物理空间中循环。

**先右后左。** 写 $K(L,R)=\langle L\,B_r(e,f)\,R\rangle$。三项中点数不同，分别做切口配对再线性组合。固定所有几何参数和正的 $r$。

1. 固定纯磁词 $L$，在中间带**之后**切开。存在一个向量 $\lambda_L$ 使 $K(L,R)=\langle\lambda_L,r_R\rangle$ 对所有允许的 $R$ 成立。对纯磁 $R$，中间带识别给同一数为 $\langle A_r^*\ell_L,r_R\rangle$。右磁词总性给 $\lambda_L=A_r^*\ell_L$，于是可取任意右词。
2. 现在固定任意 $R$，在中间带**之前**切开。存在一个向量 $\rho_R$ 使 $K(L,R)=\langle\ell_L,\rho_R\rangle$ 对任意 $L$ 成立。对纯磁 $L$，第一步已经给出 $\langle\ell_L,A_r r_R\rangle$。左磁词总性给 $\rho_R=A_r r_R$。

因此

$$
 |K(L,R)|\le\|\ell_L\|\ \|A_r\|\ \|r_R\|.
$$

关键在于每次把中间带并入固定的一侧，变化侧的泛函已由一枚真正的 Hilbert 向量给出。这就避开了用磁多项式的普通范数逼近去控制任意无界外场乘积。这里既无需指定 $O_i$ 的能带上界，也不需要它们是初级场。上述两次延拓有[独立的内积空间引理](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/15c1504c7b003a150f7a165093d928febb83c3eb/research/stress-tensor-lean/output/StressTensor/IsingIII/OPE/Buffered/Extension.lean)。

## 恢复同刻方向和紧集一致性

对一个分离构形，把中心和各外点投影到一般位置的时间轴上。有限多个非零差向量仅排除有限个大圆，故能取投影两两互异。在该构形的小紧邻域内固定时间轴、外部次序及两条切口，使每段外部词和切口都留有共同正间隔。中心平移复原点。对充分小的 $r$，两枚磁点在所有方向都位于两切口之间。中心与外点移动时，两侧向量在紧参数集上连续，范数有共同有限上界，且与两磁方向和距离无关。

对给定 $r>0$ 先取两端时间不相同的稠密方向。上面的夹积界与方向无关。再用分离欧氏值的连续性，在固定 $r$ 下把同一界传给其余方向。这里不要求同一时间切口上两个锐时磁点的裸乘积是有界算子。对整个分离紧集取有限个这种邻域，间隔取最小，向量范数界取最大。坐标更换只在有限多个固定分量间作有界的线性变换。

对任意单位球面概率律 $\omega$，若 $\int f\otimes f\,d\omega(f)=I/3$，在上述一致界内对 $f$ 积分。由 $T$ 无迹，有

$$
 \frac{\left\langle\left(P_r(e)-\int P_r(f)\,d\omega(f)\right)\prod_i O_i\right\rangle}{r^3}
 \longrightarrow b\,\left\langle T_{e\otimes e}(x)\prod_i O_i\right\rangle .
$$

误差对所有这些 $\omega$ 同时一致。角向平均只在完成同刻方向的处理后使用，故也允许原子测度。

## 形式化边界

原磁 GNS 上的算子估计解决了中间带的大小。一般联合场已有[单切面内积](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/cd47b729dc10ccd78f758303ab983cc2137a649a/research/stress-tensor-lean/output/StressTensor/IsingIII/OPE/Buffered/Tube/Point.lean#L80)和[强边值](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/cd47b729dc10ccd78f758303ab983cc2137a649a/research/stress-tensor-lean/output/StressTensor/IsingIII/OPE/Buffered/Tube/Boundary.lean#L92)。要得到完整结论，还须在同一空间把它们与两侧磁点词的总性、同一阻尼型对纯磁词的 Wick 识别和跨排序相容性接在一起。一般局域场的[几何弱导数](ward.md)是另一项工作。
