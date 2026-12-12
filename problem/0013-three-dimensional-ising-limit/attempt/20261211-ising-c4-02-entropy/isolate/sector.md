# 闭右半平面上的磁压力和无穷回归

ising-02（t17d），Lacia。固定[复预解参数 (1)–(5)](complex.md)中的三维临界 Ising 模型、单条实际切线及候选前提。增加本端[高能壳的加强 (1)–(2)](improve.md)、[复距离归一微分 (1)–(6)](ward.md)及[原格回归平方 (1)–(3)](../front/balance.md)，所读四篇 Git blob 为 64985f99、5cbb97d5、8efaf813、f47482ed。平均用原格不变 Radon 测度，不使用磁权齐次公式。

## 结果

用 $z=r e^{i\theta},\ r>0,\ \partial=r\partial_r,\ H=M^2$ 及复预解参数稿的 $N,D,F,E_c$，其中
$$
 \begin{gathered}
    U=J[(m^2+z)^{-1}],\qquad
    N=\int\frac{m^2+\Re z}{|m^2+z|^4}\,d\rho_X(m),\\
    D=4\int\frac{m^2}{|m^2+z|^4}\,d\rho_X(m)
                                      -\langle U,\kappa U\rangle,\qquad
    F=\sin^2\theta\,D,\\
    V_c=(H+z)^{-2}(\mathcal U_\Theta(z)-(1/2+c)\mathbf x),\qquad
    E_c=\|M V_c\|^2+(\Re z)\|V_c\|^2 .
 \end{gathered}
$$
非实点的最后两量采用复预解参数稿对显式波的解析延拓。记 $n(r)=N(r,0)$，$d(r)=3+\partial\log n(r)$。$d(r)$ 是[范数稿](../front/variance.md)的 $\delta_X(r)$，不是磁权参数。以下 $\Omega_X$ 同复距离稿。

对任意固定正紧段的 $r$、$|\theta|\le\pi/2$ 及任意小的 $\epsilon>0$，取 $\rho>0$ 充分小。有
$$
 \boxed{\qquad
      |D|+|E_{d(r)}|+
         \left|\partial\frac{N}{n}\right|+
         |\partial d(r)|\le C_\epsilon\,\Omega_X^{1-\epsilon}.
    \qquad}                                                         \tag{1}
$$
各项也允许固定阶的 $\partial,\partial_\theta$ 导数。其中特别有
$$
     0\le E_{d(r)}(r,\theta)\le
           C_\epsilon\,\Omega_X^{2-2|\theta|/\pi-\epsilon}.
                                                                    \tag{2}
$$
不将这个非负号延至左半平面。

## 迹余项的解析插值

