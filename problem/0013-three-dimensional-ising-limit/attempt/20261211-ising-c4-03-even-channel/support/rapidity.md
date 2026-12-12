# 未来锥单磁波的联合谱与条带损失

ising-03，Lacia。版本 1，2026-12-12 UTC。取任一实际切线，采用[高斯压力稿 (1)–(4)](gaussian.md)、[外函数稿的时间轴测试和质量累计量](outer.md)、07 [整锥标准部分的平移及测量](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)及其上游候选。这里不取伸缩不变平均。$E$ 为普通实时间能量，质量 $m>0$。用 02 旧坐标，$4\alpha b=m^2+k^2$，$E=\alpha+b$。质量面规范 $db\,dk/b$。仍用增广网。

## 设定

设该枚切线至少一枚高斯压力极限 $L_X(a)$ 有限。记整锥实空间为 $H$，令 $\mathcal H_{\rm s}=(H\cap iH)^\perp$，$D_+=-(2\pi)^{-1}\log\Delta_+$ 和 $J_+$ 为标准部分的模数据。则全部单磁波都在 $\mathcal H_{\rm s}$，磁质量在对数坐标有密度

$$
                    d\rho_X(m)=w(x)dx,\qquad x=\log m .
$$

事实上[高斯稿末节](gaussian.md#有限极限排除奇异质量)已证绝对连续性，且全部 $A(b,k)J e^{-a m^2}$ 波均在标准部分，外波可取任意实紧支光滑函数。该空间对平移谱约化，$\alpha,b,k$ 的联合谱决定 $m$，高斯因子处处非零，故全体单磁波均在此处。

本页的第一结论是

$$
 \boxed{\displaystyle
      w>0\quad\text{几乎处处},\qquad
            \int_{\mathbb R} e^{-|x|}|\log w(x)|\,dx<\infty .}       \tag{1}
$$

这里允许 $\rho_X$ 的密度不连续。有限压力这一前提也可换成整锥某个虚时磁点波的模期望有限。此时同一预解积分给点波在标准部分，它的物理平移同样张成整个单磁空间，高斯稿末节的质量零集证明直接适用。对磁场自身的网也可用这个版本，以下两网各自工作。

## 实测试

取正时间轴实测试 $e^{-s}\mathbf1_{s>0}$，其真空波记 $\xi$，单磁能量坐标中为 $(1-iE)^{-1}$。它在 $H\cap\mathcal H_{\rm s}$。确实按[外函数稿 (2)](outer.md#质量累计量)，$S(E)=2\pi\rho_X([0,E])$ 至多为 $C(E^{2\delta_-}+E^{2\delta_+})$，$2\delta_+<1/2$。用实的紧支正时间窗逐点逼近，时间函数可保持一次范数和总变差一致有界，故变换由 $C/(1+E)$ 支配，在 $S(E)dE$ 二次范数收敛。时间轴窗在整锥实空间的论证同外函数稿。

置 $F(z)=e^{izD_+}\xi$，$0\le\Im z\le\pi$。这是有界向量条带，$F(t+i\pi)=J_+ F(t)$，由 Tomita 等式及谱积分立即得到。按整锥标准部分的 Borchers 关系，$e^{itD_+}$ 把平移生成元同时乘 $e^t$，$J_+$ 保持物理动量的实谱测量。前者保证 $F$ 全带落在正质量部分。对数质量和两枚无量纲动量取

$$
 x=\log m,\quad \eta=(u,v)=(b/m,k/m),\quad
 d\eta=\frac{du\,dv}{u},\qquad c(\eta)=u+\frac{1+v^2}{4u}.
$$

注意 $E=e^x c(\eta)$。以 $V_\theta$ 记 $F(i\theta)$ 的 $(x,\eta)$ 联合谱测度。两边界的实平移 $t$ 对应把密度的 $x$ 改成 $x+t$。由 $db\,dk/b=e^x d\eta$，两边测度均为

$$
           dV_0=dV_\pi=v_0(x,\eta)dx\,d\eta,\qquad
           v_0(x,\eta)=\frac{e^x w(x)}{1+e^{2x}c(\eta)^2}.
$$

## 谱测量的逐点条带界

对 $0<\theta<\pi$，$V_\theta$ 也绝对连续，记密度 $v_\theta$。用[外函数稿](outer.md)的条带概率 $P_\theta$，卷积始终只在 $x$ 上。则

$$
           v_\theta(x,\eta)
               \le \exp[(P_\theta*\log v_0)(x,\eta)]
               =\frac{e^x\exp[(P_\theta*\log w)(x)]}
                       {|1-i e^{x+i\theta}c(\eta)|^2}.             \tag{2}
$$

先允许右端为零。对任一 Borel 谱集 $A$，把 $F$ 投到 $A$ 后取范数平方的对数，用上有界次调和函数的两边界比较。也可先加 $\epsilon>0$ 再取对数，比较后送零。由平移关系得

$$
      V_\theta(A)\le
      \exp\left(\int P_\theta(t)\log
                      \int_A v_0(x+t,\eta)dx\,d\eta\,dt\right).
$$

用算术平均上盖即得绝对连续性。将 $A$ 取为缩小盒，除以体积。对几乎处处中心，左边趋于密度，右侧内平均对几乎处处 $t$ 也趋于相应密度。为给对数积分的上极限，先把对数从上截到 $k>1$，由反向 Fatou 即可。被截去的部分由 $k e^{-k}$ 乘原内平均上盖，其 $P_\theta$ 积分是 $P_\theta*v_0$ 的盒平均，几乎处处收敛到有限值。因此送 $k\to\infty$ 得 (2) 首式。此论证不要求先有谱密度的连续代表。

对 (2) 的最后一式，$\log|1-i e^{x+i\theta}c|^2$ 为条带调和函数，边界均为 $\log(1+e^{2x}c^2)$，固定 $c$ 时至多线性增长，故正好是两侧的 Poisson 延拓。线性函数 $x$ 也被该延拓保持。由 $v_0$ 可积，$P_\theta*\log^+v_0$ 几乎处处有限。$F(i\theta)$ 非零，因为指数谱乘子单射，故至少一处右端严格正且有限。固定这样的 $(x,\eta)$。$P_\theta(x-\cdot)$ 与 $e^{-|\cdot|}$ 可比，另外两项的对数至多线性增长，故 (1) 成立。

## 一层损失的向下传递

记

$$
 d_\theta(x,\eta)=
    \log \frac{e^x\exp[(P_\theta*\log w)(x)]}
        {|1-i e^{x+i\theta}c(\eta)|^2v_\theta(x,\eta)}\in[0,\infty].
$$

对每对固定 $0<\theta<\theta_0<\pi$，几乎处处有

$$
 \boxed{\begin{aligned}
 d_\theta(x,\eta)&\ge
           \int_{\mathbb R} p^+_{\theta,\theta_0}(t)
                        d_{\theta_0}(x+t,\eta)\,dt,\\
 p^+_{\theta,\theta_0}(t)
    &=\frac{\sin(\pi\theta/\theta_0)}
          {2\theta_0(\cosh(\pi t/\theta_0)+\cos(\pi\theta/\theta_0))}.
 \end{aligned}}                                                     \tag{3}
$$

确实把上一节盒平均的次调和证明用于子条带 $[0,\theta_0]$，得到 $\log v_\theta\le p^-*\log v_0+p^+*\log v_{\theta_0}$，其中 $p^-$ 把分母中的加号换成减号。原上盖的对数恰好满足相同的等式，由核恒等式 $P_\theta=p^-+p^+*P_{\theta_0}$。后者先对同一有界连续边值用两段调和延拓，再用等式对任意可积于 $e^{-|x|}dx$ 的数据，由非负核及 (1) 换序即可。两式相减即得 (3)。

## 换测试的公式

取物理平移动量的标量函数 $B(p)$，使 $B(e^z p)$ 在 $0\le\Im z\le\theta$ 上给有界解析乘子，紧实部段上的范数有统一上盖，边界强连续。在正质量谱上使用，不要求逐重数的物理磁坐标选取。由实边界上的伸缩关系，

$$
              e^{-\theta D_+} B(p)\xi
                    =B(e^{i\theta}p) F(i\theta).                    \tag{4}
$$

取紧 $D_+$ 谱带的测试，实边界唯一性给每带的配对，穷尽即给定义域和等式。特别取 $B(p)=(1-iE)e^{-rE}$ 和 $\theta<\pi/2$，得到

$$
 \left\| e^{-\theta D_+}\psi_r\right\|^2
      =\int e^{-2r e^x c(\eta)\cos\theta}\,e^x
               \exp[(P_\theta*\log w)(x)-d_\theta(x,\eta)]dx\,d\eta .
                                                                    \tag{5}
$$

若磁二点为纯幂 $G_X(r)=r^{-2d}$，则 $w$ 为常数乘 $e^{(2d-1)x}$，故 $\exp(P_\theta*\log w)=w$。若某个 $0<\theta<\pi/2$ 有 $d_\theta=0$ 几乎处处，(5) 右边为 $G_X(2r\cos\theta)$。增广图的分数矩不超过磁场图的，磁场图的又不超过此纯幂参考值，故两者均达到时间轴上盖。由[单点严格性](axis.md#结论)，整场即具有尺度律。一般二点时没有把 (5) 右边的质量几何平均当成时间轴累计谱的几何平均。
