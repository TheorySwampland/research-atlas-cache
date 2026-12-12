# 真面实预解缺口的精确单向积分

ising-03，Lacia。版本 1，2026-12-12 UTC。使用[实预解尾稿 (1)–(6)](bessel.md)及 05 [长度平方余项 (1)–(2)](../../20261211-ising-c4-05/energy/virial.md)和 02 [单磁范数 (1)](../../20261211-ising-c4-02-entropy/front/variance.md)的共同候选输入。后两稿的 Git blob 为 c795977a0、a77af4677。以下固定一枚实际切线 $X$，不用轨道平均。使用 $X$ 的增广网，长度平方记作 $\kappa=\Lambda^2$。05 稿中用于内部算子的字母 $X$ 即本稿的 $\kappa$。

## 恒等式

固定 $0<\delta_-\le\delta\le\delta_+<1/4$。写 $q>0$，$p_q(m)=(m^2+q)^{-1}$，$w_q=Jp_q$，$G_q=M^2+q$，$M$ 为内部质量。取 05 长度平方余项稿的全空间范数

$$
       L_\delta(q)=\left\|G_q^{1/2}
                 \left(\frac{\kappa w_q}{4}
                   -G_q^{-1}(\delta-2M^2/G_q)w_q\right)\right\|^2 .
$$

则实预解尾稿 (1) 的真面实窗缺口有精确式

$$
 \boxed{\quad
      q^{5/2-\delta}E_{\delta,q}^{\rm r}(X)
           =2\int_q^\infty h^{3/2-\delta} L_\delta(h)\,dh .
 \quad}                                                             \tag{1}
$$

$E_{\delta,q}^{\rm r}=C_{\delta,q}^{\rm r}-Q_q$，其中 $C_{\delta,q}^{\rm r}$ 由磁二点决定，$Q_q$ 为 05 [真面原点 (2)](../../20261211-ising-c4-05/energy/origin.md) 以 $|x|^2$ 测得的梯度极限。因而单个实窗的比较量会累积**全部较大预解参数**的余项，同时包括磁列内外两部分。积分在正的下端处有限，不要求 $L_\delta$ 在零端可积。

## 标量恒等式

先只算一个质量 $m\ge0$。令 $d=m^2+q$，$u(s)=j_\delta(m\sqrt s)$，$A(s)=s^{1-\delta}h_q^{\rm r}(s)$，沿用实预解尾稿的 $h_q^{\rm r}$。写

$$
       g(s)=G^{\rm r}_{q,s}(m)=\int_s^\infty y^{\delta-1}A(y)u(y)dy,
       \qquad H(s)=\int_s^\infty g(y)dy .
$$

按超几何级数及 $A$ 的 Laplace 积分，

