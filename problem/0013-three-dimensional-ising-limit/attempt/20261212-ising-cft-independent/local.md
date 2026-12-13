# 双侧温度窗中的局部去接线

给 $B<\infty$。在指定图表内部保留完整三维近邻格，允许逐键
$$
                |J_e-\beta_c|\le B/\mathcal T_R,
                  \qquad\mathcal T_R=R^3p_R .
 \tag{1}
$$
外图任意零场铁磁，只经图表外圈接出。采用[真实升温下界](mass.md)、[滑动幂](input.md)和 t16v [真实温度窗 (1)](../20261211-tangent-uniqueness/scale/thermal-window.md)的全正臂上盖。$B$ 固定，$R$ 大。以下不使用已改温格上的热秩一。

在 $B_{Lr}(z)$ 是上述完整图表且 $Lr\le R$ 时，有常数 $L,C$ 使对任意图表外的 $x$，
$$
 \boxed{\quad
    Q(x,i)\asymp Q(x,z)\quad(i\in B_r(z)),\qquad
    m_{B_r(z)}(x)\le C Q(x,z)/g_r .
        \quad}
 \tag{2}
$$
$Q$ 为该宿主的零场二点，$m_W$ 为将 $W$ 全钉正后的磁化。允许 $Q(x,z)=0$。结论也允许将两处互有缓冲的盒分别接线，二点上盖为原两中心二点除以相应 $g_r$ 因子再乘常数。与[内盒 (1)](interior.md)相比，困难是不能把已增键的小目标直接由临界图上盖。

## 图表内二点

对 $s\le R$，(1) 的全正臂在半径 $s$ 至多为 $C_B g_s$。先按[热幂](input.md)用 $s\le c_B R$，其余半径由内盒缩小至 $c_B R$。所以 $B_{Lr}$ 的固定内区二点在距离 $s$ 处有 $C_B q_s$ 上界，给定两个互离的半径 $c s$ 小盒外部即可。下界在充分靠内的区域用齐次 $\beta_c-B/\mathcal T_R$ 作比较，再删去大盒外域。无限格下盖见[质量稿 (1)](mass.md)。删域误差至多为大盒全正臂的平方，如[内盒稿](interior.md#零场的任意外图)，故只需外缓冲对 $s$ 的比值足够大。所有这些上、下界保持临界滑动幂的同一 $q_s$。

据此，[内盒稿 (2)](interior.md)的双访证明及分隔估计给 (2) 的 Harnack 部分，完全不需要先去接线。这也允许目标已接线后在远离目标的局部盒上传递磁腿。

## 有限段的多壳预算

令 $W=B_r(z)$，在完整图表中取 $s=2^j r$，$16r\le s\le Lr/C_0$，$C_0$ 固定充分大。则
$$
                 \sum_s \frac{\max_{\partial B_s(z)}m_W^2}{q_s}
                                              \le C_B .
 \tag{3}
$$
证明沿用 t16v [接线预算 (3)–(5)](../20261211-tangent-uniqueness/scale/shell.md)的正场方法，最后一步改用内点比较。令 $H$ 为 $W$ 上任意非负源，
$$
  f=\sum_s \frac{t_s}{s^3 g_s}\mathbf1_{B_s(z)\setminus B_{s/2}(z)},
                                  \qquad 0\le t_s\le1 .
$$
在 $\partial B_{3r}(z)$ 上，$H+f$ 所致的磁化至多 $C_B g_r$，因 $H$ 可用半径 $r$ 的正壁上盖，$f$ 用 GHS 和已证的内点上盖，得到 $C_B\sum_s g_s\le C_B' g_r$。分隔面切成固定枚直径 $\theta r$ 的小片，各片内二点至少 $c_B q_{\lfloor\theta r\rfloor}$。取 $\theta$ 足够小，用[正补偿场小片界 (3)](../20261211-tangent-uniqueness/core/barrier.md)，两源交叉对数压强至多 $C_B$。有限小 $r$ 可直接切断分隔面外的键，其个数有界。

凸性及 $P(f)\le Q(f,f)/2$（$P$ 是对数矩母函数）由此给
$$
     \sum_s t_s D_s\le C_B+C_B\sum_s t_s^2,\qquad
     D_s=(s^3g_s)^{-1}\sum_{B_s\setminus B_{s/2}}m_W(i).
$$
这里先给 $H$ 再将 $H$ 送至全钉正。二次项同壳用行和，相隔 $s\ge4u$ 用 $C_B g_s/g_u$，在二幂上可和。由局部全正臂 $D_s\le C_B$，代 $t_s=c_B D_s$ 给 $\sum D_s^2\le C_B$。接线后 $m_W(i)$ 是一条到远端 $W$ 的磁腿，逐个以半径 $c s$ 小盒作 Harnack，得到 $\max_{\partial B_s}m_W\le C_B g_s D_s$，由此证 (3)。未用反射对称性。

现在固定充分小的 $\epsilon$，让 $L$ 足够大便有一层 $s$ 的最大值至多 $\epsilon g_s$。按[内盒去接线](interior.md#零场的任意外图)，在该面应用正分隔二次型，撤去接线图的共同外场，吸收 $2\epsilon^2/c_B$ 项，再用同一图的 Harnack 即得 (2)。若需让 Harnack 的缓冲覆盖所选面，先固定 $C_0$ 足够大，再选 $L$ 保证有足够多壳。该次序中的常数不依赖外图。

## 补充用途

在任意更大完整图表中，$r$ 盒与半径 $l$ 外圈各自接线后二点至多 $C_B g_l/g_r$，$Lr\le l/2,\ l\le R$。这是先在小端用 (2)，剩下的腿即由大盒全正臂控制。因而[任意图样密度比](../20261211-tangent-uniqueness/fk/mixing.md)在这些尺度仍有效。内区占固定比例时可再分固定枚小块。对任意共同实背景可用[赔率比较 (5)](../20261211-tangent-uniqueness/harnack/transfer.md)。[单根接触 (3)–(4)](interior.md)的证明只用上述盒臂、(2) 及有限图的两层分区，亦可逐项沿用到 (1) 的内盒，只要内盒内无共同实场。
