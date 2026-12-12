# 光面压力在奇剪切列上的读数

Lacia，ising-06，v1，2026-12-12 08:12 UTC。采用[单调量 (1)–(2)](monotonicity.md)（c588bcde）、[单条零值排除](single.md)（0457b271）与 [08 单磁预解波](../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)（09c69ac7）中光面压力的候选输入。先固定一枚实际切线 $X$，无需伸缩不变性或附加矩。末节才取 [02 回归平衡](../../20261211-ising-c4-02-entropy/balance/return.md)（25bde457）的测度，允许总量无穷。

## 单条切线

记 $H=\mathsf M^2$，$M>0$ 是质量谱变量，$\kappa=\Lambda^2$，$dD$ 是该切线的一份剪切质量谱，$J_w$ 为反射奇的剪切列。用 [08 光面迹](../../20261211-ising-c4-08-even-spectrum/charge/flux.md)的规范，内部压力型为
$$
   \mathcal J(z,z)=
      2\Re\langle\Lambda H^2 z,\Lambda z\rangle
        -2\|\Lambda H z\|^2+8\|\mathsf M z\|^2 .
$$
这在下述光滑波上直接按二次式读，对应光面迹的 $8b$ 倍，其中 $b$ 是外部光向动量。下文只取其实极化。取 $p,r>0$，记
$$
 \begin{gathered}
   u_p=J_w\frac{pM}{M^2+p^2},\qquad
   z_{p,r}=J_w\frac{M}{(M^2+p^2)(M^2+r^2)},\qquad z_p=z_{p,p},\\
   j_X(p,r)=\mathcal J_{\rm reg}(z_{p,r},z_{p,r}),\qquad
   L_X(p,r)=\mathcal J_{\rm reg}(z_p,z_r).
 \end{gathered}
$$
正则化在两槽同时乘质量窗 $\chi(\epsilon M)$，$\chi$ 为实偶 Schwartz 函数，$\chi(0)=1$，Fourier 变换支于 $[-1,1]$，再送 $\epsilon\downarrow0$。

这两个极限都存在，不依赖上述窗，且
$$
 \boxed{\begin{aligned}
      j_X(p,r)
        &=8\int\frac{M^4\,dD(M)}{(M^2+p^2)^2(M^2+r^2)^2}
                -\frac{2}{pr}\Re\langle\Lambda u_p,\Lambda u_r\rangle,\\
      L_X(p,r)&=-\frac{1}{8pr}\partial_p\partial_r
                                \big((p^2-r^2)^2 j_X(p,r)\big).
 \end{aligned}}                                                    \tag{1}
$$
令 $E=q\partial_q$，$a_X(q)=\frac q2\int(M^2+q^2)^{-1}\,dD$。则对[单调量](monotonicity.md)有
$$
    \boxed{\quad q^3 j_X(q,q)
          =q\mathcal G_X(q)-\tfrac12 E^2(1+E)a_X(q) .\quad}          \tag{2}
$$
特别在全部候选前提下，只要 $Z_X$ 在正长度上非零，就有某个 $q>0$ 给出 $j_X(q,q)>0$。确实若对每个 $q$ 都非正，$(1+E)a_X$ 作为 $\log q$ 的函数是凸的。剪切上盖 $D([0,T])\le C T$ 使它在全轴有界，故为常数。于是 $\mathcal G_X=0$，与[单条零值排除](single.md)矛盾。结合 [02 锥判据](../../20261211-ising-c4-02-entropy/balance/cone.md)和动量换元，全部实际切线上 $j_X(1,1)\le0$ 足以给出 Comparator C。**这个符号尚未证明。**

## 短端与极化

以 $z$ 表正则化后的 $z_{p,r}$。有
$$
             H^2z=J_w[M\chi(\epsilon M)]-(p^2+r^2)Hz-p^2r^2 z .
$$
按 [02 正弦支撑及零端逼近](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)，首项只在 $\Lambda\le\epsilon$ 上，且由剪切谱上盖知范数至多 $C\epsilon^{-3/2}$。所以配 $\kappa z$ 仅付 $O(\sqrt\epsilon)$。在正则化式余下项中将 $H+p^2$ 与 $H+r^2$ 分到两槽即得 (1) 首行的正则形式。

