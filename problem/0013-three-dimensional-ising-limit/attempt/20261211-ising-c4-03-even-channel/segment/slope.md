# 同号比值在单位点的必要奇性

本端 ising-03，Lacia。采用[角位置逐频稿](mark.md)的平衡测度、记号与全部前提，以及本端 10450ecf 的[比值与导数 (1)–(4)](../slope.md)。后者的 $y,y'$ 条件共同律在这里记 $\nu$，$\mathbb E$ 也包括所用的独立取样。以下均为同题候选输入下的条件推导，$\alpha=2\beta-1\in(0,1/2)$。

## 正的对数谱

在 $\omega$ 的正半轴上乘 $\sqrt u$，再以 $u\mapsto\log u$ 推前，记所得有限测度为 $R$。令 $\widehat R(\xi)=\int e^{i\xi x}dR(x)$。则
$$
   \widehat R(\xi)=\frac1{\mathbb E|y|}
      \sum_{\varepsilon=\pm1}
        \mathbb E\left|
           \nu\big(\mathbf1_{\varepsilon y>0}
                       |y|^{1/2+i\xi}\big)\right|^2,\qquad
   0\le\widehat R(\xi)\le\widehat R(0)\le\tfrac12 .                 \tag{1}
$$
这里直接用条件独立。交换两份采样使 $R$ 偶。两侧的一次绝对矩在每个条件概率下相等，且没有零位置原子，所以 $\omega\{u>0\}=1/2$。交换给 $\int_{u>0}u\,d\omega=1/2$，得末个上盖。等号要求在同号双样本下几乎处处 $|y|=|y'|$，即条件概率几乎处处为二原子。由比值稿 (1)，$R$ 除零处原子 $m_0$ 外有可积密度，故 $\widehat R(\xi)\to m_0$。

如果 C 失败，则**每个实频率**都有
$$
              \boxed{\qquad
                  \widehat R(\xi)\ge c(1+|\xi|)^{-2\alpha}.
                 \qquad}                                            \tag{2}
