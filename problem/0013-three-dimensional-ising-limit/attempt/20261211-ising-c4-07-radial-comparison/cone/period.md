# 正距菱形的增差和阶界允许周期数据

针对[任意方向的菱形互信息](lorentz.md)，本页给出一个形式反例，明确只以这些性质寻求严格尺度判据时的限制。构造的是菱形对上的数值函数，并无声称它来自量子场、某个格模或一份满足完整条件互信息链式的量子态。

## 数值族

在三维 Minkowski 空间令 $D,E$ 为任意方向的开因果菱形，$\overline D\subset E$，以 $r(D),r(E)$ 表各自静止系中截面的半径，亦为两尖点固有时差的一半。$E^\perp$ 表开因果补。固定 $1/2<a<1$、$0<\eta<1$ 及以下选定的 $\kappa>0$。对 $\alpha\in\mathbb R/(2\pi\mathbb Z)$，置
$$
 \begin{gathered}
    d(x,y)=\sqrt{-(x-y)^2},\\
    J_\alpha(D,E)=
      \left(\frac{r(D)}{r(E)}\right)^{2a}
        +\int_{D\times E^\perp}
               \frac{1+\eta\cos(\alpha+\kappa\log d(x,y))}
                    {d(x,y)^6}\,d^3x\,d^3y .
 \end{gathered}                                                       \tag{1}
$$
因果补与严格嵌套使积分内均为严格类空间隔。取实单位长度一作为对数的参照。函数在共同的 Poincaré 变换及反射下不变。对内菱形扩大、外菱形收缩，它分别非降，且有[增差单调性 (3)](../../20261211-ising-kac-fold/modular/factor.md#包含的互信息差)。具体若
$$
          D_0\subset D_1\Subset E_1\subset E_0,
$$
则
$$
         J_\alpha(D_1,E_1)-J_\alpha(D_0,E_1)
                -J_\alpha(D_1,E_0)+J_\alpha(D_0,E_0)\ge0 .
$$
第一项的混合差为两个非负增量的乘积，第二项就是在 $(D_1\setminus D_0)\times(E_1^\perp\setminus E_0^\perp)$ 上的正核积分。这里半径对因果菱形的包含单调，由任意内部类时段的固有时不超过两尖点的固有时差可见。

## 近端和远端

记 $D_R,D_S$ 为同心同方向半径 $R<S$ 的菱形。对 $\alpha$ 一致有
$$
       J_\alpha(D_R,D_S)\asymp
       \begin{cases}
                   R/(S-R),&R<S\le 2R,\\
                   (R/S)^{2a},&S\ge 2R .
       \end{cases}                                                  \tag{2}
$$
故与 t13v 的[面积阶](../../20261211-ising-kac-fold/modular/split.md)及本端[严格快于一次的远距上盖](../orbit/information.md)相容。以下只需估计去掉振荡及常数正权后的核 $d^{-6}$。

写 $x=(t,\mathbf x),\ y=(T,\mathbf y)$，$r=|\mathbf x|,\ s=|\mathbf y|$。当 $S\ge2R$ 时，$s>S,\ |T|<s-S$，从
$$
        |\mathbf y-\mathbf x|-|T-t|\ge s-|T|-R
                     \ge(s-|T|)/2,\qquad
        |\mathbf y-\mathbf x|+|T-t|\ge s/2
$$
得外端积分至多
$$
        C\int_S^\infty s^{-2}\,ds
               \int_{-(s-S)}^{s-S}(s-|T|)^{-3}\,dT
                     \le C' S^{-3}.
$$
限制到 $2S<s<3S,\ |T|<S/2$ 给同阶下界。内端体积为常数乘 $R^3$，故积分为 $(R/S)^3$ 阶。加回半径比项得 (2) 第二行。

当 $\delta=S-R\le R$ 时，设 $u=R-r,\ v=s-S$，所以 $|t|<u,\ |T|<v$。定义
$$
       a_\pm=u\pm t,\qquad b_\pm=v\mp T .
$$
若面内相对极角为 $\varphi\in[-\pi,\pi]$，有
$$
       d^2=(\delta+a_++b_+)(\delta+a_-+b_-)
                                +2rs(1-\cos\varphi).
$$
对 $\varphi$ 取积分，用 $1-\cos\varphi\ge c\varphi^2$，再换元到四个非负数 $a_\pm,b_\pm$，得上盖
$$
       C\int
             \frac{\sqrt{rs}\,da_+\,da_-\,db_+\,db_-}
                  {(\delta+a_++b_+)^{5/2}(\delta+a_-+b_-)^{5/2}},
                 \qquad 0\le a_\pm\le 2R,\quad b_\pm\ge0 .
$$
$r=0$ 可略。用 $\sqrt{rs}\le C(R+\sqrt{R b_+}+\sqrt{R b_-})$。两种单对积分分别满足
$$
 \begin{aligned}
      \int_0^{2R}\!\int_0^\infty
             (\delta+a+b)^{-5/2}\,db\,da &\le C\delta^{-1/2},\\
      \int_0^{2R}\!\int_0^\infty
             b^{1/2}(\delta+a+b)^{-5/2}\,db\,da
                                  &\le C\log(1+2R/\delta).
 \end{aligned}
$$
所以总和为 $O(R/\delta)$。下界取 $\delta/8<u,v<\delta/4$、$|t|,|T|<\delta/16$、$|\varphi|<\delta/(16R)$。这部分六维体积至少为 $cR\delta^5$，而 $d^2\le C\delta^2$，即得。

对一般严格嵌套对，先在 $E$ 静止系稍收缩其同心圆盘，仍能包住 $\overline D$，由单调性和 (2) 得有限性。$J$ 在严格嵌套的开参数域光滑。可先将 $E$ 变到固定单位位置并保留相应对数相位，把 $D$ 写成固定单位菱形的仿射像。在参数紧邻域内 $x$ 始终在较小同心菱形中，有 $d^2\ge c(1+|y|_{\rm Eucl})$。对变动的有界 $x$ 区作参数微分时，$d^2$ 的每个固定阶导数只是 $O(1+|y|_{\rm Eucl})$，故被积函数的各阶导数都由同一个可积核乘常数控制，亦可用上面的远端积分。

## 尺度作用

令 $\lambda>0$，由六维体积和核的次数抵消得
$$
             J_\alpha(\lambda D,\lambda E)
                       = J_{\alpha+\kappa\log\lambda}(D,E).         \tag{3}
$$
取固定的一对 $D_1,D_2$，积分
$$
            H(\kappa)=\int_{D_1\times D_2^\perp}
                              d(x,y)^{-6+i\kappa}\,d^3x\,d^3y
$$
在 $\kappa=0$ 连续且严格正。因此可固定充分小的正 $\kappa$ 使 $H(\kappa)\ne0$。在这对几何及其共同放大 $\exp(\pi/(2\kappa))$ 后的几何上读数，就分别测得 $e^{i\alpha}H(\kappa)$ 的实部和虚部，扣除不含振荡的常数并注意符号。故 (3) 是非平凡周期轨道。任何只依据这一族全部共同性质得到的尺度非增实数，在这个周期轨道上必为常数，甚至不需连续性。

此反例只针对正距嵌套菱形对的包含、增差、Poincaré 不变性、局部光滑性及所列阶界。它不提供类空柯西片的补缝、条件互信息的纯态对偶或等号后的模群结论。特别不能据此否定使用这些附加结构的严格熵论证。
