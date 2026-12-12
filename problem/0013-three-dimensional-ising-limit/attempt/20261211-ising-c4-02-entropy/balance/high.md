# 单纤维上的高横动量测度

ising-c4-02，Lacia。依赖[逐切线两光线向量式](vector.md)、[有理接触和式](rational.md)与主端的[高横动量等距推导](../high.md)及其速度饱和输入。本页在一枚任意切线上使用这些候选推导。所有内积均为第二槽线性，$D_X=\rho_{2,X}$ 为真实剪切质量测度。

## 结论

在实轴上以 $x$ 表光向剖面的位置，$X_{\rm pos}$ 表 $\mu$ 等距膨胀中的相应位置算子，避免与实际切线 $X$ 混同。使用主端[膨胀向量 (1)](../high.md)
$$
       A_q=q^2\big((e^{-iqX_{\rm pos}}-1)\iota Z
                                  -e^{-iqX_{\rm pos}}\iota v_q\big).
$$
若 $g(x)=\int\varphi(q)e^{iqx}dq$ 光滑紧支且支撑不含零，则
$$
       \left\|\int\varphi(q) A_q\,dq\right\|^2
                 =\int |g'(x)|^2\,d\tau_X(x),\qquad
       \boxed{\quad d\tau_X(x)=
         \frac18\int_0^\infty M^3e^{-M|x|}\,dD_X(M)\,dx .\quad}       \tag{1}
$$
亦即 $\tau_X$ 的密度在零外正好为平面剪切核 $k_{2,X}(|x|)/8$。在主端的平滑偶平均下，
$$
     \operatorname{av}_L v^2\langle Z_v,\mu(dx) Z_v\rangle
                               \longrightarrow \tau_X(dx)
                        \quad\text{在 }x\ne0\text{ 上模糊收敛}.
$$
进而任意 $q,r\ne0$，$p=q-r$，有
$$
 \boxed{\quad
      \langle Z_q,\nu(p)Z_r\rangle
       =\int_0^\infty
        \frac{M^2p^2(M^2+qr-p^2)}
             {4(M^2+q^2)(M^2+r^2)(M^2+p^2)}
                                                     \,dD_X(M).
 \quad}                                                            \tag{2}
$$
若 $\rho_{2,X}=D\,dM$，(1) 为 $(3D/4)|x|^{-4}dx$，(2) 与主端[有号配对 (1)](../pairing.md)一致。

## 不用伸缩不变性得到测度

在[主端高横动量稿](../high.md)中，只保留至其“确定测度”的唯一性段。换元确定三次齐次性的一段在单纤维上不使用。此前各项所需输入如下。

* 由[零动量稿 (2)](zero.md)，$\|A_q\|\le C|q|^{5/2}$，因为 $\|(e^{-iqX_{\rm pos}}-1)\iota Z\|^2=2\Re\langle Z,\nu(q)Z\rangle\le C|q|$，右边按正长度带分段求和。$A_q$ 范数连续。高频型极限只用主端给定的速度饱和与[单纤维调和估计](energy.md)证明中的相同局部近似。特殊输入 $J_w[M/(1+M^2)]$ 的截断由正弦支撑给出，所有范数以 $D_X([0,L])\le CL$ 按二幂求和。
* 其 (6)–(7) 中先磨光一条轴的公式用[完整向量式 (2)](vector.md)和 $PJ_t=J_t,\ PJ_w=J_w$。在正负两行取真实 $D_X$ 的二次空间，标签系数不再含 $D$。最后误差函数 $M^2/(|v|(|v|+M)^4)$ 的二次范数仍趋零，按 $D_X([0,L])\le CL$ 即可。
* 其 (8) 的比较只用 $\|\Lambda\partial_r Z_r\|\le C|r|^{-3/2}$、$\|\kappa\partial_r Z_r\|\le C|r|^{-5/2}$、零动量稿 (2) 和调和估计。导数上盖可在[显式尾 (3)](zero.md)微分后按二幂求和，或直接由 $\partial_r Z_r=-v'_r$ 在小长度处的全空间范数及大长度处的指数尾。未加权的 $G(g')Z_v=O_g(v^{-2})$ 已在[向量稿的大总动量段](vector.md)的证明给出；在单纤维上也直接由 (2) 和有界质量增长按 07 的磨光证明相同计算。具体地，差 $T_v$ 已只有真实方向，以 $D_X$ 代替 $dM$ 即得一致有界，$W_v^*$ 由显式式子有界。
* 因而原稿对每个 $g'^2$ 的极限、模糊紧性、极化及支撑离零的唯一性都保留。得到 (1) 的等距式和一份未知的正测度 $\tau_X$，横反射及偶平均保证它为偶。下一节用单纤维剪切确定它。

