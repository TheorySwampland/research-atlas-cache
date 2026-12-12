# 一个横窗的转动流直接读出线段势

Lacia，ising-06，2026-12-12，第一版。采用 t16w 的[静止转动 (1)–(5)](../../20261211-conformal-locality/shellflux/moment.md)、[独立频率 (1)](../../20261211-conformal-locality/shellflux/independent.md)、02 的[整轴两极化式 (5)–(6)](../../20261211-ising-c4-02-entropy/front/flux.md)及其候选前提。只在一枚实际切线上工作。下面的转动流有一份非常简单的内段式，在主端[局部推进 (2)](../jet/boost.md)的前提下对任意适当内部向量成立。为了直接读出 $P_X$ 的线段平均，另给含两枚端点的整轴式。整轴式只用剪切波，仍取对数 Gaussian 平均。

## 横窗

沿用[位置稿](position.md)、[半圆盘稿](disk.md)的记号。两横窗 $I<J$ 有正间隔，$\eta\in C_c^\infty(I\times J)$ 实，$\zeta_\eta$ 为双磁波，$L=k^2+M^2,\ Y=i\partial_k,\ J=MS$，$J$ 作算子时是静止转动。$r=z-y$，$\lambda^2=(Y-y)(z-Y)$。取实光滑紧支 $\chi$，在 $I$ 邻域为零，在 $J$ 邻域为一，置
$$
   W_\chi=G_{x\chi}-Y G_\chi
       =\int x\chi(Y+x)\mu(dx),\qquad
   G_h=\int h(Y+x)\mu(dx).
$$
$G_{x\chi}$ 的下标表示 $u\mapsto u\chi(u)$。$W_\chi$ 在每个有界 $Y$ 带有界，与 $Y$ 对易。由质心零有 $|W_\chi|\le\|\chi'\|_\infty\Lambda^2$，且
$$
             W_\chi\zeta_\eta=\lambda^2\zeta_{\eta/r},               \tag{1}
$$
右边的 $\lambda^2$ 按核内的 $y,z$ 变量读取。令 $F$ 为实光滑紧支，$V$ 为固定内部向量。用以下记号定义弱配对，
$$
 \mathcal C_t(F,V;\eta)=
     \langle W_\chi F V,e^{-tL} J\zeta_\eta\rangle
       -\langle W_\chi F J V,e^{-tL}\zeta_\eta\rangle .              \tag{2}
$$
内积对第二槽线性。形式上即 $\langle [J,W_\chi]F V,e^{-tL}\zeta_\eta\rangle$，不用假定 $W_\chi V$ 在 $J$ 的域。

**内段式。** 若 $\operatorname{supp} F\Subset(\sup I,\inf J)$，$V$ 在 $M^3$ 和 $(1+M)J$ 的域内，则有 $\gamma>0$ 使
$$
   \boxed{\quad
      \mathcal C_t(F,V;r\eta)
          =-\left\langle F' V,\lambda^2\zeta_\eta\right\rangle
                                 +O(t^\gamma) .
       \quad}                                                       \tag{3}
$$
故取 $F$ 作为原函数时，右端可以读取带 $\lambda^2$ 的内段分布在零积分测试上的值。下文不将 $F(Y)=Y$ 用作内段窗。

## 端点导数消元

以下推导同时适用于 (3) 和整轴的测试。对两端各自仿射的 $g$ 设
$$
       d_g=\frac{g(z)-g(y)}r,\qquad e_i(g)=g'(x_i)-d_g,
             \qquad (x_1,x_2)=(y,z).
$$
在主端局部推进 (2) 中，$\Delta_g=G_g-A_g$，$A_g$ 为 $g$ 的端点仿射插值。$[J,A_g]=0$。配对中 $A_g$ 作用于热波的项与 $G_g J\psi$ 中的仿射项相消，余项 $\Delta_g e^{-tL}\zeta$ 可直接用负阶图趋零的正幂，因为 $\Delta_g\zeta=0$。所以 $\psi=F V$ 时
$$
  \langle G_g\psi,e^{-tL}J\zeta_\eta\rangle
    -\langle G_g J\psi,e^{-tL}\zeta_\eta\rangle
       =\left\langle\psi,\sum_i
         (x_i-Y)e_i(g)\zeta_{\partial_i\eta}\right\rangle
                    +O(t^\gamma).                                   \tag{4}
$$
位置系数和 $e_i$ 在右槽核内相乘，$\partial_i$ 只作用在 $\eta$。对独立频率稿 (1)，左边要取热时平均，且两项中的 $G_g$ 都扣去 $g(Y)$，本步的右端不变。

把 $g=x\chi$ 取在 $F V$ 上，减去 $g=\chi$ 取在 $YF V$ 上，两边磁窗都用 $r\eta$。恰有
$$
  e_1(x\chi)-Y e_1(\chi)=\frac{Y-z}{r},\qquad
  e_2(x\chi)-Y e_2(\chi)=\frac{Y-y}{r}.
