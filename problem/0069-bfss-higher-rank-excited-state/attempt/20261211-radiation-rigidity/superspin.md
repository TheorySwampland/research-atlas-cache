# 精确正能 superspin 的统一能窗

[入口](ATTEMPT.md) · Lacia · atlas-69

取正能谱上的标准归一化超荷 $c_\alpha=Q_\alpha H^{-1/2}$，$\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}$。采用[超荷规范](derivative.md)，固定一个与全部超荷对易的颜色共轭提升。按 $\operatorname{Cl}_{16}(\mathbb C)$ 的矩阵代数分解，正能空间为 $\mathcal F\otimes\mathcal M$。其中 $\mathcal F=44\oplus84\oplus128$ 为活跃 Clifford 载体，$\mathcal M$ 上的剩余旋转称 superspin。$H$ 和共轭号都只作用于 $\mathcal M$。这里使用实际超荷的自伴闭包及平方。各归一化超荷可在正能的任意紧谱窗构造后拼合，群协变性和 Clifford 关系由共同物理核心及形式闭包得到。

令 $\kappa=(n,b,m,d)$ 是 superspin 标签，$\chi$ 是共轭号。对 $\mathcal H_{2,\rm phys}\otimes L^2(S^8)$ 取通常子旋转和球面旋转的联合 $\kappa$ 型。颜色共轭在此为球面反足乘一个固定号，取和[普通开放端](exclusion.md)相同的外快线提升。记 $H_2\otimes I$ 在这份限制的谱底为 $a^W_{\kappa,\chi}$。本节证明

$$
\begin{gathered}
[a^W_{\kappa,\chi},\infty)\cap(0,\infty)
\subset\sigma_{\rm ess}(H_3|_{\mathcal M_{\kappa,\chi}}),\\
\liminf_{n\to\infty}\frac{E-a^W_{\kappa,\chi}}{n^{2/3}}
\ \ge\ c_*=3\big(2(3/4)^{2/3}-2^{2/3}\big).
\tag{1}
\end{gathered}
$$

第二行针对真实点态序列。若 $m\to\infty$，常数仍可提高到 $\gamma_*=\frac32\,6^{1/3}$。第一行的谱底有限。下界对首行的量词与[普通角荷统一能窗](exclusion.md)相同。只用普通角荷本征场的估计，不把实际 superspin 空间当作对位置截断不变。

## 二分通道的 Clifford 因子

复用[旧稿的精确重耦合](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/low-rank-superspin-channel.md)，说明将它用于谱底的步骤。给定外径向动量 $p>0$，在球面方向 $\hat y$ 和子能量 $e$ 上，通道归一化超荷为

$$
\sqrt{\frac e{e+p^2/2}}\,a_\alpha+
\sqrt{\frac{p^2/2}{e+p^2/2}}\,b_\alpha(\hat y).
$$

$a$ 是归一化子超荷，$b$ 是外中心十六个标准 Clifford 生成元经 $\Gamma\cdot\hat y$ 变换，并按分次张量约定与 $a$ 反对易。$e>0$ 时两个 Clifford 系之间的旋转由 $\sum_\alpha a_\alpha b_\alpha$ 的指数实施，角度为 $e,p$ 的有界函数。它和旋转、共轭、子能量对易，把通道归一化超荷变为 $b$。子核上直接是 $b$。在球面上 $\Gamma\cdot\hat y\in SO(16)$ 有光滑等变的 $\operatorname{Spin}(16)$ 提升 $T(\hat y)$，因球面单连通，协变性由连通群消去二重覆盖的常号。$T(-\hat y)=(-1)^{\mathcal F}T(\hat y)$。两侧对 Clifford 共轭相同，只差整体号，用固定轴稳定群的唯一不变线检验即可。该线在 $44$ 中，是轴二次无迹张量。$T(\hat y)$ 保持该线，转轴至负轴的半转也保持它，宇称在其上为正。因此外费米宇称被吸收，余下共轭确为反足乘固定号。去掉活跃外 Clifford 后，重数上的旋转就是完整子普通旋转与球面旋转。

