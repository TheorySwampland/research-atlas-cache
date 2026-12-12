# 一次位置差配带记录的标量系数

本端 ising-c4-07，Lacia。采用[位置展开 (1)–(4)](dictionary.md)、[高谱尾 (3)–(6)](frequency.md)及其候选前提，另用[仿射刚体作用 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)。记 $d\nu=\pi(d\xi)M(dy)M(dz)$。两份位置共用一张面记录。取 $L\ge2$，$1/L\le s,t\le1$，$|x|\le L$，令 $h=h_{s,x}$ 是正磁窗预测，$a=P_t a_0$，$\|a_0\|_\infty\le L$。对 $i=1,2$ 写

$$
       T_i(F,G)=\int k(y,z)(z_i-y_i)
                          (F_yG_z-F_zG_y)\,d\nu .
$$

## 结论

对任意实 $f\in\operatorname{Dom} A$ 有绝对可积的配对

$$
 \boxed{\quad
    T_i(D f,a D h)=-\langle f,a\,\partial_i h+R_i(a,h)\rangle ,
     \quad
       \|R_i(a,h)\|_2+\|a\,\partial_i h\|_2\le C L^C ,
 \quad}                                                            \tag{1}
$$

其中 $\partial_i$ 是把支撑向正方向平移的生成元，

$$
     R_i(a,h)(\xi)=
         \iint k(y,z)(z_i-y_i)
                (D_y a\, D_z h-D_z a\, D_y h)\,M(dy)M(dz).
$$

另有 $\|\delta(aD h)\|_2\le C L^C$，$\delta=D^*$。这些估计的右侧与 $f$ 的高频无关。

## 同一记录内的可积性

$D h$ 在全平面有 $C L^C$ 上盖，$D h$ 与 $D a$ 在 $|y|\le R$ 内有 $C (L R)^C$ 的固定指数 Hölder 上盖，见[局部模 (2)](dictionary.md)。沿用[高谱稿](frequency.md)的二幂位置环 $J_R$。写 $d=|y-z|$、$U=D a$、$V=D h$，$m_R=M(J_R)$。对每个 $\delta>0$，任意有统一各阶矩的记录乘子 $Y$，有

$$
 \begin{aligned}
   &\left\| Y\,\|U\|_{L^2(M|_{J_R})}\right\|_{2,\pi}
                            \le C_\delta L^{C_\delta} R^\delta ,\\
   &\left\| Y\,\|V\|_{L^2(M|_{J_R})}\right\|_{q,\pi}
                            \le C_q L^C R^{1-2p}\qquad(q<\infty).
 \end{aligned}                                                     \tag{2}
$$

第一行用 $\|D P_t\|\le C t^{-1/2}$、$U$ 的局部多项式上盖及总质量矩插值。第二行用 $V$ 的全域界及[尾部稿](../shell/tail.md)末节的单位片 $O_q(R^{-4p})$ 界。后者求和给 $\|m_R\|_q\le C_q R^{2-4p}$。特别 $\int |U V|dM$ 在记录上有多项式的二次上盖，因每档先用 Cauchy，再把 $R^{2p-1}\sqrt{m_R}$ 作为第一行的乘子。由乘积公式即得 $\delta(a D h)=a A h-\int U V dM$。

两位置半径相差大固定倍时，按 $R\ge8S$ 命名两档。由[远端比较 (5)](../review-heat/majorant.md)和同稿质量换元，

$$
     \sup_{J_R\times J_S} d k(y,z)\sqrt{m_Rm_S}
                 \le C\sqrt{Y_R Y_S}(S/R)^{p-1/2},
                                                                    \tag{3}
$$

$Y_R,Y_S$ 有统一各阶矩。乘 $U,V$ 的两档范数，用 (2) 并在第一行的 $Y$ 中并入所有随机上盖，给两种次序共同的费用至多
$C_\delta L^{C_\delta}(S/R)^{p-1/2} R^\delta S^{1-2p}$，可和。

