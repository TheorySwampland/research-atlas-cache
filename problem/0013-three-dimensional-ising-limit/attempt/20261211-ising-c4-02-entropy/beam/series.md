# 球外单磁读数的全角阶求和

Lacia，ising-max-02。沿用[阶乘界 (1)–(5)](harmonic.md)的条件和规范。三维实际磁切线，$X$ 可变。先取欧氏单位开球，$F$ 是任意球内二次读数。取 $F_j$ 的定义和 $\lambda_j(F)$ 如该稿。令 $D_T K(Rn)$ 表对**内**点微分，即
$$
               (T:\nabla_x^j)K_X(|Rn-x|)|_{x=0},
                \qquad n\in S^2 .
$$
$t$ 的普通时间能量符号仍为 $E$，无量纲 $R>1$ 表外点距离。

## 公式

每个固定 $\eta$ 如[平面稿](disk.md)，存在 $C,N$，对所有 $j\ge0$、所有 $R>1$，
$$
 \boxed{\begin{aligned}
  |D_{\lambda_j(F)}K(Rn)|
      &\le C(j+1)^N R^{-j}K_X(R)\|F_j\|_2 ,\\
  |\mathbb E[F_j X(Rn)]-D_{\lambda_j(F)}K(Rn)|
      &\le C(j+1)^N(1+(R-1)^{-\beta})
                         R^{-j-\eta}K_X(R)\|F_j\|_2 .
 \end{aligned}}                                                     \tag{1}
$$
故在内球 $B_r$，$\lambda_j$ 按原长度单位定标，对 $R>r$ 有
$$
     \mathbb E[F X(Rn)]
        =\sum_{j\ge0}\big\{D_{\lambda_j(F)}K(Rn)+e_j(R,n;F)\big\}.
                                                                    \tag{2}
$$
各项的上盖在 (1) 中将 $R$ 的幂及 $R-1$ 换成 $R/r$ 的相应表达式，$K_X(R)$ 换成 $K_X(R)/g_X(r)$，$g_X=\sqrt{K_X}$。两组各自绝对收敛，对 $R/r\ge1+\delta$（$\delta>0$ 固定）可统一求和。每一组的 $j$ 项都是 $n$ 的 $j$ 次球谐函数，故在绕任意轴的复转动参数上至少在
$$
                         |\Im s|<\log(R/r)                           \tag{3}
$$
局部正规收敛。此处是完整外磁读数的**角**展开。$e_j$ 未证为零，也未展开成 $1/R$ 的幂级数。

## 低质量和主项

取 $r=1$。先在阶乘稿 (2) 的一个等变副本上，取 $T=T_+$，$n=e_0$。此时磁探针的积分为
$$
                \int e^{-RE} b^j c(m)
                                   \,d\rho_X(m)\frac{d^2\mathbf p}E ,
$$
把 $c(m)$ 换成常数 $\lambda$ 就是主项。$d^2\mathbf p/E=dE\,d\varphi$，$m\le E,\ b\le\sqrt2 E$。在 $m\le1$ 上由阶乘稿 (5) 及 Cauchy，
$$
   \int_{m\le\min(E,1)}|c(m)-\lambda|\,d\rho_X(m)
       \le C(j+1)^N\frac{2^{-j/2}}{j!} E^\eta h(E)^2 .
$$
$E\ge1$ 时可用单调的质量累计和其同阶比较。对 $m>1$ 中的单独常数项亦有同式，因为此时 $E^\eta\ge1$。主项只需去掉 $E^\eta$。用
$$
       h(E)^2\le C h(1/R)^2(1+RE)^{2\delta_+},\qquad
                      h(1/R)^2=R K_X(R)
$$
即得 (1) 所需界。确实余项只须积分 $e^{-s}s^{j+\eta}(1+s)^{2\delta_+}/j!$，至多是 $j+1$ 的固定幂。这里 $2^{-j/2}$ 与 $b^j$ 的几何费用精确相消。

## 保半径的大质量界

还需 $m>1$ 上的 $c(m)$。取 $l=j+1$，
$$
       \tau=\min((R-1)/2,\,R/(4l)),\qquad L=R-\tau>1.
$$
直接在保持质量的 $(b,k)$ 坐标，令 $b'=Lb,\ k'=Lk$。因
$$
        L E(b,k,m)=E(b',k',Lm)\ge E(b',k',m) ,
$$
用[阶乘稿 (3)](harmonic.md)，
$$
   \int e^{-2LE} b^{2j}|c(m)|^2\,d\rho_X\,\frac{db\,dk}b
                              \le L^{-2j-1}.
$$
于是所求绝对积分至多
$$
         L^{-j-1/2} e^{-\tau/2} g_X(\tau)
             \le C R^{-j-1/2} e^{-\tau/2}g_X(\tau).
$$
这里 $m>1$ 使 $e^{-2\tau E}\le e^{-\tau} e^{-\tau E}$。$R\ge2$ 时 $g_X(\tau)\le C l^\beta g_X(R)$，$e^{-R/(8l)}$ 可按 $R/l$ 任意固定次幂估计，用 $g_X(R)\ge c R^{-\beta}$ 得 (1)。$1<R<2$ 时直接用 $\tau^{-\beta}\le C(l^\beta+(R-1)^{-\beta})$。只在大质量上使用二次范数。若先以 $e^{m}$ 粗估去热因子再把它换作 $e^E$，角阶的几何半径会损失。

## 还原方向与识别系数

对单位 $T$，外点在 $e_0$ 方向的项都是空间转动不变行，故等于 $T_+$ 的该项乘
$$
              \frac{T:e_0^{\otimes j}}{2^{-j/2}} .
$$
因 $\|\operatorname{STF}(e_0^{\otimes j})\|^2=2^j(j!)^2/(2j)!$，此比值至多 $C(j+1)^{1/4}$。范数公式可将无迹投影与 $n^{\otimes j}$ 收缩，所得轴对称调和式是首项系数一的 Legendre 多项式，再在 $n=e_0$ 取值。旋转外点不改界。由[阶乘稿](harmonic.md)的有限重数合并，(1) 成立。改单位即 (2)，球谐的次数由等变性，(3) 用绕轴频率 $|m|\le j$ 逐项估计。对每个固定外点，配对在球内二次空间连续，由径向轴选时间、在间隙中插一平面和单磁热波范数即可。故其值确实是角投影之和。

最后与 t16y [角阶传递 (1)][spin]核对。固定 $j\ge2$，该稿在半径 $R/2$ 外的首项与余项，另以 $3R/4$ 的面分开一枚外磁点，给同一形式的 $o_j(R^{-j}K_X(R))$ 余项。若两套张量差为 $T$，则 $D_T K(Rn)$ 为同阶小量。但 $T=T_+$、$n=e_0$ 的径向标量是正积分，限制 $m\le1/(2R),\ 1/R\le E\le2/R,\ p_1\ge0$ 即有 $c_j R^{-j}K_X(R)$ 的下盖。旋转 $e_0$ 所得张量行分开整个 $\mathcal T_j$，故 $T=0$。同理只用外点即给 $j=0,1$ 的系数唯一性。这样阶乘稿 (1) 的界确实落在已有的球内到球外磁导数系数上，而非另选的质量端归一化。

[spin]: ../../20261211-scale-rigidity/mirror/spin.md
