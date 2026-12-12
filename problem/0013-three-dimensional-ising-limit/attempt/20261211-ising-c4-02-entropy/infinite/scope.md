# 原子排除的逐切线与翻号范围

ising-02，Lacia，2026-12-12。核对[原子排除](exclude.md)所用的实际三维最近邻、单位耦合、精确临界、零场、无限体积自由态磁切线。下文短号为本机所读文件的 Git blob 前十二位。只检查从所引候选命题到本组推导的范围与接口，未重新证明从原格起的全部输入。

## 所用空间

取任一指定实际切线 $X$，物理空间取锐时面 $L^2(\pi_X)$ 的**全空间**。磁场及应力都在此重建。光线剖面、抛物线及其内部位置概率用 08 的[增广楔交网 (1)][net] 8209a5e5bc59，未把所有较小区域的两套局域代数认同。实时间应力按[实时间算子][stress] f0ebc07f1990，闭包从属于相应楔交。翻号算子固定真空与时空作用，保持每个楔代数及其相应半侧包含，所以也与模平移、截锥与其谱演算交换。以下先在全空间工作，最后限制到任一翻号扇区。单磁插入期间必须允许切换扇区，不能仅取偶网压缩。

## 逐条输入

* [整面探测器](plane.md)采用 t16w [自由壁严格幂 (1)][arm] 2288bc3ba866、[单块 (3)–(4)][score] cd2da1de8669、[有界探测器 (3)][detector] d8db493425ae。原格端 t16v [实背景赔率 (3)][odds] 2cfa8cc5bc79、[半盒约定 (1)][surface] 99b9300f147c、[锐时面 (7)][sharp] 6c9d0da14851、[片迹 (2)][piece] 01a57bbb6e68。各条件均值为给定原格自旋后再作极限，允许任意另一面柱函数。没有奇偶限制。双孔时要先把所用两处半盒底面的零层站全给齐，随后才送自由图到全格。半盒侧壁以后可任意绕行，已由端点条件化封住。
* [有限轨道窗 (1)–(4)][ward] 49d4cf4c64b1 在有限中心标签的全空间给出线性剖面、真空三列的质量谱累积上盖及余弦列的同门槛谱支撑。剖面及概率已在该稿末节搬回任意指定 $X$。[逐切线二重对易子 (1)][local] f25a21585155 和[真实二阶矩 (1)][orbit] 39dc20aac097 亦在全空间。参考余弦列 $J_c$ 具体用 08 [截锥 (5)–(7)][cap] a57778a6c3fa 的 $j=0$ 列。$J_c$ 是偶真空腿；其余弦支撑用来证明零面应力的真空腿。把点型送至两槽时用全楔循环性，不要求奇测试的真空波落在这列。
* [零面交换](slab.md)的关键异带上盖用 t16w [薄层 (2)–(5)][thin] 227c7240c859。05 [锐时应力等式 (3)][limit] c470db528173 的两槽是任一实际切线的完整 $\operatorname{Dom}\sqrt D$，另用该端[势的高度积分 (7)–(8)][potential] 60d8adc37bfb。这里只调用闭梯度 $D_{\rm grad}^*D_{\rm grad}=D$ 及式中型界，不取额外的标记半群交织。大法向带的另一槽允许 $a\le A/4$，论证重走 [薄层 (2)][thin] 的有限轴读数，未直接把固定输入能量 $L$ 的常数当成一致常数。t16w [磁点 (1)–(5)][magnet] 848ace860b8c 的晚楔图论证两槽均无奇偶限制。锐时网与楔的底稿为 t16x [能量与网][energy] 6df29cc14008、[楔对偶][wedge] b5f698938c38。
* [闭值域](range.md)和[零壳](shift.md)的普通角使用 07 [角频尾 (1)–(2)][angle] 027ba1cd415c、[逃逸荷 (1)][tail] 1799031cd907、[普通角 (1)–(5)][ordinary] b457239c5850。这些稿中为一般输入，前件是同一完整网的光线公式、能量图及剖面速度。额外 $s$ 的 $L^2$ 空间在序列极限**前**加入，只把各物理算子张量恒等，不把依赖目标编号的任意外部算子当作局域列。普通角则在序列空间形成**后**加入。只有固定角平均及能带夹取用于普通角的约化；原始角向量没有逐角投影到普通角空间。

