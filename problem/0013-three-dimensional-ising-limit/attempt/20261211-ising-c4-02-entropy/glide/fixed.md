# 一枚与切线无关的固定带宽实能量窗

Lacia，`ising-02`。固定三维最近邻单位耦合、精确临界零场无限体积自由态，单位距离二点为一，取磁场自身的网。采用 03 的[能量内函数 (1)–(3)](../../20261211-ising-c4-03-even-channel/support/hardy.md)、[实窄窗判据](../../20261211-ising-c4-03-even-channel/support/pulse.md)、[实角权](../../20261211-ising-c4-03-even-channel/support/smooth.md)、[两实窗原函数](../../20261211-ising-c4-03-even-channel/support/pair.md)和本端[原格回归 (6)–(7)](../balance/return.md#正性和较弱的端点条件)及上游候选输入。用的是窄窗稿的原始空间二阶导数波，固定同一窗和同一带宽，没有按每枚切线的谱作适配。

## 结论

固定实非负 $g\in C_c^\infty(-1,1)$，积分为一，且 $\{g>0\}$ 是一个开区间。令
$$
   a_\epsilon(E)=\epsilon^{-1}g(\log E/\epsilon),\qquad
   v_{X,\epsilon}=a_\epsilon(E)|\mathbf P|^2
                          \quad\text{在单磁正能谱上}.
$$
记 $R_X$ 为整个未来锥真空图第一块。存在仅依赖共同上盖、下盖和 $g$ 的 $\epsilon_0>0$，使每个预先固定的 $0<\epsilon\le\epsilon_0$ 都有
$$
  \boxed{\quad
     \langle v_{X,\epsilon},(2R_X-1)v_{X,\epsilon}\rangle\le0
                \quad\text{对所有实际切线 }X
                  \quad\Longrightarrow\quad \text{完整 C}.
           \quad}                                                 \tag{1}
$$
因此可直接用 03 [整数格面稿](../../20261211-ising-c4-03-even-channel/support/lattice.md)中同一个充分大的整数 $n=1/\epsilon$，只作其固定 $n$ 的转换。尚未证明 (1) 的非正上盖。下文证明的严格性针对扣除一份有界轨道导数后的量。

## 投影正差

省略 $X$，置
$$
     W(E)=2\pi\int(E^2-m^2)_+^2 d\rho(m),\qquad
     l(x)=\log W(e^x),\qquad p(x)=l'(x).
$$
用 $W_{\rm s}$ 表整锥标准部分的相同量。$O$ 是模平方边值为 $W(|E|)$ 的上半平面外函数，正虚轴取正值。令 $\phi(x)=\arg O(e^x)$ 取[实角权稿的相位积分](../../20261211-ising-c4-03-even-channel/support/smooth.md#相位)指定的实分支。因 $W$ 的角权为原始二阶导数，这里 $p,\phi$ 的数值区间可以与该稿不同。只需 $p$ 一致有界且 Lipschitz，$\phi,\phi'$ 一致有界连续，均在紧段随切线连续。前者见[窄窗稿末节](../../20261211-ising-c4-03-even-channel/support/pulse.md#从一个能量到全体实际切线)，后者也由下面的 (6) 得出。特别 $W(1)$ 有共同正上下界。

令 $V_{\rm s}(E)$ 为[能量稿](../../20261211-ising-c4-03-even-channel/support/hardy.md#能量表示)中标准部分的能量向量，$N=V_{\rm s}/O$。$N$ 在上半平面是解析收缩，边界有
$$
    d(E):=1-\|N(E)\|^2=1-W_{\rm s}(|E|)/W(|E|)\ge0 .
$$
这里 $O$ 取全磁谱，分子只取标准部分，所以上半平面收缩性只须在能量稿 (2) 的右侧用 $W_{\rm s}\le W$。若标准磁质量全零，取 $N=0$。置
$$
   F(E)=a_\epsilon(E)O(E)/\sqrt{W(1)}\quad(E>0),
        \qquad F(E)=0\quad(E<0),
$$
$\Pi$ 为正时间的整轴 Fourier 投影，$F_-=(1-\Pi)F$。在 $R$ 的非标准部分第一块为一，在标准部分是 $\Pi$ 压到正能量半轴。故
$$
 \begin{aligned}
     Y(X)&=\langle v_{X,\epsilon},(2R_X-1)v_{X,\epsilon}\rangle/W(1)\\
         &=\langle F,(2\Pi-1)F\rangle+2D(X),\\
     D(X)&=\|F_-\|^2-\|(1-\Pi)NF\|^2\\
         &=\int_\mathbb R d(E)|F_-(E)|^2dE+\|\Pi N F_-\|^2 .
 \end{aligned}                                                      \tag{2}
$$
末式因 $N$ 将正时间子空间送入正时间子空间，故 $(1-\Pi)NF=(1-\Pi)NF_-$。此写法允许标准外磁质量存在。

## 一份 Cauchy 变换的下盖

取 $z_0=1+i\epsilon$。存在统一的 $c>0$ 使
$$
               |F_-(z)|\ge \frac{c}{\epsilon+|z-1|}
                       \qquad (\Im z\le0) .                       \tag{3}
$$
边界取连续代表。确实 $F_-(z)$ 是 $F$ 的下半平面 Cauchy 积分，除一个固定非零常数外为 $\int F(E)/(E-z)dE$。置 $E=1+\epsilon u$，将 $\epsilon F(1+\epsilon u)$ 乘常相位 $e^{-i\phi(0)}$。所得函数支在固定紧段，在 $C^1$ 中与 $g(u)$ 相差 $O(\epsilon)$。这只用 $p,\phi'$ 的共同上盖和 $\log(1+\epsilon u)/\epsilon=u+O(\epsilon)$。$g$ 的 Cauchy 变换在下半平面内虚部严格定号，在边界 $g>0$ 段内虚部也不为零，在其余实轴包含两端点由实积分定号。在无穷远首项为 $-1/z$。故其模有 $c'/(1+|z|)$ 的下盖。对固定紧段内的 $C^1$ 小扰动，Cauchy 变换的改变量至多 $C\epsilon/(1+|z|)$。大端直接积分，小端在距 $\Re z$ 一以内的对称段扣掉中心值，常数项的对称积分也有共同界。缩小 $\epsilon_0$ 后得 (3)。

在下半平面定义 $J(z)=[(1-\Pi)NF]{}(z)/F_-(z)$。由 (3)，$J(z)/(z-z_0)$ 属于下半平面 Hardy 二次空间。边界上
$$
          (N-J)F_-=\Pi N F_- .
$$
因此将 $(N-J)/(E-z_0)$ 投到上半平面 Hardy 空间，恰得 $(N(E)-N(z_0))/(E-z_0)$。确实 $N(z_0)/(E-z_0)$ 只在下半平面 Hardy 空间，减去这项后的商在上半平面可去奇点，且有一致水平二次上盖。由投影压缩、(2) 和 (3)，
$$
      \boxed{\quad
       \int_\mathbb R\frac{d(E)+\|N(E)-N(z_0)\|^2}
                              {(E-1)^2+\epsilon^2}\,dE
                  \le C D(X).
                \quad}                                            \tag{4}
$$
若 $D(X)=0$，则标准外磁质量为零，$N$ 为常单位向量。按[能量稿末节](../../20261211-ising-c4-03-even-channel/support/hardy.md#常向量的后果)得到整场固定。故每枚非固定切线都有 $D(X)>0$。

## 对数谱导数的控制

用 $q(t)=(1-e^{-2t})^2$ 于 $t>0$，其余置零。$W(e^x)=2\pi e^{4x}\int q(x-\log m)d\rho(m)$，且 $W(e^x)\asymp e^{4x}\rho((0,e^x])$。在速度变量 $c=E/m=e^t$、$d\eta$ 下，$p(x)-4$ 的标准部分是
$$
       \int \frac{q'(t)}{q(t)}\|N(e^x)(\eta)\|^2d\eta .
$$
在 $q=0$ 处比值取零。因 $q'^2/q\le16$，上述比值乘 $N(e^x)$ 的二次范数有共同界。标准外部分直接在原磁质量上积分，由同一上盖和 Cauchy 至多 $C\sqrt{d(e^x)}$。故
$$
    |p(x)-p(y)|\le C(B(x)+B(y)),\qquad
           B(x)=\sqrt{d(e^x)}+\|N(e^x)-N(z_0)\|.
$$
取非负积分一的 $\zeta\in C_c^\infty(-1,1)$，$\zeta_\epsilon(x)=\epsilon^{-1}\zeta(x/\epsilon)$，令 $p_*=\int p\zeta_\epsilon$。由 (4) 换元 $E=e^x$，有
$$
 \begin{aligned}
    \int_{|x|\le1}\frac{|p(x)-p_*|^2}{x^2+\epsilon^2}dx
        +\int_{|x|>1} e^{-|x|}|p(x)-p_*|^2dx&\le C D,\\
    \|p-p_*\|_{L^2(|x|<4\epsilon)}&\le C\epsilon\sqrt D,\\
    |\dot p_*|&\le C\epsilon^{-1/2}\sqrt D .
 \end{aligned}                                                      \tag{5}
$$
确实 $\int B\zeta_\epsilon\le C\sqrt{\epsilon D}$，在第一行的总权为 $O(1/\epsilon)$。末行用 $p_{\sigma_t X}(x)=p_X(x-t)$，把导数放在窗上并减去常数 $p_*$。

按[相位积分](../../20261211-ising-c4-03-even-channel/support/smooth.md#相位)，令
$$
       J_0(h)=\frac1\pi\log\coth(|h|/2),\qquad
       \phi=-\tfrac12 J_0*p,\qquad
       J_0'(h)=-\frac1\pi\operatorname{pv}\frac1{\sinh h}.
                                                                    \tag{6}
$$
核可由两边 Poisson 核自零角积分到 $\pi/2$ 直接得到，$\widehat J_0(\xi)=\tanh(\pi\xi/2)/\xi$。故 $J_0'$ 卷积在二次范数上有界。由 $p$ 一致 Lipschitz 及 $J_0\in L^1$ 知 $\phi'$ 一致有界，局部连续性也可由 (6) 的主值式在零点扣常数得出。用 (5) 在 $|x|<4\epsilon$ 估计 $p-p_*$ 的局部二次范数，外部则将 $J_0'$ 的常规函数与 (5) 的首行作 Cauchy。对 $|x|<\epsilon$，$4\epsilon<|y|\le1$ 时 $|J_0'(x-y)|\le C/|y|$，更远处有指数上盖。于是
$$
    \|\phi'\|_{L^2(-\epsilon,\epsilon)}
                       \le C\sqrt{\epsilon D},\qquad
       \operatorname{osc}_{[-\epsilon,\epsilon]}\phi
                       \le C\epsilon\sqrt D .                       \tag{7}
$$

## 以一份有界导数吸收误差

写 $x=\log E,y=\log E'$。给实数 $p_0$ 定义概率核
$$
    dK_{p_0}(E,E')=
       \frac{a_\epsilon(E)a_\epsilon(E')}{Z(p_0)}
          e^{p_0(x+y)/2}\frac{x-y}{E-E'}dE\,dE',
$$
其中 $Z(p_0)$ 是总质量归一因子。对 $p_0$ 在 $p_*$ 的统一有界范围，$Z$ 有共同正上下界，在 $dx\,dy$ 下密度至多 $C\epsilon^{-2}$，且 $|\partial_{p_0} K_{p_0}|\le C\epsilon K_{p_0}$。定义
$$
      U(X)=-\iint dK_{p_*}(E,E')
                          \int_0^1 \phi(y+t(x-y))dt .
$$
它在实际切线紧集上连续有界。因为 $\phi_{\sigma_s X}(x)=\phi_X(x-s)$，沿流求导并用 (5)–(7) 得
$$
    \left|\dot U-
        \iint\frac{\phi(x)-\phi(y)}{x-y}\,dK_{p_*}\right|
                         \le C\epsilon^{3/2} D .                  \tag{8}
$$
确实对核的求导项可先从相位中扣去常数 $\phi(0)$，因为核总质量恒一。余项由 $|\dot p_*|\,C\epsilon\,\operatorname{osc}\phi$ 控制。

另一方面，[实脉冲的 Hilbert 核式](../../20261211-ising-c4-03-even-channel/support/pulse.md#逐点极限)给
$$
 \langle F,(2\Pi-1)F\rangle=\frac1\pi\iint
          a_\epsilon(E)a_\epsilon(E')
   e^{(l(x)+l(y)-2l(0))/2}
                    \frac{\sin(\phi(x)-\phi(y))}{E-E'}dE\,dE'.
$$
用 $Z(p_*)/\pi$ 作除数。将振幅换为 $e^{p_*(x+y)/2}$，相对误差不超过 $C\epsilon^{3/2}\sqrt D$，因为
$$
       |l(x)-l(0)-p_*x|
             \le \sqrt\epsilon\|p-p_*\|_{L^2(-\epsilon,\epsilon)} .
$$
指数本身还由 $C\epsilon$ 控制，故上述相对误差无需对 $D$ 另加假设。再由 (7) 和核密度上盖，
$$
  \iint\left|\frac{\phi(x)-\phi(y)}{x-y}\right|dK_{p_*}
       \le C\epsilon^{-1/2}\|\phi'\|_{L^2(-\epsilon,\epsilon)}
       \le C\sqrt D.
$$
所以振幅误差贡献至多 $C\epsilon^{3/2}D$。把正弦换成角差的误差至多 $C\epsilon^2 D$，因角差平方由 (7) 控制而差商有统一上盖。结合 (2)、(8)，
$$
           \frac{\pi Y(X)}{Z(p_*)}-\dot U(X)
                   \ge \left(\frac{2\pi}{Z(p_*)}
                                   -C\epsilon^{3/2}\right)D(X).
                                                                    \tag{9}
$$
固定充分小的 $\epsilon_0$ 后右边在所有非固定切线上严格为正。若 (1) 的前件成立，则 $\dot U<0$ 于非固定集。它有界，正部为零。若该集非空，按[回归单侧平衡](../balance/return.md#正性和较弱的端点条件)对一份非零回归测度取积分，导数必须可积且积分为零，矛盾。故所有切线固定，继由[原格固定点选择](../../20261211-conformal-locality/light/selection.md#回到全部正实格距)得 C。

本页没有用到非标准部分的真空分离，也没有从格上不等式证明 (1) 前件。证明显示了一枚实际切线的正差如何支付用固定实窗替代依谱挑选的测试所产生的二次误差。
