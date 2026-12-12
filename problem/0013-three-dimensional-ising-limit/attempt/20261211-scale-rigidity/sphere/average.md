# 实际磁二点的一个角平均给出锐下界

沿用[磁零点 (1)–(7)](residue.md)及该稿的候选输入。设固定切线为 $X$，沿所取大半径列 $r$，$X_{[r]}\to Y_*$，$d=\lambda_{Y_*}>1$，$b_*=b(Y_*)$。假定同稿 (1) 的范数上盖，令 $Z$ 为相应的任意弱极限。另用 t16w [单磁谱 (1)–(2)][support]、[长度取等的整场后果][select]及 02 [磁标量 (3)–(5)][scalar]。后者只在二点已得幂律之后用于实际质量空间。

记
$$
    \mathcal H_d(X)=\frac2\pi\int_0^{\pi/2}
          (2\sqrt2\cos u)^d K_X(2\sqrt2\cos u)\,du ,
              \qquad A_d=(2\sqrt2)^{-d}.
$$
实际 $K_X(1)=1$。由于 $d-2\beta>-1$，此量一致有界、严格离零且对 $X,d$ 连续，$d$ 在首谱的共同紧段。无须 $K_X$ 为幂。结论为
$$
 \boxed{\qquad
          \mathcal H_d(X)\|Z\|^2\ge A_d |b_*|^2 .
       \qquad}                                                      \tag{1}
$$
若 $b_*\ne0$ 且取等，则 $K_X(R)=R^{-d}$，并且 $X$ 的整场律以维数 $d/2$ 伸缩。这里不要求 $X$ 与 $Y_*$ 相同，也不要求所有弱极限都取等。

## 参考长度窗

写 $\delta=(d-1)/2>0$（本页为参考参数，区别于[分频稿](packet.md)中的滑动上幂差）。令
$$
    d\rho_d(m)=\frac{m^{2\delta-1}dm}{2\pi\Gamma(2\delta)},\qquad
    n_d(S)=\rho_d([0,S]),\qquad
    c_d=\frac1{\sqrt{2\pi}\,2^{d/2}\Gamma(d/2)}.
$$
因此 $(2\pi/R)\int e^{-Rm}d\rho_d(m)=R^{-d}$。记实偶窗
$$
  F_S(m)=S^\delta m^{-\delta} J_\delta(mS)
       =\frac{n_d(S)}{c_d}\,
                   {}_0F_1(\delta+1;-m^2 S^2/4).
                                                                    \tag{2}
$$
这里 $J_\delta$ 表第一类 Bessel 函数。等式用幂级数和 Gamma 倍角公式，$F_S(0)=n_d(S)/c_d$。其 Fourier 支撑在 $[-S,S]$。确实右侧超几何函数等于 $[-1,1]$ 上密度正比于 $(1-x^2)^{\delta-1/2}$ 的概率分布对 $\cos(mSx)$ 的均值，逐项用 Beta 积分即得。$F_S$ 属于实际 $L^2(\rho_X)$，因为上述表示分部积分或两端分带给 $O_S((1+m)^{-\min(1,\delta+1/2)})$。具体在 $\delta<1/2$ 时截去两端 $1/m$ 并对中段作一次分部，两个代价均为 $O(m^{-\delta-1/2})$，其余情形直接用有界变差。实际磁谱累积上幂 $2\beta-1<1/2$ 足够。

按[磁零点稿 (3)](residue.md)和[长度支撑 (2)][support]，有
$$
               I F_S=\mathbf1_{\Lambda\le S} I F_S,\qquad
               \langle I F_S,C_S\rangle=b_* n_d(S).                \tag{3}
$$
可将 $F_S$ 乘以趋于一的有界 Schwartz 窗，窗在零点值一、Fourier 支撑趋于零。这在磁二次空间强收敛，长度上盖 $S+o(1)$，过极限时统一与 $C_{S+1}$ 配对，再由支撑得 (3)。$F_S$ 关于 $S>0$ 二次连续。$C_S$ 为右连续的相容截断。

## 两份长度积分

取
$$
       w_{d,T}(S)=\frac{2\sqrt\pi\,\Gamma(d+1/2) S}
                                  {(T^2+S^2)^{d+1/2}},\qquad T>0 .
$$
则
$$
 \boxed{\begin{aligned}
       \int_0^\infty w_{d,\sqrt2}(S)\|C_S\|^2\,dS &=\|Z\|^2,\\
       \int_0^\infty w_{d,T}(S)n_d(S)\,dS &=(2T)^{-d},\\
       \int_0^\infty w_{d,T}(S)\|I F_S\|^2\,dS
               &=\frac2\pi\int_0^{\pi/2}
                         (\cos u)^d K_X(2T\cos u)\,du .
 \end{aligned}}                                                     \tag{4}
