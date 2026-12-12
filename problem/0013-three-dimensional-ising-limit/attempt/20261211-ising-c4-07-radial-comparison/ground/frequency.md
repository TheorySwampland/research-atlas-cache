# 首态的物理时间导数在二次时钟中的高谱尾

本端 ising-c4-07，Lacia。采用[变速斜率](slope.md)及其候选输入，另用 t16v [标记跳率 (1)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)和[二次位置共同图 (1)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)中封顶也一致的估计。沿用该稿完整有限能域。$A=D^*D$ 是物理时间生成元，$B=D^*wD$，$w_y=1+|y|^2$，$Bv=\lambda v$ 是中心化单位首态，$a=\langle v,Av\rangle$。以下目标是

$$
                  (B-\lambda)b=2b,\qquad b=(A-a)v .
$$

这要求 $b$ 在 $B$ 的算子域内。先给出低于半阶的图上盖，不要求所示等式成立。

## 结论

记 $\beta_*<1/2$ 为 [05 小片 (3)](../../20261211-ising-c4-05/evolution/cell.md)的对数指数。对 $E\ge2$ 有

$$
 \boxed{\qquad
        \|\mathbf1_{[E,2E]}(B)b\|
                  \le C E^{-1/2}(1+\log E)^{1+\beta_*}.
        \qquad}                                                    \tag{1}
$$

常数一致于实际切线。因此 $\|(1+B)^{1/2-\epsilon} b\|\le C_\epsilon$ 对任意 $\epsilon>0$ 成立。也可将 $v$ 换为任何有界谱段的单位本征向量，常数依赖谱段，使用[高矩 (1)](power.md)。本式不在 $\epsilon=0$ 求和。

## 变速对易子

取 $f$ 是 $[E,2E]$ 谱段的任一实单位向量。令 $c_y=1+(|y|\wedge N)^2$，$B_c=D^*cD$，$N\ge1$，写

$$
   f_N=(1+B_c)^{-1}(1+B)f,\quad v_N=(1+B_c)^{-1}(1+\lambda)v,
       \qquad F=\sqrt c D f_N,\quad G=\sqrt c D v_N .
$$

无权联合标记型记为 $\mathfrak h$。由[二次共同图 (1) 的封顶证明](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)，

$$
  \|A f_N\|+\sqrt{\mathfrak h(F)}\le C E,\qquad
  \|A v_N\|+\sqrt{\mathfrak h(G)}\le C.
$$

且 $f_N\to f$、$B_c f_N\to B f$ 于二次范数，$v_N$ 一样，由递增型收敛。故对于给定的 $E,f$，可限于充分大的 $N$，使

$$
         \|F\|_{2,\mu}\le C\sqrt E,\qquad \|G\|_{2,\mu}\le C .      \tag{2}
$$

根据无权[联合闭型 (2)](../shell/form.md)，用 $d Df_N=d Dv_N=0$，有

$$
 \begin{aligned}
 I_N&=\langle B_c f_N,A v_N\rangle-\langle A f_N,B_c v_N\rangle\\
    &=\int k(y,z)\,
              \frac{c_z-c_y}{\sqrt{c_yc_z}}\,
                (F_y G_z-F_z G_y)\,d\nu ,
      \qquad d\nu=\pi(d\xi) M(dy)M(dz).                            \tag{3}
 \end{aligned}
$$

确实先写成 $\mathfrak h(c D f_N,D v_N)-\mathfrak h(D f_N,c D v_N)$，乘子合法性只需固定 $N$ 的[有界乘法](../../20261211-tangent-uniqueness/harnack/rotation/axis.md)。记录梯度与势直接相消，跳差展开后合并成 (3)。由 $A f_N,A v_N$ 有界和闭性，分别弱趋 $Af,Av$，故 $I_N\to\langle(B-\lambda)f,Av\rangle$。

## 逐面质量的轻微加权

写 $R,S$ 为至少一的二幂，$J_R=\{R\le1+|y|<2R\}$。若 $Y$ 是非负面记录量，有统一的每阶有限矩，则对任意 $\delta>0$，

$$
              E_\pi\!\left[Y^2\int_{J_R} |G|^2dM\right]
                                             \le C_\delta R^\delta .
                                                                    \tag{4}
$$

