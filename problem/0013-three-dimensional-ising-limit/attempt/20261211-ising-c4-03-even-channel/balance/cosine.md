# 不含剪切总量的迹下界

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。采用本端[全轨道径向扣除](radial.md)、[能量方程](speed.md)、[正弦列的正规值 (2)](tail.md)和[倍率估计 (4)](../ratio.md)的前提与版本。原有候选上游保留。本页只在标量径向方程上使用 Mellin 变换，不假设角联络 $C$ 自伴、$Cd=0$、角能量与 $C$ 对易或平坦剪切可积。

## 结论

取[径向稿 (1)–(4)](radial.md)的 $c,F,T$，写 $\delta=\|c\|^{2}=\pi q_{m}/8$，其中 $q_{m}$ 是截锥的正尾系数。对满足该稿条件的平衡轨道测度，若 $\delta>0$，则
$$
       \boxed{\qquad B>\frac{\pi}{65536\cosh(3\pi)}\,\delta .\qquad} \tag{1}
$$
特别 08 的[含对数下界](../../20261211-ising-c4-08-even-spectrum/ward/lower.md)中的剪切总量可从此处下界去掉。改进用到了完整向量和能量方程。常数未作优化。这仍允许 $B>0$，未得 C。

## 余弦列的投影损失

写 $p,r>0$，$G_{p}(l)=\sqrt{\pi/2}\,p e^{-pl}$，$\mathcal C$ 为正半轴上酉余弦变换。令
$$
  a(\lambda)=\Re\langle c,F(\lambda)\rangle,\qquad
  Z_{p}^{e}=(Z_{p}+Z_{-p})/2,\qquad \Pi_{R}=\mathbf1_{\Lambda>R}.
$$
按[径向稿 (3)、(6)–(7)](radial.md)，$a$ 在正长度上几乎处处有定义，投影为角空间的带权对偶配对。因为 $Z$ 横反射偶，$a$ 也可用 $F$ 的偶部读取。记
$$
 \begin{aligned}
    I(p,r)&=\int_{0}^{\infty}2R e^{-pR}
                   \int_{R}^{\infty}\frac{a(r\lambda)}{\lambda^{2}}
                                                     \,d\lambda\,dR,\\
    X(s)&=I(p,r)+I(r,p)-\frac{2\delta}{p+r},
                 \qquad p=e^{s/2},\quad r=e^{-s/2},\\
    K(s)&=(P_{+}(s)+P_{-}(s))/2 .
 \end{aligned}
$$
则
$$
                 \boxed{\quad X-K\text{ 为正半定核。}\quad}        \tag{2}
$$
这里 $X$ 用作单变量函数，单纤维的切线标签下文改用 $Y$。

证明。用[单纤维尾公式 (1)](../../20261211-ising-c4-02-entropy/balance/zero.md)在余弦列上的版本，可得
$$
    \Pi_{R} J_{t}\mathcal C(\mathbf1_{l>R}G_{p})
                  =\Pi_{R}(e^{-pR}Z-Z_{p}^{e}).
$$
具体地，全输入给 $Z-Z_{p}^{e}$，在 $[0,R]$ 上的输入因其余弦变换在零质量处为 $1-e^{-pR}$，故外尾为 $(1-e^{-pR})\Pi_{R}Z$。这是 $J_{t}=J_{c}-J_{\ell}/2$ 中 $J_{c}$ 的余弦支撑与 $J_{\ell}$ 的单一尾式。也可用 $\mathcal H\mathcal C$ 为 Hardy 平均减恒等直接验证。截断输入可用变差有界的近似，其大质量上盖为 $O_{R,p}(1/M)$，足以在每份真实质量谱取极限。