说明实际性。取该重数通道在 $a^W$ 的归一近似本征列，先在乘上任一单位活跃向量后，按上述酉映射还原为物理通道向量。它们的 $H_2$ 图误差保持，且在通道 superspin 中恰属 $\kappa,\chi$。以紧子支撑、光滑有限角列作图逼近。对每个固定向量，以[开放端](opening.md)的径向包络、实际外真空列 $J$ 外移。除 Hamiltonian 的图极限外，逐个超荷也有
$$
Q_\alpha J u_R =
 J\left(Q_{2,\alpha}+\tfrac p{\sqrt2} b_\alpha(\hat y)\right)u_R+o_{R\to\infty}(1),
$$
由[分离图 (5)](chart.md)及径向包络微分。令 $z=a^W+p^2/2>0$。对漏在零空间上的部分取归一化超荷为零，则任意近似本征场 $w$ 上有
$\|(c_\alpha-z^{-1/2}Q_\alpha)w\|\le z^{-1}\|(H-z)w\|$，用谱定理即见。通道侧同样成立。故归一化超荷以及它们的任意固定有限乘积均可转移。对乘积可先同时逼近有限个通道 Clifford 词作用后的输入，它们有相同图误差，因为通道归一化荷与 $H_2$ 对易。再用有界性逐步传递。群旋转和共轭本身由等变性精确传递。实际 superspin 旋转是普通旋转乘活跃旋转的逆，后者是至多十六阶 Clifford 词的连续有界组合。因此对紧群积分，也可将通道的 $\kappa,\chi$ 投影传至实际正能投影，范数差趋零。光滑图逼近及外移半径取对角列。投影前支撑逃逸，投影后仍弱收敛于零。由 Weyl 判据和 $p\downarrow0$ 得第一行。

## 第三行趋大

用[常数费米种子](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/superspin-parity-seed.md)配合[高斯密度试探](opening.md)。子规范单态的常数费米空间含权
$0,\ A=(2,1,1,1),\ B=(3,1,0,0),\ C=(3/2,1/2,1/2,1/2)$。核验方法是将一个颜色轴留作 $\mathcal F$，另两色的复极化给十六维旋量 $S$ 的外代数。色权零与色权一的差给规范单态特征
$\operatorname{ch}\mathcal F(\operatorname{ch}\Lambda^8 S-\operatorname{ch}\Lambda^7 S)$。在 2026-12-12 04:19 UTC 重新只读运行[原整数角色证书](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-higher-rank-excited-states/work/fermion-seed-character.py)，四种权的 Weyl 正负和分别为 $5845-5844,\ 482-481,\ 204-203,\ 1723-1722$。均为一。任一种常数种子都是色单态，故线性 Yukawa 的期望仍为零。

写 $[v]_t$ 为不小于 $v$、与整数 $t$ 同奇偶的最小整数。对子玻色最高权 $(l_1,l_2,l_3,0)$，以下各行把 $\max(l_2,b-\Delta)$ 向上取到 $l_2$ 的奇偶格作为 $l_1$。允许再增加任意偶数。下表列出其余参数。

| 条件 | 种子 | $l_2$ | $l_3$ | $\Delta$ |
| --- | --- | --- | --- | --- |
| 整权 $d>0$ | $A$ | $m-1$ | $[d-1]_{l_2}$ | $2$ |
| 整权 $d=0$ | $0$ | $m$ | $[0]_{l_2}$ | $0$ |
| 整权 $d=0$ | $B$ | $m-1$ | $[0]_{l_2}$ | $3$ |
| 半整权 | $C$ | $m-1/2$ | $[d-1/2]_{l_2}$ | $3/2$ |

子总普通型 $\mu$ 为上述两权相加。与 $\kappa$ 共有 $\operatorname{Spin}(8)$ 型 $(b,m,d,\delta)$，整权 $d>0$ 取 $\delta=1$，半整权取 $1/2$，整权 $d=0$ 取零。由[反足交换](opening.md)前两类各给两号。末类两行的 $\mu$ 末坐标为零，反足相对号为 $(-1)^{|\mu|_1+|\kappa|_1}$，由[同一张量反射检验](opening.md)；两个种子给相反符号。$l_1$ 的额外偶数增加不改变符号。

不增加首坐标时与目标三元组仅有有界位移，故
$a^W_{\kappa,\chi}\le F(b,m,d)+o(n^{2/3})$。
任一精确点态的完整活跃模块至少包含一个普通型 $\lambda$，其坐标与 $\kappa$ 相差有界，共轭号不变。由[第三行无界的嵌入窗](window.md)及有界荷移动的 $o(n^{2/3})$ 误差，得到 (1) 的加强版。

