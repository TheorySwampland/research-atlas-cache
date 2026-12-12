# 用正核将迹余项移到两波的共线误差

Lacia，ising-max-02。沿用[一阶图余项 (1)–(6)](jet.md)、[正交分量 (1)–(5)](normal.md)（74bde526）、[图代价 (1)](channel.md)、[普通条件方差 (1)](ordinary.md)（e2821ee7）上的实际切线、各项候选前提。以下的时间 $t$ 是正质量参数的平方根，不是物理时间。

## 估计

写 $z=t^2$，$N(z)=N_3(z)$，$\|w\|_{L_t}^2=\|Mw\|^2+t^2\|w\|^2$。$U(t)=J_X[(m^2+t^2)^{-1}],\ V(t)=J_X[(m^2+t^2)^{-2}]$。沿用正交分量稿
$$
       c(z)=\delta(z)-e(z),\qquad
       G(t)=Q U(t)-4(c(t^2)-2)V(t)-8t^2 U_3(t^2),
           \qquad Q=\Lambda^2 .
$$
故 $\|G(t)\|_{L_t}^2=16 N(t^2)E^\circ(t^2)$。存在非负实标量函数 $h(t,r)$，对每个 $t>0$ 在 $r\ge0$ 上 Lipschitz 常数共同有界，且 $0\le h(t,0)\le C/t$，使
$$
 \boxed{\begin{aligned}
   \frac{t^2\mathfrak b_X(t^2)}{N(t^2)}
      &\ \le\frac{\mathfrak a_X(t^2)}{N(t^2)}
          \ \le\frac{\|V(t)-h(t,\Lambda)U(t)/(2t)\|_{L_t}^2}{N(t^2)},\\
   \frac{\|V(t)-h(t,\Lambda)U(t)/(2t)\|_{L_t}}{\sqrt{N(t^2)}}
      &\ \le C\int_0^\infty e^{-(1-\delta_+)x}
                                      \sqrt{E^\circ(t^2 e^{2x})}\,dx .
 \end{aligned}}                                                     \tag{1}
$$
$0<\delta_+<1/4$ 为磁滑动上幂减 $1/2$。两个代价各自取最小的乘子无需一样。$h$ 由 $c$ 的整段值确定，未把 $\delta$ 当常数。

## 正的比较方程

令 $a(1)=1,\ a'(s)/a(s)=(3-2c(s^2))/s$。有
$$
       C^{-1}(s/t)^{3-2\delta_+}\le a(s)/a(t)\le(s/t)^3
                                      \qquad(s\ge t>0).             \tag{2}
$$
上盖因 $c=2\delta/3+A\ge0$。下盖用 $E=e+\partial(\delta-2e)\ge0$，$\partial=\partial_{\log z}$，故任一区间 $\int e(z)d\log z\ge-C$。$\partial\log(z^3N)=\delta$，按磁谱的共同滑动上盖即得 (2)。这里不需要 $c$ 的逐点小上界。

