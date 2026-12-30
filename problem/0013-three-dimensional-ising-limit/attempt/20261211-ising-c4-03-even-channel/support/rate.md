# 修正压力的 Laplace 表示与端点代价

ising-03，Lacia。版本 1，2026-12-12 UTC。采用本端[高斯压力](gaussian.md)、[严格下盖](penalty.md)、[对角密度 (1)](diagonal.md)、[质量内函数 (1)–(2)](inner.md)及其候选上游。取一枚实际切线 $X$。不要求存在有限压力点或伸缩平均。

## 结论

在 $x=\log m$ 的坐标下，写

$$
 \begin{gathered}
    s=-\tfrac12\log(2a),\quad R_a(x)=e^{-2a e^{2x}},\quad
    Z(s)=\int R_a\,d\lambda_X,\qquad
    \gamma\in I=[2\delta_-,2\delta_+],\\
    B_\gamma(a)=2L_X(a)-e^{\gamma s}
                            L(e^{-\gamma\,\cdot} Z)(s),\qquad
    L(\xi)=\xi\tanh(\pi\xi/2).
 \end{gathered}
$$

$L$ 作用在至多指数增长的数据时用[整锥稿 (3)](cone.md#二点上盖)的对称积分核 $j(t)=\cosh t/(\pi\sinh^2 t)$。$B_\gamma$ 中的第二项有限。若标准外磁质量 $\lambda_\perp$ 非零，则 $B_\gamma(a)=+\infty$ 对每个 $a>0$ 都成立。若 $\lambda_\perp=0$，则对一切 $a>0$ 有扩展值恒等式

$$
    \boxed{\displaystyle
       B_\gamma(a)=\int_{\mathbb R} R_a(x)
                         \big(e_\gamma(x)+w(x)b(x)\big)\,dx.}         \tag{1}
$$

这里 $w(x)dx=d\lambda_X(x)$，$e_\gamma$ 是[局部下盖稿](local.md#三种代价)的指定幂熵密度，$b$ 是[内函数稿 (2)](inner.md#结论)的平方差密度，二者均不依赖 $a$。特别若 $B_\gamma(a_0)<\infty$，则在 $a>a_0$ 上 $B_\gamma$ **完全单调**，并在 $a\to+\infty$ 趋零。

若 $X$ 非固定，则存在 $c_X>0$，使全部 $\gamma\in I$ 同时满足

$$
 \boxed{\begin{aligned}
   D_\gamma(x)&\ge c_X e^{\gamma x-|x|}
                         &&\text{在有限压力开集 }U\text{ 几乎处处},\\
   2\ell_X[g]-\int L_\gamma^*\chi\,d\lambda_X
        &\ge c_X\int_{\mathbb R}\chi(x)e^{\gamma x-|x|}\,dx
                         &&\big(\chi(x)=g(e^x)^2,\quad
                                     g\in C_c^\infty(0,\infty;\mathbb R)\big),\\
   B_\gamma(a)&\ge c_X(1+a)^{-(1+\gamma)/2}
                         &&(a>0).
 \end{aligned}}                                                     \tag{2}
$$

$D_\gamma$ 的定义见[对角密度稿 (1)](diagonal.md#开带与结论)。在完全单调区间内每个正整数 $k$ 还满足

$$
        (-1)^k B_\gamma^{(k)}(a)
                    \ge c_{X,k}(1+a)^{-k-(1+\gamma)/2}.             \tag{3}
$$

因此若每枚实际切线都能在某列 $a_n\to\infty$、某列 $\gamma_n\in I$ 上证明 $B_{\gamma_n}(a_n)=o(a_n^{-(1+\gamma_n)/2})$，则按 07 [固定点集内排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的候选前提即得完整 C。没有从原格证明所需改进。

## 高斯的完整转移

若 $\lambda_\perp\ne0$，实外波张量 $f_a$ 在整锥多值部分有正平方质量，因为 $f_a$ 处处非零。按高斯稿 (2) 后的整锥极限，$L_X(a)=+\infty$。以下假设 $\lambda_\perp=0$，所以[联合谱条带](rapidity.md)所用的单磁波全部在标准部分。其证明只需这一点，不需高斯的有限压力。正密度和对数可积性也可由[法向导数稿](current.md#磁质量的标准部分)直接取得。

取严格下盖稿的 $A(b,k)=C b^8 e^{-b-k^2/b}$，$\int A^2 db\,dk/b=1$。按该稿 (3)–(5) 及[质量内函数 (1)](inner.md#结论)，令 $\Phi=A Jf_a$。则

$$
 \begin{aligned}
       I_\theta &= \|e^{-\theta D_+}\Phi\|^2\\
          &=(\cos\theta)^{-17}
              \int R_{a\cos(2\theta)}(x)
                 V_\theta(x)\|n(x+i\theta)\|^2dx ,
                          \qquad 0<\theta<\pi/4,\\
       2 L_X(a)&=\lim_{\theta\downarrow0}
                       \frac{Z(s)-I_\theta}{\theta},
             \qquad V_\theta=\exp(P_\theta*\log w).
 \end{aligned}                                                       \tag{4}
$$

$D_+$ 是整锥标准部分的模生成元。$A$ 的图估计和截锥极限单调收敛仍逐项成立，即使极限无穷。第一式保证负谱的一阶矩有限，故最后差商允许正无穷。

令 $W_\theta(x)=\int P_\theta(t)e^{-\gamma t}w(x+t)\,dt$。由算术平均上盖 $V_\theta\le W_\theta$。任一 $a'>0$ 有

$$
         \int R_{a'} W_\theta
                 =\int P_\theta(t)e^{-\gamma t}Z(s'+t)\,dt,\qquad
                              s'=-\tfrac12\log(2a').
$$

$Z$ 及其固定阶导数由 $C(e^{2\delta_- s}+e^{2\delta_+ s})$ 上盖，理由同[严格下盖稿](penalty.md#实外波和整锥模期望)。乘倾斜因子后两端的指数增长均小于一。因此右边连同关于 $s'$ 的一阶导数在固定紧段有小 $\theta$ 的共同上盖。$R_{a\cos(2\theta)}\ge R_a$，故 (4) 中把 $R_{a\cos(2\theta)}$ 换回 $R_a$、把外系数换成一，总代价为 $O_a(\theta^2)$。这里直接用 $W_\theta$ 支配差，未假定右端密度在更小的 $a$ 也可积。

再按[对角密度稿](diagonal.md#平方测试的精确余量)的三项分解。首项给

$$
    \lim_{\theta\downarrow0}
           \int R_a(x)\frac{w(x)-W_\theta(x)}{\theta}\,dx
                 = e^{\gamma s} L(e^{-\gamma\,\cdot}Z)(s).
$$

这使用上式的实参数积分，近零作对称二阶差。第二、三项合并后非负，除以 $\theta$ 的点态极限为 $e_\gamma+w b$，有 $C(e_\gamma+w b)$ 上盖。若该极限的 $R_a$ 积分有限就支配收敛，否则 Fatou 足够。于是 (1) 在有限端点本身也成立。完全单调性与 $a\to\infty$ 的极限由 (1) 直接得到，不在收敛区间的左端点对参数微分。

## 固定小窗强迫两端下盖

先取任意固定 $\gamma\in I$。允许常数暂时依赖 $\gamma$。若 $\lambda_\perp\ne0$，在某个有界区间 $J$ 上有 $\lambda_\perp(J)>0$。因 $j(t)\ge c e^{-|t|}$，对角稿的 $r_\gamma(x)$ 保留此区间就给 $c_X e^{\gamma x-|x|}$，常数在 $I$ 上统一。

设 $\lambda_\perp=0$。若 $w$ 不是 $c e^{\gamma x}$，取一枚有界区间 $J$，使 $u_\gamma(y)=e^{-\gamma y}w(y)$ 在其上不几乎处处为常数。熵核 $h(a,b)=a\log(a/b)-a+b$ 是一次齐次函数，于是

$$
 \begin{aligned}
 e_\gamma(x)
    &\ge c_J e^{\gamma x-|x|}
           \int_J h(e^{-\gamma x}w(x),u_\gamma(y))\,dy,\\
 \inf_{q>0}\int_J h(q,u_\gamma(y))\,dy
    &=\int_J u_\gamma(y)\,dy
         -|J|\exp\left(\frac1{|J|}\int_J\log u_\gamma(y)\,dy\right)
                >0 .
 \end{aligned}
$$

第二行是直接极小化和严格的算术几何平均差。若 $w$ 不是任何纯幂，可用同一枚 $J$ 排除全部 $\gamma\in I$。否则取递增有界区间穷尽，若每个区间都吻合某个幂，则重叠给出同一个幂。固定 $J$ 后上式右边关于 $\gamma$ 连续，在紧集 $I$ 上有共同正下盖。

余下的 $w(x)=c e^{\gamma_* x}$，其中 $\gamma_*\in I$。$X$ 非固定，故内函数不是常单位向量。取有界 $J$ 使 $n_0$ 在其上不几乎处处为常向量。用[内函数稿 (2)](inner.md#结论)保留 $x+t\in J$，第二个核本身已有 $c_J e^{-|x|}$ 下盖，而

$$
    \inf_{\|q\|=1}\int_J
       \|q+i\mathfrak c n_0(y)\|^2dy
        =2|J|-2\left\|\int_J n_0(y)dy\right\|>0 .
$$

因此 $b(x)\ge c e^{-|x|}$。要取得关于 $\gamma$ 的一致性，不能直接把 $e^{\gamma_*x}$ 换成 $e^{\gamma x}$。在 $e^{(\gamma_*-\gamma)x}\ge1/2$ 的地方，$w b$ 的下盖已够。其余位置有 $q=e^{-\gamma x}w(x)<c/2$。在以零为心的固定小区间 $J_0$ 上，$u_\gamma(y)=c e^{(\gamma_*-\gamma)y}\ge3c/4$ 对全部 $\gamma$ 成立。故 $\int_{J_0}h(q,u_\gamma(y))dy$ 有一致正下盖，再用熵核即可。

上面的下盖对每个 $x$ 在 $w$ 正且有限、$b$ 的方差公式成立的同一满测集上使用。由[对角密度 (1)](diagonal.md)得 (2) 第二行。对无限压力窗则直接成立。对 (1) 保留 $e^x$ 在 $[1/(2\sqrt{1+a}),1/\sqrt{1+a}]$，有 $R_a\ge e^{-2}$，该段的对数长度恒为 $\log2$，即得 (2) 最后一行。导数只多出 $(2e^{2x})^k$，同一段给 (3)。
