# 一个指定的振子向量与二次长度的零质量方程

Lacia，ising-max-02。任一题定实际切线，增广网奇正质量内部空间，$H=M^2,\ Q=\Lambda^2$。采用[全自旋首项 (1)](uniform.md)（2442d899）、[两端唯一方向](liouville.md)、[热传递 (1)–(4)](evolution.md)、[复热圆盘 (1)](disk.md)（8e04b98f）及所列候选前提。另用[真实长度双交换](../critical/radial.md)和[磁点消去](jet.md)。以下没有先验二点幂律。记 $c(v)=\langle Z,v\rangle$，$\Phi$ 为磁点，均按两端稿的相容向量读，$E_u=\mathbf1_{M\le u}$，$L_r=\mathbf1_{\Lambda\le r}$。

## 判据

对 $s>0$ 按型和置
$$
       T_s=(s^{-2}H+s^2 Q)/2,\qquad V_s=e^{-s^2Q/2}Z .
$$
令 $\mathscr W$ 为所有有限长度、在每阶 $H$ 算子域的波。无需要求它们有有限静止自旋。下列条件等价。

* 该条实际切线整场伸缩协变。
* 对某个 $s>0$，$V_s$ 是 $T_s$ 的本征向量。无需指定本征值，亦无需假设基态单重。
* 对某个常数 $\lambda$，有
  $$
           c(QH v)=-4\lambda c(v)
           \qquad(v\in\mathscr W).                                \tag{1}
  $$
* 仅有以下零式，
  $$
           \boxed{\qquad c(QH^2 v)=0\qquad(v\in\mathscr W).\qquad}  \tag{2}
  $$

取等时 $\lambda$ 为磁维数减半，$T_s V_s=\lambda V_s$ 对全部 $s>0$ 成立。式 (2) 可写为 $H^2 QZ=0$ 的局部测试版本，测试包含零端，不只在长度开轴上。它没有要求 $H^2 Q$ 在全部向量上定义。

## 局部计算与域

取 $Z_u=E_u\Phi/\|E_u\Phi\|^2$。在每个固定有限长度带上 $Z_u\to Z$，$\|H Z_u\|\le u^2/\|E_u\Phi\|\to0$。由真实长度双交换，每个光滑紧支于闭半轴的 $f$ 都有
$$
        f(Q)Z\in\operatorname{Dom}M,\qquad
        \|M f(Q) Z\|^2=4\|\Lambda f'(Q) Z\|^2 .                     \tag{3}
