# 全质量负图与磁列的逐点反演

Lacia。固定三维最近邻临界零场自由态。采用[两次长度平移 (1)–(7)](../light/mellin.md)、[正长度](exclude.md)、[磁乘子无零点 (1)](multiplier.md)、08 [联络型 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)、02 [全尺度系数 (1)–(3) 及高阶接口][coefficient]、[闭曲线 (4)–(7)][contour]及其候选前提。只用一份磁权概率，不要求实际切线逐条齐次。这里检验的是全内部空间上的负图，保留共同磁方向以外的输出。

## 对照算子

沿用[两次长度平移](../light/mellin.md)的全部符号。用 $x=\log M$ 和 $y=\log\Lambda$ 分别写全质量和全长度的 Lebesgue 坐标，角重数为 $\mathcal E,\mathcal N$，写 $a_M,a_\Lambda$ 为同一向量 $a$ 的两份表示，$\mathbf e\in\mathcal E$ 为共同磁方向。两份伸缩的方向相反，故几乎处处有酉算子 $S(t):\mathcal E\to\mathcal N$ 使
$$
           \widehat a_\Lambda(t)=S(t)\widehat a_M(-t).
$$
设 $\mathcal V=\operatorname{Dom}\sqrt A$，取角能量图范数，$\mathcal V^*$ 取反对偶。存在全纯算子
$$
  S(z):\mathcal E\longrightarrow\mathcal V^*,
       \qquad 0<\Im z<1,\qquad
  S(z)\mathbf e=b_\delta(z)\mathfrak m(z),\quad
  b_\delta(z)=2^{-iz}\frac{\Gamma((\delta-iz)/2)}
                              {\Gamma((\delta+iz)/2)}.               \tag{1}
$$
它与上面的实边值相符。特别 $S(i\delta)\mathbf e=0$，且此列在该点的导数非零。若有 $s\in(0,1)$ 使
$$
      M^{-s} a,\ M a,\ \Lambda^s a,\ \Lambda^{-r} a\in\mathcal H
                    \qquad\text{对某 }r>0,
$$
则
$$
     \widehat a_\Lambda(z)=S(z)\widehat a_M(-z)
                   \qquad(0<\Im z<s).                               \tag{2}
$$
这里不要求负高度的长度乘子有任何延拓。

确实取 $n\in\mathcal V$ 及 $\chi\in C_c^\infty(\mathbb R)$，令 $a_\Lambda(y)=\chi(y)n$。由 08 联络型，
$$
       \|a\|+\|Ma\|\le C_\chi\|n\|_{\mathcal V}
$$
（型坐标下用 $e^{-y}\chi(y)n$）。故 $\widehat a_M(-w)$ 在 $-1<\Im w<0$ 全纯，任一内紧集上的范数至多 $C_{K,\chi}\|n\|_{\mathcal V}$。它在实边 $L^2$ 收敛到 $\widehat\chi(t)S(t)^*n$。用
$$
        S(z)^*n=\widehat a_M(-\bar z)/\widehat\chi(\bar z)
$$
定义局部延拓，选择分母在该处不为零的 $\chi$。两份选择交叉乘后之差为零，因该差在闭内带至实边有一致 $L^2$ 界，边值为零，条带唯一性即给出。最后取伴随得 (1) 的算子，局部范数界与弱全纯性给算子范数全纯。对 (2) 的波用同一个实边恒等式，以固定 $n\in\mathcal V$ 测试后过实轴。质量和长度的两个变换都跨实轴全纯，上述算子在与 $n$ 配对后局部有 $L^2$ 边值，故由边界唯一性得 (2)。

对共同磁方向，只需取 $a=U$。其质量变换跨实轴全纯，长度变换在上半面为 $\mathfrak m(z)b(z)$，在实边有局部 $L^2$ 极限。这里不需 $U$ 有负长度图，仍可同样配对到 $\Im z<\delta$，因为右槽的质量变换在此高度内全纯。由 $b(z)=b_\delta(z)\widehat u(-z)$ 得 (1)，再按全纯性过 $i\delta$。导数断言用 $b_\delta$ 的简单零点和 $\mathfrak m(i\delta)\ne0$。

## 两个值域条件

