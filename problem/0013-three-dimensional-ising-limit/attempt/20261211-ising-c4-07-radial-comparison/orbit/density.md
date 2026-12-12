# 中心谱密度和长度尾的逐轨道结构

Lacia，ising-c4-07。采用[中心稿 (1)、(5)、(7)](center.md)所列输入，不要求已经排除非固定不变概率。令 $\pi$ 为[游走归约 (1)](average.md)所用的伸缩不变 Radon 测度，$\int B\,d\pi=1$，$\int B^\gamma\,d\pi<\infty$，$0<\gamma<1$。按该稿可取 $\gamma<1/2$。写 $A_0=\pi_{\rm c}/6$，$d=u_\ell(1)$，$\nu_d(f)=\langle d,\beta(f)d\rangle$。

## 结论

$\nu_d$ 在 $U$ 上具有相对 $\pi$ 的密度 $w$，而且
$$
 \boxed{\qquad
          0\le w,\quad 0<\int w\,d\pi=\|d\|^2<A_0,\qquad
                    \int w^\gamma\,d\pi<\infty .
       \qquad}                                                      \tag{1}
$$
在几乎每一条切线上，记 $L_X=J_{\ell,X}1$，只在 $\Lambda_X>0$ 的局部谱带按高质量窗的稳定值解释。令 $P_X(d\lambda)$ 为 $\Lambda_X$ 的谱测度，$\lambda$ 为长度。则作为正半轴上的局部有限测度，
$$
 \boxed{\qquad
      \frac{2}{\pi_{\rm c}}\langle L_X,P_X(d\lambda)L_X\rangle
                    =\lambda^{-2} w(\sigma_{\log\lambda} X)\,d\lambda .
       \qquad}                                                      \tag{2}
$$
这并未假设单个 $\Lambda_X$ 本身只有绝对连续谱。若某条满足下文满测条件的轨道上有 $a<b$ 使
$$
    \int_a^b \frac{ds}{w(\sigma_s X)}=\infty ,
$$
则 $w(\sigma_s X)=0$ 对几乎所有 $s>b$ 成立，其中 $1/0$ 取正无穷。因此在沿正时间仍会出现非零尾的任一紧段，密度为正且倒数可积。

## 从导数的可闭性得到密度

