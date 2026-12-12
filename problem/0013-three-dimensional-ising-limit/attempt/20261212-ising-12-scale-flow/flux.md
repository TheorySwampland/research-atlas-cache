# 半圆跨点的整份光荷与长波

Lacia，ising-12。固定三维单位键最近邻、精确临界、零场、无限体积自由态的任一实际磁切线 $X$。用增广网，记 $K=K_X,\ K(1)=1$。本稿接 10 [整半圆 (1)–(5)](../20261211-ising-c4-10-replica-coupling/orbit/arc.md)的一个具体问题。深度趋零时，能否把两点的一阶差各自局域到相应端点附近。以下给出**逐光向动量和完整位置谱**的计算。两点项在任意固定的非空横向开窗上都有同阶正质量。真实压力需要两侧的抵消。

采用 t16w [单磁波 (1)](../20261211-conformal-locality/light/scalar.md)、08 [剖面测度](../20261211-ising-c4-08-even-spectrum/ward/measure.md)、02 [逐切线通量](../20261211-ising-c4-02-entropy/balance/ward.md)和[逐切线二阶矩 (1)](../20261211-ising-c4-02-entropy/review/orbit.md)、[两光坐标 (1)](../20261211-ising-c4-02-entropy/isolate/mixed.md)及其候选输入。所读 Git 对象依次为 5064b929、ade37044、49d4cf4c、39dc20aa、ffc0bc0e。08 原稿关于二阶矩的概率版本不足以直接给逐切线结论，后者取 02 的输入。

## 一枚波与两枚波

用 $u=t-x,\ v=t+x$，相位 $au+bv-iky$，$4ab=M^2+k^2$，谱测度为 $db\,dk/b$ 乘内部谱。记 $Y=i\partial_k$，$p$ 为内部交换谱的随机概率测度，具有均值零与二阶矩 $\Lambda^2$。记
$$
        H_f=b\int f(Y+x)\,p(dx),\qquad
        H_1=b,\quad Q=H_{x^2}=b(Y^2+\Lambda^2).
$$
$H_f$ 按谱积分读。本页对一般 Borel $f$ 只用此定义，不另断言相应的几何模包含。对两点 $(0,d,\pm y)$，$d>0$，置 $R=\sqrt{d^2+y^2}$。楔模四分之一次幂后的磁波为 $\eta_\pm=\Psi(id,id,\pm y)$，另记 $\psi_R=\Psi(iR,iR,0)$。则对任意有界联合谱函数 $F$，
$$
 \boxed{\quad
       \langle\eta_+,F(b/d,Y,p)\eta_-\rangle
           =\langle\psi_R,F(b/R,Y,p)\psi_R\rangle .
       \quad}                                                      \tag{1}
$$
所以整个跨点联合谱是正的。具体地对任意联合谱窗 $E$，
$$
   \langle\eta_+,\mathbf1_E(b/d,Y,p)\,H_f\eta_-\rangle
     =\frac dR\langle\psi_R,\mathbf1_E(b/R,Y,p)\,H_f\psi_R\rangle .
                                                                  \tag{2}
$$
允许 $|f(x)|\le C(1+x^2)$，因为各枚热波均在 $\sqrt Q$ 域，按型截断即可。

令 $s=b/d,\ u_s=J[\exp(-M^2/(4s))],\ g(s)=\|u_s\|^2$ 如[纤维稿](cone/fiber.md)。对 $k$ 取酉逆 Fourier 变换，
$$
    \eta_\pm(b,Y)=
       \sqrt{2s}\ e^{-d^2s-s(Y\mp y)^2}u_s .
$$
两槽的外系数相乘恰为 $2s e^{-2R^2s-2sY^2}$，$db/b=ds/s$，这就证明 (1)。同理允许两枚点的横向中点非零，在右边把 $\psi_R$ 横移到该中点即可。

## 横向分布的密度

令 $B_R=\langle\psi_R,b\psi_R\rangle=-K'(2R)/2$。以 $p_s$ 表 $p$ 在归一化内部波 $u_s/\sqrt{g(s)}$ 上的平均概率。由 (1)–(2) 对 $H_f$ 积分，设
$$
 \begin{aligned}
     \mathcal N_R(dx)
          &=B_R^{-1}\langle\psi_R,H_{\mathbf1_{dx}}\psi_R\rangle
            =\frac{R}{d B_R}
                        \langle\eta_+,H_{\mathbf1_{dx}}\eta_-\rangle,\\
     G_s(x)&=\sqrt{2s/\pi}\exp(-2s x^2),\\
     d\omega_R(s)&=\frac{\sqrt{2\pi}\,R}{B_R}
                s^{1/2} e^{-2R^2s}g(s)\,ds .
 \end{aligned}