$$
第一行直接由[磁零点稿 (5)](residue.md)对 $(2+\Lambda^2)^{-(d-1/2)}$ 分层，包括长度零处。第二行把 $S^2/T^2$ 作变量，用 Beta 积分及倍角公式。

为核对第三行，先固定 $m>0$。有
$$
     J_\delta(mS)^2=\frac2\pi\int_0^{\pi/2}
                                  J_{2\delta}(2mS\cos u)\,du .
$$
可直接比较级数。左侧第 $j$ 项卷积中用
$\sum_{l=0}^j\binom{j+\delta}{l}\binom{j+\delta}{j-l}
 =\binom{2j+2\delta}{j}$，右侧对每项积分 $\cos^{2j+2\delta} u$ 给同一系数。再用
$$
   \int_0^\infty
       \frac{S^{2\delta+1}J_{2\delta}(xS)}
                       {(T^2+S^2)^{2\delta+3/2}}\,dS
          =\frac{\sqrt\pi\,x^{2\delta}}
                  {2^{2\delta+1}T\Gamma(2\delta+3/2)}e^{-Tx}.
$$
确实将分母写成参数 $q$ 的 Gamma 积分，$S$ 上的 Gaussian 积分由级数给 $x^{2\delta}(2q)^{-2\delta-1}e^{-x^2/(4q)}$。再用 $\int_0^\infty q^{-1/2}e^{-T^2 q-x^2/(4q)}dq=\sqrt\pi e^{-Tx}/T$，这是通常 Gaussian 积分，也可对 $x$ 求导并令 $q\mapsto x^2/(4T^2 q)$ 验证。固定 $m$ 的换序绝对可积，例如用上述余弦表示给 $|J_{2\delta}(xS)|\le C(xS)^{2\delta}$，尾为 $O_m(S^{-2})$。每个固定 $q$ 下级数积分也绝对收敛。合并得到
$$
     \int_0^\infty w_{d,T}(S) F_S(m)^2\,dS
             =\frac2T\int_0^{\pi/2}(\cos u)^{d-1}e^{-2Tm\cos u}\,du .
$$
此时两侧均为非负积分，按实际磁谱积分并用 $K_X(R)=(2\pi/R)\int e^{-Rm}d\rho_X(m)$，证第三行。没有在变号的 Bessel 乘积展开中先积分无界的磁质量。

## 一次 Cauchy 及其取等

在测度 $w_{d,\sqrt2}(S)dS$ 的向量二次空间中，以两槽 $I F_S,C_S$ 使用 (3)–(4)，得到
$$
           |b_*|^2 A_d^2
                \le A_d\mathcal H_d(X)\,\|Z\|^2 .
$$
即 (1)。取等且 $b_*\ne0$ 时，对全部 $S>0$ 有
$$
       C_S=\frac{b_*}{\mathcal H_d(X)} I F_S,\qquad
             \|I F_S\|^2=\mathcal H_d(X)n_d(S) .                    \tag{5}
$$
从几乎处处到全部用前述右连续性。第二式再按**任意** $T$ 应用 (4)，得
$$
      \int_0^{\pi/2}
             [(2T\cos u)^d K_X(2T\cos u)-\mathcal H_d(X)]\,du=0 .
$$
令 $G(v)=[v^{d/2}K_X(\sqrt v)-\mathcal H_d(X)]/\sqrt v$，$v=(2T\cos u)^2$，得 $\int_0^x G(v)(x-v)^{-1/2}dv=0$ 对所有 $x>0$。$G$ 在零端局部可积由 $d-2\beta>-1$。同一 Abel 积分再做一次即得 $\pi\int_0^x G=0$，故 $K_X(R)=\mathcal H_d(X) R^{-d}$。轴距一归一给 $\mathcal H_d(X)=1$，滑动幂给 $2\alpha\le d\le2\beta$。

最后 $\rho_X=\rho_d$，由 Laplace 唯一性。此时可用 t16v [单点定标 (4)][anchor]的酉 Hankel 变换 $\mathcal B$，其核为 $c_d^{-1}{}_0F_1(\delta;-m^2 R^2/4)$，这里 $c_d=2^\delta\int e^{-m^2}d\rho_d(m)$。将 $R$ 从零积到 $S$ 得 (2)，故 $F_S=\mathcal B^*{\bf1}_{[0,S]}$。由 (5) 首式与 $C_S$ 的截断相容性，
$$
    \mathbf1_{\Lambda\le l}\, I\mathcal B^*{\bf1}_{[0,S]}
           = I\mathcal B^*{\bf1}_{[0,\min(l,S)]}.
$$
对阶梯函数线性延伸再取闭包，得到完整长度交织。按 t16w [整场选择第一步][select]，这条切线是真正的尺度固定点。上述一次 Cauchy 的反向仍缺，见[单边判据](bound.md)。

[anchor]: ../../20261211-tangent-uniqueness/shell/ground/anchor.md
[support]: ../../20261211-conformal-locality/light/scalar.md
[select]: ../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