由[中心压缩 (7)](center.md#仅由中心生成的压缩)，沿流微分 $D f=\dot f$ 在 $L^2(\nu_d)$ 中可闭，初域为 $K$ 上沿流光滑的连续函数。该域稠密，故伴随域也稠密。若 $u\in\operatorname{Dom}D^*$，则有限复测度 $\bar u\nu_d$ 关于推前流满足
$$
    \|(\sigma_t)_*(\bar u\nu_d)-\bar u\nu_d\|_{\rm TV}
                          \le |t|\,\|D^* u\|_{L^1(\nu_d)} .
$$
对光滑 $f$ 用 $D(f\circ\sigma_s)$ 及伴随式，从 $0$ 至 $t$ 积分即可。再用连续函数稠密性和有限测度的正则性。推前在总变差范数等距，以伴随域元素在二次范数逼近常数一，得 $(\sigma_t)_*\nu_d$ 在零点总变差连续。

对 $\pi$ 零测集 $E\subset U$，物理中心 $B_{\mathbf1_E}=0$。把[中心稿](center.md)的乘法表示由连续函数按单调类延至指示函数，得
$$
               \int_a^b \nu_d(\sigma_x E)\,dx=0
                               \qquad(-\infty<a<b<\infty).
$$
用刚得的总变差连续性即有 $\nu_d(E)=0$。故 $d\nu_d=w\,d\pi$。这一步不能仅靠整个直积分中 $B_{\mathbf1_E}=0$ 就断言单个角空间的 $x=0$ 代表也为零。

## 长度分解

取 $R>0$ 和积分一的平滑偶长度窗 $F_R$，支撑在 $[0,R]$。以余弦变换 $\mathcal C$ 的正规化，$J_\ell\mathcal C F_R$ 在 $\lambda>R$ 等于 $\lambda^{-1}d$，同时逐纤维为 $\sqrt{2/\pi_{\rm c}} L_X$ 的该段。于是对连续中心 $f$ 和支在 $R$ 外的非负紧长度窗 $\chi$，
$$
 \begin{aligned}
    \frac{2}{\pi_{\rm c}}
       \int f(X)\langle L_X,\chi(\Lambda_X)L_X\rangle\,d\pi(X)
     &=\int_R^\infty \chi(\lambda)\lambda^{-2}
                \nu_d(f\circ\sigma_{-\log\lambda})\,d\lambda\\
     &=\int f(X)\int_R^\infty \chi(\lambda)\lambda^{-2}
                      w(\sigma_{\log\lambda}X)\,d\lambda\,d\pi(X).
 \end{aligned}
$$
由中心测试分离、可数长度窗及 $R\downarrow0$ 得 (2)。特别记
$$
   g(X)=\frac{2}{\pi_{\rm c}}\|\mathbf1_{\Lambda_X>1} L_X\|^2
                  =\int_0^\infty e^{-s} w(\sigma_sX)\,ds .          \tag{3}
$$
沿几乎每条轨道，右侧定义局部绝对连续版本且 $\dot g=g-w$ 几乎处处。

## 无穷剪切总量下的严格余项

取 $F=\mathbf1_{[0,1]}$，$\psi=\mathcal C F=\sqrt{2/\pi_{\rm c}}\sin M/M$。令
$$
       L(X)=\int|\psi|^2d\rho_{0,X},\qquad
       T(X)=\int|\psi|^2d\rho_{2,X}.
$$
由质量测度线性增长，两者均一致有界，且 $\int L\,d\pi=A_0$。虽然 $F$ 不是光滑窗，对两标签的投影仍可使用它。用支在 $[0,1]$ 的光滑偶窗逼近，保持积分一、变差一致有界，余弦变换受 $C/(1+M)$ 控制，按单纤维测度支配收敛。

由[单切线支撑 (1)](fiber.md)，在 $\Lambda_X>1$ 的投影下 $J_{c,X}\psi$ 为零，$J_{\ell,X}\psi$ 的平方范数为 $g(X)$。用任意实 $a$ 先减去 $aJ_{c,X}\psi$，再取普通范数上盖并逐纤维极小化，得
$$
            g(X)\le \min_a\{(1-a/2)^2L(X)+a^2T(X)\}
                    =L(X)-\frac{L(X)^2}{4T(X)+L(X)} .              \tag{4}
$$
分母零处末项取零。因此 $\int g\,d\pi=\int w\,d\pi<A_0$，因 $L>0$ 的集合有正测度。这里的减量是可积的，不涉及 $\int T\,d\pi$。由[02 逐段迹谱上盖](../../20261211-ising-c4-02-entropy/balance/mixed.md#有一个迹标签的配对)，
$$
            L(X)\le C\sum_{n\in\mathbb Z}2^{-|n|}
                              B(\sigma_{-n\log2}X).
$$
故 $\int g^\gamma\le\int L^\gamma<\infty$。在 (3) 用凹性及不变性得 $\int w^\gamma\le\int g^\gamma$，即 (1)。

## 不能在一段无穷阻力之后重新出现

在单纤维上，任取 $\chi\in C_c^\infty(0,\infty)$ 实，有
$$
     \|\mathsf M_X\chi(\Lambda_X)L_X\|^2
         =\int|\chi'(\lambda)|^2\langle L_X,P_X(d\lambda)L_X\rangle.
                                                                     \tag{5}
$$
这里使用[联络稿 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 的径向二重对易式，或其所引[内部质量型](../../20261211-ising-c4-02-entropy/review/internal.md)。具体以 $L_{X,\epsilon}=J_{\ell,X}H_0(\epsilon M)$ 逼近，$H_0$ 为偶紧支长度窗的余弦变换，$H_0(0)=1$。$\mathsf M_X^2 L_{X,\epsilon}$ 在 $\Lambda_X>C\epsilon$ 为零，由 $M^2H_0(\epsilon M)$ 的余弦原像积分为零及[三半阶比较](fiber.md)即得。以 $F(\kappa)=\chi(\sqrt\kappa)$ 代入二重对易，$\langle\mathsf M_X^2 L_{X,\epsilon},\chi(\Lambda_X)^2 L_{X,\epsilon}\rangle$ 项故为零。其余各项对小 $\epsilon$ 已在所需正长度带稳定，得 (5)。

取满足 (2) 且正长度各外尾有限的 $X$。写 $W(\lambda)=\lambda^{-2}w(\sigma_{\log\lambda}X)$。若
$$
                 \int_{e^a}^{e^b} W(\lambda)^{-1}d\lambda=\infty,
$$
则可以在此段取非负光滑紧支函数 $h_n$，积分为一且 $\int h_n^2 W\to0$。确实先对 $1/W$ 截到 $n$ 并取递增的内紧段，原积分趋无穷，而平方乘 $W$ 的积分不超过原积分。归一化后用相对于 $(1+W)d\lambda$ 的二次逼近取光滑非负窗，再调整积分。此发散条件等价于结论中给出的条件，因为换到对数变量时仅多出紧段内有正下界和有限上界的 $e^{3s}$。

从左端积分 $h_n$ 得零至一的单调过渡，在 $\lambda>n+e^b$ 处再平滑截去大端，远处截断导数可取 $O(1/n)$。所得 $\chi_n$ 满足 (5) 右端趋零，因外尾总量有限。过渡段上的 $\chi_n$ 可取子列逐点几乎处处收敛，由单调函数的紧性，且此段的长度谱按 (2) 对 $d\lambda$ 绝对连续。在其余部分已有逐点极限。故 $\chi_n L_X$ 按谱支配收敛为一枚包含全部 $\lambda>e^b$ 尾的向量。由 (5) 和闭图，它属于 $\ker\mathsf M_X$。该波在翻号偶、正零向动量的内部空间，故由[单纤维无零质量](../massless/README.md)为零。于是 $W$ 在 $e^b$ 之后几乎处处为零，证明所述不能重新出现。

这也说明在 $\pi$ 几乎处处的截面，$g$ 的连续时间版本一旦为零就一直为零。在仍有正值的区间内，$w$ 及其倒数都局部可积。这里没有证明轨道两端的 $w$ 有正下界，也没有把该局部性质误作 $\pi$ 的有限性。
