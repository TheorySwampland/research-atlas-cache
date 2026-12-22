# 有限图中心化二次自旋量的全阶界

## 两份自旋与两份独立高斯

有限图取零场铁磁 Ising 自旋 $\sigma$，二点矩阵 $G$。给定任意实对称矩阵 $B$，令
$$
 Q_B=\sigma^\top B\sigma-\operatorname{Tr}(BG),\qquad
 A=G^{1/2}|B|G^{1/2}.
$$
这里 $|B|$ 对每个条目取绝对值。令 $u,v$ 为两份独立标准高斯向量。对每个整数 $m\ge1$，
$$
 E Q_B^{2m}\le 2^{2m} E (u^\top A v)^{2m}
       \le 2^{2m}((2m-1)!!)^2\|A\|_{\rm HS}^{2m}.                 \tag{1}
$$
而且当 $2|t|\|A\|_{\rm op}<1$ 时，
$$
  E e^{tQ_B}\le \det(I-4t^2 A^2)^{-1/2}.                         \tag{2}
$$
上界只用平方迹和算子范数就能控制。对角项对 $Q_B$ 没有贡献，取上界前可先置零。

为证，取独立同律 $\sigma'$，写
$$
 U=(\sigma+\sigma')/\sqrt2,\qquad V=(\sigma-\sigma')/\sqrt2,\qquad
 D=\{i:\sigma_i\ne \sigma'_i\}.
$$
以 $\sigma'$ 为条件平均中的积分变量，$Q_B=E[2U^\top B V\mid\sigma]$。给定 $D$，$U,V$ 分别在 $D^c,D$ 取 $\sqrt2$ 倍的独立自旋，图上只留各自内部的边，键强加倍。两份配对的 Hamilton 量之和在跨边上抵消，故 $D$ 的权正比于 $Z_{D^c}(2J) Z_D(2J)$，$Z$ 为自由零场配分函数。

这个权在站集上满足 FKG 格条件。确实把诱导图上的配分除以 $2^{|D|}$，就可在固定全图上用独立公平自旋作基准，只开启 $D$ 内部的键。按 GKS，归一对数配分对每键单调，任意两键混合导数非负。对两份站集，内部边集的交等于交集的内部边集，并包含在并集的内部边集中，故归一对数配分在站集上超模。恢复 $2^{|D|}$ 和改取补集都保持此性质。相同的分歧集分解可见[有号磁源稿][dup]。

对两组有重复也允许的 $2m$ 个标号 $I,J$，条件乘积矩 $E[U_I\mid D]$ 非负且随 $D$ 递减，$E[V_J\mid D]$ 非负且随 $D$ 递增。这里 $U_I$ 表示所有指定槽的乘积。标号落出相应区域时矩为零，其余情况由 GKS 增域比较。因此
$$
  0\le E[U_I V_J]\le E U_I\, E V_J .
$$
单独看 $U,V$，它们同律，矩各由协方差 $G$ 的高斯 Wick 和上盖。将 $U$ 的每条腿展开，独立两份自旋分别使用配对界，余下的和就是两份独立高斯同样相加后的 Wick 和。对 $V$ 用第二份自旋翻号即可。

于是对 $2U^\top B V$ 展开偶次幂后，可先逐条目取绝对值，再以两份相互独立的高斯替换 $U,V$。Jensen 给 (1) 的第一步。高斯两色分别配对，每条 $|B|$ 的两端属不同颜色，所以每个环至少含两条 $|B|$，长度 $2j$ 的环给 $\operatorname{Tr} A^{2j}\le\|A\|_{\rm HS}^{2j}$。这给第二步。$2U^\top B V$ 的分布关于零对称，指数的 Jensen 上界也只剩偶次幂。先对 $v$ 后对 $u$ 做高斯积分即得 (2)。

## 连续切线上的平方

取[近端幂融合](../higher/power-fusion.md)和[全阶磁块首项](../higher/odd-projection.md)所用的原临界模型。假设全尺度平方泡界成立，并在每个固定有界集内有无接触的协方差上盖 $K(x,y)\le C|x-y|^{-p}$，其中 $p<3/2$。方差归一场的任一切线记为 $X$。取 $\rho\in C_c^\infty$ 非负、积分一，写 $X_a(z)=X(a^{-3}\rho((\cdot-z)/a))$。对有界紧支连续 $b\ge0$ 记
$$
 V_a=\int b(z) E X_a(z)^2\,dz,\qquad
 Q_a=\int b(z)X_a(z)^2\,dz-V_a .
$$
存在 $t_0>0$ 使
$$
 \sup_{0<a\le1}E e^{t_0|Q_a|}<\infty,\qquad
 \|Q_a\|_{L^s}=O_s(a^{c_s})\quad(1\le s<\infty),                  \tag{3}
$$
其中 $c_s>0$。常数可选成只依赖统一幂界、融合参数、磨光核、支撑的大小和 $\|b\|_\infty$。

确实，先取固定 $a$ 及正权求积，把 $X_a$ 替换为实际有限图磁化。此时 $B$ 条目非负，$\operatorname{Tr} A^2$ 为带两份求积权的磨光二点平方和。取有限自由耗尽、场极限、求积极限，由固定平滑窗的矩收敛和连续性，(1) 传给 $Q_a$，其中
$$
 \|A\|_{\rm HS}^2\ \text{换成}\
   \iint b(z)b(w) [E X_a(z)X_a(w)]^2\,dz\,dw\le C_b.
$$
最后的上界由 $2p<3$ 和卷积 Jensen 给出。由偶矩级数和 $e^{|s|}\le2\cosh s$ 得第一式。[首零点稿 (7)](../field/first-zero.md)所用的平方协方差估计在这里给 $\|Q_a\|_2=O(a^c)$。具体地，两中心距离 $r\gtrsim a$ 时配对界多出因子 $(a/r)^\eta$，否则只用 $C a^{-2p}$。令 $0<\eta'<\min(\eta,3-2p)$ 后积分为 $O(a^{\eta'})$。再用第一式和插值即可。对任意固定实光滑紧支场 $h$，换到密度为 $e^{X(h)}/E e^{X(h)}$ 的概率律后，用 Hölder 可得同样结论，允许改变常数。所减的 $V_a$ 一直取零场均值。

两枚独立切线 $X,Y$ 还满足
$$
 \sup_{0<a\le1} E\bigg|\int b(z) X_a(z)Y_a(z)\,dz\bigg|^s<\infty
                       \qquad(1\le s<\infty).                         \tag{4}
$$
在零场下只需两份独立的 Wick 和。加权协方差核分别记作 $C_X,C_Y$，例如 $C_X(z,w)=\sqrt{b(z)b(w)} E X_a(z)X_a(w)$。每个偶环的绝对贡献由相应 Hilbert–Schmidt 范数之积上盖。再用 Hölder 可对每层作固定外场倾斜。

[dup]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/signed-source-extremum.md
