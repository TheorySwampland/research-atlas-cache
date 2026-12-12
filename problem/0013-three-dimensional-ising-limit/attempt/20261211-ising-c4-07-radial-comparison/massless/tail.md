# 逃到横向无穷的光向动量与全部局域元对易

采用[能量紧序列空间](leak.md#能量有界序列中的实现)，先固定一个零轴 $n$，不作角平均。原来的各张网要求有[有界剖面模平移 (1)–(3)][wedge]和[饱和 (1)][sat]，逐切线的输入见 [02 有限轨道][finite] 及[局部稿][local]。本页**不需要**真空放大或应力矩阵元压缩的前件。

以 $a,b,k$ 表能量紧序列空间 $\mathcal L$ 上的法向、光向和横向平移生成元。$H'_f$ 是把序列中的各份光线荷传到此空间的算子。取 $0\le f\le1$ 光滑紧支，在零附近为一，沿两条半轴单调不增，置 $f_R(y)=f(y/R)$。按 $b$ 紧带定义
$$
       Q_n=\mathrm{s}\!-\!\lim_{R\to\infty}H'_{f_R},\qquad
       D_n^{\rm far}=b-Q_n .
$$
共同谱上这是[平方读数稿](diagonal.md)中 $\mu'$ 的总质量和所缺光向动量。允许 $b=0$，两者均在此处取零。记 $\mathfrak B$ 为以下局域元的全局 von Neumann 代数。取任意一致有界且落在同一有界菱形的算子列，使其及其伴随在有界序列的 Hilbert 超积上保持 $\mathcal L$，再限制至 $\mathcal L$。例如固定小支撑时间磨光后的局域列都可用。这里允许的列对平移封闭。

## 命题

有
$$
   \boxed{\quad
        0\le D_n^{\rm far}\le b,\qquad
        e^{itD_n^{\rm far}}\in\mathfrak B',\qquad
        [e^{itD_n^{\rm far}},U(x)]=0
                          \quad(t\in\mathbb R,\ x\in\mathbb R^{1,2}).
         \quad}                                                     \tag{1}
$$
所以 $Q_n$ 仍给原来光向平移在 $\mathfrak B$ 上的共轭作用。本页没有断言 $Q_n$ 本身从属于 $\mathfrak B$。

## 平移

写 $D=D_n^{\rm far}$。在 $b\le B$ 上有界正读数单调收敛，且平移 $v$ 沿原光线与它们交换。横向平移任意固定量 $h$ 的误差由 $C_f B|h|/R$ 上盖。法向平移也如此取极限。具体在原纤维上，由[饱和式][sat]及 $a\ge0$，对每个实窗 $g$，
$$
  |\langle w,i[a,H_g]w\rangle|
        \le \sqrt2\,\|\sqrt a\,w\|\,
                       \langle w,H_{(g')^2}w\rangle^{1/2} .
$$
确实在 $b\le B$ 带上 $H_g$ 保持法向半阶型域，$e^{-itH_g}a e^{itH_g}$ 的型值是二次多项式，二次项为 $H_{(g')^2}/2$，取判别式即可。型域保持及展开也可直接用[内部型 (1)][form]加回横向自由动能。在共同有界能带上极化后，$g=f_R$ 给 $O(1/R)$，沿固定法向平移积分再取序列极限即可。得 (1) 的平移部分。

## 对楔之间的独立共轭

记 $\alpha_t=\operatorname{Ad}e^{itD}$，$W=\{u<0<v\}$，$W^{\rm opp}=\{v<0<u\}$。若 $A,C$ 各由一列局域元给出，支撑分别紧含 $W,W^{\rm opp}$，则
$$
                  [\alpha_t(A),\alpha_s(C)]=0
                                  \qquad(t,s\in\mathbb R) .        \tag{2}
$$
只需 $s=0$。$t\ge0$ 时用原网的 $H_{1-f_R}$ 向内性。$t<0$ 时，由[楔几何][wedge]，
$$
 W_{|t|(1-f_R)}
    =\operatorname{int}\{u<0:\ v+(y-z)^2/(-2u)\ge
                                    |t|(1-f_R(z))\ \forall z\}
$$
随 $R$ 增大包含 $A$ 的共同支撑。因其紧含右楔，左端对远 $z$ 一致趋于无穷，对固定有界 $z$ 仅需等到 $f_R(z)=1$。这时 $\operatorname{Ad}e^{itH_{1-f_R}} A$ 在原网落入右楔，给出同一交换关系。对每个固定 $R$，相关酉在共同 $b$ 带上按有界函数演算传到 $\mathcal L$，因为 $H_{1-f_R}=b-H_{f_R}$，且两项均保持能量紧性。再用 $b$ 截断和 $R\to\infty$ 的强星极限得 (2)。由 (1) 的平移部分，任一共同平移后的对楔也有 (2)。

## 降频与循环

令 $\mathfrak C$ 为所有 $\alpha_s(A)$ 的全局 von Neumann 代数，$A$ 遍历上述局域列。固定一对相反楔时，以各自的局域列并允许任意 $\alpha_s$ 生成两份子代数，记为 $\mathfrak C(W),\mathfrak C(W^{\rm opp})$。由 (2) 它们彼此对易。只用这一族平行楔。

对任一物理能量有界的向量 $\xi$，有
$$
    \overline{\mathfrak C(W^{\rm opp})\xi}=
                                      \overline{\mathfrak C\xi} .    \tag{3}
$$
确实，若 $\zeta$ 对左端正交，任取有限多个生成元 $\alpha_{s_i}(A_i)$，对它们作彼此独立的时空平移。所有支撑可平移入该开楔，并允许每个平移在一小开集内变化。于是这份乘积作用于 $\xi$ 与 $\zeta$ 的配对在一个开集为零。改用依次相邻的平移差以及最后一次平移为变量。有限物理能量让作用在最右边 $\xi$ 的逆平移可整延拓，其余平移均按前向谱在未来管内有界。开集内取这些变量的积盒，逐个变量沿三个线性独立的未来类时方向应用一元边界唯一性，得到任意实平移时配对仍为零。取生成代数的弱闭包，得 (3)。这里没有要求 $\xi$ 对全空间循环。

给定 $\gamma>0$，取 $A$ 为任一局域列，可选一枚平移后的右楔严格含其共同支撑。对 Schwartz 核 $h$ 按 $\widehat h(q)=\int e^{itq}h(t)\,dt$，若 Fourier 支撑在 $q<-\gamma$，则
$$
                L_h=\int h(t)\alpha_t(A)\,dt
$$
将 $D$ 的谱降低至少 $\gamma$，由在两侧 $\mathbf1_{D\in I}$ 间用谱积分即得。$L_h$ 属于该右楔的 $\mathfrak C(W)$。由 $D\ge0$，$L_h$ 消去 $E_1=\mathbf1_{D<\gamma}$ 的像。先取这个像内物理能量有界的 $\xi$，用 (2)、(3) 得 $L_h\mathfrak C\xi=0$。因 $D$ 与物理能量对易，故
$$
                 L_h\,\overline{\mathfrak C E_1\mathcal L}=0 .
$$
令 $P_j$ 投到 $\overline{\mathfrak C\mathbf1_{D<j\gamma}\mathcal L}$。每个 $P_j$ 都约化 $\mathfrak C$、平移和 $D$，因这两个酉群保持 $\mathfrak C$ 并与 $D$ 交换。在 $1-P_j$ 上，$D\ge j\gamma$，故 $L_h$ 在这里消去 $D<(j+1)\gamma$ 的部分。仍按 (2)、(3) 得到 $L_h P_{j+1}=0$，其中 $P_j$ 上用归纳假设。由于 $P_j\uparrow1$，$L_h=0$。

再取伴随处理正频率，故 $\alpha_t(A)$ 的每个矩阵元 Fourier 支撑只余原点。有界函数只能为常数，强连续性给 $\alpha_t(A)=A$。这证明 (1)。

## 适用边界

同一论证适用于按角弧取 $L^2$ 后再作能量紧序列，各算子按角取值，$\mathfrak B$ 可允许依角变化但支撑与界一致的局域列。只需先在短角弧上选对所有方向均有严格余量的两份区域，(3) 用这批对楔的共同内部，最后按角分片。这里 $D$ 仍与**共同的**物理平移对易。即使知道每个 $D_n^{\rm far}$ 与所有局域元对易，也还需论证有一个前向四动量同时给出这些分量，或者找出足够强的替代结论。

[wedge]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[sat]: ../../20261211-ising-c4-08-even-spectrum/ward/saturation.md
[finite]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[local]: ../../20261211-ising-c4-02-entropy/review/local.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
