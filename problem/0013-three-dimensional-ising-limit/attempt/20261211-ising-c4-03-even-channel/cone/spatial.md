# 局域纵动量与全局交换子代数的正规乘积表示

ising-max-03，Lacia。题定三维最近邻临界零场无限自由态的一列实际磁切线 $X_i\to X$。用[联合密度 (1)–(9)](matrix.md)、t16w [局域纵荷 (1)–(5)][local]、[表示余量 (1)–(5)][residual]、[慢纵窗 (1)][slow]及 07 [应力局域逼近][aff]的候选前提。$2ab=k^2+M^2$。

## 结论

在 t16w 两楔支撑 $\mathcal T=P\mathcal T_n$ 上令 $\mathfrak B_{\rm all}=\pi(\mathfrak A_X)''|_{\mathcal T}$，$p=\mathbf1_{\{b>0\}}\in\mathfrak B_{\rm all}$。取正 $b$ 部分
$$
        \mathcal H=\mathbf1_{\{b>0\}}P\mathcal T_n,\qquad
        \mathfrak B=p\mathfrak B_{\rm all}p,\qquad
        \mathcal C=(\mathfrak B\vee W^*(a))' .
$$
这里 $W^*(a)$ 表真实法向平移的 von Neumann 代数，$a=a_0+A$。$b,k,a_0$ 从属于 $\mathfrak B$。$a$ 不预设从属，故 $\mathcal C=\mathfrak B'\cap W^*(A)'$。则
$$
    \boxed{\qquad
       L^\infty(\mathbb R_+,db)\ \overline\otimes\ \mathcal C
                     \longrightarrow B(\mathcal H),\qquad
                     f\otimes X\longmapsto f(b)X
        \quad\text{延拓为正规含幺星表示}.
       \qquad}                                                     \tag{1}
$$
不主张忠实。特别地，每个 $v,w\in\mathcal H$ 都有
$D_{v,w}\in L^1(db;\mathcal C_*)$，且
$$
 \boxed{\begin{aligned}
       \langle v,f(b)X w\rangle &=\int f(p)D_{v,w}(p)(X)\,dp,\\
       \lim_{|t|\to\infty}\sup_{\|X\|\le1,\ X\in\mathcal C}
                 |\langle v,b^{it}Xw\rangle|&=0 .
 \end{aligned}}                                                     \tag{2}
$$
后一条允许 $X$ 随 $t$ 改变。亦可把 $p^{it}$ 换成任一在 $L^\infty(db)$ 上弱星趋零的一致有界列。

## 固定能带

限 $a\le H,\ d\le b\le H$，$0<d<H<\infty$。该空间约化 $\mathcal C$。取 $0\le g\le1$ 横向光滑紧窗。对实光滑紧支 $h$，将
$$
                  T_{vv}(\delta_0(u) h(v_{\rm lab})g(y))
$$
按原列在该带上压缩，使用 t16w 慢纵窗的有界带间型。记压缩为 $T(h)$，用稍宽原带取代表，与选择无关。固定窗的光滑连续性、平移协变和慢窗正型误差正给联合密度稿 (1) 的相应条件。

每个 $T(h)$ 与 $\mathcal C$ 对易。具体先在 $u$ 上作固定光滑紧支近似单位，所成应力按 07 两端图逼近用局域列有界元在任意有限多个固定带向量上逼近，取共同时间小磨光以保持能量紧性。这些局域元在 $\mathcal H$ 上给出 $\mathfrak B$ 的压缩作用。此处去掉 $b=0$ 后未要求 $\mathcal H$ 约化局域网。每个上述有界元先在 $\mathcal T$ 上作用，再取 $p$ 压缩，最后取共同能带。能带投影在 $\mathfrak B\vee W^*(a)$ 内，所以仍与 $\mathcal C$ 对易。撤掉 $u$ 窗可直接在两槽限带后用平移连续性和固定的点型上盖。于是 $T(h)$ 在 $\mathcal C'$ 的压缩中。没有把 $p\pi(\cdot)p$ 当作原局域网的一份星表示。

给定带内单位 $v$，由 $b=b^0$ 先放大横窗，再送固定纵窗尺度至无穷，给出联合密度稿 (2)。其余输入已满足。按该稿 (3) 得 $D_{v,v}$，对被压缩的 $\mathcal C$ 用限制映射拉回即为 $\mathcal C_*$ 中的密度，极化给两槽。

## 正规性

带内的 $D_{v,w}$ 定义空间张量积上的正规泛函，确实 Bochner 一次范数中可以有限个矩形简单函数逼近。正对角给正泛函，范数为 $\|v\|^2$。唯一性由代数张量积的超弱稠密性。不同能带相容。对任一固定的空间张量积元 $Z$，这些泛函作用于 $Z$ 给带并上的双线性型（第一槽反线性），当 $0\le Z\le1$ 时被恒等型上盖，故扩张为 $\mathcal H$ 上的有界正算子。按线性得有界正规映射，正规性也可先在带并上读被上盖的单调网，再以范数逼近任一向量。它在代数张量积上是星表示，由两槽各自的超弱连续性，乘法恒等式先后放开两因子，得到 (1)。全空间的向量泛函按带内向量逼近，正规泛函的范数等于相应密度的一次范数（对简单密度在各片分别取近极大元即可），故得 (2) 首行。对简单密度先作标量弱星极限，余项按一次范数控制，即得次行。

## 交换标签的条件分布

例如 t16w [角标放大 (4)][label]（`527d1023`）的压缩给值在 $\mathcal C$ 的正算子值概率测度 $\mathcal E(dq)$。由 (2)，向量态下 $(b,q)$ 的联合概率对 $db$ 乘 $q$ 的边际绝对连续。为说明参照测度，$D_{v,v}(p)$ 几乎处处取值在一可分子集中，因此这些正泛函所给的有限 $q$ 测度也在总变差下本质可分。取一份正系数可求和的可数稠密族混合使之全受支配，先用此测度和 $db$ 写出联合密度，再剔除边际密度为零的部分即可。这里仅对标准 Borel 标签陈述。即便压缩的 $\mathcal E$ 没有乘法性，结论仍成立。

**适用边界。** (1) 给纵动量与 $\mathcal C$ 的乘积正规性。没有证明任意局域网表示对真空全局正规，也没有把全部 $\mathfrak B'$ 放入 (1)。若先取同时约化相关作用的 $A=0$ 部分，该处 $a=a_0$ 从属，才可直接用相应的全局交换子代数。

[local]: ../../20261211-conformal-locality/midpoint/local.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md
[slow]: ../../20261211-conformal-locality/horizon/slow.md
[aff]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[label]: ../../20261211-conformal-locality/marginal/label.md
