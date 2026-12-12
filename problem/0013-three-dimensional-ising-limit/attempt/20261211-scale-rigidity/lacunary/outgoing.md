# 可变密度的一维出射波

在[径向约化 (2)](reduce.md)、[正则性 (1)](regularity.md)的前提下工作。以下给出普通正时间的强极限，包含对单磁质量测度可能的奇异部分的处理。用 $\mathcal L=W^*M^2 W$ 的自然零端自伴实现，$\mathcal T=W^* I$ 是单磁质量 $L^2(d\rho_X)$ 到 $L^2(w\,dS)$ 的酉变换，$\mathcal T^*\mathcal L\mathcal T$ 为乘 $k^2$，$k>0$ 是质量。相应的零端公式为
$$
          \kappa g(0)=\int(\mathcal T^*g)(k)d\rho_X(k)
                        \qquad(g\in\mathcal D_w).
$$
以 $\sqrt w$ 表从加权长度二次空间到普通二次空间的乘法酉。记
$$
          (\mathcal D_t v)(p)=\sqrt{2t}\,v(2tp),\qquad t,p>0 .
$$
此处 $\mathcal D_t$ 是伸缩酉，不是型域。

## 结论

存在连续处处非零的 $A(k)$ 使
$$
        \boxed{\qquad
        d\rho_X(k)=b(k)\,dk,\qquad b(k)=\frac1{2\pi |A(k)|^2}
                           \quad(k>0).
                  \qquad}                                          \tag{1}
$$
对任一 $f\in L^2(d\rho_X)$，有
$$
 \boxed{\quad
       \lim_{t\to\infty}\mathcal D_t\sqrt w\,
          e^{-iS^2/(4t)}e^{-it\mathcal L}\mathcal T f
        = \sqrt{2\pi}\,e^{-i\pi/4} A(p)b(p) f(p)
                             \quad\text{于 } L^2(dp).
          \quad}                                                    \tag{2}
$$
证明只用一维系统、酉性和[正则性 (1)](regularity.md)的任一正平移差幂。无需事先有整锥标准性或极限谱密度。

## 零端解