置 $H_{p,R}=\mathcal C(\mathbf1_{l>R}G_{p})$，$W_{p,Y}(R)=(1-\Pi_{R})J_{t,Y}H_{p,R}$。对 $p,r>0$ 作实极化，
$$
 \begin{aligned}
   \int_{0}^{\infty}2R\langle W_{p,Y}(R),W_{r,Y}(R)\rangle\,dR
       ={}&D_{Y}[d_{pr}]-\tfrac12\big(K_{Y}(p,r)+K_{Y}(p,-r)\big)\\
          &+I_{Y}(p,r)+I_{Y}(r,p)-J_{Y}(p+r),\\
   d_{pr}(M)={}&\int_{0}^{\infty}2R H_{p,R}(M)H_{r,R}(M)\,dR,\\
   I_{Y}(p,r)={}&\int_{0}^{\infty}2R e^{-pR}
                          \Re\langle\Pi_{R}Z,\Pi_{R}Z_{r}^{e}\rangle_{Y}\,dR,\\
   J_{Y}(t)={}&\int_{0}^{\infty}2R e^{-tR}\|\Pi_{R}Z\|_{Y}^{2}\,dR .
 \end{aligned}                                                       \tag{3}
$$
$K_{Y}$ 为[速度稿 (4)](speed.md)左侧的逐切线配对。$I_{Y},J_{Y}$ 均绝对可积，因 $\|\Pi_{R}Z\|_{Y}$ 的 $L^{1}(m)$ 范数为 $O(R^{-1/2})$，$\|\Pi_{R}Z\|_{Y},\|\Pi_{R}Z_{r}^{e}\|_{Y}$ 的 $L^{\infty}(m)$ 范数也为 $O(R^{-1/2})$，见 02 [混合积分 (2)](../../20261211-ising-c4-02-entropy/balance/mixed.md)。它们对 $m$ 积分分别为 $I(p,r),2\delta/t$。前者用 $Z_{r}(\lambda)=F(r\lambda)/\lambda$，后者用 $\|\Pi_{R}Z\|^{2}=\delta/R$。

将两份 $K_{Y}$ 换成[速度稿 (4)](speed.md)和[正弦稿 (2)](tail.md)的正规表达。纯质量项合成 $D_{Y}[d_{pr}-(b_{pr}+\widetilde b_{p,-r})/2]$，方括号内连续、有界且在大质量处为 $O_{p,r}(M^{-2})$，因
$$
        H_{p,R}(M)=p e^{-pR}\frac{p\cos(MR)-M\sin(MR)}{p^{2}+M^{2}} .
$$
方括号对 $dM$ 积分为零，因 $\int d_{pr}(M)dM=\pi pr/(p+r)^{3}$，由 Plancherel，另两项的积分见正弦稿。故纯质量项为有界连续函数的有界轨道导数。先取 $p=r$，左端非负，其余项均可积，导数的负部即可积。再用 02 的单侧端点平衡，得导数可积且积分为零。于是 $W_{p,Y}$ 对 $2R\,dR\,dm(Y)$ 二次可积，再取任意 $p,r$ 用 Cauchy 和同一平衡。对 (3) 积分，右侧为 $(pr)^{-1/2}(X-K)(\log(p/r))$，即证 (2)。

## 一条 Mellin 线

设 $z=3/2+i\xi$，$\widehat f(\xi)=\int e^{-i\xi s}f(s)ds$，记
$$
       \mathcal A(z)=\int_{0}^{\infty}\lambda^{z-2}a(\lambda)d\lambda,
            \qquad \gamma=|\Gamma(1/2+i\xi)|.
$$
$|\lambda^{z-2}a|$ 可积。零端由 $F=c+\lambda g$ 及[径向稿 (3)、(6)](radial.md)的带权可积性，无穷端由 $F=F_{c}+\lambda e^{-\lambda}h+\lambda y$ 及 $\lambda^{2}y\in\mathcal H_{-}$ 即可。令 $R=t\lambda$，得
$$
  I(e^{s/2},e^{-s/2})
       =2e^{s/2}\int_{0}^{1}t\int_{0}^{\infty}
                                e^{-te^{s}\lambda}a(\lambda)d\lambda\,dt .
$$
先取绝对值再积 $s$ 仍有限，因 $t$ 的剩余幂为 $1/2$。作 Fourier 变换得到 $2\Gamma(1/2-i\xi)\mathcal A(z)/z$。剩项 $2\delta/(p+r)=\delta\operatorname{sech}(s/2)$ 的变换为 $2\delta\gamma^{2}$，$\gamma^{2}=\pi/\cosh(\pi\xi)$。故
$$
         \widehat X(\xi)
            =4\Re\frac{\Gamma(1/2-i\xi)\mathcal A(z)}{z}
                                  -2\delta\gamma^{2}.              \tag{4}