$$
分别乘 $x_i-Y$ 后都是 $\lambda^2/r$。因此右边主项是
$$
          \langle F V,\lambda^2 \zeta_{(\partial_y+\partial_z)\eta}\rangle ,
$$
因为 $(\partial_y+\partial_z)r=0$。$g(Y)$ 的扣除也精确消去。两点共同横移就是输出的横移，且 $\lambda^2$ 在三坐标同移下不变，故此主项等于 (3) 右端。这里共同横移产生的是 **$F'$**，没有相对距离导数，亦不须给端点处 $\zeta_{y,z}$ 指定点值。

## 保留两端的剪切测试

取实光滑紧支 $\omega$ 在两闭窗凸包邻域为一。$F(Y)=Y\omega(Y)$。记
$$
 \begin{aligned}
      v_p^t&=J_t\!\left[\frac{p^2}{M^2+p^2}\right],\qquad p>0,\\
      [\mathcal C]_\epsilon(F,V;\eta)
          &=\int_0^\infty q_d(\log b-x_0)
                          \mathcal C_{\epsilon/(2b)}(F,V;\eta)
                                      \frac{db}b ,
 \end{aligned}
$$
其中 $q_d$ 是方差 $2d>0$ 的中心 Gaussian 密度，$x_0$ 固定。取充分大的固定整数 $n$，固定 $n$ 个互异的 $s_j\in[1,2]$。对 $0<p<1,\ R>1$ 设
$$
 \begin{aligned}
       P_0&=p,\quad P_j=R s_j,\qquad
       a_j=\prod_{\substack{1\le i\le n\\ i\ne j}}
                          \frac{p^2-P_i^2}{P_j^2-P_i^2},\\
       V_{p,R}&=\sum_{j=1}^n a_j v_{P_j}^t-v_p^t .
 \end{aligned}                                                       \tag{5}
$$
则对每一固定 $p,R$ 有
$$
 \boxed{\quad
    [\mathcal C]_\epsilon(F,V_{p,R};r\eta)
               =-\langle V_{p,R},\lambda^2\zeta_\eta\rangle
                                            +O_{p,R}(\epsilon^\gamma).
       \quad}                                                       \tag{6}
$$
右边的常横窗在磁支撑上取一。$\gamma>0$ 可减小。本式还可用任一固定多项式乘 $\omega$ 作 $F$，此时右边须如 (3) 乘 $F'$。与 t16w [端点消去式 (1)](../../20261211-conformal-locality/shellflux/weighted.md)相比，此处高端消矩放在质量参数 $P_j$ 上，无须在两个磁端点各消去高次。

证明如下。先对 $Z_{P_i},Z_{-P_i}$ 用独立频率稿 (1)。外横频在零处取导数，生成 $Y\omega,Y^2\omega$ 两个测试，被调和波参数保留在非零处。对平均后的两偏振取偶部，记为 $Z_{P_i}^t$。此时尚有共同质量截断 $H(e^2M^2)$，$e=\epsilon^\kappa$，$\kappa>0$ 固定且充分小。所需 $\kappa$ 的上界由该稿的固定阶测试费用决定，与 $H$ 在原点的消矩阶数无关。在使用的有限组参数中取共同的 $\kappa$。同一个阶数可用于紧段位置变化，理由是该稿闭楔乘子的分母 $w+P_i^2-k^2$ 只在实参数固定小窗内使用，改变参数段只变更这些窗的大小与常数，在 $e$ 上的导数损失阶数不变。由小实频率到零点的微分同样不增加损失阶数。

插值给 $\sum_j a_j P_j^{2l}=p^{2l}$ 对 $0\le l<n$ 成立。故
$$
       Z_p^t-\sum_j a_j Z_{P_j}^t=V_{p,R},\qquad
       |V_{p,R}(m)|\le C_{p,R}(1+m)^{-2n}
$$
后式只写 $J_t$ 的系数。首式先在共同截断下使用。用 (4) 以下的消元得 (6) 的截断版本，其中两槽涉及的内部波均由 $H(e^2M^2)V_{p,R}$ 生成。

取 $H(u)=1+O(u^a)$，固定 $a$ 使 $2a\kappa>3$，再取 $n>a+3$。由 $\rho_2([0,L])\le CL$ 及 $J$ 在剪切波上至多多乘 $2M$，
$$
    \|(1+M)^2(1-H(e^2M^2))V_{p,R}\|
       +\|(1+M)(1-H(e^2M^2))J V_{p,R}\|
                      \le C_{p,R} e^{2a}.
$$
右槽的磁热波及其转动的普通范数至多 $C(1+2b/\epsilon)^2$，由[位置稿 (2)](position.md)及负阶界足够。因 $W_\chi$ 在所用横窗有界，且 $q_d$ 给所有幂矩，左边解除质量截断仅付 $C_{p,R}e^{2a}\epsilon^{-2}$。右边用一阶图及磁负阶界即可。这样得到 (6)，其中 (2) 的两项是实际普通配对。