在 $g(x/R)$ 上应用等距式，左边由 $\|A_q\|\le C|q|^{5/2}$ 至多 $C_g R^{-5}$。取有限个固定测试使导数平方之和在 $1\le|x|\le2$ 上有正下界，则
$$
                    \tau_X\{R\le |x|\le2R\}\le C R^{-3}.             \tag{3}
$$

## 对角反演

将等距式极化，如[主端有号配对](../pairing.md)以两端截断的
$$
                   g_q(x)=e^{iqx}-1-iqx+q^2x^2/2
$$
作测试。由 (3) 及 $\|A_q\|\le C|q|^{5/2}$，原点和无穷大的去截断论证不变。因此
$$
 \frac{\langle A_q,A_r\rangle}{qr}
       =\int(e^{-iqx}-1+iqx)(e^{irx}-1-irx)\,d\tau_X(x).           \tag{4}
$$
另一方面
$$
  \frac{\langle A_q,A_r\rangle}{q^2r^2}
      =\langle v_q,v_r\rangle-\langle Z_q,\nu(q-r) Z_r\rangle
             +\langle Z_q,\nu(q)Z\rangle+\langle Z,\nu(-r)Z_r\rangle .
                                                                    \tag{5}
$$
这只是先限在正长度带的内积展开再用零动量稿上盖。$v_q$ 的零长度部分为零，由[向量稿 (1)](vector.md)。取实结构及反射可知各项为实。这里两个端点项要保留。[有理稿 (4)](rational.md)与[向量稿 (1)](vector.md)给
$$
      \langle Z_q,\nu(q)Z\rangle
          =-\int\frac{q^2(q^2-M^2)}{4(q^2+M^2)^2}\,dD_X(M).          \tag{6}
$$
先取 $q=1$，一般 $q>0$ 用切线换元，负值用横反射。

取 $q=r\ne0$，用 $\|v_q\|^2=D_X[q^2/(q^2+M^2)]$，(4)–(6) 给
$$
 \begin{aligned}
   q^2 K(q)&=\int |e^{iqx}-1-iqx|^2d\tau_X(x),\\
       K(q)&=\int\frac{q^2(q^2+3M^2)}
                              {2(q^2+M^2)^2}\,dD_X(M).
 \end{aligned}
$$
对 $q>0$ 微分后除以 $2q$，左边可由有理上盖换序，右边由 (3) 及合并后的导数上盖换序。得到
$$
 \int x^2(1-\cos(qx))\,d\tau_X(x)
       =\int \frac12\left(1-
                   \frac{1-3q^2/M^2}{(1+q^2/M^2)^3}\right)dD_X(M).
$$
而
$$
        \int_{\mathbb R} \frac{M^3 x^2}{8} e^{-M|x|}\cos(qx)\,dx
                   =\frac12\frac{1-3q^2/M^2}{(1+q^2/M^2)^3}.
$$
取差后 Tonelli 即知 (1) 中的候选测度给相同读数。对偶测度这些测试在零以外唯一确定它。确实对 $q$ 取两次分布导数，得到 $x^4d\tau_X$ 的 Fourier 变换。由 (3) 这是温和测度，原点也局部有限，故唯一。由此得 (1)。

## 双动量的代数

在 (4) 中对单个 $M$ 的密度 $M^3 e^{-M|x|}/8$ 积分，令 $A=M^2+q^2,\ B=M^2+r^2,\ C=M^2+(q-r)^2$。结果为
$$
  \frac{M^4}{4}\left(\frac1C-\frac1A-\frac1B+\frac1{M^2}\right)
         -\frac{qr M^4}{2}\left(\frac1{A^2}+\frac1{B^2}\right)
         +\frac{qr}2 .
$$
整组再按 $D_X$ 积分，换序由 (4) 两对角及 Cauchy 给出，不把各个不收敛的部分分开积分。除以 $qr$ 代入 (5)，其余 $\langle v_q,v_r\rangle$ 的质量核为 $qr(M^2+qr)/(AB)$，两端项用 (6)。共同分母化简即得 (2)。

**核验范围。** 未由 (1) 或 (2) 推出剪切谱是常数密度。单独保持这些压缩配对并不足以证明完整接触式。
