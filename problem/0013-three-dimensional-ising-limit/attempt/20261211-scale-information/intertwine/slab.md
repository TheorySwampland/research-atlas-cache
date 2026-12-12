# 整个动量球面的厚板 Gram 矩阵

ising-c4-04，Lacia。沿用[后验偶混合](mix.md)的候选输入。在单一实际切线中工作，白报告精度为 $t>0$，$r_t$ 满足 $t b_X(r_t)^2=1$，记 $\rho_t=1+r_t$。取正数 $d$ 并设
$$
       H(z,p)=e^{ip\cdot z} A(z,p),\qquad
       A(z,p)=d\, t\int C_t(z,w)e^{ip\cdot(w-z)}\,dw .
$$
本稿考察半径 $h$ 严格夹在两个给定正常数之间的动量球面，设
$$
               \gamma=E|H(z,p)|^2\in[1/2,2],\qquad |p|=h.          \tag{1}
$$
与位置及方向无关，空间变量按几乎处处理解。特别 $d\gtrsim1$，由[单行矩](row.md#随机核的界)换单位即得。下文的常数与切线、精度、半径及 $d$ 无关，允许依赖半径区间及正的指数参数。

## 结论

用 $z=(x,y)\in\mathbb R\times\mathbb R^2$，$D=[-L/2,L/2]\times[-R/2,R/2]^2$，其中 $L\ge1$。取
$$
 \begin{aligned}
       \Gamma_R(h)&=(2\pi/R)\mathbb Z^2\cap\{|q|<h\},\\
       p_h^\pm(q)&=(\pm\sqrt{h^2-|q|^2},q).
 \end{aligned}
$$
对每个 $q\in\Gamma_R(h)$ 和两个符号，取一列 $R^{-1}H(z,p_h^\pm(q))$ 限于 $D$，合成从有限维复空间到 $L^2(D)$ 的算子 $U$。这些列在共轭下成对，按[正交校正稿](rotation.md)可作为同样列数的实算子。记
$$
                   G_\delta=d^{\,2+\delta}\rho_t^3 .
$$
对任意 $\delta>0$ 有
$$
 \boxed{\quad
      \limsup_{R\to\infty}
          \frac{E\|U^*U-\gamma L I\|_{\rm HS}^2}{R^2 L}
                                  \le C_\delta G_\delta .
       \quad}                                                       \tag{2}
$$
也可平移 $D$ 或将各波在相应中心重新定相位。

## 归一化行积的偶混合

记 $F_z(p,p')=\overline{A(z,p)} A(z,p')$，两动量均在球面。则在 $w=z+u$ 处
$$
 \begin{split}
   |\operatorname{Cov}(F_z,F_w)|
        +\rho_t^{-1}|\nabla_p \operatorname{Cov}(F_z,F_w)|
        \le C_\delta d^{2+\delta}(1+|u|/r_t)^{-4a} .               \tag{3}
 \end{split}
$$
复协方差对后一槽取共轭，导数作用于两槽的同一变量。这里 $4a>2$ 为[偶混合稿 (1)](mix.md)所用指数。按该稿换单位，$t A_t(z,p)$ 与单位精度下动量 $r_t p$ 的行同律。导数除以 $\rho_t$ 后亦受单位精度下带一个位移因子的行控制，因此只须在单位精度证明。行与各阶导数除去 $d$ 后的任意固定高矩均有上界。由 Hölder、(1) 与高矩插值，任意 $\varepsilon>0$ 有
$$
    \|F_z\|_2+\rho_t^{-1}\|\nabla_p F_z\|_2\le C_\varepsilon d^{1+\varepsilon}.
                                                                    \tag{4}
$$
例如保留未求导的第二个因子，用其 $2+\eta$ 次范数，令 $\eta>0$ 足够小。另一个因子用相应的高矩。此处使用未求导因子在这一枚球面上的二阶归一化，不能将它也粗略地计为 $d$。

依[局部逼近 (2)–(3)](mix.md)，上述积及其归一化导数都有支在以离 $z$ 最近的整数点为中心、半径为 $B$ 的单位精度报告内的翻号偶局部近似，二次误差的平方根至多 $C_N d^2 B^{-N}$，任意 $N$ 均可。多出的位移因子只给域内多项式，域外用更高行矩。在单位精度下从 $B_0=C(1+d)^\varepsilon$ 开始按二倍尺度作望远镜分解，取 $N$ 足够大，首项的二次范数受 (4) 控制，各后续项再多一个任意指定的 $(B/B_0)^{-M}$。给两局部偶读数的协方差用[该稿的偶混合证明](mix.md#单行偶读数)，求和得到
$$
     C_\varepsilon d^{2+2\varepsilon}
                 (1+|u|/(B_0 r_t))^{-4a} .
$$
令 $(2+4a)\varepsilon\le\delta$ 得 (3)。频率求导可用位移权的高矩作支配，(3) 同时适用于球面切向导数。

## 平均与波动

在 $E[U^*U]$ 中，若横向频率不同，则横向正交使矩阵元为零。同一 $q$ 的同号项为 $\gamma L$，相反符号的项由 Cauchy 受 $C\min(L,(h^2-|q|^2)^{-1/2})$ 上盖。因此
$$
   \limsup_{R\to\infty}
      R^{-2}\|E[U^*U]-\gamma L I\|_{\rm HS}^2
         \le C\int_{|q|<h}\min(L^2,(h^2-|q|^2)^{-1})\,dq
         \le C(1+\log L).
$$

记 $K_u(p,p')=\operatorname{Cov}(F_z(p,p'),F_{z+u}(p,p'))$。随机部分的平方期望除以 $R^2 L$ 等于
$$
 \int_{\mathbb R^3}
  \frac{|D\cap(D-u)|}{|D|}
     \frac1{R^4}\sum_{p,p'}
          e^{-i(p'-p)\cdot u} K_u(p,p')\,du .                       \tag{5}
$$
和为两枚离散列的全部组合。对每个固定 $L$，因 (3) 的幂严格大于二，$\{|u_1|\le L\}$ 上有可积上盖。故 $R\to\infty$ 时可在积分内取极限。两重离散和成为两份半径 $h$ 的球面积分，若 $p=h\omega$，各份测度为
$$
                  (2\pi)^{-2} h^2|\omega_1|\,d\omega ,
$$
$d\omega$ 是单位球的通常面积测度。行积的动量连续性及赤道为零测集保证 Riemann 和收敛。

在第一枚球面积分中沿 $u$ 的方向取坐标 $\xi=\omega\cdot u/|u|$，另一坐标为方位角。面积元是 $d\xi$ 乘角元。固定角度，$\omega$ 对 $\xi$ 的导数模为 $(1-\xi^2)^{-1/2}$，可积，权 $|\omega_1|$ 也有这一绝对连续上盖。由 (3) 分部积分一次，并保留不分部的上盖，(5) 的极限绝对值至多
$$
        C_\delta d^{2+\delta} \int_{\mathbb R^3}
                  (1+|u|/r_t)^{-4a}
                   \min(1,\rho_t/|u|)\,du
             \le C_\delta d^{2+\delta}\rho_t^3 .
$$
末步用 $4a+1>3$。这给出 (2)。只在一个时刻的一个边际内作过估计，两份真实边际可任意相关。
