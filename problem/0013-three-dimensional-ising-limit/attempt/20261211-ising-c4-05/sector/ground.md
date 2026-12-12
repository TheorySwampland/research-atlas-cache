# 固定零轴上不能局域降频的态

**ising-05，Lacia，候选证明。** 采用 07 的[能量紧列](../../20261211-ising-c4-07-radial-comparison/massless/leak.md#能量有界序列中的实现)、[局部正规表示](../../20261211-ising-c4-07-radial-comparison/massless/local.md)、[横向逃逸](../../20261211-ising-c4-07-radial-comparison/massless/tail.md)、[角频尾](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)、[普通角空间](../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md)、[从属](../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md)及[空间直线唯一性](../../20261211-ising-c4-07-radial-comparison/massless/ground.md)的候选输入。这里辅助角只用于比较两条别的轴。待判定的轴固定，不对它作平均。

## 命题

令 $Y_j\to Y$ 为任意实际切线列，$\mathcal L$ 为其能量紧序列 Hilbert 空间，$\mathfrak B=\pi(\mathfrak A_Y)''$ 为局域列生成的代数，$P$ 为物理平移。选 $n,d$ 为相反的未来零轴，$n\cdot d=1$，$e$ 为与之正交的单位空间矢量。记 $b=P\cdot n$。取一个非负强对易分解
$$
     b=B+D,\qquad e^{itD}\in\mathfrak B',\qquad [D,P]=0 .
$$
这里无需 $B$ 从属于 $\mathfrak B$。主例是固定原轴的
$$
      B=\mathrm{s}\!\!\lim_{R\to\infty}H_{n,f_R}',\qquad
      D=D_n^{\mathrm{far}},
$$
各带上的单调极限用[横向逃逸 (1)](../../20261211-ising-c4-07-radial-comparison/massless/tail.md)，$H'$ 为原网光线荷逐项传入序列空间的算子。

设 $\mathcal R\subset\mathcal L$ 约化物理平移和 $B$，且
$$
    \mathfrak B\,\mathbf1_{[c,\infty)}(B)\mathcal R
                     \subset\mathbf1_{[c,\infty)}(B)\mathcal L
                          \qquad(c>0).                              \tag{1}
$$
则对所有 $w\in\mathcal R$，
$$
      \boxed{\quad \langle w,\pi(A)w\rangle
        =\|w\|^2\langle\Omega_Y,A\Omega_Y\rangle
                    \qquad (A\in\mathfrak A_Y).\quad}               \tag{2}
$$
特别 $\ker B$ 满足 (2)，此时 (1) 自动成立。

## 辅助角

以 $r\in I=(1,2)$ 为辅助参数，在 $\mathcal K=L^2(I;\mathcal L)$ 使用 $\mathfrak B_I$，即 $\mathfrak B$ 和角乘法生成的代数。令
$$
 u=\pm r,\quad n_u=n+u e+u^2 d/2,\quad e_u=e+u d,\quad
 b_u=P\cdot n_u,\quad k_u=-P\cdot e_u,\quad a=P\cdot d .
$$
于是 $b_{u+h}=b_u-hk_u+h^2a/2$，$h=-u,-2u$ 时分别是 $b,b_{-u}$。在两条辅助轴上取 [07 普通角空间 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md)的 $H_{u,g},Q_u,D_u=b_u-Q_u$。两轴分别用角坐标 $r,-r$ 即可，换元酉在角乘法上只是换坐标。由[从属 (1)](../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md)，$H_{u,g},Q_u$ 的酉在 $\mathfrak B_I$，而 $D_u$ 的酉在 $\mathfrak B_I'$ 并与 $P$ 对易。于是 $Q_r,Q_{-r},B,P$ 和角乘法均强交换，且每个 $H_{u,g}$ 与 $D_{-u}$、$D$ 强交换。完全没有要求原轴的 $H_{n,g}'$ 与 $D_u$ 对易。

取物理能量 $\le L$、$B\in[c,c+\epsilon]$ 的单位向量 $w\in\mathcal K$，要求
$$
      \mathfrak B_I w\subset\mathbf1_{[c,\infty)}(B)\mathcal K .
                                                                  \tag{3}
$$
允许 $c=0$。写 $q_u=\langle w,Q_u w\rangle$，$x=\langle w,(B-c)w\rangle\in[0,\epsilon]$。以 $F_R=H_{u,y f_R}$，$f_R$ 为原始单调光滑截断，对实 $z$ 作用 $U_R=\exp(iz F_R/u)$。角权 $1/u$ 在此有界，酉在 $\mathfrak B_I$。由 (3) 与 $Q_{-u}\ge0$，
$$
       \langle U_R w,(b-D-c)U_R w\rangle\ge0,
       \qquad
       \langle U_R w,(b_{-u}-D_{-u})U_R w\rangle\ge0 .
$$

按[普通角空间 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md#角方向的凸性)的原网二次型公式，保留 $h=-u,-2u$ 两式共同的一次项。精确地，若
$$
      Z=\lim_R\langle w,u\, i[a,F_R] w\rangle
$$
是任意共同子列聚点，则
$$
 \begin{aligned}
   0&\le x+z(q_u+Z/2)+z^2 q_u/4,\\
   0&\le q_{-u}+z(2q_u+2Z)+z^2 q_u .
 \end{aligned}                                                      \tag{4}
$$
说明极限次序。固定 $R$，先用略大物理紧带中的列代表。原网共轭 $k_u$ 加 $(z/u)H_{u,(yf_R)'}$，共轭 $a$ 加 $(z/u)i[a,F_R]+(z/u)^2H_{u,((yf_R)')^2}/2$。在原网 $b,b_{-u}$ 均非负，传递其期望只用正谱下半连续取上界。$D,D_{-u}$ 在极限空间中直接用与酉的交换换回，未在原网预设这些逃逸份额。带权参数可按角简单函数逼近，亦可在原网逐角作公式，因 $1<|u|<2$，在 $b_u$ 带的函数演算一致。$Z$ 有界由[横向逃逸稿的判别式](../../20261211-ising-c4-07-radial-comparison/massless/tail.md#平移)及 $(y f_R)'$ 的一致上界。最后令 $R$ 沿子列趋无穷，两个导数读数由逐点收敛和有限测度强趋 $Q_u$。这给出 (4)。

## 横移

由两个判别式，
$$
       |q_u+Z/2|\le\sqrt{x q_u},\qquad
       |q_u+Z|\le\sqrt{q_u q_{-u}} .
$$
故 $\sqrt{q_{-u}}\ge\sqrt{q_u}-2\sqrt\epsilon$，$q_u=0$ 时也成立。交换两轴，在共同能带上得
$$
      |\langle w,(Q_r-Q_{-r})w\rangle|\le C_L\sqrt\epsilon .       \tag{5}
$$
此处可升级到 $\|(Q_r-Q_{-r})w\|\le C_L\sqrt\epsilon$。事实上该差的谱投影属于 $\mathfrak B_I$ 且保持物理带和 $B$ 带，投影后的非零向量归一仍满足 (3)，故 (5) 在每个谱片成立。

令 $\xi\in\mathcal R$ 在物理能量 $\le L$，将其视作角常值向量。按 $B$ 谱分成宽 $\epsilon$ 的半开小段，由 (1) 各份均满足 (3)。$Q_r-Q_{-r}$ 保持这些正交小段，平方求和再送 $\epsilon\downarrow0$ 得
$$
                  (Q_r-Q_{-r})\xi=0 .
$$
而 $(Q_r-Q_{-r})/(2r)$ 的酉实现 $P\cdot e$ 的同一共轭作用，因为
$$
   (Q_r-Q_{-r})/(2r)=P\cdot e-(D_r-D_{-r})/(2r)
$$
且后项的酉在交换子代数中。故 $\xi$ 的局域态在一条完整空间直线的平移下不变。由 [07 空间直线唯一性 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ground.md) 得 (2)。去掉物理能带由稠密性即得。
