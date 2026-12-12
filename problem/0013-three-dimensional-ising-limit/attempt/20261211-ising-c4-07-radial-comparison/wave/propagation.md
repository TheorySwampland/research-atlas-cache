# 磁波与转动后的精确位置支撑

沿用[端点配对](endpoint.md)的候选前提与记号，包括其 $\mathcal T$、$J$ 链式法则、$\mathcal H^s$、$L=M^2+k^2$、$\zeta_\eta$ 和 $0<s<1/2$。目标是去掉[二次截平](flat.md#两磁点的二阶测试)转动侧的截断。先给一个同时适用于质量和转动的传播命题。这里 $p$ 表共同乘法谱上的**实际横向**概率 $p(f)=G_f=\int f(Y+x)\mu(dx)$。写 $K=\sqrt L$，$F\subset\overline I_1\times\overline I_2$ 为 $\eta$ 的闭支撑，$\eta\in L^2(I_1\times I_2)$，非零。

## 结论

若 $\chi$ 为偶 Schwartz 函数，Fourier 原像支在 $[-1,1]$，$r>0$，则对每个整数 $n\ge0$，
$$
  \boxed{\begin{gathered}
       v_n= J^n\chi(rK)\zeta_\eta\in \mathcal H^1,\\
       \mathbf1_{\{d_F(p)>r\}}v_n=0,\qquad
       d_F(p)=\min_{(y,z)\in F}
          \left[\int\min\{(x-y)^2,(x-z)^2\}\,p(dx)\right]^{1/2}.
  \end{gathered}}                                                     \tag{1}
$$
此处采用本端[无零质量](../massless/README.md)的候选输入，在翻号偶非真空空间中工作。函数 $d_F$ 可测，因为被取最小的函数关于 $y,z$ 以最大范数为一的 Lipschitz 常数连续。并且对 $0<r\le1$ 有
$$
      \|v_0\|\le C_\chi(1+r^{-s})\|\eta\|_2,\qquad
      \|v_n\|\le C_{\chi,n} r^{-2n}(1+r^{-s})\|\eta\|_2
                                     \quad(n\ge1).
                                                                     \tag{2}
$$
这里高次幂在 $r$ 很大时需另计低频。对全部 $r$ 及任意 $n$ 可将该式的 $r^{-2n}$ 换为 $1+r^{-2n}$；对 $n=1$ 原式在全部 $r$ 成立。常数仅需 $\chi$ 的有限个 Schwartz 半范数。

确实，[端点配对 (4)](endpoint.md#换轴与热截断)和 $Y\zeta_\eta$ 的负阶界给
$$
                \|(2J/L)\zeta_\eta\|_{-s}\le C\|\eta\|_2.
$$
这已证 $n=1$ 上盖。任意 $n$ 时在 $|2J/L|\le\ell+1$ 上直接算，其中 $\ell$ 为横窗直径。在其余谱上用[角速度带外 (1)](aperture.md#角速度带外)，写 $J^n=2^{-n}K^n(2J/K)^n$，指数吸收后一个因子。两处均允许再乘任意固定阶 $(1+L)^{1/2}$，故 $v_n$ 属于所有正质量图。

## 质量波的有限速度

先取有界实乘子 $U$，保持 $\mathcal H^1$，在该型域中有
$$
     \tfrac12[U,[L,U]]=\Gamma,\qquad 0\le\Gamma\le c^2,
      \qquad [U,\Gamma]=0 .
$$
则对 $d>0$ 和实数 $a$ 有
$$
          \mathbf1_{U\ge a+d}\cos(tK)\mathbf1_{U\le a}=0
                                \qquad(c|t|<d).                      \tag{3}
$$
给出证明以固定速度的常数。取 $u,v$ 分别在左、右谱带内。由[热波的实参数估计](distance.md#复热参数估计)，
$$
       \|e^{\tau U}e^{-x L}e^{-\tau U}\|\le e^{c^2\tau^2 x},
           \quad x>0,\quad\tau\in\mathbb R.
$$
这是对平方范数微分后直接用实部下界 $-c^2\tau^2$。优化 $\tau>0$，得
$$
         |\langle u,e^{-x L}v\rangle|
                    \le\|u\|\|v\|e^{-d^2/(4c^2 x)} .
$$
可把 $c$ 取得稍大，故只证 $c>0$。令 $D=d^2/c^2$，$H(w)=\langle u,e^{-L/(4w)}v\rangle$，$\Re w>0$。由象限的 Phragmén–Lindelöf 估计，
$$
                    |H(w)|\le\|u\|\|v\|e^{-D\Re w}.
$$
具体地 $e^{Dw}H(w)$ 在实轴正向及两条虚半轴均有该无指数上盖，离原点的小圆周再多付趋于一的因子。在上象限乘 $e^{-\epsilon(e^{-i\pi/4}w)^{3/2}}$，大弧的上盖趋零，作最大模估计后去掉 $\epsilon$。下象限相同。

Gaussian 反演给
$$
     \sqrt{\pi/w}\,H(w)=
       \int_0^\infty e^{-wx}
                 \langle u,\cos(\sqrt{x}K)v\rangle\,\frac{dx}{\sqrt{x}} .
$$
任取光滑紧支测试支在 $(0,D)$，上端 $D'<D$。在 $\Re w=R>1$ 以 Fourier 反演配对右端的密度。测试变成乘 $e^{Rx}$ 后的 Fourier 变换，其一次范数至多 $C(1+R)^2e^{RD'}$，左端在该直线上至多 $C e^{-DR}$。令 $R\to\infty$ 得密度在 $(0,D)$ 为零。用余弦的强连续性及谱带分离即证 (3)。

令 $h$ 为实光滑紧支函数，在 $\overline I_1,\overline I_2$ 的邻域为零，$\|h'\|_\infty\le1$。取
$$
              H=G_{h^2},\qquad U=\sqrt{H+\delta}-\sqrt\delta
                                 \quad(\delta>0).
$$
按[距离估计](distance.md#复热参数估计)有 $c=1$，$U\zeta_\eta=0$。对任意 $a>0$，取光滑 $q$ 支在 $(-a,a)$，零点附近为一。则 $q(U)\zeta_\eta=\zeta_\eta$，因为差乘子含 $U$ 因子，其余光滑乘子在负阶有界。用普通二次向量在负阶逼近 $\zeta_\eta$，再作用 $q(U)$，得到支在 $U\le a$ 的普通近似。对每枚近似用 (3) 和 $\chi$ 的 Fourier 原像，知 $\chi(rK)$ 作用后支在 $U\le a+r$。因 $\chi(rK)$ 从负阶到普通二次空间连续，可先取此极限再去 $a,\delta$，得
$$
                 \mathbf1_{\{H>r^2\}}v_0=0.                          \tag{4}
$$

## 转动保持该支撑

设 (4) 已对 $v_n$ 成立。取任意实光滑紧支 $q$，支在 $(r^2,\infty)$，并取 $\psi=\gamma(Y)u$，$\gamma$ 光滑紧支、$u\in\mathcal T$。由[幂稿 (1)](../commutator/power.md#结论)，有
$$
       J q(H)\psi=
          q(H)J\psi+q'(H)(JH\psi-HJ\psi)
              -\tfrac12 q''(H) B\psi
$$
在 $\mathcal H^{-1}$ 中成立。这里 $B=[H,[J,H]]$ 是实乘子，在固定 $Y$ 上按幂稿取平移的 $h^2$。因 $J$ 与 $Y$ 对易，该式逐 $Y$ 植入，且在 $\gamma$ 的紧支上由[端点稿测试界 (3)](endpoint.md#测试与正则性余量)给出一致的图估计。右端每项作用于 $v_n\in\mathcal H^1$ 的配对皆为零，因为 $q(H),q'(H),q''(H)$ 均将 $v_n$ 送到零向量，且在 $\mathcal H^1$ 有界。于是
$$
               \langle q(H)\psi,v_{n+1}\rangle
                         =\langle Jq(H)\psi,v_n\rangle=0.
$$
第一等号按 $M,J$ 联合谱截断即可验证，$v_n$ 在 $J$ 的普通域内。测试 $\psi$ 在普通空间稠密，故 (4) 对 $v_{n+1}$ 成立。此处没有对 $J$ 的绝对值或 $J$ 的谱投影主张局域性。

## 横窗细分

令 $h$ 逐点逼近 $\operatorname{dist}(x,\overline I_1\cup\overline I_2)$，仍满足上述条件。可先把两窗稍扩大，将到扩大两窗的距离与 $(m-|x|)_+$ 取较小值，再用支撑充分小的正近似单位卷积。各枚斜率界为一，保持原窗邻域的零值。由 Fatou 不等式，(4) 给
$$
      \int\operatorname{dist}(x,\overline I_1\cup\overline I_2)^2
                                                         \,p(dx)\le r^2
$$
在 $v_n$ 所见的联合谱上成立。现在将 $I_1\times I_2$ 分成有限个直径至多 $\delta$ 的小矩形，对 $\eta$ 的每份非零限制各用一次结论，所用横窗只需包含相应小矩形。其闭包与 $F$ 相交，取交点中的一对 $(y,z)$。距两点的函数至多为距两小窗的函数加 $\delta$，所以 $d_F(p)\le r+\delta$ 在每份输出上均成立。由有限相加再去 $\delta$，得到 (1)。

特别地，上式给半圆附近的量化支撑。设 $C$ 包住两窗中所有端点的绝对值，则 $\sqrt{Y^2+\kappa}\le C+r$。对支撑内的某一对 $(y,z)\in F$，有
$$
      |Y^2+\kappa-(y+z)Y+yz|\le r(r+2C).
$$
这是把 $(x-y)(x-z)$ 对 $p$ 积分，较近的距离平方的均值至多 $r^2$，另一距离至多再加 $2C$。它与 [t16w 零宽半圆式](../../20261211-conformal-locality/midpoint/arc.md)相容。(1) 只保证对某一对端点成立，要在积分波中使用原来的端点标号，还需估计[一阶差](removal.md)。