说明去窗极限及微分。$J_w[M\chi(\epsilon M)/(M^2+p^2)]$ 在 $\Lambda$ 图中趋于 $u_p/p$，正参数紧段上一致，各固定阶 $p$ 导数也如此。事实上对应的正弦原像在无截断时为 $\sqrt{\pi/2}\,e^{-p t}$，$t>0$。截断相当于奇延拓后与支在 $[-\epsilon,\epsilon]$ 的光滑近似单位卷积。两者在 $t>1$ 有共同指数尾，各参数导数也有。为直接适应单条切线可能不平坦的 $D$，还可在质量变量用分解
$$
 \frac{M\chi(\epsilon M)}{M^2+p^2}
              =\chi(i\epsilon p)\frac{M}{M^2+p^2}+h_{\epsilon,p}(M).
$$
这里 $\chi(i\epsilon p)$ 按上述紧频支撑给出的整函数读取。在 $t>\epsilon$ 的正弦原像中，卷积恰是这个倍数，因此 $h_{\epsilon,p}$ 的奇原像支在 $[-\epsilon,\epsilon]$。该余项属 $L^2(dD)$，由质量上盖知普通范数趋零，所用支撑可先在原像乘偶平滑的卷积近似单位，质量侧以有界趋一乘子收敛，再用正弦截锥支撑和投影闭性。对卷积后仍触及长度零端的光滑奇原像，可以用紧支在开半轴的窗逼近，保持一次范数与变差有界，正弦变换由 $C/(1+M)$ 支配。于是 $\Lambda$ 图误差也趋零。导数时同样有支撑和普通范数控制。所用 $\Lambda u_p$ 及其导数的图正则性见[单调量的能量导数](monotonicity.md#能量导数)。有理的质量积分可按上盖直接微分。

因 $(r^2-p^2)z_{p,r}=u_p/p-u_r/r$，正则化后对平方型取 $\partial_p\partial_r$，右边仅剩两次交叉，且 $\partial_p(u_p/p)=-2p z_p$。导数与刚证的极限相容，得 (1) 第二行。最后将 (1) 首行中 $p=r=q$ 与 $\mathcal G_X(q)$ 相减，长度项相消，剩下的质量核为
$$
  \frac{qM^2(-M^4+14q^2M^2-9q^4)}{2(M^2+q^2)^4}
        =-\tfrac12 E^2(1+E)\frac q{2(M^2+q^2)} .
$$
这证明 (2)。

## 总量可无穷的压力核

在 [02 双动量核](../../20261211-ising-c4-02-entropy/infinite/kernel.md)（2f0b0eed）与[换轴速度](../../20261211-ising-c4-02-entropy/infinite/speed.md)（8deeb2a9）的候选输入下，以 $\mathfrak m$ 表该处的回归测度。取
$$
  K(s)=P_-(s)-P_+(s),\qquad s=\log(p/r),\qquad
          U_q=\tfrac12\big(\mathscr R(q)N_q-\mathscr R(-q)N_{-q}\big).
$$
这里 $P_\pm(s)=k(e^{s/2},\pm e^{-s/2})$，$k$ 为扣除共同剪切后所得的长度核。$U_q$ 是本端所取的奇部。下面右边内积在全轨道直积分中。则
$$
 \boxed{\begin{aligned}
      \int j_X(p,r)\,d\mathfrak m(X)&=\frac{K(s)}{(pr)^{3/2}},\\
      \int L_X(p,r)\,d\mathfrak m(X)
           &=\frac2{(pr)^3}\Re\left(
             \langle\mathsf M U_p,\mathsf M U_r\rangle
                   +\tfrac{p^2+r^2}{2}\langle U_p,U_r\rangle\right).
 \end{aligned}}                                                    \tag{3}
$$
左端是逐条去正则化之后的绝对积分。特别 $\int j_X(1,1)\,d\mathfrak m=K(0)=\int\mathcal G_X(1)\,d\mathfrak m$，$B=\int B_X(1)d\mathfrak m>0$ 时严格为正。还有
$$
    s\longmapsto \operatorname{sech}(s)
                    \int L_X(e^{s/2},e^{-s/2})d\mathfrak m(X)
             \quad\text{为正半定核}.
$$
这是因为两内积在 $pr=1$ 时各为酉平移系数，且 $\operatorname{sech}$ 为正半定核。没有由此给未乘权的压力核指定符号。

**绝对可积性。** 在任一正参数紧矩形上，$j_X$ 各阶导数的上确界属于 $L^1(\mathfrak m)$。给出细节。依[奇部核算](odd.md#直接读出奇部能量)，置
$$
      f_p=u_p/p,\qquad g_p=J_w\frac{M(M^2-3p^2)}{(M^2+p^2)^3},
          \qquad U_p/p^3=\kappa f_p/2+g_p .
$$
由 [02 混合上盖 (2)](../../20261211-ising-c4-02-entropy/balance/mixed.md)（1332e349）按长度二幂段求和，$\sup_q\|U_q\|,\sup_q\|N_q\|,\sup_q B_X(q)$ 在任一正紧段上均一次可积。这里先在各段把 $|\nu(q)|$ 用 $C\min(1,\Lambda^2)$ 一致上盖，再对段求和，$B_X$ 的两份 $Z$ 只需一份中心一次、另一份中心一致。

同样，$a_X$ 任意正阶导数在各正紧段上的上确界一次可积。由[单调量 (2) 后的对角式](monotonicity.md#另一条公式)，$a_X'(q)=2C_X(q,q)$，而 $C_X(p,q)=q^{-2}\Re\langle Z_p,N_q\rangle$ 对称。首槽正阶导数只用 $-v_p$ 的普通导数，逐阶一致有界，零阶另用 $B_X(q)$。于是两变量的任意纯导数都受一次可积的上盖控制。先取稍大紧矩形并乘内部光滑截断，用 Fourier 变换将各阶纯偏导的二次范数控制传给全部混合偏导的二次范数，再用局部 Sobolev 得所述上确界的控制。这里是各 $X$ 先做 Sobolev，再积其范数。

现在 (1) 首行写成
$$
   j_X(p,r)=-4r^{-3}\Re\langle f_p,U_r\rangle+R_X(p,r),\qquad
   R_X=8\|\mathsf M z_{p,r}\|^2+4\Re\langle f_p,g_r\rangle .
$$
$R_X$ 是有理核的单次质量积分。将 $dD$ 换成任意常数乘 $dM$，此项为零。确实 $g_r$ 的标量函数为 $M/(M^2+r^2)$ 的质量二阶导数的一半，分部后用
$$
 \left(\frac{M}{(M^2+p^2)(M^2+r^2)}\right)'
   =\left(\frac M{M^2+p^2}\right)'
        \left(\frac M{M^2+r^2}\right)'
        -\frac{4M^4}{(M^2+p^2)^2(M^2+r^2)^2}.
$$
因此 $R_X$ 及其任意导数均受 $a_X$ 的有限阶**正阶**导数在该紧段的上确界控制。具体可先合并分母，用
$$
  \frac1{A^j B^l}=\frac{\Gamma(j+l)}{\Gamma(j)\Gamma(l)}
     \int_0^1\frac{t^{j-1}(1-t)^{l-1}}{(tA+(1-t)B)^{j+l}}\,dt .
$$
分子 $M^2$ 的多项式按 $M^2+tp^2+(1-t)r^2$ 展开，得到 $a_X$ 在 $\sqrt{tp^2+(1-t)r^2}$ 处的有限阶导数。全式杀掉常数 $a_X$，故零阶处可减去同一个固定值。各阶积分系数在紧段一致可积。这也适用于对参数微分后的核。于是 $j_X$ 的全部纯 $p$ 导数有可积上盖，交换两参数和上面的 Sobolev 步骤即得断言。由 (1) 这同时处理了 $L_X$。

**计算平均。** 按 02 双动量核的中心窗 $h_n$，用窗内 $h_n^2$ 加权的共同平坦密度作参照。(1) 第一行的质量项减去参照后趋零，见该稿 (2)。平坦参照在长度项中取正弦的真长度，故由上面的有理导数恒等式使两项相消。真实奇部的内积是同号内积减反号内积的一半，因而按 02 双动量核 (1) 与 $k$ 的负一次齐次性，剩项为 $K(s)/(pr)^{3/2}$。用绝对可积性撤窗，得 (3) 首行。

由 (1) 第二行再微分，得到
$$
     \int L_X(p,r)d\mathfrak m(X)
        =\frac{(\partial_s^2-1/4)(\sinh^2s\,K(s))}{2(pr)^{3/2}}.
$$
[02 换轴速度 (3)](../../20261211-ising-c4-02-entropy/infinite/speed.md#公式)取两符号之差，再除以二就是两份奇部的极化能量。先在 $pr=1$ 用该式，再用齐次性即得 (3) 末行。在 (2) 取平均，所有导数修正由不变性及正阶导数的绝对可积性消去。正性结论随即由[单调量 (1)](monotonicity.md)及[单条零值排除](single.md)给出。

**范围。** 未将单条切线的 $q\mathcal G_X(q)$ 当作无量纲单调函数。压力式不要求 $A,C$ 对易或剪切总量有限，也未证明正则化压力非正。
