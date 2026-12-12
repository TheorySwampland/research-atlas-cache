# 正测度的角平均分解

**ising-05，Lacia，独立分析引理。** 供[纯谱例](spectrum.md)使用。下文 $s$ 是两个正动量之比的对数。需要在保持一枚角平均不动的同时，让高自旋行的附加频率愈来愈分散。

## 引理

写 $t=|\tanh(s/2)|$，对 $j\in\mathbb Z$ 置
$$
   G_j(s)=\frac1\pi\int_0^\pi
              \cos\!\big(2j\arcsin(t\sin\psi)\big)\,d\psi .
$$
有有限正测度 $\lambda_j(d\tau)$，关于 $\tau$ 偶，$\lambda_{-j}=\lambda_j$，满足
$$
 \boxed{\begin{aligned}
    \sum_{j\in\mathbb Z}G_j(s)\int e^{i\tau s}\,d\lambda_j(\tau)
                   &=\frac1{1+t}\qquad (s\in\mathbb R),\\
    \lambda_0&=\tfrac12\delta_0+\lambda_*,
       \qquad \lambda_*\ge0,\qquad
    \sum_j\int e^{\pi|\tau|}d\lambda_j(\tau)<\infty .
 \end{aligned}}                                                      \tag{1}
$$
特别地，总质量为一。记 $w_j=\lambda_j(\mathbb R)$。有某个固定 $\eta>0$ 使
$$
  \boxed{\begin{aligned}
     \lim_{j\to+\infty} j^2 w_j &=\tfrac14,\\
     \lim_{j\to+\infty}
       \frac{\int\tau^2\,d\lambda_j}{w_j\log j}&=4\eta ,\\
     \lim_{j\to+\infty}\lambda_j([-A,A])/w_j&=0\qquad(A<\infty).
  \end{aligned}}                                                      \tag{2}
$$

## 几何权和 Abel 核

令
$$
    z(x)=\frac{1-\sqrt x}{1+\sqrt x},\qquad
    K_x(s)=\big(x+(1-x)t^2\big)^{-1/2},\qquad 0<x<1.
$$
几何级数的角平均给
$$
     \sum_{j\in\mathbb Z}z(x)^{|j|}G_j(s)=K_x(s),\qquad
                \frac12\int_0^1 K_x(s)\,dx=\frac1{1+t}.
$$
首式对 $\psi$ 积分的核为
$(1-z^2)/((1-z)^2+4zt^2\sin^2\psi)$，在 $(0,\pi/2)$ 令 $u=\tan\psi$ 即得。原始几何权还没有 $\tau$ 展宽。

记 $D(y)=4\arcsin^2\!\sqrt y$，$d(y)=\sqrt{D(y)}$，
$B_y(s)=\sinh^2(s/2)+y$。有
$$
          K_x(s)-1=\frac1\pi\int_x^1
                 \frac{\sqrt{1-y}}{\sqrt{y-x}\ B_y(s)}\,dy .        \tag{3}
$$
确实取 $a=1-x$，将 $K_x=(1-a/\cosh^2(s/2))^{-1/2}$ 写成 $\cosh^2(s/2)/(\cosh^2(s/2)-v)$ 在 $dv/(\pi\sqrt{v(a-v)})$ 下的平均，减一后置 $v=1-y$。

下文只在 $x<1/2$ 处作 Gaussian 调制。令
$$
             h(x)=\eta\log(1/x)\mathbf1_{x<1/2},
                \qquad 0<\eta<1/(4\pi^2)
$$
并在需要时进一步减小。用 $\gamma_h$ 表方差 $2h$ 的中心正态分布，$\gamma_0=\delta_0$，特征函数为 $e^{-h s^2}$。

## 修正混合权

构造实可积函数 $f$，满足
$$
      \int_0^y \frac{f(x)e^{h(x)D(y)}}{\sqrt{y-x}}\,dx=2\sqrt y
                              \qquad\text{几乎处处 }0<y<1 .         \tag{4}
$$
要求 $f$ 在 $(0,3/4)$ 介于 $1/2$ 与 $2$ 之间，$f(x)\to1$ 于 $x\downarrow0$，且 $\int_{3/4}^1|f(x)-1|dx=O(\eta)$。后一段容许有负部。

再作一次 Abel 积分。写
$$
 \begin{aligned}
    A(x,r)&=\frac1\pi\int_0^1
      \frac{\exp\{h(x)D(x+u(r-x))\}}{\sqrt{u(1-u)}}\,du,\qquad 0<x\le r<1,\\
    H(x,r)&=\partial_r A(x,r)\ge0 .
 \end{aligned}
$$
把 (4) 乘 $1/(\pi\sqrt{r-y})$ 再积 $0<y<r$，所得方程为 $\int_0^r f(x) A(x,r)dx=r$。其导数方程是
$$
           e^{h(r)D(r)} f(r)
                  +\int_0^r H(x,r)f(x)\,dx=1 .                     \tag{5}
$$
$H(x,r)=0$ 于 $x\ge1/2$，且
$$
 \sup_{r\le3/4}\int_0^r H(x,r)dx\le C\eta,\qquad
             \int_0^1\int_0^r H(x,r)dx\,dr\le C\eta .