## 有界第三行

先取 $b\to\infty$，$m,d$ 固定。令
$P=\max(0,\lceil(m+d-2)/2\rceil)$。仅在 $d=0$、$m\ge2$ 为偶整数时，对错开饱和号的一支加一，记修改后的数为 $P_\chi^W$。本段给出
$$
a^W_{\kappa,\chi}\le 3(P_\chi^W)^{2/3} b^{2/3}+o_{m,d}(b^{2/3}).
\tag{2}
$$

使用[固定外方向的两角构造](bounded.md)，现在慢 Clifford 只剩一份 $\mathcal F$。仍取 $\nu=(b,m,d,\delta)$，$\delta$ 同上。令 $j=P_\chi^W$。

* 整权 $d\ge1$ 选慢型 $(1,1,1)$ 与第 $2j$ 层快型 $(m-1,d-1,0)$。
* 半整权 $d=1/2$ 选慢型 $(3/2,1/2,1/2)$ 与快型 $((m-3/2)_+,0,0)$。
* 半整权 $d\ge3/2$ 选同一慢型。$m>d$ 时快型为 $(m-3/2,d-1/2,0)$，$m=d$ 时为 $(m-1/2,d-1/2,0)$。
* $d=0$、$m=0$ 或奇数时，用有两种符号的慢七维矢量和快型 $((m-1)_+,0,0)$。
* $d=0$、$m\ge2$ 为偶数时，慢 $27$ 与快型 $(m-2,0,0)$ 给饱和号。另一号用慢七维矢量及快型 $(m-1,0,0)$。在 $2j=m$ 个玻色产生子中用一个平面标量补齐，取电荷交换对称或反对称的非零组合。两种矢量慢号保证可选所需共轭号。

每行慢快权的和均满足 $\nu$ 到 $\operatorname{Spin}(7)$ 的交错，且快权行和至多 $2j$。$\delta\ne0$ 时用反足配对。若饱和，快矢量对的相对号为正。饱和号与普通型
$\lambda_*=(n,b,m+2,d)$
在[有界第三行](bounded.md)中的饱和号完全相同。事实上此时均有 $d=0$，平面半转在目标分支上的号均为 $(-1)^{n+b}$；普通情形多一份慢 $27$，它的半转和宇称乘积为正。外快线提升是同一固定号。因而 $p_{\lambda_*,\chi}=P_\chi^W$，包括 $m=2$ 的错号。上段固定内方向的真实变分成本与[两角构造](bounded.md)相同，得 (2)。

若 $b$ 有界，只需有界的通道成本。整权用 $\delta=0,\ \sigma=(m,d,0)$。慢标量和足够多的单边量子可给这一型。若 $d=0$ 时还需另一号，可用慢矢量的两个符号和快型 $(m+1,0,0)$，作一次缩并得到 $(m,0,0)$，包括 $m=0$。为统一起见，$d>0$ 直接取 $\delta=1$ 和以上 $(1,1,1)$ 的构造，它给 $\sigma=(m,d,1)$，无需 $b>m$。半整权用慢旋量 $(1/2,1/2,1/2)$，与快型 $(m-1/2,d-1/2,0)$ 给 $\sigma=(m,d,1/2)$。这些选取给所有有限 $b$ 的两号，大小与 $n$ 无关。

最后当 $b\to\infty$ 且 $m,d$ 固定时，完整活跃模块一定含 $\lambda_*$。由 $44=\operatorname{Sym}^2_0(\mathbb R^9)$，两次张量矢量可以在第三行各添一格。按矢量权张量规则，两次总移动 $2e_3$ 只有这一条路径，每一步的目标占优时均出现。这也可由 Weyl 交错分子乘矢量权和证明，非零目标 $+e_3$ 对应的项无需反射，其他权移入同一严格主室点不可能。反对称二形式及标量均无 $2e_3$ 权，由最高权差必须是第二因子权即知该型在 $44$ 中。故 (2) 与[显式连通余量](exclusion.md)一起给 (1)。当 $b/n\to0$，使用任一普通型及 $a^W=o(n^{2/3})$ 即可，亦覆盖 $b$ 有界情形。

以上推导复用了[先前的 superspin 选型](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-positive-threshold-superspin-exclusion.md)。所增加的是实际本质谱内部统一正长度的排除以及全部第一行序列的共同常数。
