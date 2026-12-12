# 用双曲线输运识别弱极限的磁零点

用[长段输运 (1)](hyperbola.md)、t16v [倾斜首态 (3)–(4)][tilt]、[双楔图核 (1)、(3)][core]、t16w [单磁质量和长度支撑 (1)–(2)][support]及 05 [质量窗稠密性][dense]的候选输入。以下去掉 t16v [单点定标 (2)–(5)][anchor]中辨认磁投影时的二点幂及物理能量前件，代之以沿一段尺度的范数上盖。保留其光面坐标和固定切线上的质量嵌入。结论不含幅度取等。

## 换元和上盖

固定一枚实际切线 $X$，$K_X(1)=1$。取任意 $\epsilon\downarrow0$，令
$$
   r=(\epsilon^{-1}+\epsilon)/\sqrt2,\quad
   l=(\epsilon^{-1}-\epsilon)/\sqrt2,\quad
   s=1-l/r,\quad Y=X_{[r]}=X(r\,\cdot)/g_X(r).
$$
于是 $s r^2=1+\epsilon^2$。取 $Y\to Y_*$ 的子列，$\lambda_Y\to d$，$a_Y=\lambda_Y/2$，$a_*=d/2$，$b_*=\lim b(Y)=b(Y_*)$，这里 $b(Y)$ 是 10 [带边系数 (1)][flow]。$\lambda_Y$ 是半径一的首谱。下面仅要求 $d>1$，不假设 $K_X$ 或 $K_{Y_*}$ 是幂。

写 $L_Y(u)=u^{a_Y}g_Y(\sqrt u)\|e^{(1-u)P_Y}v_1^Y\|$ 如[微分式 (4)](light.md)。假设对某个固定 $0\le\kappa<(1-\beta)/2$，
$$
 \boxed{\qquad
    \sup_{\epsilon}\ \sup_{s\le u\le1/2}(s/u)^\kappa L_Y(u)<\infty .
        \qquad}                                                     \tag{1}
$$
特别可用共同上盖 $\kappa=0$。任意有界数量的初始项可以删去。取实推进 $U_\epsilon$ 如[图核的规范][core]，在 $X$ 自身的空间中令
$$
        Z_\epsilon=\frac{s^{a_Y}}{g_X(r)}\,U_\epsilon e^{lP_X}v_r^X .
$$
其范数与 $L_Y(s)$ 的比为 $1/g_X(\sqrt{1+\epsilon^2})\to1$。

## 从弱极限到长度分布

在本页光面外变量为 $b>0,k\in\mathbb R$，另一个光动量为 $a'=(M^2+k^2)/(2b)$，外测度 $db\,dk/b$。$\Lambda$ 作用在内部 Hilbert 空间，单磁等距嵌入 $I:L^2(d\rho_X)\to\mathcal K$。$b$ 与标量 $b_*$ 分开。对 $Z_\epsilon$ 的任一弱极限 $Z$，存在内部向量族 $V(b)$，使
$$
 \boxed{\begin{aligned}
      Z(b,k)&=e^{-b-k^2/(2b)}b^{(d-1)/2} V(b),\\
      V(b)&=e^{-(b-c)\Lambda^2/2} V(c)\quad(0<c<b).
 \end{aligned}}                                                     \tag{2}
$$
在每一有界长度带上，记 $C_S=\mathbf1_{\Lambda\le S} e^{b\Lambda^2/2}V(b)$。它与 $b>0$ 无关，按长度截断相容。记 $C$ 表相应的分布向量。新的结论为
$$
 \boxed{\qquad
       \langle I F,C\rangle
             =\frac{b_*}{\sqrt{2\pi}\,2^{a_*}\Gamma(a_*)}
                            \overline{F(0)}
              \qquad(F\text{ 为偶 Schwartz 质量窗}).
       \qquad}                                                      \tag{3}
$$
特别若 $b_*\ne0$，任何弱极限都非零。若 $F(0)=1$ 且 Fourier 支在 $[-S,S]$，则
$$
          \|C_S\|^2\ge
                   \frac{|b_*|^2}
             {2\pi\,2^d\Gamma(d/2)^2\int |F|^2d\rho_X} .             \tag{4}
$$
这条下盖使用实际磁谱，未要求其有密度。

## 弱方程不需整份物理能量

