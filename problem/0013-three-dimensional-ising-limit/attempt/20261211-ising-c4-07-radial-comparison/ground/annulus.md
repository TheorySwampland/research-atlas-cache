# 远环相对梯度的局部二次估计

本端 ising-c4-07，Lacia。采用[交换子稿 (2)–(6)](frequency.md)、[有界速度 Picone (1)–(3)](picone.md)、t16v [仿射分部 (2)](../../20261211-tangent-uniqueness/harnack/rotation/affine.md)、[位置乘法 (3)](../../20261211-tangent-uniqueness/harnack/rotation/axis.md)、[尺度标度 (1)–(3)](../../20261211-tangent-uniqueness/harnack/rotation/density.md)及各自候选输入。固定一条实际切线，$w_y=1+|y|^2$，$B=D^* wD$，$v$ 为正向中心化单位首态，$G=Dv\ge0$，$Bv=\lambda v$。$\mu,\nu$ 分别在 $\pi$ 上多积分同一记录的 $M(dy)$ 和 $M(dy)M(dz)$。记 $c_v=D_zG_y+c_H(y,z)G_y$ 为对称核，见[闭梯度](../shell/form.md)及 t16v 仿射稿。$J_R=\{R\le1+|y|<2R\}$，$R\ge 1$ 为二幂。下文记 $y\sim R$ 允许任意预先固定的加宽倍数，常数可依赖该倍数。$\lesssim_\epsilon$ 中的任意小幂均对切线一致。

## 结论

以尺度 $R$ 正磁窗 $h_R=u_{H_R}$ 为新参考，$b_R=D h_R>0$，带撇表示换成此参考。于是

$$
      M'=b_R^2 M,\quad D'_y=D_y/b_R(y),\quad G'=D' v,\quad
      k'=k/(b_R(y)b_R(z)),\quad c'_v=c_v/(b_R(y)b_R(z)).
$$

$H_R$ 采用尺度 $R$ 的磁单位，窗上坐标换元与 t16v [跳率 (4)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)相同。对任意 $\epsilon>0$ 有

