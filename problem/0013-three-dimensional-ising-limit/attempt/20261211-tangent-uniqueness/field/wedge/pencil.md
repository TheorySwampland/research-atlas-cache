# 角铅笔的横截线与全一系数的代价

**候选反向准则。** 取一份 02 [磁权 (1)](../../../20261211-ising-c4-02-entropy/weight.md)，采用该端[闭曲线 (1)–(7)](../../../20261211-ising-c4-02-entropy/front/contour.md)及 03 [角铅笔 (3)](../../../20261211-ising-c4-03-even-channel/support/parabola.md)的全部候选前提。以下只将闭曲线靠实轴的一边直接放在实轴，并把回支的延拓要求化为近核。**未排除这些近核，未取到压力的符号。**

## 只在磁向量生成的角空间中取近核

沿用闭曲线稿的角空间 $\mathcal N$、长度乘子 $\mathfrak m$、维数 $1/2+\delta$、$\nu=1-\delta$ 与共同的负图余幂 $\eta$，$0<\eta<\delta/2$。取 08 [径向联络 (1)–(3)](../../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 的角型 $A,C$，$P(z)=A+2zC+z^2 I$。只用
$$
  \mathcal V=\overline{\operatorname{span}
          \{\mathfrak m(w):\Im w>0\}}^{\,\operatorname{Dom}\sqrt A},
       \qquad \|v\|_{\mathcal V}^2=\|v\|^2+A[v].
$$
$\|\cdot\|$ 为普通角范数。把 $P(z)$ 限制到 $\mathcal V\to\mathcal V^*$。因实结构把 $\mathfrak m(w)$ 换成 $\mathfrak m(-\bar w)$，$P(-\bar z)$ 与 $P(z)$ 由实结构互换。并有
$$
   P(z)\mathfrak m(z-i)=(z^2+\nu^2)\mathfrak m(z+i),
                              \qquad \Im z>1 .                     \tag{1}
$$
右侧在 $\Im z>-1$ 已是全纯的 $\mathcal V^*$ 值函数。左侧的乘子在所列域按 $\mathcal V$ 取值，用角铅笔稿证明 (3) 的局部角型界即可。下文不要求整个角型空间的紧嵌入。

设有无穷多个整数 $j\ge1$，使得 $c_j$ 在该磁权支撑上恒一。对**每个** $b\in(\nu-\eta,\nu)$、$T>0$ 至少有一项成立。

1. 有 $|t|\le T$，$P(t+i b)$ 非 Fredholm。此时有 $v_n\in\mathcal V$、$\|v_n\|=1$，在 $\mathcal V$ 弱趋零，某一固定符号有
$$
 \begin{gathered}
         P(t\pm ib)v_n\longrightarrow0\quad\text{于 }\mathcal V^*,\\
         C[v_n]\to-t,\qquad A[v_n]\to t^2+b^2 .                    \tag{2}
 \end{gathered}
$$
2. 有 $b\le s\le1$，$P(T+i s)$ 不可逆。此时同样有
$$
 \begin{gathered}
         \|v_n\|=1,\qquad P(T\pm is)v_n\longrightarrow0
                                           \quad\text{于 }\mathcal V^*,\\
           C[v_n]\to-T,\qquad P(T)[v_n]\to s^2\le1 .               \tag{3}
 \end{gathered}
$$
此处不保证弱趋零。特别在某整条横线上 Fredholm 时，(3) 对每个 $T>0$ 都成立。若没有 $A[v]\to\infty$ 且 $A[v]-C[v]^2\le1+o(1)$ 的单位方向，则可取同一个有限 $T$，使 (2) 在所有所列高度成立。

## 补上实轴的一边

假设两项都不成立。矩形
$$
   |\Re z|\le T,\qquad b\le\Im z\le 1
$$
下边全为 Fredholm，两端的竖边可逆，左边由实结构给出。沿这三条边有亚纯逆。确实在局部把定义域按核及其正交补、值域按像及其正交补拆开。可逆的大块在小邻域仍可逆，消去后余下有限矩阵。两端可逆使整段的指标为零，有限矩阵为方阵，从可逆区沿有限重叠邻域推进，其行列式不能在后一个邻域恒零。故只能有孤立极点。绕开下边上的有限多个极点，且仍令 $i\nu$ 在围成的区域内。三边均可在原来高度范围的任意小余量内变动。

令 $\zeta=\bar z+i$，即 $\Im\zeta=1-\Im z$。由 (1) 得 $\mathfrak m^\sharp(\zeta)=\mathfrak m(\bar\zeta)^*$ 沿两根竖边及其顶部连线的延拓。两端在 $\zeta=\pm T$ 都穿过了实轴。各自从原上半 $z$ 区出发得到的是同一延拓，因为在可逆点是同一条 (1) 决定的解。以实轴上的 $[-T,T]$ 闭合，得到正向环绕 $i\delta$ 一次的曲线 $\Gamma$，除去实边及两端，均在 $0<\Im\zeta<\delta+\eta$。**不需在整条实边开邻域内延拓乘子。**

采用闭曲线稿 (3)–(7) 的记号，置
$$
   Z_j(\zeta)=j^{(\delta+i\zeta)/2}D_j(\zeta),\qquad
   W_j(\zeta)=j^{(\delta+i\zeta)/2}\widehat C_j(\zeta).
$$
在给定的 $j$ 子列上，$Z_j$ 在 $\Gamma$ 内外邻域全纯且 $Z_j(i\delta)=0$。在另三边 $Z_j=\mathfrak m^\sharp W_j$，由延拓和闭曲线稿 (7)，局部一致趋于
$U_\infty(\zeta)$。此处 $\mathfrak m^\sharp(\zeta)\mathfrak m(\zeta)=1$ 先在穿过实轴的小段由边值唯一性成立。靠近两实端点处
$$
  \|W_j(t+iu)\|\lesssim 1+u^{-1/2},\qquad 0<u<\delta+\eta .
$$
确实 $W_j$ 是 $(1-A_{\sqrt j})v_j$ 在对数长度 $y$ 上的 Fourier 变换。$v_j$ 的普通范数及任意固定正长度图一致有界。$y\le0$ 时对权 $e^{uy}$ 用 Cauchy，$y>0$ 用任一更高长度图即可。故两端可积支配。

在实边直接用 $W_j\rightharpoonup\widehat v_\infty$ 于 $L^2(dt;\mathcal N)$。由 $v_j\to v_\infty$ 的普通范数收敛，只需 $A_{\sqrt j}v_\infty\rightharpoonup0$。这是 06 [位置零集 (2)](../../../20261211-c4-06-exterior-response/scalar/atom.md)及无零长度的推论，也可在对数长度上先对紧段简单张量计算 $\cos(\sqrt j e^y x)$ 的振荡积分，再用单位长度条件概率在 $x=0$ 无原子。Plancherel 即给所需弱收敛。实边几乎处处 $Z_j=\mathfrak m(t)^*W_j(t)$，$\|\mathfrak m(t)\|=1$，故 $Z_j$ 在此边弱收敛到 $U_\infty$。这样
$$
  0=\frac1{2\pi i}\int_\Gamma\frac{Z_j(\zeta)}{\zeta-i\delta}\,d\zeta
     \longrightarrow U_\infty(i\delta)>0 ,
$$
矛盾。特别是只要在一个高度能横穿且两侧能接回实端，就无需令逆算子沿贯穿实部零的竖线亚纯。

## 从不可逆到两个角矩

按角图的 Riesz 映射识别 $\mathcal V^*$。非 Fredholm 时算子或其伴随有图单位弱零的近核列。若核或余核无限维可取正交列，否则像不闭，在核的正交补取近核，任一弱极限均在核及其正交补之交。只要求不可逆时同理取图单位近核，允许真正核向量。伴随的参数为共轭。设 $z=t+is$，$s>0$，将图单位向量 $u_n$ 代入近核式的两槽，得
$$
       C[u_n]+t\|u_n\|^2=o(1),\qquad
       A[u_n]-(t^2+s^2)\|u_n\|^2=o(1).
$$
所以 $\|u_n\|^2\to(1+t^2+s^2)^{-1}$，换成普通单位即得 (2)、(3)。

## 高频情形的物理向量

若 (2) 在某整条横线上失败，取 $T\to\infty$，在 (3) 选普通单位向量 $v_T$ 使 $P(T)[v_T]\le 2$ 和 $|C[v_T]+T|\le1/T$。在对数长度 $y=\log\Lambda$、08 联络稿 (1) 的能量坐标取
$$
      w_T=\mathcal T\big[\chi(y)e^{iTy}v_T\big],
$$
$\chi$ 为非零固定实紧支光滑函数。波的普通范数为固定正数，能量平方
$$
   \|M w_T\|^2
       =\|\chi'\|_2^2+\|\chi\|_2^2 P(T)[v_T]\le C_\chi .
$$
它们支在同一固定正长度紧段，弱趋零，由张量测试和 Riemann–Lebesgue 即见。沿长度平移 $\pi/T$ 时整波近似变号。故这个替代要求即使在磁向量所生的角空间内，仍能以固定的内部质量图费用容纳任意高的伸缩频率。不能仅由紧长度和有限质量认定这类向量强预紧。