## 整光线公式的两端

08 [通量 (1)][flux] 363d7544ad5b 允许右、左楔内任意有界 Hermitian 紧局域元先作小的 Poincaré 磨光。取其中任意一对 $A,C$，在法向小区间和小角片有共同余量。按 08 [全光线段 (2)][causal] f946d3e9d223 的正负阶跃分拆，$T_{nn}$ 移过分开的局域元，右端为通量式加整线真空项。后者经角平均在转移支撑完全类空时为零。左端纵截断按该稿 Jacobian $|q|/\sqrt2$ 在横频离零片给 Schwartz 收敛。有限中心窗的真空加权上盖由[有限轨道窗][ward]取代不变概率上盖，紧角和法窗不变。这一步只用该稿将角平均写为应力测试的部分，不用针对三张量真空行的色散延拓。

角平均后所得等式在两端平移图中连续。按 07 [任意输入说明][all] ace32825887e，稍小楔片的有界元真空波复张成稠密，紧支平移卷积先给任意固定图的逼近，再撤小卷积。因而 07 [角频尾 (2)][angle] 的平均公式对全部能带输入输出成立。有限中心窗可以在输入上乘任意有界标签，故可数稠密测试给出几乎处处纤维上的同一公式。用平移、横窗和法窗的连续性扩到全部这些测试，再按单位换元选一枚这样的纤维搬回 $X$。对一般紧法窗用小片平移，Schwartz 法窗用图连续性和横频离零时的换元取极限。这里没有先假设单条质量谱有密度。

07 [窄角读数][ray] 80e60540cabe、[粒子动量][particle] 91a4f69cdbee 只需上述全空间剖面和同向动量变换。t16w [对数稿][log] 84cfe53cc34f、[一次对数 (1)–(2)][threshold] 6680dcbcfdd1 的局域源近似取任意小菱形内的有界元，能量成本一律在磁 Hilbert 空间上。该稿提示若前件只在偶空间成立应取同一扇区；这里已在前一段按两端扩到全空间。[一次对数][threshold]只用角公式和相位换轴，不依赖普通角消去的结论。因而本组证明可不调用 07 原先普通角消去来排除原子。

## 两份代表与单条尺度

