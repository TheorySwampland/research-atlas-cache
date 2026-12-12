# 能量和位移的有限部

ising-04，Lacia。固定 [题定三维原格](../../../problem.md) 的同一实际磁切线 $X$，同格同单位双层，按任一 $t>0$ 耦合。$K$ 为未耦合的单层二点。以下使用 [薄层 (1)](sheet.md)、[墙面 (2)](wall.md)、[双镜面 (1)](../mirror.md)、[镜面余项 (1)](../remainder.md) 及其候选输入。写 $A=H-T$ 为该镜面余项，**不带剂量下标**，与 [厚间隙的面积量](gap.md) $A_t(h)$ 分开。$H=t^2 Q_t$，$Q_t$ 是未乘剂量的竖键截断。记
$$
 \begin{aligned}
   U(s)&=2\pi\int_s^\infty r K(r)^2\,dr,
       &C_t^{\rm fin}&=2\pi\int_0^\infty r[H(r)-t^2K(r)^2]\,dr,\\
   D_t^{\rm fin}&=2\pi\int_0^\infty r A(r)\,dr ,
       &R_j(s)&=\tfrac12\int m e^{-ms}\,d\chi_{j,t}(m),
                           \qquad j=E,P .
 \end{aligned}
$$
两个常数都绝对收敛。近处 $|H-t^2K^2|\le C(1+K)$、$A$ 有界，远处 $0\le A\le H$ 且 $H$ 三维可积，$K^2$ 在二维远处可积。由 [镜面余项的严格量级](fraction.md) 还有 $D_t^{\rm fin}>0$。

## 每个剂量的二阶项

记 $\zeta_t$ 为在双层中撤去厚 $h$ 的带所得 [能量方差测度 (3)、(6)](gap.md)，$B_t(h)$ 为单位面积压强损失。则
$$
 \boxed{\begin{aligned}
    \zeta_t((0,h]) &= t^2\int_0^h U(s)\,ds + h C_t^{\rm fin} + o(h),\\
    hE-B_t(h) &= t^2\int_0^h (h-s)U(s)\,ds
                                   +\tfrac12 h^2 C_t^{\rm fin}+o(h^2).
 \end{aligned}}                                                     \tag{1}
$$
确实，在 [薄层 (1)](sheet.md) 取 $x=0$ 及 $v=-t\mathbf1_{S_h}$。按墙面公式，
$$
             \zeta_t((0,h])=\int_0^h J_t(s)\,ds+o(h),\qquad
             J_t(s)=2\pi\int_s^\infty r H(r)\,dr .
$$
而 $J_t(s)-t^2 U(s)=C_t^{\rm fin}+O(s^{2-2\beta})$。再按 $h$ 积分即得 (1)。由 $U(s)\to\infty$，本端 [短距稿 (1)–(4)](short.md) 原先对剂量的几乎处处限制由此去掉。

## 只与两切口相减

还有
$$
 \boxed{\quad
    \zeta_t((0,h])=
          \int_0^h [R_E(s)+3R_P(s)]\,ds-h R_P(h)
                                   +h D_t^{\rm fin}+o(h).
       \quad}                                                       \tag{2}
$$
这里的余项不再扣裸 $K^2$。按 [镜面谱的定义](../mirror.md#不等式)，
$$
            H=A+F_E-r F'_P,\qquad
            2\pi\int_s^\infty r F_j(r)\,dr=R_j(s).
$$
对 $-r F_P'$ 分部积分给
$$
       J_t(s)=R_E(s)+2R_P(s)-s R'_P(s)+2\pi\int_s^\infty r A(r)\,dr .
                                                                    \tag{3}
$$
无穷端项由两份谱的任意负矩界消失。$sR_P(s)\to0$ 由 $R_P$ 非增且可积。故从零积到 $h$ 得 (2)，因为 $A$ 在零点附近有界。特别，若以 [相对位移差额 (4)](response.md) 的测度 $\mathcal D_t$ 记，则
$$
      \mathcal D_t((0,h])
             =\int_0^h [R_E(s)-\tfrac13 R_P(s)]\,ds+h R_P(h)
                                    -hD_t^{\rm fin}+o(h).          \tag{4}
$$
$D_t^{\rm fin}$ 可由两套操作单独测得。它与 $C_t^{\rm fin}$ 并非同一定义。

在 (3) 上用 Tonelli 及分部积分，还得到
$$
    2\!\int_0^\infty J_t(s)\,ds
       =S_t(0)-E=e+3p+\int_{\mathbb R^3} A .
$$
本式中的 $S_t(0)$ 为 [计数结构因子](../structure.md) 的零频值。由 [三维磁响应 (7)](../riccati.md#其余响应和右导数)，它等于对数剂量的右导数。严格的正余项控制是对 $e+3p$ 的上盖。所缺的 $e+4p/3\ge E-P$ 是另一侧的估计，以上近端展开尚未给出它。
