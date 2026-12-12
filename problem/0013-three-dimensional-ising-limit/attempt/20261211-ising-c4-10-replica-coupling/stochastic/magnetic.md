# 同半径两核在每个总动量上的质量约束

ising-10 内部 stochastic。采用本端[对角与一次变化 (2)](../orbit/tangent.md)为附加结论，并采用 t16v [倾斜首态 (1)–(4)](../../20261211-tangent-uniqueness/shell/ground/tilt.md)、[原点定标 (1)–(6)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)及其实际切线上的真 Lorentz 输入。这里只要求同半径平移内积和能量，不假设[全部异半径内积](static.md)。以下所有弱极限都在一条固定切线内进行。

## 未推进的磁谱投影

沿用原点定标中的磁质量嵌入 $I:L^2(d\rho)\to\mathcal K$，
$$
    d\rho(m)=c_d m^{2\delta-1}dm,\qquad
          \delta=(d-1)/2\in(0,1/4),\qquad
         H_0=\int e^{-m^2}d\rho(m),\quad C_0=2^\delta H_0 .
$$
$M I$ 在磁子空间上交织乘以 $m$，$M$ 为内部质量。由真实单磁子空间的质量表示，水平总动量 $p\in\mathbb R^2$ 上磁波的标量内积用 $d\rho(m)/E$，$E=\sqrt{|p|^2+m^2}$。这由光向 $db\,dk/b$ 换元得到。正高度 $u_r$ 的波为 $e^{-rE}$。其余正交补不要求在这个同一质量测度上对角化。以 $g_r(p,m)$ 记首态 $w_r$ 的磁投影波。记 $\nu^\perp_{r,p}$ 为正交补在能量 $E$ 上的条件谱质量，相对 $d^2p$ 分解。它存在，因为全态的动量边际由 (1) 型内积核固定且对面积绝对连续。

由同半径两核作水平 Fourier 变换，对几乎每个 $p$，同时对 $j=0,1$，
$$
 \boxed{\quad
        \int E^j |g_r|^2\,\frac{d\rho}E+
          \int E^j d\nu^\perp_{r,p}
             =\int E^j e^{-2rE}\,\frac{d\rho}E .
       \quad}                                                       \tag{1}
$$
两式也允许将 $E^j$ 换成 $E-|p|$。特别地，缺少的磁投影质量为非负，且其两个矩恰由正交补支付。若以 $f=e^{-rE}$ 表示真磁波，对 $L=1$ 或 $E-|p|$，
$$
  2\int L f(f-\Re g_r)\,\frac{d\rho}E
       =\int L|f-g_r|^2\,\frac{d\rho}E+\int L\,d\nu^\perp_{r,p}.
                                                                    \tag{2}
$$
这项非负性属于带同一磁波的配对。没有假设 $g_r$ 逐质量非负。

## 极限中的逐质量读数

取 t16v 倾斜及[本端径向稿 (1)–(3)](../extension/radial.md)的弱极限
$$
              z(b,k)=e^{-b-k^2/(2b)} b^\delta v(b) .
$$
该稿已将 (1) 经实推进传到逐 $b$ 的两种上盖。本页直接使用其结论，特别 $\|v(b)\|^2\le H_0 b^{-\delta}$，$\|M v(b)\|^2\le\delta H_0 b^{1-\delta}$。由原点定标 (3)，存在同一实数 $q$ 使 $\langle I1,v(b)\rangle=C_0 q$，$|q|\le1$。定义无量纲的磁分量
$$
         h_b(x)=b^\delta(I^* v(b))(\sqrt b\,x),\qquad
                               f_*(x)=e^{-x^2/2}.
$$
于是
$$
 \boxed{\quad
     \int h_b\,d\rho=q C_0,\quad
     \int |h_b|^2\,d\rho\le H_0,\quad
     \int x^2|h_b|^2\,d\rho\le\delta H_0.
      \quad}                                                       \tag{3}
$$
真磁波 $f_*$ 在三处都取等且 $q=1$。特别地，
$$
          \int f_*(f_*-\Re h_b)d\rho
                    \ge c\,|1-q|^{2/(1-\delta)} .                  \tag{4}
$$
确实，左边至少为 $\|h_b-f_*\|^2/2$。在区间 $x\le R$，$h_b-f_*$ 的积分绝对值至多 $C R^\delta\|h_b-f_*\|$，余尾由 (3) 至多 $C R^{\delta-1}$。取 $R$ 为 $\|h_b-f_*\|$ 的倒数即得，零差情形直接成立。可对负参照 $-f_*$ 同时检验。这个估计对每个 $b>0$ 一致，故 $|q|$ 未满时磁投影在每个光向动量处均有亏损。单凭 (4) 不能区分振幅偏离和向磁空间外的泄漏。
