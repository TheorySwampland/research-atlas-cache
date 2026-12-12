# 所有复热时的质量图与割面内的回归积分

本端 ising-c2-08，Lacia。三维临界 Ising 的实际单磁切线，采用[条带稿 (1)–(6)](strip.md)、[内函数稿 (3)–(9)](inner.md)、[一阶响应 (1)](response.md)和各自的候选前提。增用奇空间的 02 [内部质量型 (3)–(5)][ims]、[复参数压力 (1)–(5)][complex]、[闭右半面 (1)–(4)][sector]和[复距离 (4)–(6)][ward]。本页将[正热时估计 (1)](integral.md)的接近半次幂保留至开右半面的任意热时紧片，并将 02 闭右半面的回归方程延伸到**整个割面内部**。常数可依赖离割线的角距。

## 结论

令 $H=M^2,\ h=\Lambda^2,\ v_t=J_X[e^{-tm^2}]$，写
$$
   d=-\tfrac12(1+K_X'(1)),\qquad
   G_t=tH v_t+\frac{h v_t}{4t}-d v_t .
$$
$d$ 为本条切线的一次校准值，不假设本身是维数。另用 $B_z$ 的[一阶响应定义](response.md#首项的双积分)，写 $\mathsf x=J_X1$，
$$
                V_d(z)=(H+z)^{-2}(B_z-d\mathsf x)
$$
在割面照 02 显式波延拓。用[条带稿的共同包络](strip.md#同一个比较参数下的两个对角) $U_0=W_*+H_0+\widetilde\Omega$，取充分小的 $\lambda>0$，
$$
             U(X)=\sum_{j\in\mathbb Z} e^{-\lambda|j|}
                                      U_0(\sigma_j X).
$$
各包络的指数可相应预先减小。$U$ 有界，且在 02 非固定回归测度 $m_*$ 下有 $U^{r_0}\in L^1$，$0<r_0<1$，由不变性和次加性即得。对 $\epsilon>0$ 任意小，
$$
 \boxed{\qquad
      \|(1+H)^{1/2}G_t\|
       +\|(1+H)^{1/2}V_d(z)\|
                          \le C_\epsilon U(X)^{1/2-\epsilon}.
 \qquad}                                                            \tag{1}
$$
第一项在 $\Re t>0$ 任意紧片，第二项在 $z\in\mathbb C\setminus(-\infty,0]$ 任意紧片，均可作固定次参数导数。第一项只需 $U_0$。第二项在正轴附近仍可用 02 [高能壳 (2)](../../20261211-ising-c4-02-entropy/isolate/improve.md)的更强幂。下文给出 [02 回归方程 (4)][sector]的适用域扩张，不把有号能量在左半面认作非负。

## 普通图从内函数得到

置 $\lambda_y=1-iy$，$u,v>0,\ R=2\sqrt{2uv}$，$t_0=u/(2b)$，$t=t_0/\lambda_y$。由[内函数 (3)](inner.md#半平面的内函数)在实边的显式 Gaussian，固定 $y$ 有
$$
 \begin{aligned}
 S_X'(y)
      &=\frac{-i\,e^{-bv-t_0 k^2}}{\sqrt{\lambda_y}\,O_X(y)}
          e^{-iyh/(4t_0)}
                     (G_t+(d-d_y)v_t),\\
       d_y&=-\frac12+i\lambda_y O_X'(y)/O_X(y).
 \end{aligned}                                                       \tag{2}
$$
式中 $d_y$ 只在本页表示该标量。固定 $b$ 后直接微分即可，指数为酉。对有限 $y$ 段、正紧段 $R$，有
$$
          |d_y-d|\le C_\epsilon H_0(X)^{1-\epsilon},\qquad
          \|S_X'(y)\|\le
                    C_\epsilon U_0(X)^{1/2-\epsilon}.
$$
第一式把外函数的对数模与 $K_X(r)$ 换成 $r^{-1-2d}$ 时比较。后者的外函数是正常数乘 $\lambda_y^{1/2+d}$。真实对数模与该参照之差在 $y$ 有限段有二阶导数上盖 $C_\epsilon H_0^{1-\epsilon}$，由 02 [有限表 (3)](../../20261211-ising-c4-02-entropy/glide/average.md#有限表控制)可见。实轴远端差至多 $C_\lambda (1+|y|)^\lambda H_0$，积分对数导差即可。外函数相位导数的主值核为常数乘 $(s-y)^{-2}$，近处减去仿射项，远处绝对可积。第二式就是[内函数稿 (7) 的局部消矩证明](inner.md#从一个点传至有限段)，用零点读数的 (8) 及有限表上盖。把 (2) 的 $d_y$ 换成 $d$ 时，所加波范数有共同上盖乘该标量差。

改写 $t=(1+iy)/(8w)$，所以 $b=4uw/(1+y^2)$。在 (2) 平方模中积 $k,b$，横向 Gaussian 给 $w^{1/2}$ 乘局部正有界因子，故对任意固定 $c>0$ 和 $Y<\infty$，
$$
  \boxed{\qquad
      \sup_{|y|\le Y}
      \int_0^\infty w^{-1/2} e^{-cw}
                \|G_{(1+iy)/(8w)}\|^2dw
                              \le C_{\epsilon,c,Y} U_0^{1-\epsilon}.
  \qquad}                                                           \tag{3}
$$
只须取 $R^2=c(1+y^2)$，仍在紧段内。常数中的 $\epsilon$ 已预先减小。在 $w,y$ 的正内紧片换回 $\Re t,\Im t$，由向量全纯的次均值上盖即得 (1) 第一项的普通图。

## 质量一阶图中的线性项

固定 $t=\alpha+i\beta,\ \alpha>0,\ s=\bar t,\ T=t+s$。写
$$
 \begin{aligned}
  n(T)&=\int e^{-Tm^2}d\rho_X,\qquad n_j=(-\partial_T)^j n,\qquad
       A(T)=T n_1(T)-d n(T),\\
  D(s,t)&=4st n_1(T)-\langle v_{\bar s},h v_t\rangle,\qquad
       x_t=(d-tH)v_t .
 \end{aligned}
$$
取独立的 $s,t$ 微分后再代 $s=\bar t$。由定义
$$
         \langle H^j v_{\bar s},G_t\rangle
                =(-\partial_s)^j
                              \left(A(T)-\frac{D(s,t)}{4t}\right).
                                                                    \tag{4}
$$
在下面 $\partial_\alpha$ 固定 $\beta$，$\partial_\alpha=\partial_s+\partial_t$ 用于解析配对。则
$$
 \boxed{\begin{aligned}
    \|M G_t\|^2={}&
       A'(T)+\frac{d\alpha}{|t|^2}A(T)-\frac{D(s,t)}{4|t|^2}\\
     &-2\Re\langle Hx_t,G_t\rangle
         -\frac1{|t|^2}\partial_\alpha
                        (|t|^2\Re\langle x_t,G_t\rangle)\\
     &-\frac1{2|t|^2}\partial_\alpha(|t|^2\|G_t\|^2).
 \end{aligned}}                                                       \tag{5}
$$
核对一阶图。由 02 [内部质量型][ims]，用[单倍率稿 (6) 的长度截断](spectrum.md#全重数上的周期消去)，同样可代复热时，得到
$$
        \|M h v_t\|^2
           =4\langle v_t,h v_t\rangle
                             -\tfrac12\partial_\alpha\|h v_t\|^2 .
$$
因 $Hv_t$ 有全部长度矩，截断差在质量一阶图趋零，正紧扇区上局部一致。故 $h v_t$、$G_t$ 在 $M$ 图中全纯，可先在普通图全纯后用局部的图上盖及质量谱截断。用 $h v_t=4t(G_t+x_t)$，移出 $x_t$ 的两槽并用
$$
      \partial_\alpha\|x_t\|^2
                      =-2\|M x_t\|^2-2\Re\langle Hv_t,x_t\rangle .
$$
剩余不含 $G_t$ 的项为
$$
     (1+d)n_1-T n_2+\frac{d\alpha}{|t|^2}(Tn_1-dn)
                          -\frac{D(s,t)}{4|t|^2},
$$
恰为首行。由 (4)，前两行全部是 $A,D$ 的线性导数，没有单独取范数造成的平方根损失。

## 先作角和径向积分

取非负 $\chi\in C_c^\infty(\mathbb R)$。在 (5) 代入 $t=(1+iy)/(8w)$，按
$$
                       \chi(y) w^{1/2}e^{-w}\,dw\,dy
$$
积分。最后一行分部后由 (3) 控制。确实
$\partial_\alpha=-8 w^2\partial_w-8wy\partial_y$，且 $|t|^2=(1+y^2)/(64 w^2)$，故移去微分后乘 $\|G_t\|^2$ 的权受 $C_\chi w^{-1/2}e^{-w/2}$ 支配。可先在 $w$ 两端光滑截断再发送到端点，导数代价同样受此界，或用热波图的幂上盖和指数衰减。左边用非负性穷尽。

说明前两行的积分。令 $\zeta=t/T=(1+iy)/2$，有
$$
    \partial_s=\partial_T-\zeta T^{-1}\partial_\zeta,\qquad
    \partial_t=\partial_T+(1-\zeta)T^{-1}\partial_\zeta .
$$
故 (4) 代入前两行后，都是下列有限项乘 $y$ 的光滑系数再取实部，
$$
       T^{-1}(T\partial_T)^j A(T),\qquad
       T^{-2}(T\partial_T)^j\partial_\zeta^k
                              D(T(1-\zeta),T\zeta),
                 \quad 0\le j+k\le2 .
$$
$T=1/(4w)$，将 $T\partial_T=-w\partial_w$ 作分部。第二类的 $w$ 积分于是为
$$
   \int_0^\infty w^{1/2}e^{-w} P(w)\partial_\zeta^k
              D((1-\zeta)/(4w),\zeta/(4w))\,dw
$$
其中 $P$ 为固定多项式。按 t16w [单条线段式 (1)](../../20261211-conformal-locality/light/single.md)，即 $P_X(r,\zeta)$ 在 $r=1$ 处的有限个径向和角导数的线性组合。由[条带稿 (1) 的证明](strip.md#同一个比较参数下的两个对角)，受 $C_{\chi,\epsilon}U_0^{1-\epsilon}$ 上盖。此步只在实竖线取值，但使用了其局部复导数。

第一类归为
$$
        \int_0^\infty w^{-1/2}e^{-w} P(w) A(1/(4w))\,dw .
$$
这里 $A(1/(4w))=(w\partial_w-d)n(1/(4w))$。用
$$
       K_X(r)=2\sqrt\pi\int_0^\infty w^{-1/2}e^{-r^2w}
                                      n(1/(4w))\,dw
$$
对 $w$ 分部得 $P=1$ 且指数取 $r$ 时，此积分是
$-(r\partial_r+1+2d)K_X(r)/(4\sqrt\pi)$。一般多项式由 $-\partial_{r^2}$ 的幂得到，故 02 [复距离 (1)][ward]及 Cauchy 给同一上盖。所有这些积分分部在 $w\downarrow0$ 有正余量，由磁质量上盖、热波图和 $\zeta$ 的内紧性可核验，大端有指数衰减。

至此得到
$$
     \int_\mathbb R\!\!\int_0^\infty
        \chi(y)w^{1/2}e^{-w}\|M G_{(1+iy)/(8w)}\|^2dw\,dy
                     \le C_{\chi,\epsilon}U_0^{1-\epsilon}.
                                                                    \tag{6}
$$
在目标复热时紧片外取稍大的内紧片，$\chi=1$ 于所用角段。由图全纯的次均值不等式及 Cauchy 导数上盖，证 (1) 第一项。可将 $d$ 换成[一阶响应稿](response.md#标量归一)的 $\delta_X(1)$，因为两数之差由 02 [复距离 (6)][ward]在实轴的值控制。

## 主支割面上的回归方程

用整数尺度 $a=e^j$，$Y=\sigma_j X,\ q=a K_X(a)$。在同一内部单位，
$$
      G^X_{a^2 t}=\sqrt q\left(G^Y_t+
                                    (d(Y)-d(X))v_t^Y\right),
                           \qquad M_X=a^{-1}M_Y .
$$
$|d(Y)-d(X)|\le C_\lambda e^{\lambda|j|} H_0(X)$。由 $U_0(Y)\le e^{\lambda|j|}U(X)$ 和严格滑动幂，(1) 第一项在 $|\arg t|\le\theta_0<\pi/2$ 的全径向上至多多付
$$
        C_\lambda (|t|^\lambda+|t|^{-\lambda})
            (1+|t|^{-1/2})
                      \sum_{\delta=\delta_\pm}|t|^{-\delta/2}.
$$
可先把各包络中的 $\lambda$ 减小。现在 $V_d(z)=\int_0^\infty t e^{-zt}G_t\,dt$ 在正轴由[一阶响应 (1)](response.md#首项的双积分)给出。$|\arg z|<\pi$ 时将 $t$ 的射线转到角 $-\arg z/2$，在所用紧片内两角均有严格余量。先在相交收敛域内转线，再用全纯唯一性，原点小弧由上述幂消失。故得 (1) 第二项及全部给定阶导数。

取 02 [复参数稿][complex]的 $r=|z|,\theta=\arg z,\ N,D_{\rm res},F=\sin^2\theta D_{\rm res}$，其中 $D_{\rm res}$ 表该稿的 $D$，不与 (4) 的热波差型混用。对 $d_r=\delta_X(r)$ 记
$$
         E_{d_r}=\|M V_{d_r}(z)\|^2+(\Re z)\|V_{d_r}(z)\|^2 .
$$
由 (1) 及 [复距离 (6)][ward]，在任一割面内紧片上，$|E_{d_r}|$ 和各固定次导数均为 $O_\epsilon(U^{1-\epsilon})$。同样有
$$
                 |D_{\rm res}(z)|\le C_\epsilon U^{1-\epsilon}.
                                                                    \tag{7}
$$
在闭右半面已有 02 [扇区 (1)][sector]。余下直接在**有限**特征矩形使用 02 [复参数 (4)][complex]。令 $c$ 为 $d$ 截在 $[0,1/2]$ 后的常值，$G=r^{7/2-c}F$，$a=r\cos^2(\theta/2),\ b=r\sin^2(\theta/2)$。取 $0<a_0\le a\le a_1,\ 0\le b\le a_1$ 盖住目标紧片。$G(a,0)=0$，$G(a_1,b)$ 都在闭右半面。由上述 $E_c$ 上盖及 [复距离 (6)][ward]，
$$
        |\partial_a\partial_b G|\le C|G|+ C_\epsilon U^{1-\epsilon}
$$
在整矩形成立。沿 $[a,a_1]\times[0,b]$ 积分，迭代余项有 $(C a_1^2)^n/(n!)^2$ 上盖乘原共同粗界。故得 $G=O_\epsilon(U^{1-\epsilon})$。远离零角和割线处可除以 $\sin^2\theta$，得 (7)。任意固定阶导数可通过稍大紧片上统一高阶粗界的有限差分取得，只损失任意小幂。

因此 02 [不变测度下的式子 (4)][sector]在整个 $|\theta|<\pi$ 成立。明确地，$n(r)=N(r,0), f=F/n,\ q_0=N/n,\ \dot d_r=r\partial_r d_r$，在 $r=1$ 有
$$
  \partial_\theta^2\int f\,dm_*+
       \int\big((1-d_r)^2-\dot d_r\big)f\,dm_*
                 =8\int\left(E_{d_r}/n-\dot d_r q_0\right)dm_* .
$$
径向导数的平均消去与原稿相同，所需绝对可积性由 (1)、(7) 和 $\partial_r q_0$ 的 02 复距离上盖给出。这里未在 $\Re z<0$ 使用 $E_{d_r}\ge0$，也未取得 $\theta\to\pm\pi$ 的共同可积上盖。

[ims]: ../../20261211-ising-c4-02-entropy/review/internal.md
[complex]: ../../20261211-ising-c4-02-entropy/isolate/complex.md
[sector]: ../../20261211-ising-c4-02-entropy/isolate/sector.md
[ward]: ../../20261211-ising-c4-02-entropy/isolate/ward.md
