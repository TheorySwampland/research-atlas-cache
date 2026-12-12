# 单磁预解波上的光面应力迹

本端 ising-c2-08，Lacia。固定[入口](../ATTEMPT.md)的原模型、正归一化与 C 的量词。以下先取任一实际磁切线 $X$，按 $K_X(1)=1$ 归一，无须先取不变平均。采用 t16w 的[磁质量支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[线段公式 (1)](../../20261211-conformal-locality/light/single.md)、[一阶调和矩 (1)–(4)](../../20261211-conformal-locality/escape/length/average.md)和[有序光面迹 (2)、(7)](../charge/flux.md)的共同候选上游。单磁波在翻号**奇**空间。此处只用磁场所见的截锥长度，$Q=b(Y^2+\Lambda^2)$。在直接由 $Q$ 定义二阶型时，下面的预解公式不需先把 $\Lambda^2$ 写成有界剖面的二阶矩。

## 式子与量词

用 $H=\mathsf M^2$，$m$ 表质量。取单磁等距 $J_X:L^2(d\rho_X)\to\mathcal K_X$，$H J_X=J_X m^2$，其中 $K_X(r)=2\pi r^{-1}\int e^{-rm}\,d\rho_X$。记
$$
  f_q(m)=\frac1{m^2+q},\qquad
  g_{q,r}=f_q f_r,\qquad
  z_{q,r,\delta}=J_X(e^{-\delta m^2}g_{q,r})
                             \qquad(q,r,\delta>0).
$$
置
$$
 \begin{aligned}
   \mathcal J_X(z,z)&=
      2\Re\langle\Lambda H^2 z,\Lambda z\rangle
                 -2\|\Lambda H z\|^2+8\|\mathsf M z\|^2,\\
   j_X(q,r)&=\lim_{\delta\downarrow0}
                        \mathcal J_X(z_{q,r,\delta},z_{q,r,\delta}).
 \end{aligned}
$$
则极限存在，且
$$
 \boxed{\quad
   j_X(q,r)=2\left(\int f_q'(m) f_r'(m)\,d\rho_X
           -\Re\langle\Lambda J_X f_q,\Lambda J_X f_r\rangle\right).
 \quad}                                                             \tag{1}
$$
撇号是质量微分。物理坐标取 $2du\,dv-dy^2$，如在[有序压力](../charge/flux.md)中，$\mathcal J_X$ 在任意单位外部正紧 $b$、紧 $k$ 光滑窗上是 $8b\mathcal P$ 的配对。这一读法只用 $\sqrt Q$ 图公式和 $2ba=H+k^2$，对奇扇区同样成立。若只在有限中心窗上建立了整份有序压力，物理读法在对应中心积分中用，(1) 仍是逐切线的截锥型式。

令 $\widetilde L_X$ 如 t16w [一阶调和矩](../../20261211-conformal-locality/escape/length/average.md)，则
$$
 \boxed{\quad
     \widetilde L_X(s)=\frac{\sqrt\pi}{8}
                   \int_0^\infty q^{5/2}e^{-qs^2/4}j_X(q,q)\,dq
                              \qquad(s>0).
       \quad}                                                       \tag{2}
$$
因此以下任一条件均足以推出**完整 Comparator C**，保留该稿全部上游。

* 对每枚实际切线，(2) 右侧在 $s=1$ 时非正。
* 对每枚实际切线，仅要求 $j_X(1,1)\le0$。

特别，若 C 失败，在上述候选前提下必有一枚实际切线在固定参数 $(1,1)$ 上给出严格正的正则化压力。未证明这个符号不可能。这里没有要求所有角向量或任意动量上的压力都有符号。

## 正则化的两端

由所引磁质量上盖，$\rho_X([0,T])\le c(T^{2\delta_-}+T^{2\delta_+})$，$0<\delta_-\le\delta_+<1/4$。若 $u_a=e^{-am^2}$，则
$$
   \|J_Xu_a\|\le c(a^{-\delta_-/2}+a^{-\delta_+/2}),\qquad
   \|\Lambda J_Xu_a\|+\|u_a'\|_{L^2(\rho_X)}
      \le c(a^{(1-\delta_-)/2}+a^{(1-\delta_+)/2}).
$$
特别 $\|\Lambda J_Xu_\delta\|\to0$，虽然不能把 $J_X1$ 当作普通向量。由 $f_q=\int_0^\infty e^{-qa}u_a\,da$ 和二重积分给出的 $g_{q,r}$，它们在 $J_X$ 的长度图内及质量一阶微分图内存在。先乘 $u_\delta$ 再送 $\delta\to0$ 在这些图内收敛，因只需将 $u_a$ 换成 $u_{a+\delta}$，小 $a$ 用上界支配。$m g_{q,r}$ 在磁质量空间平方可积，亦允许此截断。所有固定正 $\delta$ 的波对质量任意次幂仍在长度图中。

写 $z=z_{q,r,\delta}$。质量变量上的两个代数式为
$$
  H^2 z=J_X u_\delta-(q+r)H z-qr z,\qquad
        (H+r)z=J_X(u_\delta f_q),\quad
        (H+q)z=J_X(u_\delta f_r).
$$
代入压力，得到
$$
 \begin{aligned}
   \mathcal J_X(z,z)
      &=2\Re\langle\Lambda J_X u_\delta,\Lambda z\rangle
       -2\Re\langle\Lambda J_X(u_\delta f_q),\Lambda J_X(u_\delta f_r)\rangle
              +8\int m^2 u_\delta^2 g_{q,r}^2\,d\rho_X .
 \end{aligned}
$$
首项趋零，$f_q'f_r'=4m^2g_{q,r}^2$，故得 (1)。此计算也说明不能在 $\delta=0$ 处直接要求 $H^2 J_X g_{q,r}$ 是 Hilbert 向量。

## 平均和单个参数

记 $\mathfrak d_X$ 为磁质量导数型减物理长度型，$D_X(a,b)=\mathfrak d_X(u_a,u_b)$。按所引一阶调和矩稿的积分，
$$
   \widetilde L_X(s)=\frac{\sqrt\pi\,\Gamma(7/2)}4
         \iint_{(0,\infty)^2}\frac{D_X(a,b)}{(a+b+s^2/4)^{7/2}}\,da\,db .
$$
将分母作 Laplace 分解。上节的界及 Cauchy 允许绝对换序。具体当 $q\downarrow0$ 时，内层两份长度图半范数积分至多 $c q^{-(3-\delta_-)/2}$ 的平方，乘 $q^{5/2}$ 后至多 $c q^{-1/2+\delta_-}$。无穷端由指数因子控制。两槽各自的热波积分就是 $f_q$，结合 (1) 得 (2)。

最后令 $X_t=X(t\,\cdot)/\sqrt{K_X(t)}$，$t>0$。质量坐标乘 $t$，内部长度除以 $t$，磁质量测度按 $d\rho_{X_t}(tm)=d\rho_X(m)/(tK_X(t))$ 搬运。前两项来自磁网在坐标变换下的酉识别及截锥模差，最后一项直接由磁二点公式。因 $f_1(tm)=t^{-2} f_{t^{-2}}(m)$，两份型同乘 $t^{-6}$，故
$$
                  j_{X_t}(1,1)=\frac{j_X(t^{-2},t^{-2})}
                                              {t^7 K_X(t)} .        \tag{3}
$$
实际切线集对全部正倍率封闭。于是单个参数在每枚切线上的非正性给出所有 $q>0$ 的同一非正性，由 (2) 得第一条充分条件。所引调和矩稿还给出回归平均的版本，在该版本中应使用 (2) 的整份加权积分，不把平均测度暗换成伸缩不变概率。