[双代表 (5)–(13)][pair] 52af5bbc7bcb 原文在不变平均中陈述。当前所用版本另见[复核][audit] 47f301e3b880、[整抛物线 (3)–(5)][annulus] ad507f903df1。08 [法向积分][normal] 98b61d8ef5b8、[移位壳 (3)][shell] b18ef61c1084 同样保留有限中心窗。这里只需[剪切波 (4)–(5)](pole.md#保留窄窗的双代表等式)的局部流等式和[横窗压缩 (4)–(7)](compression.md#两种平移的共同误差)，不用 08 的位置纯奇异性。08 [图稠密证明][dense] 3124fb6e9367 的额外扇区限制用于其高频小量，本组只用局部有界元先小平移磨光再推进入 Gaussian 卷积的稠密性。该论证使用全楔真空循环，任意固定 Poincaré 光滑测试的 Gaussian 卷积在每个固定平移图中随宽度趋零而返回原向量。

说明[剪切波 (5)](pole.md#保留窄窗的双代表等式)为何可先对单条 $X$ 使用。通量式按上一节得到，所需真空半线向量由 $T_{vv}$ 的 $b^2$ 与阶跃 Fourier 的 $1/b$ 在 $b=0$ 相消。原始分离稿 (6)、(11) 所需的真空上盖只在正质量上积分迅降界。若上盖是 $C(1+M/L)^{-N}$，用 $\rho([0,\ell])\le C\ell$ 在 $[0,L]$ 及后续二幂段求和，费用正是 $O(L)$。固定次数非负质量幂吸入迅降。在 $a,k,M$ 的相反标架上，[剪切波 (4)](pole.md#保留窄窗的双代表等式)的偏振商一致有界，$\partial_q$ 对该商的 $C/(m+|q|)$ 上盖由外面的 $q^2$ 支付。只在这几步用质量谱，没有以质量密度作乘法逆。其余是指定楔的 Tomita 关系、固定偏振、物理谱积分及 Gaussian 磨光。

亦可从有限中心版本搬回关键等式。令 $c=e^t,\ 0<t<1$，$V_c$ 为由 $X_t$ 到 $X$ 的单位酉。取 $x_t=V_c^* x$，原点推进卷积随之搬运。原测试在 $X_t$ 中的坐标缩为原来的 $1/c$，余量有共同正下界。将[剪切波稿](pole.md)的窗改为
$$
    g_t(y)=g(cy),\qquad \rho_t(u)=c^{-1}\rho(cu),\qquad
    \chi_t(a)=\chi(a/c),\qquad \theta_t(v)=\theta(cv).
$$
因 $\widehat{\rho_t''}(a)=\widehat{\rho''}(a/c)$，且 $H_{g_t(\cdot/h)}$ 被送至 $c H_{g(\cdot/h)}$，该稿的 $F_h$ 变为 $c F_h$。在真空振幅上 $q_t=cq,\ m_t=cm,\ \psi_t(ca)=c^{-1}\psi(a)$，横窗变换多 $c^{-1}$，阶跃乘子 $m_{0,t}(cb)=m_0(b)$。偏振商不变，故 (4) 的标量振幅不变。测度 $dk_t\,d\rho_{i,X_t}(M_t)$ 在换元后多 $c^2$，即真空波经酉送回多 $c$。代表差本身为同一算子。因 $1<c<e$，原局域余量、有限阶半范数、Gevrey 常数和光滑选择一致，允许把这些连续变化的窗按简单表逼近，所需质量积分仍可直接按共同的迅降上盖在中心取 (3)。因此该稿 (5) 的误差平方在中心积分恰为单条误差平方乘 $\int_0^1 e^{2t}dt$。这不是从任意一份无速率的几乎处处极限推出指定纤维的速率。

其后本端[固定类空窗][fixed] bd43c6d75838、[纵核][long] da83521b8d8e、[平滑限制][trace] ef6ffc50e1a9 对每条 $X$ 的使用只剩真实平移、应力能量图、纵核 Jacobian 与共同窄角上盖。这几页的坐标均保留物理重数，不先压到三偏振输出。

## 保留中心时的对角选列

若前段的带速率估计仍只按有限中心使用，可取以下独立退路。反设一枚 $X$ 有非零原子，按[单位换元 (2)][ward]，在相邻长度一的中心窗中每纤维都有非零原子。用可数测试表选择一份有共同能带及横窗的源截面，在正测度中心上有正取样；也可直接将固定源沿单位酉搬运。先取[降频 (2)](descent.md#对数尺度的一枚可和事件)的 $e_j$ 对中心积分。由正性仍有 $\sum_{j\ge2}\int e_j/\log j<\infty$，有限多个表可相加。故对每张固定有限表可沿无穷多项令 $j\int e_j$ 任意小。

先取第 $n$ 批有限表，使 $K_n$ 充分大，令[平滑限制 (2)][trace]与[纵核零壳 (5)](shift.md#在旋转轴上读源的权重)所需的中心积分平方误差的上极限各小于 $2^{-n}$ 乘该批表长的倒数。再取足够大的 $j_n$，使这些误差在实际序号处至多加倍，且 $j_n K_n\int e_{j_n}$ 的有限和小于 $2^{-n}$。$K_n$ 先固定，故另可要求 $\sqrt{K_n j_n}\delta_{j_n}^{1-\beta}<2^{-n}$ 等所有固定逆幂误差。按 Fubini 及可数表得到共同满测的中心。选择其中正取样的一枚，**从这一步起**取单纤维序列空间及其收敛目标子列。按[截面估计](section.md)和固定窗上的测试稠密性延拓，不在带有任意变化中心的表示上假定单一真空中心。这样得到的排除与最初 $X$ 有原子矛盾。

## 复核接口

* t16w、05 的接口为[薄层 (2)][thin]的高频去势和本端[零面型 (3)](slab.md#涂抹零面型)的异带放宽。所用的 $a$ 阶严格小于 $1/2$，若只知等于 $1/2$，高带求和不够。
* 07 的接口为[普通角][ordinary]在额外外标记 $s$ 先放大后的约化与凸性，以及 [完整局域逼近 (7)][bridge] 490839e36442 所需的局部正规性。[入射截面](incident.md)耗尽端点使用该端 [全空间无零壳][free] 7bcef68ff2bf、[局部正规][rep] 40861a7c6037、[直线真空唯一][ground] dd6c0d80b6c0 和[真空中心支撑][singular] 8c9cd23997c1，只在选取 $Y_j\to Y$ 后使用。
* 08 的接口为[全光线][causal]角平均及[移位壳][shell]偏振规范。特别是 $T_{vv}$ 的余弦列与换成固定 $a$ 轴后的偏振是两个不同的适配标架。
* [末步](exclude.md)另用 07 [磁字][word] 446906167828、[从属][affil] 60f6049a0727 和[剪切][shear] 2a133058a61e。复核重点为 $N$ 一阶图反对偶的半轴延拓和有界截断的二次上盖；没有假定第一次矩算子存在。

[net]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[arm]: ../../20261211-conformal-locality/surface/arm.md
[score]: ../../20261211-conformal-locality/horizon/score.md
[detector]: ../../20261211-conformal-locality/horizon/detector.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[surface]: ../../20261211-tangent-uniqueness/harnack/surface.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[ward]: ../balance/ward.md
[local]: ../review/local.md
[orbit]: ../review/orbit.md
[thin]: ../../20261211-conformal-locality/light/slab.md
[limit]: ../../20261211-ising-c4-05/boost/limit.md
[potential]: ../../20261211-ising-c4-05/boost/potential.md
[magnet]: ../../20261211-conformal-locality/shellflux/point.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[flux]: ../../20261211-ising-c4-08-even-spectrum/ward/flux.md
[causal]: ../../20261211-ising-c4-08-even-spectrum/ward/causal.md
[all]: ../../20261211-ising-c4-07-radial-comparison/global/angle.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/massless/tail.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[ray]: ../../20261211-ising-c4-07-radial-comparison/massless/ray.md
[particle]: ../../20261211-ising-c4-07-radial-comparison/massless/particle.md
[log]: ../../20261211-conformal-locality/horizon/logarithm.md
[threshold]: ../../20261211-conformal-locality/horizon/threshold.md
[pair]: ../audit/disjoint.md
[audit]: ../review/pair.md
[annulus]: ../pencil/annulus.md
[normal]: ../../20261211-ising-c4-08-even-spectrum/normal/local.md
[shell]: ../../20261211-ising-c4-08-even-spectrum/pencil/shell.md
[dense]: ../../20261211-ising-c4-08-even-spectrum/pencil/vanish.md
[fixed]: ../circle/spacelike.md
[long]: ../circle/longitudinal.md
[trace]: ../circle/trace.md
[cap]: ../../20261211-ising-c4-08-even-spectrum/parabola.md
[bridge]: ../../20261211-ising-c4-07-radial-comparison/commutator/bridge.md
[free]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[rep]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
[singular]: ../../20261211-ising-c4-07-radial-comparison/massless/singular.md
[word]: ../../20261211-ising-c4-07-radial-comparison/massless/word.md
[affil]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[shear]: ../../20261211-ising-c4-07-radial-comparison/massless/shear.md