$$
另一方面，[倍率估计 (4)](../ratio.md)中 $0\le2B-V\le B$，$t=|s|/2$，$t/\sinh t\le1$，故 $|P_{\pm}(s)|\le6B\operatorname{sech}(s/2)$。这给 $\|K\|_{1}\le12\pi B$。由 (2) 的正性和可积性，
$$
                    -12\pi B\le\widehat K(\xi)\le\widehat X(\xi).
                                                                    \tag{5}
$$
例如用长区间截断的指数作二次型测试，除区间长度再取极限即可。

## 标量强迫的参考解

令 $\tau(\lambda)=\Re\langle c,T(\lambda)\rangle$。由[径向稿 (4)、(11)](radial.md)及 $B\le J$，
$$
    \|\tau\|_{2}\le 2\sqrt{\delta B},\qquad
    \int_{0}^{\infty} a(\lambda)d\lambda=2B,\qquad
    \lambda a-\lambda^{2}\left(\frac{a-\delta}{\lambda}\right)''=\tau.
                                                                    \tag{6}
$$
最后一式在开半轴上按分布读取。定义
$$
    a_{0}(\lambda)
       =1+\lambda\int_{0}^{\infty}
                \frac{e^{-u\lambda}-e^{-\lambda}}{u^{2}-1}\,du
       =\lambda\int_{0}^{\infty}
                \frac{u^{2}e^{-u\lambda}-e^{-\lambda}}{u^{2}-1}\,du.
$$
两式中的 $u=1$ 均取连续值，等式用 $\lambda\int e^{-u\lambda}du=1$。对第一式微分可见 $a_{0}$ 满足 (6) 的微分式，其中 $\delta=1,\tau=0$。第二式给出 $1<\Re z<3$ 内
$$
 \begin{aligned}
   \mathcal A_{0}(z)
     &=\Gamma(z)\int_{0}^{\infty}\frac{u^{2-z}-1}{u^{2}-1}\,du
       =-\frac{\pi}{2}\tan(\pi z/2)\Gamma(z),\\
   U_{0}(z)&=\frac{\mathcal A_{0}(z)}{z\Gamma(z-1)}
       =-\frac{\pi(z-1)}{2z}\tan(\pi z/2).
 \end{aligned}                                                       \tag{7}
$$
绝对换序在 $u$ 近一时用分子的一阶差商，上盖在 $\lambda$ 上只多 $1+\lambda$ 及固定指数衰减，另两端则恰需此开带。积分值可用 $v=u^{2}$ 后的余切积分。具体令 $b=(3-z)/2$，将 $v>1$ 的积分以 $v\mapsto1/v$ 折回，得到 $\frac12\int_{0}^{1}(v^{-b}-v^{b-1})(1-v)^{-1}dv=-\frac\pi2\cot(\pi b)$，由展开几何级数及余切部分分式即可。特别 $\int a_{0}=\mathcal A_{0}(2)=0$。$a_{0}(\lambda)$ 在无穷端为 $O(\lambda^{-2})$，由第二个积分在 $u\le1/2$ 用 $u^{2}e^{-u\lambda}$ 上盖主项，其余按区间使用指数衰减和差商。

置 $b_{*}(\lambda)=(a(\lambda)-\delta a_{0}(\lambda))/\lambda$，则 $\lambda^{2}(b_{*}-b_{*}'')=\tau$。该解在无穷端不含增长指数。具体地，按[径向稿 (5)–(6)](radial.md)的标量 Green 公式写
$$
     b_{*}=H e^{-\lambda}+y,\qquad y(1)=0,
$$
$y$ 在 $[1,\infty)$ 取核 $(e^{-|\lambda-s|}-e^{2-\lambda-s})/(2s^{2})$ 作用于 $\tau(s)$。若还含 $e^{\lambda}$ 项则违反 $a,a_{0}$ 的绝对可积性。该核乘 $\lambda^{2}$ 后由 $(1+|\lambda-s|)^{2}e^{-|\lambda-s|}/2$ 上盖，故
$$
   \|\lambda^{2}y\|_{L^{2}(1,\infty)}\le5\|\tau\|_{2},
                \qquad |y'(1)|\le\|\tau\|_{2}.
