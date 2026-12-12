# 任意阶差商和移动带的质量门槛

Lacia，t16v。沿用[高次矩 (1)–(4)](arrival-moment.md)、[相干大角 (3)–(4)](arrival-line.md)、主端[标准部分的直线 (1)–(8)][line]、02 [切口 (3)–(6)][slit]的实际切线及其全部候选输入。采用 08 [零角正频投影 (1)–(5)][delay]，以下说明其多个导数与非零角版本。Fourier 取酉规范 $e^{-ips}/\sqrt{2\pi}$。$P_\pm$ 分别为正、负频投影。$a=\sqrt{2M}$，$\nu=2\pi\rho_X$，$T_m$ 的角下标仍用普通角 $m$。

## 量和结论

$f$ 取[高次矩稿](arrival-moment.md)允许的两端平坦切口测试，写
$$
    \psi(M)=\mathbf1_{M>0}(\mathcal B(f\Phi))(-M),\qquad
    h(x)=e^{x/4}\psi(e^x),\qquad
    f_\sigma(M)=f(-M+i\sigma0).
$$
测度约定与[相干稿 (3)](arrival-line.md)相同，特别
$\|\psi(M)\|^2dM=|f(M)|^2\vartheta(M)d\rho_X(M)$。同 08 的式子，内反酉已包含在 $\psi$ 中，不擅自把 $h$ 共轭。

令 $\gamma(\sigma r,M)$ 为在 $G=\sqrt{E+M}$ 的 $\sigma$ 支、$r>a$ 处单磁输入经定宽带投影后保留的范数平方比例。它是 $[0,1]$ 值的联合可测乘子，**不依赖普通角**。质量上的乘法由主端[反向 (1)][return]与 t16x [另一支 (1) 前][sheet]。为见角无关，在同一支原始物理输入坐标中，收缩的平方与 $r$、$E$ 及 $\mathbf p$ 强对易，单磁压缩是 $(r,M,\varphi)$ 的乘法。普通转动交织由 02 [角频保留][flux]的同一步骤，$G$ 相位是旋转标量，故乘子不依赖角。置
$$
 \begin{aligned}
    \Gamma_{n,m,\sigma}(M)
        &=(2n-1)\int_1^\infty t^{-2n}
                     \left(\frac{4n(t-1)}{t+1}\right)^m
                                \gamma(\sigma at,M)\,dt ,\\
         I(h)&=\int_\mathbb R e^{2\pi\xi}\|\widehat h(\xi)\|^2d\xi .
 \end{aligned}
$$
这里只需 $m\ge0,\ n=1,2,\ldots$。给多项式 $p(w)=\sum_{m=0}^d c_m w^m$，记
$$
 J(p)=\frac1\pi\int_\mathbb R e^{-y^2}
          \left\|P_-^{\,x}\big[e^{-x^2/2}p(x+i y)\big]\right\|_2^2dy,
       \qquad N(p)=\sum_{m=0}^d m!\,|c_m|^2 .
$$
则对每个这样的多项式及输入，
$$
 \boxed{\quad
   \liminf_{n\to\infty}
         \sum_{m=0}^d |c_m|^2
            \int_0^\infty |f_-(M)|^2
                         \Gamma_{n,m,-}(M)\frac{d\nu(M)}{a}
                     \ \ge\ \sqrt2\,\pi\, J(p)\, I(h).
       \quad}                                                       \tag{1}
$$
特别 $I(h)<\infty$。若取 $p=1$，$J=1/2$。有 $\sup_{p\ne0}J(p)/N(p)=1$。比如令
$$
      \gamma_-^*(M)=\lim_{\epsilon\downarrow0}
                 \operatorname*{ess\,sup}_{1<t<1+\epsilon}\gamma(-at,M) .
$$
则
$$
 \boxed{\qquad
     \sqrt2\,\pi\, I(h)
          \le\int |f_-|^2\gamma_-^*\,\frac{d\nu}a
          \le\int |f_-|^2\,\frac{d\nu}a .
      \qquad}                                                       \tag{2}