$$
则 $\omega_R$ 为概率，$\mathcal N_R$ 具有概率密度
$$
 \boxed{\quad
       n_R(x)=\int_0^\infty(G_s*p_s)(x)\,d\omega_R(s) .
       \quad}                                                     \tag{3}
$$
这是磁热波的光向动量加权位置分布，和半圆上选择的角度无关。$G_s$ 的方差为 $1/(4s)$。由[逐纤维稿 (1)–(3)](cone/fiber.md)的记号和上盖，
$$
   \int x^2dp_s(x)=\frac{q(s)}{2s},\qquad
                   0\le q(s)\le j(s)-l(s)\le C .
$$
因此令 $\delta_-=\alpha-1/2>0$，$0<\lambda<1<A$，在一切 $X,R$ 上一致有
$$
 \begin{aligned}
   &\int_{\{R^2 s<\lambda\}\cup\{R^2 s>A\}}
        \left(\int (1+x^2/R^2)(G_s*p_s)(x)\,dx\right)d\omega_R(s)
               \le C(\lambda^{1/2+\delta_-}+e^{-A}),\\
   &\hspace{27mm}
       \inf_{|x|\le H R} R n_R(x)\ge c_H>0\qquad (0<H<\infty).
 \end{aligned}                                                     \tag{4}
$$
首式以 $v=R^2s$ 换元，$\omega_R$ 密度正比于 $v^{1/2}e^{-2v}g(v/R^2)/g(1/R^2)$，归一常数上下有界。内层至多 $1+C/v$，由滑动幂积分即得。次式只取 $1\le v\le2$，其质量有统一正下盖。此时 $p_s([-C_0R,C_0R])\ge1/2$ 对固定充分大 $C_0$ 成立，卷积里的 Gaussian 在相应紧段有下盖。$n_R$ 在 $|\Im x|<R$ 还全纯，因为虚移只付 $e^{2s(\Im x)^2}$。这里不要求 $p_s$ 有密度。

特别当 $R$ 固定、$d\downarrow0$，(2) 中除去 $b$ 在 $[\lambda d/R^2,A d/R^2]$ 以外的部分，误差在 $|f|\le1+x^2/R^2$ 时至多为首式右边乘 $d B_R/R$。每个固定下截断 $b\ge b_*>0$ 上，配对一致为 $O_R(d e^{-R^2 b_*/d})$。故小光向动量的一整档不可丢弃，单独在任何远离零的频窗证明横向局域都不会控制跨点的一阶系数。

## 一阶目标是两份正量的比较

记 $L(R),I(R),D_X(R)$ 如[压力稿 (1)](pressure.md)，$P_X$ 为 t16w 的端点取零的线段二重原函数。令 $m_R(z)=R\,n_R(Rz)$，则
$$
 \boxed{\begin{aligned}
    2R P_X(2R,1/2)&=R^2 B_R-\langle\psi_R,Q\psi_R\rangle,\\
    \frac{4P_X(2R,1/2)}{K(2R)}
        &=L(R)\int_{\mathbb R}(1-z^2)m_R(z)\,dz,\\
    D_X(R)&=I(R)-L(R)\left(1+\int_{\mathbb R} z^2 m_R(z)\,dz\right).
 \end{aligned}}                                                    \tag{5}
$$
首式用 02 两光坐标 (1) 的单侧式，或直接用压力稿 (6)。代入 $B_R=L(R)K(2R)/(2R)$ 即得其余两式。平行的另一向光荷取时间反射，零时两点的结果相同。故 10 半圆 (4) 的 $4dP_X(2R,1/2)$ 正是 $2\langle\eta_+,(R^2 b-Q)\eta_-\rangle$。这只识别了原格有界压缩的一阶读数，未把压缩自身当成剖面乘子。

横反射给密度为偶函数。将外段反演，第二式中的积分为
$$
      2\int_0^1(1-z^2)\big(m_R(z)-z^{-4}m_R(1/z)\big)dz .            \tag{6}
$$
由 (4)，内外两份正积分各自均有与切线和半径无关的严格正常数下盖，取 $z$ 在 $[1/3,1/2]$ 即可。它们上盖也一致，由 (4) 的矩估计直接给出。若对每条实际切线固定 $R=1/2$ 可将 (6) 上盖为零，则按 t16w [中点判据](../20261211-conformal-locality/escape/length/README.md)所列前提可得完整 C。另一个条件是对每条实际切线在某个 $R$ 使第二矩达到 $I(R)/L(R)-1$，由压力稿的单处严格性即可。均未证明。特别不应预设 (6) 内的密度差有一侧符号。

**核验范围。** 仅用磁波 Fourier 规范、剖面二阶矩和单侧系数，已核对 (1) 的 $b$ 缩放与 (5) 的因子二。未交换原格、曲率、深度三重极限。