$$
首式由 $D'$ 在 $[0,3/4]$ 有界，积分核只需 $C\eta\log(1/x)x^{-1/4}$ 的上盖。次式先积 $r$，用 $A(x,1)-A(x,x)\le x^{-\pi^2\eta}-1$ 即得。又 $\sup_r h(r)D(r)=O(\eta)$。

于是 (5) 在 $0<r<1/2$ 上按无穷范数收缩，解与一的距离至多 $C\eta$，在零点还有 $f(r)\to1$，因 $h(r)D(r)\to0$ 且上面的核上盖在 $(0,r)$ 积分趋零。对 $r\ge1/2$，直接以 $1-\int_0^{1/2} H(x,r)f(x)dx$ 定义 $f(r)$。得到所需各界。上述积分上盖容许积分 (5) 恢复 Abel 积分方程，再对残差多作一次 Abel 积分即得原残差的原函数为零，故 (4) 成立。

对每个 $j\ge1$，有
$$
           \int_{1/2}^1 z(x)^j f(x)dx>0 .                          \tag{6}
$$
在 $[1/2,3/4]$ 的贡献至少 $z(3/4)^j/8$，另一段负部至多 $C\eta z(3/4)^j$。取同一个足够小的 $\eta$ 即可同时保证全部 $j$。因此对 $j\ne0$ 可令
$$
             \lambda_j=\frac12\int_0^1 z(x)^{|j|} f(x)\,\gamma_{h(x)}\,dx .
                                                                    \tag{7}
$$
积分在 $[1/2,1]$ 上先合并同一枚 $\delta_0$，由 (6) 为正。求和后的 $\pi$ 阶指数矩有限。事实上 $\int e^{\pi|\tau|}d\gamma_h\le2e^{\pi^2 h}$，几何和至多 $x^{-1/2}$，在零端有 $C x^{-3/4}$ 的可积上盖。

## 自旋零的补项

按 (7)，$j\ne0$ 的贡献是 $\tfrac12\int f(x)e^{-h(x)s^2}(K_x(s)-1)dx$。保留自旋零的 $\delta_0/2$。由 (3)–(4) 剩余必须补入
$$
  P(s)=\frac1{2\pi}\int_0^{1/2}\! f(x)dx\int_x^1
   \frac{\sqrt{1-y}}{\sqrt{y-x}}\ e^{h(x)D(y)}
        \frac{1-e^{-h(x)(s^2+D(y))}}{B_y(s)}\,dy .                  \tag{8}
$$
逐项验证它是正测度的特征积分。写 $d=d(y)$，则
$$
 \frac{1-e^{-h(s^2+d^2)}}{B_y(s)}
   =\frac{s^2+d^2}{B_y(s)}
                    \int_0^h e^{-u(s^2+d^2)}du ,
$$
而由正弦的整积，两列零点给
$$
     \frac{s^2+d^2}{B_y(s)}
        =\frac{d^2}{y}
          \prod_{n=1}^\infty\prod_{\pm}
               \left(1+\frac{s^2}{(2\pi n\pm d)^2}\right)^{-1}.
                                                                    \tag{9}
$$
也可将 $B_y(s)=\sin((d+is)/2)\sin((d-is)/2)$ 展开直接看出。每个逆因子为双侧指数分布的特征函数。对固定 $0<y<1$，全部这些中心独立变量的方差和有限，故和在二次范数内收敛。对其 $\pm\pi$ 指数矩先取有限积，最小的参数为 $2\pi-d>\pi$。由整积取 $s=i\pi$ 后用 Fatou，得到 (9) 所对应正测度的两份指数矩各自至多
$$
             \frac{\pi^2-d^2}{1-y}\le C(1-y)^{-1/2}.
$$
另一个因子是正态分布的正混合，其任一份 $\pm\pi$ 指数矩为 $\int_0^h e^{u(\pi^2-d^2)}du\le h e^{h(\pi^2-d^2)}$。合回 (8)，$(1-y)^{-1/2}$ 被 $\sqrt{1-y}$ 抵消。余下积分以
$$
        C\int_0^{1/2} h(x)x^{-\pi^2\eta}
                          \int_x^1\frac{dy}{\sqrt{y-x}}\,dx<\infty
$$
控制。因此 $P(s)$ 为有限偶正测度 $\lambda_*$ 的特征积分，且有 (1) 所需指数矩。各混合可先用有限积的可测核，随后用弱收敛得到可测性。令 $\lambda_0=\delta_0/2+\lambda_*$，即得 (1)。

## 大自旋

(7) 在 $x\ge1/2$ 的总变差指数小。在 $x<1/2$ 令 $r=j\sqrt x$，则 $z(x)^j\to e^{-2r}$ 且由 $e^{-2r}$ 支配。因此
$$
        j^2 w_j\longrightarrow\int_0^\infty r e^{-2r}dr=1/4 .
$$
在同一积分插入 $2h(x)/\log j=4\eta(1-\log r/\log j)$，用 $C r e^{-2r}(1+|\log r|)$ 支配，得 (2) 次式。固定 $r>0$ 时，方差 $2h((r/j)^2)$ 趋无穷，正态分布在任一固定有界段上的质量趋零，同一换元给 (2) 末式。这完成正测度分解。