若 [两次长度平移 (7)](../light/mellin.md#红外读数)使用的是全负图 $M^{-\delta-\epsilon}v\in\mathcal H$，则
$$
   \boxed{\qquad
   \mathfrak m(i(2+\delta))\in S(i\delta)(\mathbf e^\perp).
   \qquad}                                                          \tag{3}
$$
这里为实际值域。由 $v=\Lambda^2U$ 及 $Mv\in\mathcal H$，(2) 可在 $i\delta$ 使用，所给等式为
$$
       S(i\delta)\widehat v_M(-i\delta)
              = b(i(2+\delta))\mathfrak m(i(2+\delta)).
$$
系数 $b(i(2+\delta))$ 有限非零，可在左边先去 $\mathbf e$ 分量。特别这项的非磁余向量不可能为零。若仅有 $v_e$ 的负图，则本论证不适用。

另取 02 [闭曲线稿][contour]的 $V_j,C_j,h_j=1-c_j,\eta$，减小 $\eta$ 保证 $\delta+\eta<1$。若有无穷多个 $j$ 在磁权支撑上 $h_j\equiv0$，则
$$
   \boxed{\qquad
   \mathfrak m(i\delta)\in
          \overline{\operatorname{Ran}S(i\delta)}^{\,\mathcal V^*}.
            \qquad}                                                 \tag{4}
$$
特别对每个满足 $S(i\delta)^*n=0$ 的 $n\in\mathcal V$ 必有 $\langle n,\mathfrak m(i\delta)\rangle=0$。这用的是全部高阶系数，不用 (3) 的全负图。确实由[系数稿][coefficient]，所选各 $j$ 都有 $M^{-s} C_j\in\mathcal H$ 对所有 $0<s<\delta+\eta$ 成立。高端有质量一阶图，低长度端由 $0\le1-A_1\le\Lambda^2/2$ 保证 (2) 的要求，正长度矩用 $V_j$ 的长度图。令
$$
 \begin{aligned}
   g_j(z)&=j^{(\delta+iz)/2}\widehat{(C_j)_M}(-z),&
   G_j(z)&=j^{(\delta+iz)/2}\widehat{(C_j)_\Lambda}(z),\\
   U_\infty(z)&=2^{-1-iz}\sqrt{c_\delta}\,
                                      \Gamma((\delta-iz)/2).
 \end{aligned}
$$
于是由 (2) 和 02 [闭曲线 (7)][contour]，在 $0<\Im z<\delta+\eta$ 内，
$$
       S(z)g_j(z)=G_j(z),\qquad
       G_j(z)\longrightarrow \mathfrak m(z) U_\infty(z)
                     \quad\text{于 }\mathcal N\text{，局部一致}.      \tag{5}
$$
取 $z=i\delta$ 即给 (4)。这里的极限甚至在 $\mathcal N$ 中，未对 $g_j$ 取任何一致上盖。

## 不需延拓逆的圆周检验

在 $0<\Im z<\delta+\eta$ 定义逐点代价
$$
        L(z)=\inf\big\{\|n\|_{\mathcal N}:
                         n\in\mathcal V,\ S(z)^*n=\mathbf e\big\},
            \qquad \inf\varnothing=\infty .
$$
若有一枚以 $i\delta$ 为圆心、闭盘包含于此带的正半径圆周 $\Gamma$，使 $\log^+L$ 在 $\Gamma$ 上有可积上盖，则对每个充分大的 $j$，
$$
     \boxed{\qquad h_j|_{\operatorname{supp}\pi}\not\equiv0 .\qquad} \tag{6}
$$
所以全一系数必须造成**每条**小圆周上不能对数积分的反演代价。检验只在圆周几乎处处单独选解，不需要解之间可连续拼接，也不需要从某一实开段走到这枚圆周。同样可将代价限制为只在 $\mathbf e$ 和所选列 $g_j(z)$ 的线性张成上要求 $\langle n,S(z)u\rangle=\langle\mathbf e,u\rangle$，此处把 $S(z)u$ 视为 $\mathcal N$ 中的向量即可。

若否，在反例子列上用 (5)。令 $D_j(z)=b_\delta(z)\langle\mathbf e,g_j(z)\rangle$，则 $D_j(i\delta)=0$。在圆周上有解之处，由 (1) 和 (5)，
$$
   |D_j(z)-U_\infty(z)|
       \le |b_\delta(z)|L(z)
                   \|G_j(z)-\mathfrak m(z)U_\infty(z)\|_{\mathcal N}.
$$
由 $\log|D_j-U_\infty|$ 的次平均不等式，圆心处的固定值 $\log|U_\infty(i\delta)|$ 至多是右边取对数后的圆周平均。由 (5) 此上盖趋于负无穷，矛盾。未要求 $D_j$ 的任何先验一致增长控制。

本页未证明有重叠的左零向量存在，也未证明圆周检验的可积上盖。仅凭 $S(i\delta)\mathbf e=0$ 不能交换核与余核。

[coefficient]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[contour]: ../../20261211-ising-c4-02-entropy/front/contour.md
