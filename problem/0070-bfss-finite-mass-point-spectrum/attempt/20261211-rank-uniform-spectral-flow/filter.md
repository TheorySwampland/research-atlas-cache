# 有限传播的图投影及其最优常数

这里给出[图延拓式 (6)](extension.md#用有限传播隔开二阶截断代价) 可用的一组显式谱函数。设 $Q_s$ 为产品超荷，$h_s=Q_s^2$。取一个长度参数 $L>0$，傅里叶变换约定为频率 $t$ 对应 $e^{itx}$。取实偶函数 $\varphi,\psi$，要求二者的傅里叶变换为支撑在 $[-L,L]$ 的有限测度，且
\[
 \varphi(x)+x^2\psi(x)=1 .
\]
给定 $T>0$ 及两列 $f,g\in L^2$，置
\[
 z=\varphi(TQ_s)f+T^2\psi(TQ_s)g .
\]
当 $f\in D(h_s)$ 且 $g=h_s f$ 时，恰有 $z=f$。一般情形下，输出支撑在两列支撑并集的 $LT/\sqrt2$ 邻域，因为产品超荷的传播速度至多 $1/\sqrt2$。

## 显式构造

对任意整数 $j\ge0$，取
\[
 L=(j+1/2)\pi\sqrt2,\qquad b=\frac{(-1)^j}{\sinh(L/\sqrt2)},
 \qquad
 \boxed{\quad
 \varphi(x)=\frac{1-bx^2\cos(Lx)}{1+x^4},\qquad
 \psi(x)=\frac{x^2+b\cos(Lx)}{1+x^4} .
 \quad} \tag{1}
\]
则 $z\in D(h_s)$ 且
\[
 \boxed{\quad
  \|z\|^2+T^4\|h_s z\|^2
       \le \coth^2(L/\sqrt2)\big(\|f\|^2+T^4\|g\|^2\big).
 \quad} \tag{2}
\]
这是对两列合在一起的图范数估计。取这些 $L$ 时，因子 $\coth(L/\sqrt2)$ 在上述谱函数类中按**全实轴一致的矩阵范数**最优。

先验证傅里叶支撑。置 $\omega=(1+i)/\sqrt2$，有 $\omega^2=i$，$b\cos(L\omega)=-i$。两分子在 $\omega$ 消失，由偶性和实系数，在 $1+x^4$ 的四个根上都消失。两个函数均为整函数，在实轴为 $O((1+|x|)^{-2})$。在 $|x|\ge2$ 的复平面上，两者绝对值均至多 $C|x|^{-2} e^{L|\operatorname{Im}x|}$。对 $t>L$ 将傅里叶积分中的直线向下移动距离 $Y>2$，绝对值至多 $C e^{-(t-L)Y}/Y$。负频率同理。故两个连续的傅里叶变换均支撑在 $[-L,L]$，从而可积。这里并不需要 $\varphi$ 为 Schwartz 函数。实轴上的 $\varphi,\psi,x\psi,x^2\psi,x^2\varphi$ 全有与 $j$ 无关的上界。

在 $TQ_s$ 的谱变量 $x$ 上，输入 $(f,T^2g)$ 到输出 $(z,T^2h_s z)$ 的矩阵为
\[
 A(x)=
  \begin{pmatrix}1\\x^2\end{pmatrix}
  \begin{pmatrix}\varphi(x)&\psi(x)\end{pmatrix}.
\]
这是到直线 $\mathbb C(1,x^2)^t$ 的投影。记 $\delta(x)=\psi(x)-x^2\varphi(x)$。对任意满足开头条件的函数，有
\[
 \|A(x)\|^2=(1+x^4)(\varphi(x)^2+\psi(x)^2)=1+\delta(x)^2 . \tag{3}
\]
式 (1) 给 $\delta(x)=b\cos(Lx)$，故 $\sup_x\|A(x)\|^2=1+b^2=\coth^2(L/\sqrt2)$。对乘子应用谱演算即得 (2) 及图域结论。

## 任意传播长度的下界

对任意 $L>0$ 及开头的函数类有
\[
 \sup_{x\in\mathbb R}\|A(x)\|\ \ge\ \coth(L/\sqrt2). \tag{4}
\]
只需考虑 $\delta$ 在实轴有界的情形。由傅里叶表示，$\varphi,\psi$ 都有整延拓，且 $\varphi+x^2\psi=1$ 在复平面恒成立。于是
\[
 (1+x^4)\varphi(x)=1-x^2\delta(x),\qquad \delta(\omega)=-i .
\]

下面核对所需的导数常数。若 $D$ 为支撑在 $[-B,B]$ 的有限测度的逆傅里叶变换，则 $\|D'\|_\infty\le B\|D\|_\infty$。事实上在 $|t|\le B$ 有
\[
 t=\frac{8B}{\pi^2}\sum_{m\ge0}\frac{(-1)^m}{(2m+1)^2}
                 \sin\left(\frac{(2m+1)\pi t}{2B}\right).
\]
这是将 $t$ 在 $B$ 处反射再作奇的 $4B$ 周期延拓所得的 Fourier 级数，系数由两段分部积分给出。在 $t=B$ 处各项同号，故系数绝对值之和为 $B$。把 $it$ 的展开代入 $D'$ 的积分，每个 $i\sin$ 项成为两个平移之差的一半，得到所需界。反复应用即得 $r$ 次导数的因子 $B^r$。

为应用于 $\delta$，取 $\eta$ 为光滑非负概率密度在 $[-1,1]$ 内的傅里叶积分，$\eta(0)=1$，$|\eta|\le1$。$\eta(\varepsilon x)\delta(x)$ 的傅里叶变换是支撑在 $[-L-\varepsilon,L+\varepsilon]$ 的光滑函数，因为与光滑核卷积后，乘 $x^2$ 只使核再微分两次。将上段应用于此乘积，逐点令 $\varepsilon\downarrow0$，得
\[
 \|\delta^{(r)}\|_\infty\le L^r\|\delta\|_\infty .
\]
从实点 $1/\sqrt2$ 展开整函数，因实轴上 $\delta$ 为实值，只取奇次项便有
\[
 1=|\operatorname{Im}\delta(\omega)|
      \le \sinh(L/\sqrt2)\|\delta\|_\infty .
\]
结合 (3) 即为 (4)。等号构造只在 (1) 所列的离散长度上给出。这里没有给一般非谱函数延拓的最优性，也没有要求某个实际输入的谱分布在最坏频率处有质量。

## 用于有序区域的局部延拓

沿用[局部命题](extension.md#局部命题)的 $m_u,D_u,\zeta,F,d,k$ 及稍放宽壳 $\mathcal U_R$。给定 (1) 中的 $L$，对 $m_u>0$ 取
\[
 f=f_u=F(\zeta u),\qquad g=g_u=F(\zeta h_N u),\qquad
 T=T_u=c_1\min\{d/L,\sqrt{m_u/D_u}\},
 \qquad d=cR/(1+k)^2 .
\]
$c_1$ 取原延拓中的小绝对常数，$m_u=0$ 时直接置 $z_u=0$。由于 $LT\le c_1d$，原证明中隙与内外径向过渡区的分离照旧有效，$\operatorname{supp}z_u\subset\{|y|\le8R\}$。$F$ 是压缩，故
\[
 \begin{aligned}
 \|z_u\|^2+T^4\|h_s z_u\|^2
    &\le\coth^2(L/\sqrt2)
       \left(\|F(\zeta u)\|^2+T^4\|F(\zeta h_N u)\|^2\right)\\
    &\le\coth^2(L/\sqrt2)
       \left(m_u^2+T^4\|\mathbf1_{\mathcal U_R}h_Nu\|^2\right).
 \end{aligned} \tag{5}
\]
分别取界则为
\[
  \|z_u\|\le C m_u,\qquad
  \|h_s z_u\|\le C(T^{-2}m_u+D_u)
       \le C\big(1+L^2(1+k)^4\big)D_u . \tag{6}
\]
末步用 $D_u\ge R^{-2}m_u$。若两列分别选 $T_u,T_v$，(5) 对它们各自成立。

再核对误差。原延拓式 (7) 的代数恒等式只用 $\varphi+x^2\psi=1$。其中作用于 $L^2$ 源的 $T^2\psi(TQ_s)$、$T^2 Q_s\psi(TQ_s)$ 及 $T^2Q_s^2\psi(TQ_s)$ 的范数分别至多 $CT^2,CT,C$，均与 $L$ 无关。因此原延拓式 (8) 对局部误差 $e_u$ 的估计仍然成立。最后在带符号乘子的粗自旋估计里，为避免从 (6) 带入额外的 $L$，可直接用
\[
 \|Q_s z_u\|\le C\big(\|Q_s f_u\|+T\|g_u\|\big)
        \le P_N\sqrt{m_u D_u} .
\]
第二步用[原延拓式 (3)–(4)](extension.md#一阶转移需要的范围)和该文式 (8) 后的局部替换，以及 $T D_u\le C\sqrt{m_uD_u}$。这保留了原延拓中不乘下层归纳常数的误差界。

## 对跨秩递推的限制

式 (5) 中的图范数乘因子为 $1+O(e^{-\sqrt2 L})$，但增大 $L$ 会缩小允许的 $T$。当 $T$ 被 $d/L$ 限制时，单独取二阶图界会引入式 (6) 的 $L^2$ 代价。另有三个限制。

* (5) 同时比较两列的加权平方和，不能把它拆成 $\|z_u\|\le(1+o(1))m_u$ 和 $\|h_s z_u\|\le(1+o(1))\|\mathbf1_{\mathcal U_R}h_N u\|$ 两个独立结论。
* 不同壳、标号和输入可对应不同的 $T$。局部开关 $\zeta$ 的支撑会重叠，[按标号的乘子分割](exponential.md#只按剥出秩支付的几何分割)并未给这些输入图范数的平方和恒等式。
* [跨秩递推式 (5)](exponential.md#一个壳的统一估计) 还包含标量乘子的变化、子块分解和壳层求和代价。直接令 $L$ 随总秩增长，再用 (6) 代替原逐列界，甚至可能把总秩因子重新带入主项。

因而 (1)–(5) 可用于追踪单次图延拓的最优传播代价，目前不能据此把指数型间隙换成秩多项式下界，也未排除原题的有限质量聚点。
