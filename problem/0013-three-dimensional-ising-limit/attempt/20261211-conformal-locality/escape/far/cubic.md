# 三次位置矩和小横频

沿用[逐频率 (1)–(3)](analytic.md)的候选条件。$p$ 为正预解参数，$q$ 为实横频，$U_p=J[(p^2+M^2)^{-1}]$，$dm_{p,X}(x)=\langle U_p,\mu(dx)U_p\rangle$。写 $D_X$ 为单剪切质量谱，$k_X(x)=\int M^3e^{-|x|M}dD_X(M)$，$\nu(q)=I-\mu(e^{iqx})$。$h_X$ 是[七维稿](seven.md)的非负密度。以下估计在 $p$ 的正紧区间上、在全体实际切线上一致，不要求有尺度律的切线已存在。

## 三次矩

有某个 $\epsilon>0$ 和局部有界的实常数 $C_X(p)$，使
$$
 \boxed{\quad
    \int_{1\le|x|\le R}|x|^3\,dm_{p,X}
       = h_X(p)\int_{1\le|x|\le R}|x|^3 k_X(x)\,dx
                        +C_X(p)+O(R^{-\epsilon}) \qquad (R\ge1).
       \quad}                                                       \tag{1}
$$
右端的积分在 $R\ge2$ 与 $\log R$ 一致可比。若 $h_X(p)=0$，则 $m_{p,X}$ 甚至有 $3+\epsilon/2$ 阶绝对矩。对每枚切线，除至多离散的正参数外三次绝对矩均发散。后者只按标记位置的混合律读取，不主张在每枚条件位置概率上发散。

确实在 $L\le |x|\le tL,\ 1\le t\le2$ 用固定紧环上的光滑上、下窗夹逼指示函数，过渡宽度为相对尺度 $\delta$，再乘 $|x/L|^3$。上下窗的 $C^1$ 范数为 $O(1/\delta)$，对 $k_X$ 的加权积分之差为 $O(\delta)$，由 $k_X(x)\asymp |x|^{-4}$。所以由[逐频率 (1)](analytic.md#逐频率结论)，在这样的环上两边之差为 $O(\delta+L^{-\eta}/\delta)$。取 $\delta=L^{-\eta/2}$，求二幂和即得 (1)。端点开闭的任意选择有同样估计。零系数时对各环的正质量可再乘一份小正幂求和。

## 小横频

另取足够小的 $\epsilon>0$，当 $0<|q|\le1$ 时
$$
 \boxed{\quad
      \frac{q^2}2 \|\Lambda U_p\|^2
                -\langle U_p,\nu(q)U_p\rangle
            =2 h_X(p)\,q^2 D_X\!\left[\frac{q^2}{q^2+M^2}\right]
                         +O(|q|^{3+\epsilon}) .
       \quad}                                                       \tag{2}
$$
对固定 $p$ 的主项使用真实 $D_X$，不需要它有低质量渐近密度。$D_X[q^2/(q^2+M^2)]\asymp |q|$ 由谱增长和单剪切下盖。故在 $h_X(p)>0$ 时确为严格三次。误差也可取任意固定阶的 $p$ 导数。

令 $L(t)=t^2/2-1+\cos t$。横反射及质心零使 (2) 左侧为 $\int L(qx)dm_{p,X}$。取 $|x|\le2$ 的光滑截止，替换 $dm_{p,X}$ 为 $h_X(p)k_X(x)dx$ 只花 $O(q^4)$，因 $L(qx)\le C q^4 x^4$，且两边四次矩在该区间均有限。对 $p$ 导数可用预解波的普通图。余下按 $|x|\asymp R\ge1$ 作固定光滑二幂分割。$L(qR y)$ 在固定紧环上的 $C^1$ 范数至多 $C\min((qR)^4,(qR)^2)$。故总替换余项由
$$
           C\sum_{R\in2^{\mathbb N}}
                         R^{-3-\eta}\min((qR)^4,(qR)^2)
$$
控制。取 $0<\epsilon<\min(\eta,1)$ 即得所需幂。这里若取导数，只在光滑环上使用[逐频率 (1)](analytic.md#逐频率结论)。最后 $L\ge0$ 且
$$
        \int_{\mathbb R} L(qx)M^3e^{-|x|M}dx
                           =2q^2-2M^2+\frac{2M^4}{q^2+M^2}
                           =\frac{2q^4}{q^2+M^2},
$$
所以 Tonelli 给 (2)。

在磁单位变换下，(2) 等价于 $q/p\to0$ 的相对展开，系数按[单位公式 (2)](analytic.md#非退化与单位变化)变换。没有由三次项得到二次系数 $\|\Lambda U_p\|^2$ 的相反方向比较。
