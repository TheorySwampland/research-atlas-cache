# 真实截锥的热波极限等于整锥的中线磁谱

本端 ising-c2-08，Lacia。沿用[临界指数稿](critical.md)的逐条切线记号与候选上游。另用本端[截锥模群 (1)–(2)](../parabola.md)、02 [递增图](../../20261211-ising-c4-02-entropy/charge.md)、03 [标准部分](../../20261211-ising-c4-03-even-channel/support/current.md#磁质量的标准部分)及[质量内函数 (1)](../../20261211-ising-c4-03-even-channel/support/inner.md)。全文在同一个内菱形增广网上计算。只用真实 $Q=b(Y^2+h)$，$Y=i\partial_k$，$h=\Lambda^2$。不要求整锥真空分离或高斯压力有限。

## 结论

取 $x=\log m$，整锥实空间的标准直和项投影为 $P$。按 03 的记号，投影后的单磁谱为 $d\rho_{\rm s}=w(x)dx\le d\rho_X$。若其非零，令 $a(z)$ 为标准部分的磁向量，$\|a(x)\|^2=w(x)$，定义正测度
$$
       d\rho_{\rm mid}(m)
          =\|a(x+i\pi/2)\|^2 dx
          =\exp\big[(p*\log w)(x)\big]\|n(x+i\pi/2)\|^2 dx,
                     \qquad p(y)=\frac1{\pi\cosh y}.
$$
若 $\rho_{\rm s}=0$，取 $\rho_{\rm mid}=0$。对 $\Re c,\Re d>0$ 有
$$
   \boxed{\quad
       \lim_{t\to\infty}
          \langle e^{h/(4t)}v_{t-c},\,e^{h/(4t)}v_{t-d}\rangle
            =\int_0^\infty e^{-(\bar c+d)m^2}\,d\rho_{\rm mid}(m).
   \quad}                                                            \tag{1}
$$
任意有限参数组的 Gram 矩阵按正算子序递减到此值。因而在不对奇空间引入二阶矩等式的情形，仍明确知道 [临界指数稿 (5)](critical.md#精确平方和) 全部平方和在第二截面送到无穷时的值。中线谱可为零，未把它替换为实轴磁谱。

## 极限核的存在

记左边有限 $t$ 的配对为 $G_t(c,d)$。对实正 $c,d$，$t>\max(c,d)$ 时，由[解析收缩 (4)](critical.md#一族解析收缩)在参数一的值，任意有限组的 Gram 矩阵递减。复参数只须 $t>|c|^2/\Re c,\,|d|^2/\Re d$。于是有逐点极限 $G_\infty$。在参数右半平面的任意紧集，取固定充分大的 $t_0$，$t\ge t_0$ 时的上盖由 $G_{t_0}$ 对角给出。故极限关于第一变量反全纯，第二变量全纯，收敛在紧集上一致。可用各变量的 Cauchy 积分先得等度连续，再取极限。

另一方面，中线密度受 $p*w$ 上盖。因 $\int_{-\infty}^x w(y)dy\le C(e^{2\delta_-x}+e^{2\delta_+x})$，将卷积分为单位段并用 $2\delta_+<1$ 得
$$
          \|a(x+i\pi/2)\|^2\le
                        C'(e^{2\delta_-x}+e^{2\delta_+x}).
                                                                    \tag{2}
$$
故 (1) 右端也有同样解析性。以下只辨认实正参数。

## 图的四分之一次幂

用 $2du\,dv-dy^2$，点的相位为 $u\alpha+vb-yk$，$2\alpha b=H+k^2$。这相当于 03 旧坐标的 $u$ 除二，$v,b,k$ 及 $db\,dk/b$ 不变。记
$$
       W=\{u<0<v\},\qquad C_S=V_+\cap\{u<S\},\qquad
       Z_S=e^{-iQ/(2S)}e^{-iS\alpha}.
$$
按截锥模群，$Z_S$ 把 $C_S$ 的标准实空间送到 $W$ 的标准实空间。$C_S$ 的模算子记 $\Delta_S$，整锥标准部分的模生成元记 $D_+=-(2\pi)^{-1}\log\Delta_+$。在固定紧子集支于 $V_+$ 的实光滑磁窗上，写 $\psi_f=\phi_X(f)\Omega$。对所有充分大的 $S$，$\psi_f$ 属于 $C_S$ 的实空间，故 $\|\Delta_S^{1/2}\psi_f\|=\|\psi_f\|$。有
$$
    \lim_{S\to\infty}
      \langle \Delta_W^{1/4}Z_S\psi_f,\Delta_W^{1/4}Z_S\psi_g\rangle
           =\langle e^{-\pi D_+/2}P\psi_f,e^{-\pi D_+/2}P\psi_g\rangle .
                                                                    \tag{3}
$$
确实左边为 $\Delta_S^{1/4}$ 两端的配对。第一图块 $R_S=(1+\Delta_S)^{-1}$ 强趋整锥图的第一块。对角配对所用的函数是 $((1-x)/x)^{1/2}$，在 $x=1$ 为零，故多值部分无贡献。在 $x<\epsilon<1/2$ 上它至多为 $\sqrt{2\epsilon}(1-x)/x$，由半次幂域的一致界可去此段。极限端用同一标准实空间的半次幂界，或先取有界截断。极化给 (3)。这一步与直接取整锥模期望所需的正端可积性不同。

## 左端的内部热波

先看一点 $z=(u,v,y)\in V_+$，$0<u<S$。下列公式均先在实光滑磁窗下读，写出点的被积向量只是为展示因子。$\Delta_W^{1/4}$ 的虚推进把 $b$ 换为 $ib$，故 $\Delta_W^{1/4}Z_S$ 后的点波在 $b,Y$ 上为
$$
     \sqrt{\frac b{S-u}}\,
       \exp\left(-bv-\frac{b(Y-y)^2}{2(S-u)}+\frac{bY^2}{2S}\right)
                  \chi_{u/(2b)}\left(\frac S{2b}\right).
                                                                    \tag{4}
$$
这里从 $k$ 到 $Y$ 用酉 Fourier 变换，核为 $e^{ikY}/\sqrt{2\pi}$。

为核验虚推进，先对 $e^{-iS\alpha}\psi_f$ 作楔延拓。其支撑已移至 $W$，在 $b$ 及 $H+k^2$ 的紧带测试上可直接用紧窗整函数，见[共同纵向单点 (6)](../charge/heat.md#模中点)的同一论证。于是四分之一次幂处的点波为 $e^{-bv-iky-(S-u)k^2/(2b)} v_{(S-u)/(2b)}$。对于余下的 $e^{-iQ/(2S)}$，用实推进下 $Q\mapsto e^\tau Q$。将输出测在 $Q$ 有界带内，$e^{-i e^\tau Q/(2S)}$ 在紧复 $\tau$ 上有界，与前一楔波的条带相乘后按实边界唯一性即为所需延拓。故到 $\tau=i\pi/2$ 时乘 $e^{Q/(2S)}$。截带仅在这第二步使用，没有同时要求 $Q,H$ 存在共同谱带。由两枚真实实空间向量的 Tomita 域及下述可积上盖可去带。将 $Q$ 的横向及内部因子分别写出就得 (4)。

令 $Y=S w_0$。把 (4) 代入内积，配对两个点 $z,z'$，外测度 $db\,dY/b$ 连同前系数变为
$$
             \frac{S\,db\,dw_0}{\sqrt{(S-u)(S-u')}}.
$$
单点的指数为 $-b B_{S,z}(w_0)$，其中
$$
  \begin{aligned}
    B_{S,z}(w_0)
          &=v+\frac{S u w_0^2-2S y w_0+y^2}{2(S-u)},\\
    B_z(w_0)&=v+\tfrac12 u w_0^2-y w_0 .
  \end{aligned}
$$
$B_{S,z}$ 在 $S\to\infty$ 时系数趋于 $B_z$。对紧集 $z\in V_+$，由 $2uv>y^2$ 有 $B_z\ge c_0(1+w_0^2)$，故充分大的 $S$ 上也有同类严格下盖。由[临界指数稿 (3)](critical.md#热波的域)和单调性，每个内部向量的平方范数受 $C(b^{\delta_-}+b^{\delta_+})$ 上盖。乘外指数后，关于 $db\,dw_0$ 可积，因零端积 $w_0$ 只生 $O(b^{-1/2})$。故 (3) 左端的极限点核为
$$
    \int_0^\infty db\int_{\mathbb R}dw_0\
          e^{-b(B_z(w_0)+B_{z'}(w_0))}
                   G_\infty\left(\frac u{2b},\frac{u'}{2b}\right).
                                                                    \tag{5}
$$

## 右端的标准磁谱

按 03 的[模群坐标](../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标)，在正质量标准部分取 $x=\log m,\ \eta=(b/m,k/m)$，以 $e^{x/2}$ 补外部体积，$D_+$ 的酉群在 $x$ 作平移。实磁窗的投影就是把
$$
                 e^{x/2}a(x)e^{i(u\alpha+vb-yk)}
$$
对窗积分。移至中线后，$e^{x/2}a(x)$ 成为 $e^{x/2+i\pi/4}a(x+i\pi/2)$，指数成为 $e^{-(u\alpha+vb-yk)}$。可将 03 [换测试 (4)](../../20261211-ising-c4-03-even-channel/support/rapidity.md#换测试的公式)用于 $B(p)=(1-iE)\widehat f(p)$ 和投影后的时间轴指数实窗。这里 $E$ 是物理时间能量。由于 $f$ 光滑紧支于 $V_+$，对 $0\le\Im\tau\le\pi/2$，$\widehat f(e^\tau p)$ 的相位衰减因子至多为一，时间分部给任意阶 $(1+E)^{-1}$ 上盖，$\Re\tau$ 限于紧段即可。因此这确为所需的有界解析乘子。

还原 $db\,dk/b$，以 $k=bw_0$ 换元，$u\alpha+vb-yk=bB_z(w_0)+u m^2/(2b)$。于是 (3) 右端的点核正是 (5) 中把 $G_\infty(u/(2b),u'/(2b))$ 换为
$$
                \int_0^\infty e^{-(u+u')m^2/(2b)}d\rho_{\rm mid}(m).
$$
若无标准磁谱，此核恒为零。由 (2) 及前一节相同的支配，两点核在 $V_+\times V_+$ 连续，故实窗配对相等给处处相等。取 $y=y'=0$，$w_0$ 积分是共同严格正因子 $\sqrt{2\pi/(b(u+u'))}$。任取 $v+v'>0$，由 Laplace 唯一性及连续性得两个被积核对每个 $b>0$ 相等。$u,u'>0$ 可任取，得到 (1)。

## 含义

由 (1)，若某个 $t>0$ 有
$$
       \liminf_{c\downarrow0}\left(
            R(t,c)-\int_0^\infty e^{-2cm^2}\,d\rho_{\rm mid}(m)
                             \right)=0 ,
$$
则[临界差判据 (1)–(2)](critical.md)在该切线上成立。这里是**绝对差**，把两项都除以 $\|v_c\|^2$ 后的渐近等号不自动够用。有限两截面的条件还允许不计算 $\rho_{\rm mid}$。本文只确定全锥极限，没有证明临界指数处的这条上盖。