$$
这些是单磁列上给定标准部分对另一支的必要谱量。按主端[有号质量直线 (1)][line]，在已知标准投影大小的情况下，已有逐 $r$ 的相应下盖。此页保留每一阶的 Hardy 比较，尤其保留正频部分的分布和两端的归一。未从 (1) 宣称标准部分充满。

## 取高阶导数

取 $f_n(M)=M^{(n-1)/2}f(M)$，属同类测试。在普通角 $m=0,\ldots,d$ 取系数 $c_m(4n)^{m/2}$，令 $u_n(r)$ 是这些 $U_m(r)f_n$ 的加权和，$p_{n-1}(r)$ 是它在零端至 $n-1$ 阶的共同 Taylor 多项式。按[高次矩 (3)](arrival-moment.md#只用下半面与上半面的分开)，各行商的范数由跳量支付。取
$$
 B_n=2^{n-1}(2n-1),\qquad
         Y_n=B_n\int_{\mathbb R}
            \|u_n(r)-p_{n-1}(r)\|^2\frac{dr}{r^{2n}} .
$$
行间正交，故
$$
         Y_n\le\sum_{m=0}^d |c_m|^2
                    \sum_{\sigma=\pm1}
           \int |f_\sigma|^2\,\Gamma_{n,m,\sigma}\,\frac{d\nu}a .   \tag{3}
$$
确实 $|f_{n,\sigma}|^2=M^{n-1}|f_\sigma|^2$，令 $|r|=at$，则 $2^{n-1} M^{n-1}=a^{2n-2}$，只留下 $a^{-1}$。这里左侧只保留了跳量二次分解的上半面一项，未计重。

以直线稿的 $L=L_{e_1}$ 作左乘，$L(r)^*$ 是下半面收缩。给任意 $\epsilon>0$，
$$
          Y_n\ge B_n \int
          \left\|P_+^{\,r}\left[
                 \frac{L(r)^*u_n(r)}{(r-i\epsilon)^n}\right]\right\|^2dr .
                                                                    \tag{4}
$$
这是因为左乘后的多项式除同一分母仍在下半面二次 Hardy 空间。对 $\alpha=(\lambda,b),\ \lambda>0$，按[相干稿 (3)](arrival-line.md)将变量换为 $M=u+\lambda r$，$u=(\lambda^2+b^2)/2$。除分母前的内层振幅为
$$
         \Psi_{\lambda,b}(M)=M^{(n-1)/2}\psi(M)\,
             p\left(2\sqrt n\,
                    \frac{\sqrt{2M}+b+i\lambda}{\sqrt{2M}+b-i\lambda}
                    \right)
$$
在正轴取值，负轴取零，已略去公共模一常数。于是 (4) 内的 $dr$ 积分给
$$
    \lambda^{2n-1}\left\|P_+^{\,M}
       \frac{\Psi_{\lambda,b}(M)}{(M-u-i\lambda\epsilon)^n}\right\|_2^2 .
$$

说明可以先送 $\epsilon\downarrow0$，再在全部内积分中统一改成任意 $\delta u$ 代替 $\lambda\epsilon$。一般给 $\Psi\in L^2$，$g=P_+\Psi$，则
$$
     P_+\!\left(\frac{\Psi(M)}{(M-z)^n}\right)
       =\frac{g(M)-\sum_{k<n}g^{(k)}(z)(M-z)^k/k!}{(M-z)^n},
                             \qquad \Im z>0 .
$$
这是 08 所用的去极点公式逐次施用。若 $z=u+iv$、$v\downarrow0$ 时某列范数有界，则这些多项式在离开 $u$ 的一个固定有限段上二次有界，因而系数有弱收敛子列。在离开 $u$ 的其它有限段先用下半连续，再穷尽，可得一个次数小于 $n$ 的多项式 $P$，使 $(g-P)/(M-u)^n$ 的二次范数至多为原下极限。对任意正的 $\delta u$，$P/(M-u-i\delta u)^n$ 属于下半面二次 Hardy 空间，故改后所测的范数不超过刚才这个上盖。下极限无穷时也成立。这一比较逐 $(\lambda,b)$ 有效，不必可测选择 $P$，故可用 Fatou。

## 精确的 Mellin 乘子

取 $\lambda=\sqrt{2u}\cos\theta,\ b=\sqrt{2u}\sin\theta$，$|\theta|<\pi/2$，$d\lambda\,db=du\,d\theta$，再取 $M=us,\ u=e^x$。记
$$
       p_{n,\xi}=\frac n2-\frac34+i\xi,\qquad
       \eta_\theta(s)=
              \frac{\sqrt{s}+\sin\theta+i\cos\theta}
                   {\sqrt{s}+\sin\theta-i\cos\theta}.
$$
在正轴上，$\Psi_{\lambda,b}(us)$ 等于
$u^{n/2-3/4}s^{n/2-3/4}p(2\sqrt n\,\eta_\theta(s))h(x+\log s)$。由 $\lambda^{2n-1}$ 及 $\delta u$ 分母，剩下恰为 $dx$。对 $x$ 用 Plancherel，在每个 $\xi$ 处所用的 $s$ 函数是
$$
        P_+^{\,s}\left[
            \frac{\mathbf1_{s>0}\,s^{p_{n,\xi}}
                         p(2\sqrt n\,\eta_\theta(s))}
                 {(s-1-i\delta)^n}\right].
$$
这些换序在 $\delta>0$ 时直接由 $-1/2<\Re p_{n,\xi}<n-1/2$、$\eta_\theta$ 在正实轴模一与 $h\in L^2$ 保证。$\sqrt{s}$ 从下半面延拓到两岸时，$\eta_\theta$ 在下半面模至多一。于是将 $\mathbf1_{s>0}s^{p_{n,\xi}}$ 换成整轴的 $(s-i0)^{p_{n,\xi}}$，所得函数被 $P_+$ 消去。确实分母没有下半面极点，原点局部二次可积，无穷端幂可积平方，在下半面 Hardy 范数有限，也可先去掉原点小半圆再移线。故只剩负轴，带系数 $-e^{-i\pi p_{n,\xi}}$，其模平方为 $e^{2\pi\xi}$。

令 $s=-v$，得负频投影，$v>0$ 上分母绝对值至少 $(1+v)^n$。可以在每个 $\theta,\xi$ 先以普通二次支配送 $\delta\downarrow0$，再用 Fatou。综上
$$
 \boxed{\quad
      Y_n\ge \sqrt2\,\pi\int_\mathbb R
                      e^{2\pi\xi} A_n(p,\xi)
                            \|\widehat h(\xi)\|^2 d\xi ,
       \quad}                                                       \tag{5}
$$
其中
$$
 \begin{aligned}
  A_n(p,\xi)&=\frac1{c_n b_n}
     \int_{-\pi/2}^{\pi/2}\cos^{2n-1}\theta\,
       \left\|P_-^{\,v}\left[
         \mathbf1_{v>0}\frac{v^{p_{n,\xi}}}{(1+v)^n}
                      p(2\sqrt n\,\eta_\theta(-v-i0))\right]\right\|_2^2d\theta,\\
       c_n&=\int_{-\pi/2}^{\pi/2}\cos^{2n-1}\theta\,d\theta
                      =\frac{\sqrt\pi\,\Gamma(n)}{\Gamma(n+1/2)},\\
       b_n&=\int_0^\infty \frac{v^{n-3/2}}{(1+v)^{2n}}dv
                   =\frac{\Gamma(n-1/2)\Gamma(n+1/2)}{\Gamma(2n)} .
 \end{aligned}
$$
常数来自 $B_n 2^{n-1/2}c_n b_n=\sqrt2\,\pi$。在 $n=1,\ p=1$ 时，(5) 是 08 零角正频的同一积分下盖。

## 正交多项式的角相干

对固定 $p,\xi$，
$$
                            A_n(p,\xi)\longrightarrow J(p).          \tag{6}
$$
确实在 $P_-$ 中用正向仿射换元 $v=1+2x/\sqrt n$，在角积分中取 $\theta=y/\sqrt n$。两项的平方权按 $b_n,c_n$ 归一后都点态趋于 $e^{-x^2}/\sqrt\pi,e^{-y^2}/\sqrt\pi$，用相应根密度读振幅，区间外补零。由
$$
  2\sqrt n\,\eta_\theta(-v-i0)=
           2\sqrt n\,\frac{\sin\theta+i(\cos\theta-\sqrt v)}
                             {\sin\theta-i(\cos\theta+\sqrt v)}
                           \longrightarrow x+i y
$$
且 $v^{i\xi}\to1$，得投影前向量在 $dx\,dy$ 下点态收敛。核对二次尾。分母模至少一，故 $2\sqrt n\,|\eta|\le C(|x|+|y|)$，其中 $\sqrt n|\sqrt v-1|\le2|x|$。角密度的全部固定阶矩一致有界，由 $\cos\theta\le e^{-c\theta^2}$。$v$ 的归一密度是两枚独立 Gamma 随机变量的比，形状分别为 $n-1/2,n+1/2$、速率同为一。对任意固定正整数 $k$，两枚变量之差的 $4k$ 阶矩为 $O_k(n^{2k})$，由对数矩母函数在零处的固定阶导数为 $O_k(n)$ 可得；分母的 $-4k$ 阶矩是 $O_k(n^{-4k})$，只需 $n$ 充分大。由 Cauchy 及 $x=\sqrt n(v-1)/2$ 得 $x$ 的 $2k$ 阶矩一致有界。故固定多项式下有普通二次收敛，$P_-$ 为收缩且不因正向仿射换元而变化，得到 (6)。

对固定 $m$，定义中把 $\gamma$ 换成一，所得 $\Gamma_{n,m,\sigma}$ 趋于 $m!$。写 $t=1+u/(2n)$，权逐点趋于 $e^{-u}u^m$，且 $4n(t-1)/(t+1)\le u$，充分大的 $n$ 可用一个固定充分高次的 $(1+u)^{-1}$ 幂支配。任何固定 $\epsilon>0$ 外 $t>1+\epsilon$ 的费用趋零，故实际 $\Gamma$ 有同一充分大 $n$ 的共同上盖及逐质量上极限 $m!\gamma_\sigma^*$ 的上盖。

把 (6) 代入 (5)，用 Fatou 并接 (3)。先取 $p=1$，$J(1)=1/2$，由此得 $I(h)<\infty$。为去掉 $\sigma=+$ 的项，把 $f(q)$ 换成 $q^{iL} f(q)$，$L>0$ 固定。$h(x)$ 多乘 $e^{iLx}$，故 $I(h)$ 多乘 $e^{2\pi L}$，同时两条切口平方分别多乘 $e^{\mp2\pi L}$。除以 $e^{2\pi L}$ 后送 $L\to\infty$，先前 (3) 中正号一项有共同上盖，故证 (1)。最后
$$
                        \sup_{p\ne0} J(p)/N(p)=1 .
$$
不投影时二维 Gaussian 的普通范数平方是 $N(p)$，由角正交给出。取 $e^{-itw}$ 的 Taylor 部分和，先令次数趋无穷，因 $\sum t^{2m}/m!<\infty$ 在该范数逼近整个指数。实部方向的 Fourier 变换向负端移动 $t$，$y$ 方向只改变归一因子，故 $t\to\infty$ 后负频份额趋一。至此由 $\Gamma$ 的上极限和 (1) 得 (2)。

**限制。** 所用逆质量权全部先乘平坦切口测试，高阶时又先在两侧乘 $M^{(n-1)/2}$ 才作正频差商。未将无权磁常数列代入。$N(p)$ 的极限上端只在次数固定后取到，未交换多项式次数与 $n$。

[line]: ../arrival/cone.md
[return]: ../arrival/return.md
[slit]: ../../../20261211-ising-c4-02-entropy/border/slit.md
[delay]: ../../../20261211-ising-c4-08-even-spectrum/rotation/delay.md
[sheet]: ../../../20261211-ising-kac-fold/mellin/sheet.md
[flux]: ../../../20261211-ising-c4-02-entropy/border/flux.md