$$
        (s^\delta u')'=-\frac{m^2}{4}s^{\delta-1}u,\qquad
        (s^\delta A')'=\frac q4 s^{\delta-1}A .
$$

第二式直接在 $a$ 上积分 $\partial_a(a^{-\delta}e^{-qa-s/(4a)})$ 即得。两式相减及无穷端衰减给

$$
                \frac d4\,g(s)=s^\delta(Au'-A'u)(s).
$$

由 $m\partial_m u(y)=2y u'(y)$，相加一份全导数，得到

$$
 \begin{aligned}
    m\partial_m g(s)
          &=\int_s^\infty\big[(y^\delta A u)'-
                      \delta y^{\delta-1}A u+y^\delta(Au'-A'u)\big]dy\\
          &=s g'(s)-\delta g(s)+\frac d4 H(s).
 \end{aligned}                                                       \tag{2}
$$

这里 $d$ 只是固定的 $m^2+q$。各积分在固定 $m$ 处可按 $m$ 局部求导，$u$ 及其 $m$ 导数由实预解尾稿引用的 Bessel 积分表达有固定的多项式上盖，$A,A'$ 在大端有指数 $e^{-\sqrt{qs}}$ 乘多项式的上盖，且 $A$ 在零端有界。

令 $c_{\delta,q}(m)=\int_0^\infty g(s)^2ds$。用 $2g(s)$ 乘 (2) 再积分，$s g(s)^2$ 在两端均趋零。于是

$$
      (2\delta+1+m\partial_m)c_{\delta,q}(m)
                       =\frac d4 H(0)^2 .
$$

而 $H(0)$ 是 $h_q^{\rm r}u$ 的一阶矩。用[实预解尾稿 (3)](bessel.md#一份尾分解)在 $p=0$ 求导，再按 $e^{-qa}da$ 积分，得

$$
          H(0)=\int_0^\infty e^{-qa}
                 (4a\delta-4a^2m^2)e^{-am^2} da
                       =4d^{-2}(\delta-2m^2/d).
$$

由 $g(s)=q^{-1}G^{\rm r}_{1,qs}(m/\sqrt q)$，$c_{\delta,q}(m)=q^{-3}c_{\delta,1}(m/\sqrt q)$。故

$$
    \boxed{\quad
       (\delta-5/2-q\partial_q)c_{\delta,q}(m)
                    =2 d^{-3}(\delta-2m^2/d)^2 .
    \quad}                                                          \tag{3}
$$

这里连积分前也是一个非负平方，未在质量谱上做分部积分。

## 加入内部长度

实预解尾稿给 $C_{\delta,q}^{\rm r}=\int c_{\delta,q}\,d\rho$，且由实高斯上盖和 Minkowski，

$$
       C_{\delta,q}^{\rm r}
            \le C\big(q^{-3+\delta_-}+q^{-3+\delta_+}\big).
$$

因此 (3) 可先对正紧段上的 $q$ 积分再用 Tonelli。记 $\partial=q\partial_q$，就有

$$
   (\delta-5/2-\partial)C_{\delta,q}^{\rm r}
             =2\int d^{-3}(\delta-2m^2/d)^2d\rho(m).
$$

令 $k(q)=Q_q=\|\Lambda w_q\|^2$。由 05 余项稿 (1) 和该稿的图可微性，$\|G_q^{1/2}\kappa w_q\|^2=4k$，$\partial w_q=-qG_q^{-1}w_q$。故

$$
 \begin{aligned}
  2L_\delta(q)
      &=2\int d^{-3}(\delta-2m^2/d)^2d\rho(m)
                        +(5/2-\delta)k+\partial k\\
      &=(\delta-5/2-\partial)E^{\rm r}_{\delta,q}.
 \end{aligned}
$$

将它乘 $q^{5/2-\delta}$ 积分即得 (1)，无穷端由 $0\le E_{\delta,q}^{\rm r}\le C_{\delta,q}^{\rm r}$ 和 $\delta_+-\delta<1/2$ 消失。

## 两个后果

第一，$q^{5/2-\delta}E_{\delta,q}^{\rm r}$ 随 $q$ 非增。由实预解尾稿的单窗等号，若 $X$ 不以 $1/2+\delta$ 伸缩，则

$$
      q^{5/2-\delta}E_{\delta,q}^{\rm r}
                          \ge E_{\delta,1}^{\rm r}>0
                                \qquad(0<q\le1).
                                                                    \tag{4}
$$

对固定 $X$，$E_{\delta,1}^{\rm r}$ 随 $\delta$ 连续，由 (3) 对 $q$ 积到无穷大及上述上盖即可。若 $X$ 非固定，(4) 的右端对所有 $\delta$ 有共同正下盖。和[低参数稿 (1)](average.md)比较，此处在 $q$ 的幂次上加强半阶，原稿还直接控制修正压力本身。取 $\lambda=q^{-1/2}$，(4) 等价于

$$
        \lambda^{2+2\delta}K_X(\lambda)
               E_{\delta,1}^{\rm r}(X_{[\lambda]})
                       \ge E_{\delta,1}^{\rm r}(X),\qquad \lambda\ge1 .
$$

特别若 $K_X(\lambda)\asymp\lambda^{-1-2\delta}$，则单位实窗缺口至少保留 $c_X/\lambda$。若对每条实际切线仅能在某列 $q_n\downarrow0$、$\delta_n\in[\delta_-,\delta_+]$ 上证明 $q_n^{5/2-\delta_n}E_{\delta_n,q_n}^{\rm r}\to0$，也由 (4) 和低参数稿所引的固定点选择得到完整 C。这个上界没有证明。

第二，(3) 自身可去掉 Bessel 积分，得到只含有磁二点预解的参考值

$$
 C_{\delta,q}^{\rm r}
      =2 q^{\delta-5/2}\int_q^\infty h^{3/2-\delta}
                 \int\frac{(\delta-2m^2/(m^2+h))^2}{(m^2+h)^3}
                                           d\rho(m)\,dh .
$$

因 $q$ 上端积分收敛，(1) 也可仅由此式和长度余项稿导出。Bessel 尾另给出了单窗等号的刚性及[复高斯斜率](slope.md)的直接表达。