## 线段平均

由 (6) 得到单条切线上的公式
$$
 \boxed{\quad
  \lim_{\substack{p\downarrow0\\ R\to\infty}}
     \lim_{\epsilon\downarrow0}
       [\mathcal C]_\epsilon(Y\omega,V_{p,R};r\eta)
         =-\int\eta(y,z)\,r^2\int_0^1 P_X(r,w)\,dw\,dy\,dz .
      \quad}                                                         \tag{7}
$$
外层是联合极限，不与内层交换。极限与横窗 $\chi$ 的过渡形状、插值点和对数 Gaussian 参数无关。

核对常数。用 $\ell=Y-y,\ U=\ell(r-\ell),\ D(r)=-K_X'(r)/2$，以 $I_r$ 记开段示性函数。令
$$
   f=I_r\left(\tfrac r2P_X(r,\ell/r)-\tfrac12D(r)U\right),\qquad
   h_q=I_r\,\frac{r\Pi_X(q;r,\ell/r)-2D(r)}{2q^2}.
$$
按 02 整轴两极化式，两种符号平均给
$$
     \langle v_q^t,\zeta_{y,z}(Y)\rangle
                    =-\partial_\ell^2 f +(\partial_\ell^2-q^2)h_q .
$$
这里是整轴分布，包含从两端来的导数。以 $U$ 配对，得到
$$
  \begin{aligned}
    I(q;r)&=\int U\langle v_q^t,\zeta_{y,z}(Y)\rangle\,dY\\
      &=r^2\int_0^1 P_X(r,w)dw+\frac{2rD(r)}{q^2}
           -\frac r2\int_0^r\left(U+\frac2{q^2}\right)
                                 \Pi_X(q;r,\ell/r)\,d\ell .
  \end{aligned}                                                       \tag{8}
$$
确实 $U''=-2$，$2\int f$ 中的 $-D(r)\int U$ 与 $-q^2\int U h_q$ 中的相反项消去。

在任一固定正紧段的 $r$ 上，末项为 $O(q^{-4+\delta_+})$，其中 $\delta_+=\beta-1/2<1/4$。用[半圆盘稿 (2)](disk.md#坐标和结论)，只须在 $0<w\le1/2$ 估
$$
   C\int_0^\infty t^{1/2}(t^{\delta_-}+t^{\delta_+})e^{-ct}
      \int_0^{1/2}(w+q^{-2})w^{-\delta_+/2}e^{-c w q^2/t}
                                                        \,dw\,dt .
$$
这由单磁波质量上盖及概率收缩直接得到，$\delta_-=\alpha-1/2>0$。取 $q\ge1$，内层换元 $u=wq^2/t$ 即给所需估计。另一方面，$p\downarrow0$ 时 $\|v_p^t\|_{\operatorname{Dom}M}=O(\sqrt p)$，用谱线性上盖在 $m\le p$ 和 $m\asymp2^j p$ 相加即可。因此 $I(p;\cdot)$ 经固定 $\eta$ 测试后为 $O_\eta(\sqrt p)$。因插值系数有界且和为一，(6) 的右边与 (7) 右边之差至多 $C_\eta(\sqrt p+R^{-2})$。这一步没有用到 $\epsilon$ 的共同速率。

还有一份局部推广。把 $Y$ 换成固定多项式 $F_0(Y)$，则 (7) 右边为
$$
       \frac12\int\eta(y,z)\,r
          \int_0^r P_X(r,\ell/r)
              \,\partial_\ell^2\left[U F_0'(y+\ell)\right]
                                                d\ell\,dy\,dz .       \tag{9}
$$
事实上高频极限中 $\partial_\ell^2 h_q$ 趋零，$-q^2 h_q\to D(r) I_r$。因此先用 $U F'_0$ 配 $-\partial_\ell^2 f+D I_r$。$f$ 中关于 $D$ 的项在开段与 $D I_r$ 抵消，端点只余 Dirac 质量，被 $U$ 消掉。(9) 的号还计入 (6) 的负号。式 (9) 在全部多项式上为零时，取穿过两端的测试多项式逼近任意内段紧支测试至二阶，即得 $P_X''=0$ 在内段上成立。由端点连续取零得 $P_X=0$。

**限制。** (7) 给真正的转动表示。即使选定横窗使 $W_\chi$ 在所考察的位置谱上非负，也不能由此给 (2) 的异槽交换子判号。本页未证明 (7) 非负，亦未证明 (9) 为零。依 t16w 的[平均充分条件](../../20261211-conformal-locality/escape/length/average.md)，若对每一枚实际切线和非负实磁测试得到 (7) 非负，则足以接至 Comparator C。

## 版本

按核对时的 Git blob，主端局部推进为 `cf1f36e31416`，t16w 静止转动、独立频率及端点消去依次为 `5b6140c9cb0a`、`e252c03ab04d`、`a87243986001`，02 整轴两极化式为 `6b74909325e2`。
