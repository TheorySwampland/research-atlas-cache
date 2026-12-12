# 以整锥的实热缺口上盖有限截锥压力

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线 $X$，$K_X(1)=1$。增广网采用[热参数传播 (4)](transport.md#两条平行线)、[临界边极限](edge.md)、03 [实热单调性 (1)](../../20261211-ising-c4-03-even-channel/balance/criterion.md#只需一个实数下界) 和各自候选前提。实热单调性来自动量 $b$ 的预解序及相应的全纯收缩链，此处将它用在截锥内部，不交换无穷端的一阶矩。

## 反向估计

定义

$$
      N(d)=\int_0^\infty e^{-m^2/(2d^2)}\,d\nu_0(m),\qquad
      A(d)=\exp\int_{\mathbb R}
              \log g(d^2 v^2)\frac{dv}{\pi(1+v^2)},\qquad
      E_X(d)=1-\frac{N(d)}{A(d)} .
$$

此页 $A(d)=|O_0(id)|^2$，不同于传播稿的 $A$。由[临界边 (1)](edge.md#结论)，$E_X(d)=1-\|U_0(id)\|^2\in[0,1]$，任一处为零等价于该枚切线固定。任意 $d^2\ge\sigma>0$，
$$
 \boxed{\qquad
     R_X(\sigma)\le C\,\frac{g(d^2)}{g(\sigma)}
                       \left(E_X(d)+\frac{\sigma}{d^2}\right).
       \qquad}                                                      \tag{1}
$$

所有常数对实际切线一致。还有含精确外函数的版本，写
$$
       b=\frac{d^2}{\sigma},\qquad s=\frac{\sigma}{1+b},
       \qquad O=|o_s(-ib)|^2 .
$$

对任意正 $d,\sigma$，

$$
 \boxed{\qquad
        R_X(\sigma)
             \le\frac{3(1+b)}{2b\,g(\sigma)}\,\big(O-N(d)\big).
       \qquad}                                                      \tag{2}
$$

若该切线的[零端角导数](origin.md)
$D=\lim_{d\downarrow0} E_X(d)/d$ 有限，记其低质量指数为 $\delta$。取 $d=\sigma^{1/3}$，则

$$
       R_X(\sigma)\le C_X \sigma^{(1-\delta)/3}
                                \qquad(0<\sigma\le1).               \tag{3}
$$

确实可用 $g(x)\asymp_X x^\delta$ 于 $0<x\le1$。非固定切线上另有 $R_X(\sigma)\ge c_X\sqrt\sigma$ 在充分小的 $\sigma$ 成立。即使只知 $E_X(d)\to0$，也得 $R_X(\sigma)\to0$。先固定 $b\ge1$，在 (1) 取 $d^2=b\sigma$，由共同幂给 $\limsup_{\sigma\downarrow0} R_X(\sigma)\le C b^{\delta_+-1}$，再送 $b\to\infty$。

## 内线差商

设 $F$ 为下半面解析收缩，实边范数为一，取 $b>0$。有

$$
       \frac1\pi\int_{\mathbb R}
            \frac{\|F(x-ib)-F(-ib)\|^2}{x^2}dx
                 \le\frac3{2b}\big(1-\|F(-ib)\|^2\big).             \tag{4}
$$

令 $\zeta=(z+ib)/(z-ib)$ 将下半面送到圆盘，写 $F(z)=F(-ib)+\zeta H(\zeta)$。$H$ 为有界向量值解析函数，圆周二次均值是 $1-\|F(-ib)\|^2$。在 $z=x-ib$，$\zeta=x/(x-2ib)$，沿实 $x$ 走过圆心 $1/2$、半径 $1/2$ 的圆，$2b\,dx/(\pi(x^2+4b^2))$ 是圆上均匀概率。故左侧为该圆上 $\|H\|^2$ 的均值乘 $1/(2b)$。用单位圆周值的 Poisson 平均上盖 $\|H\|^2$，沿稍小的同心圆取均值，到极限圆用 Fatou，即得该均值至多单位圆周二次均值的三倍。因 Poisson 核在 $1/2$ 的最大值为三，(4) 得证。

取 $F=F_s$。由[热参数传播 (4)](transport.md#两条平行线) 去掉非负 Jensen 余项，再去掉收缩 $e^{-sb\kappa}$，有

$$
  \frac{g(\sigma)}{O}R_X(\sigma)
       \le \frac{3(1+b)}{2b}
                 \left(1-\frac{\|e^{s b\kappa}u_\sigma\|^2}{O}\right).
$$

恰有
$$
     u_\sigma=G_r,\qquad
        r=\frac1{4\sigma},\qquad a=\frac1{4d^2},\qquad
        sb=\frac1{4(r+a)} .
$$

由 03 实热单调性，$\|e^{sb\kappa}u_\sigma\|^2\ge U_X(a)=N(d)$。因此得 (2)。需要的上游只要求正热时单调，不要求磁质量有密度。

## 两个外函数

写 $p=b/(1+b)$，$u=1/(1+b)$。按 Poisson 公式

$$
         \log\frac{O}{A(d)}
            =\int_{\mathbb R}\log
                  \frac{g(d^2(pv^2+u^2/p))}{g(d^2v^2)}
                                         \frac{dv}{\pi(1+v^2)} .
$$

因 $|l|=|x(\log g)'|\le C$，右侧绝对值不超过

$$
       C\left(|\log p|+\int_{\mathbb R}
                   \log(1+1/(b^2 v^2))\frac{dv}{\pi(1+v^2)}\right)
           =3C\log(1+1/b).
$$

最后一式可在 $1/b$ 微分后按普通有理积分计算。又 $A(d)\asymp g(d^2)$，由有界 $l$ 及对数矩。故 $b\ge1$ 时 $O-N(d)\le C g(d^2)(E_X(d)+b^{-1})$，代入 (2) 即得 (1)。

## 自核范围

已核 $s,\sigma,d$ 与 03 热时的换元、圆平均系数、$g(d^2)/g(\sigma)$ 的方向和幂次。$D<\infty$ 仍是额外条件。两向比较有指数间隙，不能把 (3) 代回临界边的 (2) 得到等号。
