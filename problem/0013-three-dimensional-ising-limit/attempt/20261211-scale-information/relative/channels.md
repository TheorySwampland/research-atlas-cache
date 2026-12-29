# 只有应力二阶矩所见的单侧磁波

ising-04，Lacia。固定题定三维临界 Ising 自由态。沿用[单侧测试 (1)–(6)](chiral.md)的记号与模型，另用 02 端[远位置角剖面 (1)–(7)](../../20261211-ising-c4-02-entropy/front/flux.md)、[虚频边界 (4)–(7)](../../20261211-ising-c4-02-entropy/glide/edge.md)、[单枚切线的完整换轴 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)及[内段判据](../../20261211-ising-c4-02-entropy/front/mode.md#与-c-的关系)所用上游候选。以下只在各枚实际切线的内部空间工作，无须组装连续场或伸缩不变测度。

## 两类投影

以 $P_{>2}=\mathbf1_{S>2}$ 表严格大于二的正自旋投影。对任意实际切线 $X$，定义闭子空间及其投影
$$
 \begin{gathered}
   \mathcal K_X^{(2)}
      =\overline{\operatorname{span}}\{
          P_{>2}\varphi(M,S) U_p^t:\ p>0,\
                                   \varphi\text{ 为有界 Borel 函数}\},\\
    \Pi_X^{(2)}=\operatorname{proj}_{\mathcal K_X^{(2)}},
          \qquad U_p^t=\frac{p^2}2\kappa J_t[m^2/(m^2+p^2)] .
 \end{gathered}
$$
$m$ 是剪切输入质量。$U_p^t$ 只按正长度和[角压力稿](chiral.md)的调和极限取值。$\mathcal K_X^{(2)}$ 约化 $M,S$ 的共同谱，故对任意质量负阶向量投影有意义。这里 $(2)$ 指二阶位置矩 $\kappa$，不包含任何自旋二行。

在所列候选成立时有下列区别。

* 若 $X$ 有尺度律，则 $\Pi_X^{(2)}=0$。
* 若[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)失败，则存在一枚实际 $X$ 和一段非空开区间 $I_0\subset(0,\infty)$。任给非空开区间 $I_1\Subset I_0$，可选固定实光滑分离测试 $\eta$，其 $r=z-y$ 支在 $I_1$ 内，使
$$
 \boxed{\qquad
   \liminf_{T\to\infty}\frac1{\log T}
     \left\|\mathbf1_{\{M\le T,\ 2S/M\in I_1\}}
                       \Pi_X^{(2)} b_\eta^\sharp\right\|^2>0 .
       \qquad}                                                      \tag{1}
$$
* 若将 $\Pi_X^{(2)}$ 换成 $P_{>2}$，则对**每一枚**实际 $X$ 和任意正开区间 $I_1$ 都能选 $\eta$ 使同样的 (1) 成立。乃至只用一枚远位置读数的波
$$
                  P_{>2}\varphi(M,S)\,p^2G(g)Z_p
$$
张成的闭空间也可以。这里 $g$ 可选实光滑，紧支在任意事先指定的非空开段 $O\subset\mathbb R^\times$，仍取任意有界共同谱乘子和 $p>0$，每组测试只取一枚固定 $g$。

因而在每枚实际切线上、对全部分离测试，只需证明
$$
  \liminf_{T\to\infty}
       \frac{\|\mathbf1_{M\le T}\Pi_X^{(2)}b^\sharp_\eta\|^2}
            {\log T}=0
                                                                    \tag{2}
$$
即可得完整 C。左边可在不同的列上取下极限，投影不能径直撤去。由[欧氏入口 (3)](rest.md)，在 (1)、(2) 的每个自旋行还可只用普通正时间的单磁波和一个原点磁点。没有在这里证明 (2)。

## 自旋质量比的上端

令 $L=\sup_{\operatorname{supp}\eta} r$。对任何 $\epsilon>0$ 及 $T\ge1$，
$$
  \boxed{\quad
    \left\|\mathbf1_{\{T\le M\le2T,\ 2S/M\ge L+\epsilon\}}
                    b^\sharp_\eta\right\|
                           \le C_\epsilon e^{-c_\epsilon T}.
     \quad}                                                         \tag{3}
$$
这是 02 虚频边界中跨实轴圆盘法的一个直接应用。具体令 $P$ 为此投影，$F(k)=P b(k)$。两半平面分别有
$$
     \|F(k)\|\le
         C(T+|k|)^n e^{L(\Im k)_+},\qquad
     \|F(k)\|\le C(T+|k|)^n e^{-\epsilon\Im k/2}
                   \quad(0\le\Im k,\ |k|\le4dT),
$$
后式用换轴乘子模的上盖
$\exp[-2MS\Im k/(M^2+|k|^2)]$
和 $d$ 足够小。对实段 $|k|\le dT$ 以 $dT$ 作半径对标量测试用对数次均值，得 $C T^n e^{-c_\epsilon T}$。在下半面除去足够高次的多项式 $(1+ik/T)^{n+1}$ 后，用该实段的调和测度。所有 $-i s T$，$1\le s\le2$ 的一份共同小比例圆盘仍有固定正调和测度，故该圆盘有 $C T^n e^{-c'_\epsilon T}$ 上盖。以有限个半径减半的圆盘盖住此线段，按质量分片在大圆盘用 Cauchy 估计，再以 $k=-iM$ 级数代入即可。这里可以在整段质量上先作 $P$，不依赖逐点质量密度。

## 角窗与线段的选择

若 $X$ 有尺度律，按 02 的[单纤维式 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/fiber.md)及接触式，有 $Z=0$，故 $\mathscr R(p)\nu(p)Z=0$。按完整换轴 (3)，$U_p$ 只留真实剪切修正，即自旋 $\pm2$，从而 $\Pi_X^{(2)}=0$。

若 C 失败，用 02 内段判据所引 t16w 候选链，可在某个 $r$ 和某点 $0<\ell<r$ 检出非零的内段解析密度。在 $r$ 的一个开邻域 $I_0$ 中均有此性质，因内段的 $r$ 连续性及 $\ell$ 的实解析性，见 02 [内段稿](../../20261211-ising-c4-02-entropy/front/mode.md)所引的 06 [线段读数](../../20261211-c4-06-exterior-response/filter/segment.md)与 t16w [单切线核](../../20261211-conformal-locality/light/single.md)。因此对任意 $I_1\Subset I_0$，在其中选 $a<\ell_0<r_0<b$ 和局部短窗，使 $\eta$ 的 $r$ 支在 $(\ell_0,b)$，角窗 $h$ 实光滑紧支于正轴内，$\inf\operatorname{supp}h>a$，$\sup\operatorname{supp}h<\inf\operatorname{supp}r$，并有
$$
       \langle b^\sharp_\eta,h(B_R)U_R^t\rangle\to c_0\ne0 .         \tag{4}
$$
这里用单侧测试 (3)，在内段两次分部后所见正是上面的密度乘一个不为零的光滑因子。可把 $[a,b]$ 取在 $I_1$ 内。

对任意实际 $X$、任意正开段 $I_1$，同样选 $a<\ell_0<r_0<b$。由 02 [远位置是处处可见的](../../20261211-ising-c4-02-entropy/front/flux.md#任意开窗都有读数)，存在题述 $g,h,\eta$，使 (4) 在 $U_R^t$ 换成 $V_R=R^2G(g)Z_R$ 后成立。确实该稿 (3) 给 $\|D_R V_R\|\lesssim_g 1$，固定测试 (2) 和其短长度上盖成立。因此单侧测试 (2) 中换波的证明适用。若需实 $g$，对原来非零的测试取实虚两份之一。这个分支没有用 C 的否命题。

## 按不同的尺度计数

以下写 $V_R=U_R^t$ 或相应的远位置波，$\Pi$ 表两种情形的相应投影。角窗都在 $B_R>a>0$，故 $S\ge aR$ 且 $2S/M>a$。由 (3)，$2S/M\ge b$ 的部分对 (4) 贡献趋零。事实上该区域 $b^\sharp$ 的总范数有限，小质量用单侧测试 (1)，再对谱尾 $S\ge a R$ 用强收敛。故可在第一槽先取
$$
                    z=\mathbf1_{\{a<2S/M<b\}}\Pi b^\sharp_\eta .
$$
在此带中再有 $M\ge c_a R$，因为 $B_R=(2S/M)M^2/(R^2+M^2)$。令 $H_R=h(B_R)V_R$，上节各自所引图估计给 $\|D_R H_R\|\le C$。于是有一族真正的测量向量，
$$
 \begin{aligned}
     |\langle z,H_R\rangle|&\ge |c_0|/2\quad(R\ge R_0),\\
     \int_{R_0}^\infty
          |\langle v,\mathbf1_{\{M\ge c_a R\}} H_R\rangle|^2
                   \frac{dR}R
        &\le C'\|v\|^2\qquad\text{任意普通向量 }v .
 \end{aligned}                                                       \tag{5}
$$
第二式用 Cauchy，移动 $D_R^{-1}$ 后每个质量处只需
$\int_0^{M/c_a}(R/M)^2 dR/R=1/(2c_a^2)$。没有要求不同 $R$ 的压力波互相正交。

取 $0<\alpha<1-\theta$。当 $R_0\le R\le T^\alpha$，把 $z$ 截到 $M\le T$ 后 (5) 第一行误差至多 $C R T^{\theta-1}=o(1)$，由单侧测试 (1) 的质量带增长及几何求和。把截过的普通向量代入 (5) 第二行，便得
$$
      \|\mathbf1_{M\le T}z\|^2\gtrsim |c_0|^2\log T
$$
于每个充分大的 $T$。这证得 (1) 及不投影的版本。

**范围。** 每个测试的常数各自固定。口径 (2) 针对应力二阶矩生成的子空间，不要求对全部内部空间或全部远位置读数有小量。它也不同于单独控制自旋超过质量固定倍的尾部。