半径可比时用 $d\asymp\ell R$ 的距离档，$\ell\le C$。由[高谱稿 (5)](frequency.md)的行和论证，$d k$ 在这一档对 $M$ 的行和、列和均至多 $C Y_R(1+|\log\ell|)^{\beta_*}$。由 Schur 检验及 (2)，这一档对 $R_i(a,h)$ 的绝对二次费用至多 $C_\delta L^{C_\delta} R^{1-2p+\delta}(1+|\log\ell|)^{\beta_*}$。在 $\ell\ge R^{-K}/4$ 上可和。更小的 $\ell$ 用反对称差，绝对值至多 $C(L R)^C(\ell R)^\eta$，$\eta>0$，再乘一份行和与总质量。取 $K$ 固定充分大使总和收敛，即得 (1) 中的记录上盖。


## 先移动整份梯度

对 $f\in\operatorname{Dom}A$，$D f$ 在无权标记型中，型范数由固定倍的 $A$ 图范数控制。$T_i(D f,a D h)$ 绝对收敛，且按该图范数连续。说明如下。$d\le1$ 时用

$$
   F_y V_z-F_z V_y=(F_y-F_z)V_z-F_z(V_y-V_z) .
$$

$F=D f$ 与 $V=D h$ 的原跳差平方可积。带 $d^2$ 的另一份平方按[高谱稿中近距离估计](frequency.md#距离小于逆能量的部分)取 $E=1$。$a$ 只按上界计。$d>1$ 处半径相差大倍用 (3) 及 $V$ 的第二行 (2)，此时只要求 $F$ 的无权二次范数有界。确实 $V$ 所在位置的尺度 $T$ 有 $T^{1-2p}$ 衰减，另一端按半径比求和即可。可比半径用上段的行和及 $V$ 的衰减，$\ell\ge c/R$。这证明所述可积性和连续性。

令 $\phi_n(y)$ 为坐标 $y_i$ 的大尺度光滑截断，Lipschitz 界一致。由[联合型 (2)](../shell/form.md)、[位置乘子 (1)](../../20261211-tangent-uniqueness/harnack/rotation/projection.md)和梯度交织，

$$
 \begin{aligned}
    T_i(D f,D h)
      &=\lim_n\left[
       \mathfrak h(\phi_n D f,D h)-\mathfrak h(D f,\phi_n D h)\right]\\
      &=\lim_n\left[
       \langle D f,\phi_n D A h\rangle
                     -\langle A f,\delta(\phi_n D h)\rangle\right]\\
      &=\langle f,J_i A h-A J_i h\rangle
                            =-\langle f,\partial_i h\rangle .
 \end{aligned}                                                     \tag{4}
$$

首行按刚证的绝对上盖取极限，$J_i=L_{y_i}$ 为刚体推进。$h,A h$ 都是光滑正高度磁窗的预测，平移及转角导数有固定正高度壳代表，所以这里的两份算子乘积有定义。符号由 $J_i P_t=P_t(J_i+t\partial_i)$ 在 $t=0$ 求导得到，见[推进配对 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)。这也是 (1) 中 $\partial_i h$ 的多项式范数界的来源。

现在先让 $f$ 为任意有界、正高度、紧支预测。则 $f a\in\operatorname{Dom} A$，因
$A(fa)=a A f+f A a-2\int D f\,D a\,dM$。
前两项二次可积，末项用 $D f$ 全局有界、(2) 和总质量远尾如上。乘积式对有界物理型域测试按链式法则给出，所得二次代表即证算子域。将 (4) 用于 $fa$，展开 $D(fa)=a Df+f Da$，第二项正给 $E f R_i(a,h)$。最后以正高度有界紧支预测在 $A$ 图内逼近一般 $f$，两端分别按图连续性和二次上盖传递，证 (1)。