中心搬移后如[倾斜稿 (3)][tilt]，写 $C_\epsilon^{\rm pos}$ 为该稿的二次位置型，$Q_{\rm light}=b(-\partial_k^2+\Lambda^2)$，$J=-i b\partial_b$。在型对偶有
$$
   [C_\epsilon^{\rm pos}+2(b+\epsilon^2 a')
         +2i(1-\epsilon^2)J-\lambda_Y(1+\epsilon^2)]Z_\epsilon=0 .
$$
用实部与范数上盖可得一致的 $C_\epsilon^{\rm pos}$ 型上盖及
$\|(b+\epsilon^2a')^{1/2} Z_\epsilon\|\le C$。这两项已经足够使用[图核 (3) 的证明][core]。具体地，有界位置截断时只出现 $(b+\epsilon^2a')^{1/2} Z_\epsilon$，它弱趋于 $b^{1/2}Z$，因为把乘子移到 $a',b$ 在有界段上的稠密测试槽后有强收敛。再用一致范数界即可识别并得到 $Z\in\operatorname{Dom}\sqrt b$。另外一槽是固定图核，位置尾一致，故仍可按 Cauchy 去截断，并得 $Z\in\operatorname{Dom}\sqrt{Q_{\rm light}}$。推进项的导数移给固定槽。径向性经共轭给零旋转等式，先对固定群光滑向量取极限，此处只需 $Z_\epsilon$ 有界。其余图核稠密及解除 $b,\Lambda$ 截断的步骤同该两稿。故
$$
       (Q_{\rm light}+2b+2iJ-d)Z=0,\qquad (b\partial_k+k)Z=0 ,
$$
按[倾斜稿 (4)][tilt]即得 (2) 前两行。**没有**其最后一行的 $M V(b)$ 信息，以下不用该行。

由 (2) 积分 $k$ 再积分 $b$，得
$$
 \|Z\|^2=\sqrt\pi\,\Gamma(d-1/2)
          \int_{[0,\infty)}(2+S^2)^{-(d-1/2)}\,d\|C_S\|^2 .         \tag{5}
$$
原点的长度原子按跳量计。特别 $C$ 在足够高有限次 $\Lambda$ 图上连续。由[长度支撑 (2)][support]，任一偶 Schwartz 窗 $F$ 的 $I F$ 在全部这些图中，映射按 Schwartz 拓扑连续。确实按 Fourier 原像在 $\pm S$ 二幂带上分割，每段的 $L^2(d\rho_X)$ 范数按任意负幂衰减，长度上盖为该段外半径，逐段求和即可。因而
$$
                \lim_{b\downarrow0}\langle I F,V(b)\rangle
                               =\langle I F,C\rangle
$$
且对紧的 Schwartz 窗族一致。

## 使外动量和输运参数同时趋零

这是识别 (3) 的步骤。固定 $0<\rho<1/4$，在 $Y$ 的单位用[双曲线 (1)](hyperbola.md)，参数选成
$$
                         \sigma=s/\rho,\qquad t=\rho .
$$
保持乘积为 $s$。任取 $f,D_0,g_0$ 如该稿，令 $\epsilon\downarrow0$。按 (1)，输运误差积分中的 $L_Y(s/u)\le C u^{-\kappa}$，所以
$$
 \limsup_{\epsilon\to0}
  |W_Y(s/\rho,\rho;f,D_0)-b_* c_{f,*}D_0(0)|
                  \le C_{f,D_0,g_0}\rho^{(1-\beta)/2-\kappa},
 \qquad
  c_{f,*}=\frac{\int f(x)x^{a_*-1}e^{-x}dx}{2^{a_*}\Gamma(a_*)}.      \tag{6}
$$

把左边改回 $X$ 的单位并实推进。此时 $\sigma N_Y,\rho B_{-,Y},\sqrt s k_Y$ 分别变成 $b/\rho,(1+\epsilon^2)\rho a',\sqrt{1+\epsilon^2} k$。点磁除以 $g_X(r)$，新的水平指数多出
$$
                e^{-(1/\rho-1)(b-\epsilon^2a')}.
$$
在固定 $\rho$ 上，乘此因子后的 $Z_\epsilon$ 范数仍有共同上盖，只需对它换用 $L_Y(s/\rho)$，其它因子为 $\rho^{a_Y}/g_X(\sqrt{(1+\epsilon^2)/\rho})$，对固定 $\rho$ 有界。故沿原弱收敛子列，乘后向量弱趋于 $e^{-(1/\rho-1)b} Z$，先在 $a',b$ 有界的谱带检验，再用该上盖。不能把正号指数 $e^{(1/\rho-1)\epsilon^2a'}$ 单独判为一致有界。与它配对的波由 $D_0$ 快降及 $f,g_0$ 的固定支撑在二次空间强收敛。所以 $W_Y$ 的极限正好是
$$
  \rho^{-a_*}\int f(b/\rho)g_0(k)e^{-(1/\rho-1)b}
        \left\langle I\!\left[D_0\!\left(
             \rho\frac{m^2+k^2}{2b}\right)\right],Z(b,k)\right\rangle
                        \frac{db\,dk}b .                           \tag{7}
$$

现在才令 $\rho\downarrow0$。代入 (2)，取 $b=\rho x,\ k=\sqrt{\rho x}\,u$，所有 $\rho$ 幂恰好消去。磁窗变为 $D_0(m^2/(2x)+\rho u^2/2)$，对 $x$ 在固定正紧段、$u$ 任意，这族窗有共同 Schwartz 半范数上盖。外乘 $e^{-u^2/2}$，用 (5) 后的图连续性支配收敛，得 (7) 趋于
$$
       \sqrt{2\pi}\int f(x) x^{a_*-1}e^{-x}
                  \langle I[D_0(m^2/(2x))],C\rangle\,dx .
$$
与 (6) 比较，因 $f$ 任意、被积因子关于 $x$ 连续，可取 $x=1/2$，即得 (3) 在 $F(m)=D_0(m^2)$ 上成立。允许将[质量窗](light.md#质量窗)的 $1/4$ 次幂前加任何固定正常数，并变化 $w$，Laplace 反演和其余上盖不变。由 05 [质量窗稠密性][dense]即得全部偶 Schwartz 窗，复数情形按反线性。最后 (4) 用长度支撑与 Cauchy。

[tilt]: ../../20261211-tangent-uniqueness/shell/ground/tilt.md
[core]: ../../20261211-tangent-uniqueness/shell/ground/core.md
[anchor]: ../../20261211-tangent-uniqueness/shell/ground/anchor.md
[support]: ../../20261211-conformal-locality/light/scalar.md
[dense]: ../../20261211-ising-c4-05/energy/packet.md
[flow]: ../../20261211-ising-c4-10-replica-coupling/orbit/flow.md