$$
先对 $Z_u-Z_{u'}$ 用热传递稿 (4) 的证明，再用闭性。函数及导数有指数衰减时相同，在固定负指数权下的收敛用两端稿 (2)。若 $w$ 为有限长度的一阶图向量，紧支 $f$ 在该带附近为一，$\langle M f(Q)Z,Mw\rangle=0$，由配对 $H Z_u$ 和质量局域性。这里质量局域性是长度支撑相离时的一阶型为零，由余弦传播在时间零取二阶差商得到。

对有限长度一阶图测试 $w$ 定义局部型泛函
$$
        B(w)=\langle M f(Q) Q Z, M w\rangle
$$
其中 $f$ 如上，和 $w$ 支撑留一丝余量。它独立于 $f$，在每个固定带上的质量图连续。在 $\mathscr W$ 上 $B(w)=c(QH w)$，因 $H$ 不扩大已有长度支撑，由余弦的二阶差商。$\mathscr W$ 在每一有限长度图带留任意余量后图稠密，乘 $\chi(\epsilon M)$ 即可，$\chi(0)=1$，偶 Schwartz 且时间宽度一。故 (1) 亦决定 $B$ 在这些图上的作用。

对 $a>0$ 和上述 $w$ 有
$$
    \langle M e^{-aQ} Z,Mw\rangle
            =-a B(e^{-aQ}w)-4a^2\langle Qe^{-aQ} Z,w\rangle .
                                                                    \tag{4}
$$
证明。局部取有界的 $q=Q$ 截断，令 $[H,q]=C$，型上 $[C,q]=-8Q$ 于所用带。对 $e^{-a q}$ 用乘积式，
$H e^{-a q}=e^{-a q}(H-aC-4a^2 Q)$ 于局部测试成立。这由双交换式迭代多项式，再用质量图上有界乘子的指数级数给出。应用在截断 $Z$ 上，$HZ=0$ 和 $CZ=HQ Z$ 都按局部型读。得到 (4)，并未把支撑的锐截断当作图乘子。

## 从单尺度到全部尺度

取 $a=s^2/2$，(4) 表明 $T_s V_s=\lambda V_s$ 在有限长度图上恰给
$$
          B(e^{-aQ}w)=-4\lambda c(e^{-aQ}w).
$$
在固定有限长度带可逆乘 $e^{-aQ}$，因此得到 (1)。反向用 (1) 的图延拓及 (4)，即得所有 $s$ 的本征式。有限长度一阶图向量在 $\operatorname{Dom} M\cap\operatorname{Dom}\Lambda$ 稠密，用大长度光滑窗截断，质量一阶图用[磁预解方程 (3) 前后](jet.md#点源图和方程)。$V_s$ 在此型域，因此由型本征式也得到算子域。

(1) 立即给 (2)。反向取 (2)，对 $v\in\mathscr W$，$B(\cos(tM)v)$ 二阶导数为零，因有界时间内支撑有界，图导数合法，且 $H\cos(tM)v\in\mathscr W$。该函数偶故恒定。于是每个 $R>0$，
$$
               B(\chi(RM)v)=B(v).
$$
若 $c(v)=0$，$L_r v=v$ 且 $R>2r$，按[两端 (1)](liouville.md)用于乘子 $m^2\chi(m)$，
$$
 \begin{aligned}
    |B(v)|&\le (R+r)^2\|L_{R+r}Z\|\,\|H\chi(RM)v\|\\
      &\le C (r/R)^\eta\,\|v\|/h(1/r).
 \end{aligned}
$$
送 $R\to\infty$ 得零，故 $B$ 是 $c$ 的固定倍数。$c$ 在此域非零，可用 $J_X\chi$。这样由 (2) 恢复 (1)，没有要求 $B$ 先有普通范数。$\lambda$ 实且正，因相应的 $T_s$ 非负、无零核，$V_s\ne0$。

## 由热方程识别磁点

已知 (1)，则 $H e^{-aQ} Z=4a(\lambda-aQ)e^{-aQ} Z$，由 (4) 在质量图上延拓。故普通向量
$$
            Y_t=t^{-\lambda}e^{-Q/(4t)} Z,\qquad t>0,
$$
满足 $\partial_tY_t=-H Y_t$，在任意两正时间间 $Y_{t+b}=e^{-bH}Y_t$。再用 (3) 或 $V_s$ 的本征式，$\lambda=s^2\|\Lambda V_s\|^2/\|V_s\|^2$，故热传递稿 (4) 给
$$
          \|V_s\|^2=C s^{-2\lambda},\qquad
          \|L_r Z\|^2=C r^{2\lambda}/\Gamma(1+\lambda) .
$$
后一式由 Laplace 唯一性。与统一首项两端幂比较有 $\delta_-\le\lambda\le\delta_+$，$h(1/r)\asymp r^{-\lambda}$。

$Y_t\to C\,4^\lambda\Phi$ 在共同有限质量段的普通范数中成立。确实 $c(Y_t)=C\,4^\lambda$，且[两端 (6)](liouville.md)用 $u=t^{-1/2}$ 给乘 $t^{-\lambda}$ 后的低带误差 $O_B(t^{\eta/2})$ 于 $M\le B$。因此先把热等式投到任意有限质量带，再令初时趋零，得
$$
          e^{-tH}\Phi=(C\,4^\lambda)^{-1}Y_t\qquad(t>0).
$$
代入热圆盘得到 $F_t(w)=(1-w)^{-\lambda}W_s$。由范数算 $n(t)$ 是纯幂，从而圆盘等号给整场固定。反向由[热角稿 (1) 后](angle.md#只看低质量传到长度的首系数)同一热公式，对时间求导即可。对每条实际切线若均满足任何一项，则接[全格距和混合矩](family.md#全格距混合矩及正归一化)。未由 (3) 的一阶能量等号单独证明 (1) 或 (2)。