取实解 $\phi(S,k)$，
$$
       (w\phi')'=-k^2 w\phi,\qquad
                 \phi(0,k)=1,\quad(w\phi')(0,k)=0 .
$$
在任意有限段上 $w,w^{-1}$ 可积，故由 Volterra 迭代有唯一解，$\phi,w\phi'$ 对 $S$ 绝对连续，对 $k$ 连续且在各紧段上一致有界。具体地令
$$
       (Tg)(S)=\int_0^S\frac{dx}{w(x)}
                           \int_0^x w(y)g(y)dy .
$$
在 $[0,L]$ 用上确界范数，$\|T^j\|\le(\int_0^L w\int_0^L w^{-1})^j/j!$，只保留外积分变量的次序。$\phi=\sum_{j\ge0}(-k^2 T)^j1$。写
$$
                 U(S,k)=\sqrt{w(S)}\,\phi(S,k)/\kappa .
$$
对质量支撑紧含正开轴的任一 $f$，
$$
        \sqrt w\,\mathcal T f(S)
                  =\int U(S,k) f(k)d\rho_X(k)
                     \quad\text{在每个有限段的二次空间中}.            \tag{3}
$$
确实 $g_j=\mathcal T(k^{2j}f)$ 满足 $g_j=g_j(0)-Tg_{j+1}$。自然端点通量为零，来自型域含近零常数窗，见[约化末节](reduce.md#零端的谱唯一性)。各 $g_j$ 的上确界由型图范数控制，在任意给定长度紧段至多按 $j$ 的固定指数增长。迭代并用零端公式即得 (3)。反向地，对紧长度支撑的普通二次向量 $h$，$\mathcal T^*(h/\sqrt w)$ 由 $\int U(S,k)h(S)dS$ 给出，在每份正紧质量段上以对偶读。单磁谱在零点无质量。

## 高频原函数与振幅极限

记 $\tau=(\log w)'/2$，则 $\tau_l(s)=l\tau(ls)$。固定质量内紧段 $J\Subset(0,\infty)$。由[正则性 (1)](regularity.md) 对所有 $l\ge1,\ k\in J$ 有
$$
  \int_l^{2l}|\tau|\,dS\le C,\qquad
  \int_l^{2l}|\tau|^2dS\le C/l,\qquad
  \sup_{l\le x\le2l}
       \left|\int_l^x e^{2ikS}\tau(S)dS\right|\le C_J l^{-\eta}
                                                                      \tag{4}
$$
其中缩小取 $0<\eta<\min(1-\beta,1/2)$。最后一项换到 $1\le s\le2$，将积分平移 $\pi/(2kl)$ 得相反相位。内段的差由二次平移差界，两端小区间由 Cauchy 付 $O(l^{-1/2})$。有限的 $l$ 用一次上盖即可。

置 $V=\sqrt w\,\phi'/(\kappa k)$。在正开轴上
$$
          U'=\tau U+kV,\qquad V'=-kU-\tau V .
$$
令 $a(S,k)=\tfrac12 e^{-ikS}(U-iV)$，则
$$
         U=e^{ikS}a+e^{-ikS}\bar a,\qquad
                       a'=\tau e^{-2ikS}\bar a .
$$
在 $[l,2l]$ 内 $|a|$ 和在 $l$ 的值相互控制，且总变差至多 $C|a(l,k)|$，由 (4) 首项。从 $l$ 到 $x$ 积分最后一式，用 (4) 的振荡原函数分部，
$$
             |a(x,k)-a(l,k)|\le C_J l^{-\eta}|a(l,k)|.
$$
取二幂段，尾部的相对误差可和。$a$ 在任何正点不为零，否则一阶系统唯一性违背初值。故 $a(S,k)$ 在 $J$ 上一致趋于连续且不为零的 $A(k)$，并有
$$
          |a(S,k)-A(k)|\le C_J S^{-\eta},\qquad
                  |\partial_S a(S,k)|\le C_J|\tau(S)|\quad(S\ge1).
                                                                      \tag{5}
$$

## 不预设谱密度

固定非零非负 $\chi\in C_c^\infty(1,2)$。对 $k\in J$，取普通长度向量 $h_L(S)=\chi(S/L)U(S,k)$，并记
$$
      B_L(m)=\int h_L(S)U(S,m)dS,\qquad
      B(\xi)=\int_0^\infty\chi(s)\cos(\xi s)ds .
$$
由 (3) 的反向和酉性，$\|B_L\|_{L^2(\rho_X)}=\|h_L\|_{2}$。由 (5) 展开两个实振荡项得
$$
 \begin{aligned}
   \frac{\|h_L\|_2^2}{L}&\longrightarrow
                                  2|A(k)|^2\int_0^\infty\chi^2,\\
   \frac{B_L(k+\xi/L)}{L}
                  &\longrightarrow 2|A(k)|^2 B(\xi) .
 \end{aligned}                                                       \tag{6}
$$
在 $k\in J$ 和 $\xi$ 的任意紧段上一致。和频的两项按普通 Fourier 快降趋零，差频的相位为 $\pm\xi s$，振幅用稍大紧段上的一致连续性。由 $B(0)>0$ 及 $A$ 离零，存在 $c_J>0$ 使
$$
                \rho_X([k-c_J/L,k+c_J/L])\le C_J/L
$$
对所有足够大的实 $L$ 成立。这是对全部小区间的上盖，故 $\rho_X$ 在正开轴绝对连续，有局部有界密度 $b$。

为定常数，用 $h_L/\sqrt w$ 属于 $\mathcal L$ 的域及
$$
           \|(\mathcal L-k^2)(h_L/\sqrt w)\|_w
                           \le C_J L^{-1/2}.
$$
将其写成 $\sqrt w$ 乘回后的普通函数，三项为
$-\chi''(S/L)U/L^2$、$-2\tau\chi'(S/L)U/L$、$-2k\chi'(S/L)V/L$。由 (4)、(5) 得上盖，局部绝对连续及紧支分部给算子域。由酉变换，
$$
     L^{-1}\int_{|m-k|\ge H/L}|B_L(m)|^2d\rho_X(m)
                            \le C_J H^{-2} .
$$
这里 $m+k\ge\min J$。在 $b$ 的任一 Lebesgue 点 $k$，其余部分按 $\xi=L(m-k)$ 换元，并用 (6)，再送 $H\to\infty$，得
$$
       2|A(k)|^2 \int\chi^2
                    =4 |A(k)|^4 b(k)\int_{\mathbb R} B(\xi)^2d\xi .
$$
偶 Fourier 变换给末个积分为 $\pi\int_0^\infty\chi^2$。这就证明 (1)，并可选连续版本。

## 二次相位

先令 $f$ 支在 $J$，取 $\gamma\in C_c^\infty(0,\infty)$ 测 (2) 的左侧。按 (3) 在 $\gamma$ 的紧段上积分，把 $U(2tp,k)$ 的两项拆开，内积分为
$$
 \begin{split}
   &\sqrt{2t}\int e^{-it(p-k)^2}\overline{\gamma(p)}a(2tp,k)\,dp\\
   &\qquad {}+\sqrt{2t}\int e^{-it(p+k)^2}
                          \overline{\gamma(p)}\overline{a(2tp,k)}\,dp .
 \end{split}
$$
$\gamma$ 乘两份振幅的 $H^1(dp)$ 范数有共同上盖，由 (4) 的二次估计和 (5) 得到。对 $H^1(\mathbb R)$ 中的紧支 $G$，有
$$
       \left|\sqrt{2t}\int e^{-it(p-k)^2}G(p)dp
                 -\sqrt{2\pi} e^{-i\pi/4}G(k)\right|
                        \le C t^{-1/4}\|G'\|_2 .
$$
确实 Gaussian 加正阻尼后取 Fourier，再送阻尼至零，误差乘子为常数乘 $e^{i\xi^2/(4t)}-1$。除以 $\xi$ 后的二次范数为 $O(t^{-1/4})$，配以 $G'$ 即得。故第二项因 $\gamma(-k)=0$ 消失，第一项趋于 $\sqrt{2\pi}e^{-i\pi/4}\overline{\gamma(k)}A(k)$，在 $J$ 上一致。外层按 $f(k)b(k)dk$ 积分，得弱极限。由 (1)，极限范数等于 $\|f\|_{L^2(\rho_X)}$，正是变换前后的公共范数，故收敛强。穷尽 $J$ 由等距得全部 (2)。此处单有 (5) 的逐点误差不足以在整个扩张长度段上按绝对值积分，保留了慢振幅的一阶估计。