写 $A_0(t)=\int_t^\infty a^{-1}$，则 $A_0(t)\asymp t/a(t)$。对 $r\ge0$ 令 $k_r(s)$ 为正的衰减解，归一任选，
$$
          (a k_r')'=r^2 a k_r,\qquad
          K(t,s;r)=k_r(s)/k_r(t),\qquad
          h(t,r)=-k_r'(t)/k_r(t).
$$
对 $s\ge t>0$ 有
$$
  \begin{aligned}
        0<K(t,s;r)&\le A_0(s)/A_0(t),\qquad
        K(t,s;r)\le C e^{-c_0 r(s-t)},\\
        0\le h(t,r)&\le C(t^{-1}+r),\qquad
        |\partial_r h(t,r)|\le C,\qquad
        |\partial_r K(t,s;r)|\le C(s-t)K(t,s;r) .                   \tag{3}
  \end{aligned}
$$
导数上盖可按 Lipschitz 意义使用。具体在 $[t,T]$ 取左值一、右值零，常微分方程最大值原理给正、非增，且随 $T$ 增大上升，由 $A_0(s)/A_0(t)$ 控制。在 $s\ge t+C_0/r$，因 $|a'/a|\le C/s$，由值一开始的 $\exp(-r(s-t-C_0/r)/2)$ 是上解，给第二上盖，$r=0$ 直接用第一式。取极限得所要解，局部 $C^1$ 收敛可由初值线性系数与一点的值确定。衰减使归一解唯一，沿轴一致。$h$ 非负，由分部等于左值一的函数中
$$
              a(t)^{-1}\int_t^\infty a(s)(|f'|^2+r^2 |f|^2)\,ds
$$
的最小值，$r=0$ 时另要求趋零。只需先对有限 $T$ 的解用宽 $(r+t^{-1})^{-1}$ 的三角窗给上盖，令 $T$ 充分大并取极限即可。$r=0$ 时直接为 $1/(a(t)A_0(t))$。

对 $r>0$，两个不同参数的衰减解作 Wronskian 后相除并取极限得到
$$
               \partial_r h(t,r)=
                  2r\int_t^\infty\frac{a(s)}{a(t)}K(t,s;r)^2\,ds .
$$
参数连续性由 (3) 的已有上盖、初值紧性和解唯一性，严格正参数处的积分极限由指数支配。零端按 $A_0$ 上盖同样有连续性。为估计积分，取 $\lambda<2$ 充分接近二，使 $\lambda-(\lambda-1)(3-2\delta_+)<0$。用 $\lambda$ 次第一上盖及 $2-\lambda$ 次第二上盖，有
$$
             \frac{a(s)}{a(t)} K(t,s;r)^2
                       \le C e^{-(2-\lambda)c_0r(s-t)}
$$
由 (2) 即可。故导数共同有界。对 $\log K=-\int_t^s h(u,r)du$ 求导，得末式。

## 向量的 Wronskian

参数求导给
$$
         (a U')'=a(Q U-G).
$$
对真实长度先截取固定内紧段。将上式与 $K$ 的齐次式相减并在 $s\ge t$ 积分，得
$$
        \boxed{\quad
         V(t)-\frac{h(t,\Lambda)}{2t}U(t)
          =-\frac1{2t}\int_t^\infty
                  \frac{a(s)}{a(t)} K(t,s;\Lambda)\,G(s)\,ds .
              \quad}                                                \tag{4}
$$
确实对 $a(s)(K U'-K' U)$ 求导得到 $-a(s) K G$，在固定长度内带无穷端为零，由 (3) 指数上盖及质量矩的幂上盖。$K'= -h(s,\cdot)K$，且 $U'(t)=-2tV(t)$，给出符号。

按 (3)，乘子 $a(s) K/a(t)$ 的模至多 $C s/t$，长度导数至多 $C s^2/t$。用长度速度等式和互补窗，其从 $L_s$ 图至 $L_t$ 图的范数至多 $C s/t$。Lipschitz 窗可先用普通磨光，按绝对连续长度谱及一阶图闭性传递。于是以 $ds=s\,dx,\ s=t e^x$ 写右端积分，除以 $\sqrt{N(t^2)}$ 的图上盖至多
$$
     C\int_0^\infty e^{2x}
                 \sqrt{\frac{N(t^2 e^{2x})}{N(t^2)}}\,
                           \sqrt{E^\circ(t^2 e^{2x})}\,dx .
$$
用磁谱滑动幂得 (1)。积分为普通可分图空间中的强积分，可先逐个窗测试再由可测与上述绝对上盖定义。左侧 $h(t,\Lambda)U(t)$ 在 $\mathcal R_{L_t}$，因 $p$ 有长度二次矩，$h$ 至多线性增长且导数有界，按[完备化 (3)](channel.md#投影代价)或先截大端再磨光即可。撤去长度内段即得整个 (4)，使用真长度零点无谱质量。由两种闭包定义及 $L_t\ge t^2$ 得 (1) 第一行。

## 同一份回归测度

若完整 C 失败，则[非固定回归 (1)](../front/balance.md)的同一非零伸缩不变 Radon 测度 $m$（允许无穷）给
$$
 \boxed{\qquad
   0< \int\frac{\mathfrak b_X(1)}{N_X(1)}dm
        \le\int\frac{\mathfrak a_X(1)}{N_X(1)}dm
        \le C\int E_X^\circ(1)dm <\infty .
        \qquad}                                                    \tag{5}
$$
两种距离均可用可数光滑窗和一维积分取下确界，因而可测。最左严格性由测度支在非固定部分及[普通共线判据](ordinary.md)。最右用 (1) 平方、指数权 Cauchy 与伸缩不变性，再用[正交分量 (4)](normal.md#任一测度与原格回归)。本稿只给正的有限费用，尚未证明其消失。