$$
在 $(0,1)$ 上用初值解
$$
  y(\lambda)=y'(1)\sinh(\lambda-1)
                -\int_{\lambda}^{1}\sinh(s-\lambda)\tau(s)s^{-2}\,ds .
$$
由 $\sinh(s-\lambda)\le2s$ 和上端 Hardy 算子 $\int_{\lambda}^{1}f(s)\,ds/s$ 的二次范数至多二，得 $\|y\|_{L^{2}(0,1)}\le6\|\tau\|_{2}$。故对 $\alpha=1,1/2$ 都有 $\int\lambda^{\alpha}|y|\,d\lambda\le11\|\tau\|_{2}$。由 (6) 的积分式，
$$
        |H|\le 2B+11\|\tau\|_{2},\qquad
         |\mathcal A(z)-\delta\mathcal A_{0}(z)|
                          \le 2B+44\sqrt{\delta B}\quad(\Re z=3/2).
                                                                    \tag{8}
$$
末步只用了 $\Gamma(3/2)<1$。

## 一个固定频率

由 (4)、(5)、(7) 和 (8) 得
$$
     \delta\gamma^{2}\big(2-4\Re U_{0}(z)\big)
          \le12\pi B+\frac{4\gamma}{|z|}
                                      \big(2B+44\sqrt{\delta B}\big).
                                                                    \tag{9}
$$
取 $\xi=3$，由复正切公式
$$
    \Re U_{0}(3/2+i\xi)
       =\frac{\pi}{2}\frac{(\xi^{2}+3/4)\operatorname{sech}(\pi\xi)
                                   +\xi\tanh(\pi\xi)}{\xi^{2}+9/4}.
$$
用 $\pi<22/7,\ \cosh(3\pi)>1000$ 即得 $2-4\Re U_{0}(z)>1/4$。再用 $|z|>3,\ \gamma<1$，在 (9) 中令 $t=\sqrt{B}/(\gamma\sqrt{\delta})$，得
$$
                     1/4<42t^{2}+59t .
$$
故 $t>1/256$，由 $\gamma^{2}=\pi/\cosh(3\pi)$ 即为 (1)。

**核验范围。** 参考解 (7)、常数估计和投影差 (3) 已按文内计算手校。由 (1) 与 $B=(\pi/2)\int E_{\omega}|y|\,d\alpha_{c}$ 可知角位置平均的一阶绝对矩在 $c$ 方向上有统一正下界。尚无强到推翻 $B>0$ 的上盖。

## 两次读数之间的严格余量

令 $V=\|MN_{1}\|^{2}=J$，沿用[速度稿 (1)](speed.md)和[径向稿的条件独立抽样](radial.md#双读数与范数和式)。还有
$$
    \boxed{\quad
       2B-V=\|N_{1}\|^{2}\ge\frac{32B^{3}}{9\pi^{2}\delta^{2}},
       \qquad V<
        \left(2-\frac{32}{9\cdot65536^{2}\cosh^{2}(3\pi)}\right)B .
      \quad}                                                        \tag{10}
$$
在每个条件概率上暂写 $m_{1}=E|y|$，$F_{\pm}(t)=\Pr(\pm y>t)$，$F=F_{+}+F_{-}$，$t\ge0$。则 $\int F=m_{1}$，$\int tF=1/2$，因二阶矩为一。对两次独立读数，
$$
    2m_{1}-E|y-y'|
      =2\int_{0}^{\infty}(F_{+}^{2}+F_{-}^{2})dt
                            \ge\int_{0}^{\infty}F^{2}dt .
$$
取 $L=3/(2m_{1})$，由 $\int F(t)(1-t/L)_{+}dt\ge m_{1}-1/(2L)$ 及 Cauchy，
$$
                  \int F^{2}dt\ge\frac3L
                      \left(m_{1}-\frac1{2L}\right)^{2}
                                          =\frac89m_{1}^{3}.
$$
在角概率 $d\alpha_{c}/\delta$ 上取 Jensen，再用 $B=(\pi/2)\int m_{1}\,d\alpha_{c}$，给出 (10) 第一式。第二式由 (1) 得出。此估计不要求角概率具有三阶矩。