$$
核验[逐频稿 (3)](mark.md#从切线到角谱)的方法也适用于 (1) 的无截断测试。将正、负中心均限制在固定离零紧段，归一后仍在相应的稍大紧段。先把测试光滑截断到该稍大紧段，耦合误差为 $O((1+|\xi|)t)$。原归一化位置落在这两个紧段外的概率为 $O(t^2)$，因为它至最近归一化中心的均方距为 $O(t^2)$。在此例外集上原测试的积分模至多 $O(t^{3/2})$，用绝对值的四次矩一和 Hölder。取 $t=c'_X/(1+|\xi|)$，使 $c'_X$ 足够小到对所有 $\xi$ 都适用。每枚有非零内段读数的切线在逐频稿 (3) 的积分中，改用绝对平方后有下界 $c_X(1+|\xi|)^{-2\alpha}$。对任一频率列作同一 Fatou 论证即得 (2)。两个符号可以分别做。

## 普通范数

写 $N_p,U_p,L,B,\mathcal V$ 如[比值稿](../slope.md)。令
$$
 C_0(s)=B^{-1}e^{-s/2}\langle N_{e^s},N_1\rangle,\qquad
 C_1(s)=B^{-1}e^{-3s/2}\langle MN_{e^s},MN_1\rangle .
$$
则
$$
 \boxed{\begin{aligned}
    C_0(s)&=2\int e^{-|s-x|/2}dR(x),&
             \widehat C_0(\xi)&=\frac{2\widehat R(\xi)}{\xi^2+1/4},\\
    C_0(s)+C_1(s)&=2e^{-|s|/2},&
             \widehat C_1(\xi)&=\frac{2(1-\widehat R(\xi))}{\xi^2+1/4}.
 \end{aligned}}                                                      \tag{3}
$$
确实 $p=e^s>0$ 时，去掉相同积分常数后，
$$
 B^{-1}\langle N_p,N_1\rangle
        =p+1-\mathfrak a(p)
        =\int(p+|u|-|p-u|)\,d\omega(u) .
$$
被积式只在正侧非零，乘 $p^{-1/2}$ 就是 $2\sqrt u\,e^{-|s-\log u|/2}$。另一式是比值稿所用的精确总内积。特别由 (2)，C 失败需要对所有 $\xi$ 有 $\widehat C_0(\xi)\gtrsim(1+|\xi|)^{-2-2\alpha}$。

取 $A=\mathfrak a(1)$ 及 $h>0$，定义 $G(h)=B^{-1}\|N_{1+h}-N_1\|^2$。有精确等式与失败时的必要下界
$$
 \boxed{\begin{aligned}
 G(h)&=2\mathfrak a(1+h)-(2+h)A\\
     &=2m_0 h+4\int_0^h(h-u)r(1+u)\,du,\\
 G(h)&\ \ge\ c h^{1+2\alpha}\qquad(0<h\ll1).
 \end{aligned}}                                                       \tag{4}
$$
第一行用上述内积，第二行由 $\mathfrak a''=2\omega$ 及 $\mathfrak a'_+(1)=A/2+m_0$。后一个恒等式由 $\mathfrak a(p)=p\mathfrak a(1/p)$ 和导数跳跃得到。为证下界，在 $p=1+h$ 用
$$
  G(h)=(\sqrt p-1)^2 C_0(0)+
                  2\sqrt p\,[C_0(0)-C_0(\log p)] .
$$
按 (3) 作 Fourier 反演，差的被积式为非负的 $(1-\cos(\xi\log p))\widehat C_0(\xi)$ 除以 $2\pi$。在 $1<\xi\log p<2$ 用 (2) 即得。因此
$$
                    \omega([1,1+h])\ \gtrsim\ h^{2\alpha}.
$$
只要能够证明包含整个单位点邻域的 $H^s$ 密度，某个 $\max(0,2\alpha-1/2)<s<1/2$，即与此矛盾。确实对长度 $h$ 的指标作 Fourier 估计，$H^{-s}$ 范数为 $O(h^{1/2+s})$。这里必须算上允许的原子。

## 去掉一阶互项后的符号

置
$$
 F(p)=B^{-1}\langle N_p,L-N_1\rangle_{\mathcal V},\qquad
 Q(h)=(A-1)+(2A-1)h+(A/2-1)h^2.
$$
实配对采用比值稿的反射约定。对 $p=1+h>1$ 有
$$
 \boxed{\quad
    F(1+h)-Q(h)=
           \tfrac12\big[(1+2h)G(h)-h(1+h)G'(h)\big].
      \quad}                                                        \tag{5}
$$
由比值稿 (3)，写 $w(p)=\mathfrak a(p)-|p-1|$，则
$$
 F(p)=(2p-1)w(p)-p(p-1)w'(p)-p,\qquad
 w(1+h)=(1+h/2)A-h+G(h)/2 .
$$
代入即得。由 (4)，
$$
   Q(h)-F(1+h)
      =2\!\int_0^h \big((1+2h)u-h^2\big)r(1+u)\,du-m_0 h^2 .
                                                                    \tag{6}
$$
故负部总是 $O(h^2)$。若 C 失败，则有下述二择一
$$
 \boxed{\qquad
       m_0>0
        \qquad\text{或}\qquad
       \limsup_{h\downarrow0}
                \frac{Q(h)-F(1+h)}{h^{1+2\alpha}}>0 .
         \qquad}                                                    \tag{7}
$$
事实上，(5) 给
$$
   \left(\frac{G(h)}{h(1+h)}\right)'
                 =\frac{2[Q(h)-F(1+h)]}{h^2(1+h)^2}.
$$
左侧原函数在零处取值 $2m_0$。若该值为零且右边正部为 $o(h^{2\alpha-1})$，从零积分得到 $G(h)=o(h^{1+2\alpha})$，与 (4) 矛盾。由 $1+2\alpha<2$，在 (7) 分子中删掉二次项也成立。

**范围**　$m_0>0$ 表示在一份正角概率上至少有某个非零位置原子，不要求全部是两位置。$m_0=0$ 时 (7) 直接要求 $F$ 低于其一次 Taylor 式的差在某列可见，不能将此差的符号反向使用。尚未从实际场证明无原子，也未取得排除后一种符号所需的上盖。