上盖允许 $Y$ 依赖 $R,N$。给出不需全域带权高矩的证明。$v_N$ 有统一 $2+\eta$ 次矩，因 $v$ 有且预解式保 Markov 性。取任意 $0<d<1/2$，如[物理梯度 (1)](slope.md)近似 $Dv_N$ 为 $D e^{-dA}(v_N\text{ 截到 }[-d^{-L},d^{-L}])$，无权二次误差至多 $C\sqrt d$，$L$ 固定充分大。该近似在 $J_R$ 上有上界 $C(R/d)^{C_0}$，只需在[谱窗 (4)](window.md)将几何小参数减为 $d/(2R)$，并用物理正时间的压缩性。对误差按二幂阈求和得某个 $\eta'>0$ 满足

$$
       \int_{J_R}|G|^{2+\eta'}d\mu\le C R^{C_1} ,
$$

因 $\sqrt c\le C R$。与 (2) 插值得指数略大于二时的任意小幂，再对 $Y^2$ 作 Hölder。$M$ 的总质量有各阶矩，故证 (4)。

## 距离小于逆能量的部分

令 $d=|y-z|$，$\omega=(c_z-c_y)/\sqrt{c_yc_z}$。有 $|\omega|\le2d$。对 $U=F,G$，由[标记跳率 (1)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)按二幂距离档求和得

$$
   \int_{d\le1/E} k\,\omega^2 |U_z|^2 d\nu
      \le C\left(E^{-2}\mathfrak h(U)+E^{-1}\|U\|_{2,\mu}^2\right) .
$$

在 (3) 写 $F_y G_z-F_zG_y=(F_y-F_z)G_z-F_z(G_y-G_z)$。两份未乘 $\omega$ 的跳差平方积分依次为 $O(E^2),O(1)$，因为无权势有界。上式给另两份平方积分依次为 $O(E^{-1}),O(1)$。用 Cauchy 得小距离总费用 $O(\sqrt E)$。

## 其余距离

先取 $y\in J_R,z\in J_S$，两半径相差至多固定倍，$d>1/E$。在 $d\asymp \ell R$ 的档上，$1/(C E R)\le\ell\le C$，有 $|\omega|\le C\ell$。若 $R$ 远大于 $N$，此项为零。否则以 $R$ 为单位，在该档的核 $|\omega| k$ 对 $M$ 的两侧行和均至多

$$
           C R^{-1} Y_R(1+|\log\ell|)^{\beta_*},                    \tag{5}
$$

$Y_R$ 有各阶统一矩。确实用[远端比较 (4)–(5)](../review-heat/majorant.md)改为高度 $R$ 的参考，质量多出的 $a_R^2$ 与核的 $a_R^{-2}$ 抵消，同一档两端都可如此比较。尺度换元的质量还付 $R^{-1}$。在新单位下用 05 小片 (1)、(3)，$\ell$ 档的 $k$ 行和至多 $C Y_R(1+|\log\ell|)^{\beta_*}/\ell$，乘上 $\omega$ 即证。若 $\ell$ 有固定正下盖，用同稿的紧区分离界及质量总矩即可。

逐面作 Schur，再用 (2)、(4) 得此档费用至多 $C_\delta R^{-1+\delta}\sqrt E(1+|\log\ell|)^{\beta_*}$。先求和 $\ell$ 再求和 $R$，得 $C\sqrt E(1+\log E)^{1+\beta_*}$。

若 $R\ge8S$，则 $|\omega|\le C R/S$。由同一[远端比较 (4)–(5)](../review-heat/majorant.md)，

$$
      \sup_{J_R\times J_S} |\omega|k\,\sqrt{M(J_R)M(J_S)}
           \le C\sqrt{Y_RY_S}\frac{(S/R)^{p-1}}{\sqrt{R S}},
                       \qquad p>1 .                                \tag{6}
$$

确实 $k\lesssim a_S^{-2}$，$M(J_T)\le C a_T^2 Y_T/T$ 对 $T=R,S$，$a_R/a_S\le C(S/R)^p$。两端 $F,G$ 的逐面二次范数乘上 (6)，再在记录上作 Cauchy，用 (4) 支付 $C_\delta R^\delta$。这两档的总和为 $O(\sqrt E)$。相反次序同样。

故 $|I_N|\le C\sqrt E(1+\log E)^{1+\beta_*}$，送 $N\to\infty$，在 $[E,2E]$ 中取上确界，$E\ge 2\lambda$ 时除以 $E/2$ 即证 (1)。其余 $E$ 用 $\|Av\|\le C$。