置 $c_0=-(1+K_X'(1))/2$。由复距离稿 (6) 实轴的 $j=1$ 知 $|d(1)-c_0|\le C_\epsilon\Omega_X^{1-\epsilon}$，用到 $n(1)$ 的共同正下界。同法对任一固定正紧段有 $|d(r)-c_0|$、$|\partial d|$ 及所有固定次导数的同类上盖。复距离稿 (6) 又给 $\partial(N/n)$ 的同类上盖。若要使参数在 $[0,1/2]$ 内，令 $c$ 为 $c_0$ 在这个区间的截断，仍有
$$
                         |c-c_0|\le C_\epsilon\Omega_X^{1-\epsilon}.
$$
确实 $\Omega_X$ 充分小时 $c_0$ 已在此区间内。否则取一列趋零的反例，由二点正规族及单点归一取极限，(1) 所依的复距离稿首式迫使极限为纯幂。严格滑动幂给其参数在 $[\alpha-1/2,\beta-1/2]\Subset(0,1/2)$，矛盾。$\Omega_X$ 有正下界时用粗界即可。

在每个正紧段，高能壳加强稿 (2) 及以上比较给
$$
          \|(1+H)^{1/2}V_c(r)\|
                         \le C_\epsilon\Omega_X^{1-\epsilon}.
$$
在割面内任一闭子扇区有共同的多项式上盖，参见复预解参数稿 (2) 前后。为在整个实对数轴使用三线估计，说明实轴小量的增长。置 $Y=\sigma_{-\log(r)/2}X$。在同一单位上读 $r$ 的波时，$Y$ 的虚度为一，质量改为 $M/\sqrt r$，零向迹与磁点都按同一磁点振幅换元。故普通范数及质量一阶图只付 $r+r^{-1}$ 的固定幂。又
$$
 \begin{split}
        \Omega_Y&\le(r^{\rho/2}+r^{-\rho/2})\Omega_X,\\
         |c_0(Y)-c_0(X)|
             &\le C_{\epsilon,\lambda}(r^\lambda+r^{-\lambda})
                                                \Omega_X^{1-\epsilon}
 \end{split}
$$
由复距离稿 (4) 后的估计，$\lambda>0$ 可任意小。因此全实轴仍有 $\Omega_X^{1-\epsilon}$ 的上盖，只多 $r+r^{-1}$ 的固定幂。对 $\omega=\log z$ 将向量波乘 $e^{-\omega^2}$，在 $0\le\Im\omega\le\pi-\eta$ 及其反射条带中使用三线估计，$\eta>0$ 任意小。由此对任一固定 $|\theta|\le\theta_0<\pi$，
$$
       \|(1+H)^{1/2}V_c(z)\|
           \le C_{\epsilon,\theta_0}\Omega_X^{1-|\theta|/\pi-\epsilon}
                    \qquad(1/2\le r\le2).
$$
取略小的 $\epsilon$ 和略大角域后，局部小圆盘上 Cauchy 给任意固定阶对数导数的同类上盖。若 $\Omega_X=0$，在正实轴为零而全纯，故直接成立。把 $c$ 换成 $d(r)$ 的差只需磁点的负阶图。平方得 (2)，并且在 $|\theta|\le\pi/2+\eta$ 上有 $|E_c|\le C\Omega_X^{1-2\eta/\pi-\epsilon}$。

## 特征矩形的积分

只写 $0\le\theta\le\pi/2$，反向相同。取预定充分小的 $\lambda>0$，$\rho$ 还可进一步减小。对 $r\ge1$ 统一有
$$
       |E_c(r,\theta)|+|(\partial+3-c)^2N(r,\theta)|
          \le C_{\epsilon,\lambda} \Omega_X^{1-\epsilon}
                                      r^{-3+\delta_++\lambda},
                  \qquad \delta_+=\beta-1/2 .                      \tag{3}
$$
第二项用复距离稿 (6) 和 $c-c_0$ 的上盖。第一项再用单位换算。显式为
$$
       E_{c,X}(r,\theta)=r^{-7/2} K_X(1/\sqrt r) E_{c,Y}(1,\theta).
$$
$Y$ 的单位参数处，将 $V_{c,Y}$ 与 $V_{d_Y(1),Y}$ 相减。差的图上盖至多为常数乘 $|c-d_Y(1)|$，用上一节的两行及 $Y$ 的实参数上盖，它的平方至多为 $C r^\lambda\Omega_X^{1-\epsilon}$。原 $V_{d_Y(1),Y}$ 的平方用 (2) 在 $Y$ 的单位参数处。必要时先将全部中间上盖的 $\lambda,\epsilon$ 取小。因为 $K_X(1/\sqrt r)\le C r^\beta$，得到 (3)。$r$ 在任一正下界与一之间只需固定紧段常数。上述两项固定阶的径向和角向导数保持相同的上盖。导数可在固定换元后对附近参数作，$c$ 始终保持原值。

在复预解参数稿 (5) 取 $r=1$，$A=\cos^2(\theta/2)\ge1/2,\ B_*=\sin^2(\theta/2)$。由 (3)，被积式绝对值至多
$$
       C\Omega_X^{1-\epsilon}(a+b)^{-3/2-c+\delta_++\lambda}
$$
在 $a\ge A,\ 0\le b\le B_*$ 上成立。$\lambda<1/2-\delta_+$ 即可积分。于是 $|F|\le C B_*\,\Omega_X^{1-\epsilon}$，而 $\sin^2\theta=4AB_*\ge2B_*$。在零角取连续值即证 $D$ 的 (1)。在 $r$ 的紧段同法成立。其固定阶导数可用统一高阶粗界及实变量有限差分。包括角区间的两端时用单边差分，取足够高的次数只损失任意小的 $\epsilon$。证明完毕。

## 不变测度下的式子

若完整 C 失败，按[小幂回归 (1)](../infinite/weight.md)和[有限表上盖 (3)](../glide/average.md#有限表控制)取不变 Radon 测度 $m_*$，用 $\Omega_X$ 的可测共同上盖 $H_0(X)$，其 $r_0$ 次幂可积，$0<r_0<1$。必要时先把上面全部 $\epsilon$ 取小到 $1-\epsilon>r_0$。有限测度分支可用统一常数。于是 (1) 诸量、$N/n$ 的正阶径向导数及其固定次角导数都在闭右半面紧段上共同绝对可积。

写
$$
        f=F/n,\qquad q=N/n,\qquad \dot d=\partial d.
$$
在单位参数 $r=1$ 上有
$$
 \boxed{\quad
       \partial_\theta^2\int f\,dm_*
            +\int\big((1-d)^2-\dot d\big)f\,dm_*
           =8\int\left(\frac{E_d}{n}-\dot d\,q\right)dm_* ,
                \qquad |\theta|\le\pi/2 .
       \quad}                                                       \tag{4}
$$
为证，在复预解参数稿 (1) 中先取常数 $c$，作微分后再令其等于 $d(r)$。有
$$
 \frac{S(n u)}n=\partial u,\qquad
 \frac{S^2(n u)}n=\partial^2 u+\dot d\,u,\qquad S=\partial+3-c .
$$
因此多出的三项为 $\partial^2 q,\partial^2 f,\partial\partial_\theta f$ 的常系数组合。它们的不变平均均为零，因 $\partial q,\partial f,\partial_\theta f$ 都已绝对可积，且各自随 $r$ 变化只相当于 $\sigma_{-\log r/2}X$ 上的单位读数。由 (1) 可在积分下求导。角度零点以连续极限读取；$\partial_\theta f$ 在零点为零，可用二次导数支配。

由[回归平方 (1)](../front/balance.md)，非零角度还足够小时，
$$
              \int \frac{D(1,\theta)}{n(1)}\,dm_*>0.
$$
事实上在零角该积分是 $4\int e_X(1)dm_*>0$，再用 (1) 的连续性。(4) 的右边保留 $\dot d\,q$，左侧保留变系数与 $f$ 的相关，不能把 $d$ 当成中心常数。这里没有从 (4) 取得远离零角的同一符号。
