# 低侧的交叉切口给出一份显式的双谱密度

采用[低侧大角主项 (1)–(6)](production-pole.md)和[两段精确曲线 (1)](production-curve.md)的候选前提。以下只为局部构造的两段写出密度，未预设整份散射振幅有全局双谱表示。用 $x$ 表二旁的实能量，$w$ 表八旁的实能量。记
$$
 \begin{aligned}
      \gamma(t,v)&=\operatorname{arcosh}(1+2t/(v-1)),
              & J(t,v)&=\partial_t\gamma(t,v)=1/\sqrt{t(t+v-1)},\\
      h(x,a,b)&=\gamma(a,x)+\gamma(b,x),
              & W(x,a,b)&=(x-1)\sinh^2(h(x,a,b)/2).
 \end{aligned}
$$
取 $1\le a,b\le1+\sigma$，$\sigma>0$ 如[低切口](production-pole.md)，必要时从一开始即取更小的固定值。于是
$$
         W(x,1,1)=T(x),\quad \partial_x W<0,
                        \quad\partial_a W,\partial_b W>0
$$
在所用小邻域都有严格余量。取足够小的闭段 $J_\ell,J_h$ 分别以二、八为内点，宽度可再缩小。在其乘积上规定正密度
$$
   \boxed{\quad
   \rho(x,w)\,dw=
       \frac1{\pi^2\sqrt x}
       \iint D(a,x)D(b,x)
          \frac{J(a,x)J(b,x)}{J(W(x,a,b),x)}
                         \,\delta_{W(x,a,b)}(dw)\,da\,db .
                 \quad}
 \tag{1}
$$
右侧限制在 $J_h$。由[阈值吸收 (6)](production-pole.md)，$D$ 有界非负，用 $\partial_a W$ 取密度，$\rho$ 有界可测。支撑在 $w\ge T(x)$，等价于 $x\ge U(w)$。所有多项式和振幅均按[无量纲单位](symmetric.md)取。

## 在低侧的含义

对 $x$ 充分靠近二、$t$ 在八的小复邻域，$D(x,t)$ 可写成
$$
           D(x,t)=\int_{J_h}\frac{\rho(x,w)}{w-t}\,dw
                                                 +D_{\rm reg}(x,t).
 \tag{2}
$$
等式先在原角级数内部读。余项在小复邻域全纯，模的逐 $x$ 上盖可积。还允许在共同更小的复邻域对 $t$ 求固定阶导数。这里的陈述对几乎处处的 $x$，不把 $D_{\rm reg}$ 视作 $x$ 的全纯函数。

确实，按[低侧指数余项 (1)](production-pole.md)，可以将 $D$ 中 $I_j(x)$ 换成 $A_j(x)^2/(2\sqrt x)$，余项已具所需上盖，因为在 $t=T(x)$ 有 $\gamma(t,x)=2\alpha(x)$，所取变量都可在这个点对的足够小邻域。第零项可照此替换，只有一项有界差。新级数中作二重积分，前因子为 $2/(\pi^2\sqrt x)$，角核为
$$
     \sum_{j\in2\mathbb Z}
            e^{-|j|h+j\gamma(t,x)}
               =\tfrac12\big(\coth(h-\gamma(t,x))
                                  +\coth(h+\gamma(t,x))\big).
$$
先取 $\operatorname{Re}\gamma(t,x)<2\alpha(x)$。在正端附近减去
$1/[2J(W,x)(W-t)]$，
余下核在共同小复域有界全纯，因为 $\gamma(W,x)=h$，导数非零，且没有其它周期极点。$W$ 在 $J_h$ 外时选 $t$ 近八，分母也有正距。正好得到 (1)–(2)。若 $J_\ell$ 是先取的大段，(2) 可只施于其二旁的一小段。

## 在高侧取相反次序

令
$$
   D_0(w,t)=
          \int_{J_\ell}\rho(x,w)
                  \left(\frac1{x-t}+\frac1{x+w-1+t}\right)\,dx .
 \tag{3}
$$
这是高侧的比较函数。其正、负方向都取同一份密度。按 $t=-(w-1)(1-\cos\theta)/2$，由[Poisson 角核 (2)](length.md)，只有偶数的角系数
$$
          I_j^0(w)=2\int_{J_\ell}\rho(x,w)J(x,w)
                                      e^{-|j|\gamma(x,w)}\,dx .
 \tag{4}
$$
记 $b_h(w)=\gamma(U(w),w)$。在八的一个固定小邻域，
$$
       \boxed{\quad
         e^{j b_h(w)} I_j^0(w)
                  \sim\frac{8\pi^2}{\sqrt w}\,
                               \frac{(w-4)^2}{4j^2\log^4 j}
                      \qquad(j\to\infty,\ j\text{ 正偶}).
                 \quad}
 \tag{5}
$$
取由下文积分给出的代表，等价式一致。对整个 $J_h$，$I_j^0(w)e^{j b_h(w)}$ 至多为固定常数，因为 $\rho$ 有界且 $x\ge U(w)$。此时尚未证明真 $I_j$ 在高侧对每个 $j$ 有同样的能量平均。

为核 (5)，在 (1)、(4) 中对 $x$ 取密度，解 $W(X,a,b)=w$。对 $w$ 在八旁足够小的闭段，$x_0=U(w)$ 始终在 $J_\ell$ 的内区。只要 $a,b$ 足够近一，根 $X$ 存在且解析。其余有根时 $X-x_0$ 有共同正下界，指数可略。记
$$
       r=4/(x_0-1)^2,\qquad
       c_*=\frac{J(x_0,w)}{r J(w,x_0)}
                             =\frac{\sqrt{w/x_0}}r .
$$
在 $a=b=1$ 处 $\partial_x W=-r$，故
$$
   \gamma(X,w)-b_h(w)
         =c_* J(1,x_0)(a-1+b-1)
                            +O((a-1+b-1)^2).
$$
在其小邻域左侧与 $a-1+b-1$ 一致可比。因子 $D(a,X),D(b,X)$ 各有[阈值渐近 (6)](production-pole.md)。分别以 $a=1+u/j,\ b=1+v/j$ 作支配收敛，$u,v\le\sqrt j$ 用该式的上盖，其余指数小。所得 $j^2\log^4 j$ 归一后的常数为
$$
       \frac{2(2\pi^2)^2}{\pi^2\sqrt{x_0}}
          \frac{J(x_0,w)J(1,x_0)^2}
               {r J(w,x_0)}
          \frac1{(c_*J(1,x_0))^2}
                    =\frac{8\pi^2 r}{\sqrt w}.
$$
其中相应的 $D(a,X)$ 可用[低端的解析代表 (5)](length.md)，或按几乎处处的 $w$ 读。因 $r=(w-4)^2/4$，得 (5)，与[交叉矩 (1)](production-moment.md)独立算出的系数相同。
