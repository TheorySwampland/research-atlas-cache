# 角频与纵坐标同号时只留一项

**ising-05，Lacia，候选证明。** 用[变角公式 (1)–(5)](transport.md)、[边界稿 (1)–(3)](boundary.md)及所列前件。目标是消去普通角频以外的响应。以下不作无穷总量的轨道平均。

## 结论

沿用[变角稿 (1)](transport.md)的全部窗。对 $\sigma v>0$，$\sigma=\pm1$，分成
$$
         2^r\le1+|v|+|y|<2^{r+1},\qquad r=0,1,\ldots .
$$
取 $R_r=2^{r+1}+2$。令 $Z_{\delta,r}^-$ 为[同楔稿 (1)](../boost/notch.md)对 $C_\delta$ 在 $O_{R_r}$ 给出的 $C_\delta-C'_\delta$，$Z_{\delta,r}^+$ 为对 $J_\delta$ 在反楔给出的 $J_\delta-J'_\delta$。令 $r=r(v,y)$。用[变角稿 (3)](transport.md#真空波的换元)的乘子，定义
$$
   \mathcal A_\delta(\nu)=
        \sum_j\int_{v\nu>0} f(B)K_{j,\nu,v}
          \int \vartheta(y) T_j(0,v,y)
              \frac{Z_{\delta,r(v,y)}^{\operatorname{sgn} v}\Omega}
                   {\sqrt\delta}\,dy\,dv .
$$
则对 $|\nu|\ge1$，有固定的 $m$，对每个 $L$，
$$
     \boxed{\quad
       \|\widehat Y_\delta(\nu)-\mathcal A_\delta(\nu)\|
                 \le C_L(1+|\nu|)^{-L}
                         + C\sqrt\delta (1+|\nu|)^m .
           \quad}                                                   \tag{1}
$$
特别若源切线上有非零位置原子谱，必有固定的双代表、各窗及有限的 $K$，使
$$
       \boxed{\quad
       \lim_{R\to\infty}\liminf_{\delta\downarrow0}
          \int_{R<|\nu|<K\log(1/\delta)}
                    \|\mathcal A_\delta(\nu)\|^2\,d\nu>0 .
              \quad}                                                \tag{2}
$$
在 $\mathcal A_\delta$ 中只有应力作用在局域变化后的入射波上。应力真空波先受有界代表差作用的另一种次序已消去。未证明 (2) 不可能。

## 两个次序

取[变角公式 (4)](transport.md#真空波的换元)的 $\sigma=\operatorname{sgn}\nu$。给单点 $(0,v,y)$ 写 $S=T_j(0,v,y)$，$Z=Z_{\delta,r}^\sigma$。由[边界稿的两面图](boundary.md#两面图)，两种符号下均有
$$
         \sigma D_\delta S\Omega= S Z\Omega-Z S\Omega .            \tag{3}
$$
这在高阶能量对偶图中有意义。对 $v<0$ 是左楔 $C_\delta$ 与 $S$ 的对易子取负，$v>0$ 是右楔 $J_\delta$ 与 $S$ 的对易子。由同楔稿，$Z\Omega,Z^*\Omega$ 的任意固定阶图范数至多为 $C (1+|v|+|y|)^2\sqrt\delta$。

给 $K=K_{j,\nu,v}$，取[边界稿 (3)](boundary.md#两面图)的模位移 $s\pi$，其中 $s=-\sigma$。在闭带 $0\le s\theta\le\pi$，$a$ 换作 $e^{i\theta}a$，$b$ 换作 $e^{-i\theta}b$。有
$$
           |\exp(i v e^\ell e^{-i\theta}/a)|
                       =\exp(v e^\ell\sin\theta/a)\le1 .
$$
所以 (3) 第二项可按该稿移动到模边界。对 $\ell$ 分部得到的 $v$ 迅降仍成立，允许代价为 $\nu$ 的固定幂。对 $K$ 在 $\theta=s\pi$ 处的值，改用合并的相位
$$
                   -\nu\ell-v e^\ell/a .
$$
因 $v\nu>0$，相位导数的模在 $p$ 的支撑上至少为 $c(|\nu|+|v|/a)$，更高导数至多为其固定倍数。故对任意 $d,N$，
$$
               \|E^d K_{i s\pi}\|_\infty
                          \le C_{d,N}(1+|\nu|+|v|)^{-N} .           \tag{4}
$$
这里 $K_{i s\pi}$ 的下标表示[边界稿](boundary.md#零平面)中的条带值。对数高斯吸收 $a$ 与 $a^{-1}$ 的所有固定幂，因此 $\theta=s\pi$ 时可将分部所得 $|v|/a$ 换成 $|v|$。参数 $q=\sqrt{k^2+2e^\ell}$ 未随 $a$ 改动，不会在此条带端出现平方根零点。

对 $f(B)K Z S\Omega$，在[边界稿 (3)](boundary.md#两面图)的证明中只需 $K_{i s\pi}$ 的图上盖乘 $\|f(B)e^{-s\pi B}\|$，可直接用 (4)。因此乘 $\delta^{-1/2}$ 后仍可用任意逆幂求和。对 $f(B)K S Z\Omega$，则只用 $K$ 在实轴的图上盖及两面点型，积分绝对收敛，费用可随 $|\nu|$ 多项式增长。由 (3) 得 (1)。由[变角稿 (2)](transport.md#一条能检测原子的频带)，(1) 的第二个误差在一次对数带上的二次范数趋零，第一个误差的高频尾一致可小，故得 (2)。

## 余项的定位

给定任意 $\gamma>0$，在 $\mathcal A_\delta(\nu)$ 中可只保留
$$
             |\nu|^{1-\gamma}\le |v|\le|\nu|^{1+\gamma}
$$
而在 (1) 中仅增加任意逆幂的误差。确实在 $|\nu|^{-\gamma/2}\le a\le|\nu|^{\gamma/2}$ 上，删去区的实轴相位 $-\nu\ell+v e^\ell/a$ 导数模亦至少为 $c(|\nu|+|v|/a)$，可分部。其余 $a$ 由对数高斯获得 $|\nu|$ 的任意逆幂，另以一次对 $v$ 的可积尾界支付积分。故这里只需处理远离原点、同号的真实纵向位置。

不能把 (4) 也用于 $S Z\Omega$。该项移到模边界会给 $Z^* S^\dagger\Omega$，同楔稿的 $\sqrt\delta$ 只控制 $Z^*$ 作用于真空。即使在每个固定 $v$ 上能读出 $Z\Omega/\sqrt\delta$ 的极限模型，也未得到允许上面纵向窗口增长的可和界。