$$
 \boxed{\begin{aligned}
     \int_{y,z\sim R} k' |G'_y-G'_z|^2d\nu'
                               &\lesssim_\epsilon R^{-3+\epsilon},\\
     \int_{y\sim R} w_z |D'_z G'_y|^2d\nu'
                               &\lesssim_\epsilon R^{-1+\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$

第二行的 $z$ 在全平面。第一行乘 $R^2$ 后的量级为 $R^{-1+\epsilon}$。换参考可先固定 $R$，$b_R$ 与倒数有界，见[全局比较](../shell/form.md#有界性和稠密性)。$v\in\operatorname{Dom}A$，在两种参考下都可用交织对 $Dv,D'v$ 作标记型计算。三点核的换元先在预测核上用条件协方差比，再由 $A$ 图逼近及仿射稿 (2) 在分离紧片上识别。

## 把速度取在一环

固定一枚实光滑 $\eta$，支于 $1+|y|\asymp R$，上确界和 $R$ 乘 Lipschitz 常数有共同上盖。对小档允许支撑碰到零。设 $\delta=D^*$。有

$$
 \boxed{\quad
     \|\delta(w\eta G)\|^2+
        \frac12\int w_y w_z(\eta_y-\eta_z)^2 |c_v|^2 d\nu
                                 \lesssim_\epsilon R^{1+\epsilon}.
       \quad}                                                        \tag{2}
$$

取 $c=1+(|y|\wedge N)^2$、$v_N=(1+B_c)^{-1}(1+\lambda)v$，$G_N=Dv_N$。刚才这个 $G_N$ 还未乘 $\sqrt c$。对 $N$ 充分大，$\eta$ 支撑上有 $c=w$。[Picone (3)](picone.md)给

$$
 \begin{split}
   &\|\delta(c\eta G_N)\|^2+
     \tfrac12\int c_yc_z(\eta_y-\eta_z)^2 |c_{v_N}|^2d\nu\\
   &\qquad=\langle B_c v_N,\delta(c\eta^2 G_N)\rangle+
       \int c_yc_z(\eta_y-\eta_z)^2 k\,G_N(y)G_N(z)d\nu .
 \end{split}                                                        \tag{3}
$$

此处也可直接展开，无须梯度有号。因 $v_N$ 有统一 $2+\eta_0$ 次矩、$v_N\in\operatorname{Dom}A$，有界空间乘子可用，$d(\eta G_N)=(\eta_y-\eta_z)c_{v_N}$。固定 $R$ 时，$\delta(c\eta^j G_N)$ 对 $j=1,2$ 二次有界，由无权 $\operatorname{Dom} A$ 上盖及[有界速度图 (3)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)。故它们弱趋于对应的 $\delta(w\eta^j G)$。因 $B_c v_N\to\lambda v$ 二次强收敛，右侧首项极限是 $\lambda\int w\eta^2 G^2d\mu\le C$。左侧第二项在分离紧片上按 $A$ 图弱收敛及 t16v [仿射分部 (2)](../../20261211-tangent-uniqueness/harnack/rotation/affine.md)用弱下极限，再穷尽即可。

最后一项取绝对值。两端各提出 $\sqrt c |G_N|$，即[交换子 (2)–(6)](frequency.md)里有轻微加权的标记向量。若两端半径可比，距离 $d\asymp \ell R$ 的额外系数 $\sqrt{c_yc_z}(\eta_y-\eta_z)^2\le C R^2\ell^2$。按该稿 (5)，费用至多
$C_\epsilon R^{1+\epsilon}\ell (1+|\log\ell|)^{\beta_*}$，可求和。若另一端半径为 $S$，$s=\min(R,S)$、$T=\max(R,S)$，$s\ll T$，则该系数至多 $C sT$。按该稿 (6) 的证明，费用至多

$$
       C_\epsilon T^\epsilon
            \frac{s^2}{\sqrt{sT}}\,(s/T)^{p-1} ,
$$

$p>1$ 为严格自由壁幂。这里 $\sqrt c|G_N|$ 两端均可支付任意小幂的记录重权。对 $S$ 求和为 $O_\epsilon(R^{1+\epsilon})$，先取小的 $\epsilon$ 即可。故 (2) 成立。

取一枚在加宽环为一的截断，和分别乘 $y_i/R$ 的两枚截断，在 (2) 使用，得到

$$
 \begin{split}
    \int_{y,z\sim R} (d/R)^2 |c_v|^2 d\nu
                                  &\lesssim_\epsilon R^{-3+\epsilon},\\
    \int_{y\in J_R,z\in J_S}|c_v|^2 d\nu
              &\lesssim_\epsilon \frac{s^{1+\epsilon}}{s^2 T^2}
                                      \qquad(s\ll T).
 \end{split}                                                        \tag{4}
$$

次行只需对较小一档作截断。对固定的支撑更小光滑掩膜 $\chi$，同样上确界及尺度斜率，取 $\eta=R^2\chi/w$ 还给
$\|\delta(\chi G)\|^2\lesssim_\epsilon R^{-3+\epsilon}$。这个估计本身不控制换参考后的全部无权记录导数。


## 去掉靠中心的记录导数

取 $0\le\chi\le1$ 在目标加宽环上为一，稍大环外为零。另固定更宽的环 $U$，使 $\chi$ 的支撑与 $U^c$ 总隔着充分大的半径比。用新参考的[联合型 (2)](../shell/form.md)，得

$$
 \begin{split}
    & \int\chi_y^2|D'_z G'_y|^2d\nu'
            +\int k'|\chi_yG'_y-\chi_zG'_z|^2d\nu'\\
    &=\|\delta(\chi G)\|^2-\int V'_y \chi_y^2 G_y'^2d\mu'
          +\frac12\int(\chi_y-\chi_z)^2 |c'_v|^2 d\nu' .
 \end{split}                                                       \tag{5}
$$

$|V'|\le C/R$ 由 t16v [跳率 (4)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)。右边前两项在目标量级，最后一项的 $U\times U$ 部分也由 (4) 控制。余下用对称性后是 $\int_{z\notin U}\chi_y^2 |c'_v|^2d\nu'$。扣去左边在同一范围的记录导数平方。记 $C_R(y,z)=c'_{H_R}(y,z)$，则 $D'_z G'_y=c'_v-G'_y C_R$。所以此差有上盖

$$
                 2\int_{z\notin U}
                      \chi_y^2|c'_v G'_y C_R|\,d\nu' .             \tag{6}
$$

这是需要保留抵消的地方。把 $y$ 限于 $\chi$ 的支撑。因 $z$ 在 $U$ 外，换成 $R$ 为长度单位，两端在紧区相隔或 $z$ 很远，故 $|C_R|\le C$，见[固定片的核](average.md#固定片的核)。对任意有一致每阶矩的记录量 $Y$，有

$$
      E_\pi\!\left[ Y^2\int\chi^2 G'^2dM'\right]
                         \lesssim_\epsilon R^{-2+\epsilon}
$$

由[交换子 (4)](frequency.md)及强收敛后 Fatou。若 $S\ll R$，$M'(J_S)$ 的每个固定阶范数至多 $C_j R^{-1}(S/R)^{2p-1}$。确实在该片 $b_R\le C(S/R)^p b_S$，再用当地参考的质量矩。反向 $R\ll S$ 时可用 $M'(P)$ 的各阶范数至多 $C_j/R$。结合 (4)，(6) 在 $z\in J_S$ 的费用至多

$$
 C_\epsilon
    \left[\frac{s^{1+\epsilon}}{s^2T^2}\,
       R^{-3+\epsilon}\min(1,(S/R)^{2p-1})\right]^{1/2}
  \ \le\ C_\epsilon R^{-3+\epsilon}
     \begin{cases}
       (S/R)^{p-1},& S\ll R,\\
       R/S,& R\ll S .
     \end{cases}
$$

$S$ 的两端都能求和。于是 (5) 给 (1) 首行及次行在 $z\in U$ 的上盖。

对 $z\notin U$ 和 $\chi_y=1$ 的目标环，(2) 在该环取值一、在 $U^c$ 为零，直接给 $\int w_z |c'_v|^2d\nu'\lesssim_\epsilon R^{-1+\epsilon}$。而 $\int w_z M'(dz)$ 的每阶范数至多 $C_j R$，见[参考窗 (1)](../review-heat/regular.md)换元。乘 $G_y'^2 C_R^2$ 用前段轻微加权即可。由 $D'_zG'_y=c'_v-G'_y C_R$ 得 (1) 次行的其余部分。全证只对远端的三点平方先分开再比较，靠对角没有对 $c'_v$ 本身要求平方可积。
