# 有限零端角导数时的近平方根上盖

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线 $X$，$K_X(1)=1$，用增广网。采用[零端角导数 (1)–(4)](origin.md)、02 [辅助半轴 (1)](../../20261211-ising-c4-02-entropy/ray/extension.md)、05 [长度平方余项 (1)–(3)](../../20261211-ising-c4-05/energy/virial.md)、03 [实预解原函数 (1)](../../20261211-ising-c4-03-even-channel/support/primitive.md)及 [Bessel 尾 (3)–(6)](../../20261211-ising-c4-03-even-channel/support/bessel.md) 的候选前提。只对本页用到的换元及型计算作局部核验。

## 结论

假定该切线的零端角导数 $D<\infty$，取其低质量指数 $\delta\in[\delta_-,\delta_+]$。令 $M$ 为内部质量，$\kappa=\Lambda^2$，$G_t=J[e^{-tm^2}]$，
$w_q=J[(m^2+q)^{-1}]$，$A_q=M^2+q$。置

$$
    Z(q)=\kappa w_q-4 A_q^{-1}
                         (\delta-2M^2 A_q^{-1})w_q,\qquad
    L_\delta(q)=\tfrac1{16}\|\sqrt{A_q}Z(q)\|^2 .
$$

这就是 05 稿的全重数平方余项。则存在固定有限整数 $p$，使 $0<q\le1$ 时，写 $W(q)=(1+|\log q|)^p$，

$$
 \boxed{\begin{aligned}
   L_\delta(q)&\le C_X q^{-5/2+\delta} W(q),\\
   E_{\delta,q}^{\rm r}(X)
               &\le C_X q^{-5/2+\delta} W(q),\\
       R_X(q)&\le C_X q^{1/2} W(q) .
 \end{aligned}}                                                     \tag{1}
$$

这里 $E_{\delta,q}^{\rm r}$ 是 03 固定幂权的实预解尾损失，$R_X(q)$ 是本端逐光向动量的有限热窗损失。若 $X$ 非固定，再由[临界边 (2)](edge.md#结论) 得
$\lim_{q\downarrow0}\log R_X(q)/\log q=1/2$。相比[直接比较 (3)](comparison.md#反向估计) 本稿用到了真实质量型的双对易子。没有证明 $D<\infty$，也没有去掉对数损失。

## 辅助半轴上消去常项

令 $\lambda=1/2-\delta$，$r=(\kappa+y^2)^{1/2}$，$y>0$，$s>0$。按 02 辅助半轴稿置

$$
     P_s(y)=\int_0^\infty (2t)^{-\lambda}
             e^{-s^2 t-y^2/(4t)}G_t\,dt,\qquad Q_s=e^{sr}P_s .
$$

对 $Q_s$ 只在有限长度和有限 $y$ 窗内取向量值。取
$\nabla=(M,\partial_y)$，$\mathscr H_\lambda=L^2(y^{2\lambda-1}dy;\mathscr K)$。由零端角导数稿 (4)，02 辅助半轴稿中

$$
  \lim_{s\downarrow0}\|B_\lambda(s)\|^2
       =\frac\pi{2\sin\pi\lambda}
                      \int m^{-1-2\delta}dR_\delta^{\rm ph}(m)<\infty.
                                                                    \tag{2}
$$

**临界指数的解释。** 固定 $s>0$ 后先取 $Q_{s,\tau}=e^{\tau sr}P_s$，$\tau<1$ 趋向一。按 02 的强梯度极限，可对每个 $s$ 取 $\tau$ 足够接近一，使 $\|\nabla Q_{s,\tau}\|_{\mathscr H_\lambda}\le C_X$。下文只用其有限长度窗分布极限，故不会假定 $Q_s$ 的全空间二次范数有限。实际可在 $s\downarrow0$ 时任取这样一列 $\tau\uparrow1$。

写 $\mathcal L=y^{-1}\partial_y$。置 $h_s=-\mathcal L P_s$，$\mathcal U_s=(r^2\mathcal L+1)h_s$。对 $c=\tau s$，有

$$
          \mathcal U_s=e^{-cr}
              \big[-r^2\mathcal L^2 Q_{s,\tau}
                      +(2cr-1)\mathcal L Q_{s,\tau}
                      -c^2 Q_{s,\tau}\big].
                                                                    \tag{3}
$$

因 $\mathcal Lr=1/r$，两次链式求导即得。$\mathcal U_0$ 直接用 $G_t$ 的积分作一次、二次 $y$ 导数定义，$P_0$ 自身不必存在。

固定 $0<K\le1$。从 $Q_{s,\tau}$ 减去其在 $[1/K,2/K]$ 上按 $dy$ 的均值，记作 $V_s$。平均的 $M$ 范数至多 $C K^\lambda$。加权 Cauchy 给

$$
   \|V_s(y)\|\le C K^{\lambda-1}(1+(Ky)^{1-\lambda}),\qquad
    \|MV_s(y)\|\le H_s(y)+ C K^\lambda,\quad
    \int_0^\infty H_s(y)^2 y^{2\lambda-1}dy\le C .
                                                                    \tag{4}
$$

首式将 $\partial_y Q_{s,\tau}$ 从平均段积到 $y$，用
$\int_0^u y^{1-2\lambda}dy=u^{2-2\lambda}/(2-2\lambda)$。沿子列在每段正紧 $y$ 区间按 $M$ 图的二次空间取弱极限 $V$。它仍满足 (4) 的同类界，第二式可将 $MV_s$ 写成一个全局加权二次有界项减一常向量分别取弱极限。

对任一有限真长度窗，用 (3) 在正紧 $y$ 段作分布极限。末项就是 $-c^2 P_s$，其范数趋零，因为
$\|G_t\|\le C(t^{-\delta_-/2}+t^{-\delta_+/2})$ 且 $\lambda>0$。其余两项可用 $V_s$，系数在窗内光滑收敛。左侧直接在 $t$ 积分取极限。得到

$$
                 \mathcal U_0=-r^2\mathcal L^2 V-\mathcal L V
                      \qquad\text{在有限长度窗内}.                \tag{5}
$$

这一步只用普通空间和截后分布，不断言 $M$ 与长度投影对易。

## 变换恰给全重数余向量

令 $a=\lambda+2$，$j_a(x)={}_0F_1(a;-x^2/4)$，$c_a=2^{1-a}/\Gamma(a)$。取 $\xi\in C_c^\infty((1/2,2))$，定义
$\phi(z)=c_a\int \xi(u)j_a(uz)du$。则

$$
       \int_0^\infty \xi(u) Z(K^2u^2)\,du
         =-\int_0^\infty \phi(K y)\mathcal U_0(y)y^{2a-1}dy
                              \qquad\text{在有限长度窗内}.         \tag{6}
$$

确实
$h_0=\int(2t)^{1-a}e^{-y^2/(4t)}G_tdt$，
$\mathcal L h_0=-\int(2t)^{-a}e^{-y^2/(4t)}G_tdt$。以 $c_a y^{2a-1}dy$ 和核 $j_a(ky)$ 作积分，$(2t)^{-a}e^{-y^2/(4t)}$ 对应 $e^{-k^2t}$，按幂级数和 Gamma 积分即可核对。乘 $y^2$ 对应
$-\partial_k^2-(2a-1)k^{-1}\partial_k$。因此 $\mathcal U_0$ 对应

$$
       -\kappa w_{k^2}+
          \big(8 k^2 A_{k^2}^{-2}+(2-4a)A_{k^2}^{-1}\big)w_{k^2}
           =-Z(k^2).
$$

用 $2-4a=4\delta-8$。对 $t$ 换序时先保持 $\phi$ 整体。它及固定阶导数迅降，所需上盖只花 $\xi$ 的有限阶半范数。可由 $j_a$ 是 $[-1,1]$ 上权 $(1-x^2)^{a-3/2}$ 归一后的 Fourier 变换，再用其径向方程在 $u$ 分部任意次取得。这份积分表示也可直接对幂级数取 Beta 积分。大 $t$ 用 $t^{1-a}$ 的可积性和 $\phi$ 迅降，小 $t$ 用 Gaussian 的 $y$ 积分和 $\|G_t\|$ 的共同幂。因此 (6) 是普通绝对收敛的有限长度窗等式。

## 平滑平均的质量图界

令 $\chi_L=\chi(K\Lambda/L)$，$L\ge1$，其中 $\chi$ 在 $[0,1]$ 为一、在 $[2,\infty)$ 为零，平滑实值。声称有固定有限阶 $n$ 和固定 $C$，使

$$
   \left\|\sqrt{A_{K^2}}\chi_L
           \int \xi(u) Z(K^2u^2)du\right\|
       \le C_X (1+L)^2 K^{-2-\lambda}\|\xi\|_{C^n}.
                                                                    \tag{7}
$$

由 (5)–(6) 在 $y$ 分部，将全部导数移到测试上。因
$\mathcal L$ 关于 $y\,dy$ 形式反自伴，所得作用于 $V$ 的系数在 $dy$ 下恰为

$$
       y\chi_L\big(\mathcal L^2[
                 (\kappa+y^2)y^{2a-2}\phi(Ky)]
                      -\mathcal L[y^{2a-2}\phi(Ky)]\big).
                                                                    \tag{8}
$$

可先在 $y$ 内紧段取截断，最后去掉。设 (8) 为长度乘子 $b_y(\Lambda)$，$v=Ky$。两项分别求导后有

$$
   \|b_y\|_\infty+K^{-1}\|\partial_\ell b_y\|_\infty
      \le C(1+L)^2 K^{-1-2\lambda}
             v^{2\lambda-1}(1+v)^{-6}\|\xi\|_{C^n}.
$$

这里 $\partial_\ell$ 对真长度自身求导。近零的最差幂来自 $\kappa$ 一项，恰为 $v^{2\lambda-1}$。先在 $y$ 端点插光滑二幂截断，导数仍受同一上盖。由 05 长度平方稿的 (3) 有
$\|M b_y V\|\le C(\|b_y\|_\infty\|M V\|+
\|\partial_\ell b_y\|_\infty\|V\|)$。具体可先对实乘子归一到模至多 $1/2$，和 $\sqrt{1-b_y^2}$ 组成平方和为一的两项，应用 (3) 相加后丢非负项，再还原归一。各乘子在零端都是 $\Lambda^2$ 的光滑函数。复值分开实虚两项。这里只需在 $V_s$ 上用该界再取弱极限。确实固定 $s,\tau$ 时还有严格指数余量，故 $V_s$ 在有限正 $y$ 段上属于共同域。可先在有限段对 (8) 与 $V_s$ 积分，按 (4) 一致控制质量图，再用图的弱闭性和下半连续性传给 $V$。

将 (4) 代入 (8) 并对 $y$ 积分。含 $\|V\|$ 的项乘 $K$ 后至多右侧，含 $\|MV\|$ 的项用 $H_s$ 对应极限的加权二次界，变元 $v=Ky$ 后付 $K^\lambda$，因 $v^{2\lambda-1}$ 在零端可积。由支配收敛去截断，得到 (7)。

## 真长度尾和逐点化

对 $|z|\asymp K^2,\ \Re z\ge c K^2$，有

$$
        \|\mathbf1_{\{\Lambda\ge L/K\}}w_z\|
                   \le C_X K^{-2+\delta} e^{-c' L}.
                                                                    \tag{9}
$$

由 $w_z=\int_0^\infty e^{-zt}G_tdt$，用[实热配对上盖](fiber.md#单个热窗的严格性) 得
$\|e^{\kappa/(8t)}G_t\|\le C\sqrt{g(1/(4t))}$。在大 $t$ 用零端幂 $O_X(t^{-\delta/2})$，小 $t$ 用 $O(t^{-\delta_+/2})$。提出 $e^{-c'L}$ 后由 $K^2t+L^2/(K^2t)\ge2L$ 及热积分即得 (9)。

更有 $h(\ell)=(1-\chi(K\ell/L))\ell^j$，$j=0,2$ 时，

$$
       \|\sqrt{A_{K^2}}h(\Lambda)w_z\|
                   \le C_X K^{-1-j+\delta} e^{-c'' L}.
$$

确实按 05 稿 (3) 在有限光滑尾段用
$\|M h w_z\|^2+\Re z\,\|h w_z\|^2=\|h' w_z\|^2$。
这由 $(M^2+z)w_z$ 的源只在零长度得到，用该稿的 $c_h$ 正则化、取实部即可，复参数不改动。随后由 (9) 去无穷截断。Cauchy 积分给固定阶 $z$ 导数每次增加 $C_j K^{-2}$。因此对 $1/2\le u\le2$，$\sqrt{A_{K^2}}(1-\chi_L)Z(K^2u^2)$ 的范数至多 $C_X K^{-3+\delta}e^{-c'' L}$。不截长度时同一量及任意固定阶 $u$ 导数有上盖 $C_{X,j} K^{-3+\delta}$，对 $\kappa w_z$ 用上述 $j=2$ 的源等式去近零截断，或直接用 05 稿 (1) 的复参数实部版本。其余两项由质量谱上盖直接得到。

现作解析逐点化。由上段复参数界，$u\mapsto K^{3-\delta}\sqrt{A_{K^2}} Z(K^2u^2)$ 在 $|u-1|\le 1/4$ 全纯且有共同上盖。可先截长度在通常空间验证弱全纯，再由质量图的局部界和稠密测试解除截断。

在 $|u-1|\le1/8$ 取 $x=8(u-1)$，权 $w(x)=(1-x^2)_+^{n+2}$。取次数至多 $N$ 的多项式在 $L^2(w\,dx)$ 上的零点评价表示子 $P_N$，令 $\xi(u)=8 w(x)P_N(x)$。它对次数至多 $N$ 的多项式还原 $u=1$ 的值，且 $\|\xi\|_{C^n}\le C(1+N)^p$，此处 $p$ 可随固定 $n$ 增大。确实由多项式 Markov 不等式，任一次数至多 $N$ 的多项式在长 $c(1+N)^{-2}$ 的一段上至少有其最大绝对值的一半，故最大值被加权二次范数乘 $C(1+N)^{n+3}$ 控制。这先控制 $P_N$ 的加权二次范数，再控制其最大值和有限阶导数。权的零延拓有 $n+1$ 阶连续导数，故可按 $C^n$ 逼近用于 (7)。

以 Taylor 多项式逼近，误差至多 $C_X 2^{-N}$。取 $L,N$ 为 $\log(2/K)$ 的充分大常数倍，$N$ 向上取整。由尾界与 (7)，得

$$
    K^{3-\delta}\|\sqrt{A_{K^2}} Z(K^2)\|
      \le C_X (1+N)^p
         \big((1+L)^2 K^{1/2}+2^{-N}+e^{-c'' L}\big) .
$$

因为 $3-\delta-2-\lambda=1/2$。平方后令 $q=K^2$，增大固定 $p$，即 (1) 第一条。

## 回到磁波

03 实预解原函数给
$q^{5/2-\delta}E_{\delta,q}^{\rm r}=2\int_q^\infty x^{3/2-\delta}L_\delta(x)dx$。
在 $x\le1$ 代入 (1) 第一条，大端已经有限，再增大固定 $p$ 一次得第二条。03 Bessel 尾 (6) 取实热参数 $1/(4q)$，则该式的 $\kappa_z(T)$ 恰为 $q$ 乘一份 $qT$ 的固定函数，故

$$
         E_{\delta,1/(4q)}\le C_\delta q^2 E_{\delta,q}^{\rm r}.
$$

末步是 $R_X(q)\le 2q E_{\delta,1/(4q)}/g(q)$。在 03 Bessel 尾 (3) 置 $p=-qt$，其 $B_z$ 嵌入后为 $(1+it)^{-\delta}u_{q(1+it)}$。以此波除 $\sqrt{g(q)}$，其边模平方记为 $A(t)=g(q(1+t^2))/(g(q)(1+t^2)^\delta)$。展开与零点的平方差，内积的 Poisson 边导数由 $u_{q(1+y)}$ 和 $(1+y)^{-\delta}$ 给出。所得恒等式为
$$
    \frac{2q}{g(q)}E_{\delta,1/(4q)}
            =R_X(q)+\frac1\pi\int_\mathbb R
                         (A(t)-1-\log A(t))\,\frac{dt}{t^2}.
$$

可用实轴模的共同幂在半平面作 Poisson 公式，增长次数小于一。亦可先取与零点的标量配对，它本身在闭下半面有界。由 $g(q)\asymp_X q^\delta$ 得 (1) 末条。

## 界限

关键是 (3) 的辅助变量组合恰好在质量表示中给 (6) 的完整余向量，允许先平均、再逐点。只用 $\partial_y Q_{s,\tau}$ 无法由这里的论证取得质量图上盖，还需要 $M Q_{s,\tau}$ 的共同界。没有证明原格能排除 $D$ 为正或无穷。

## 主稿截锥压力的远距指数

为区别零端角导数 $D$，以 $D_X(d)$ 记[主稿 (1)](../pressure.md#结论) 在几何尺度 $d$ 的截锥压力。则每枚非固定切线都有 $\liminf_{d\to\infty}dD_X(d)>0$。若 $D=\infty$，该下极限也为无穷。若 $D$ 有限且非零，有

$$
    \frac{\Gamma(\delta+1)}{\sqrt2\,\Gamma(\delta+1/2)}D
           \le \liminf_{d\to\infty}dD_X(d),\qquad
    D_X(d)\le C_X\,\frac{(1+\log d)^p}{d}\qquad(d\ge1).
                                                                    \tag{10}
$$

故非固定且 $D$ 有限时 $\log D_X(d)/\log d\to-1$。下盖由[逐纤维等式 (1)、(5)](fiber.md#相对熵的精确余项) 去掉相对熵。按 $x=2d^2s$ 换元，$p_0$ 在 $1\le x\le2$ 始终有共同正质量，由共同幂即可。若 $D$ 有限，(1) 前所用的低质量幂给 $p_0$ 在新变量下趋于形状参数 $\delta+1/2$ 的单位率 Gamma 律，密度逐点收敛。用 $\liminf_{s\downarrow0} R_X(s)/\sqrt s\ge D$ 及 Fatou 即得 (10) 的系数。

上盖可把相对熵直接并入同一 Bessel 尾。写 $A_s(t)=g(s(1+t^2))/[g(s)(1+t^2)^\delta]$。因 $dp_t/dp_0=A_s(t)/E_{p_0}A_s(t)$，由 $\log x\le x-1$，

$$
     \operatorname{KL}(p_0\Vert p_t)
            \le E_{p_0}\big(A_s(t)-1-\log A_s(t)\big).
$$

因此 $D_X(d)\le E_{p_0}[2s E_{\delta,1/(4s)}/g(s)]$。该被积式在 $s\le1$ 时已在上节证得至多 $C_X\sqrt s\,W(s)$。在 $s\ge1$ 时也一致有界，由 $R_X$ 一致有界及 $A_s(t)-1=O(t^2)$ 于 $|t|\le1$、$A_s(t)+|\log A_s(t)|\le C(1+t^2)^{\delta_+}$ 于远端。换到 $x$ 后用共同幂和指数尾求平均得到 (10)。
