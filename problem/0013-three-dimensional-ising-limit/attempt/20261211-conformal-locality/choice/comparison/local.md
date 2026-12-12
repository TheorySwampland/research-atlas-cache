# 从一枚自由表面键到任意指定内点

取自由半空间 $H=\{x_3\ge0\}$，底面切向单位键为 $\varepsilon_0$。内点 $y$ 处取任一始自 $y$ 的最近邻正向键 $\varepsilon_y$。沿用[高处总响应](tail.md)的 $d_s$ 及[热系数稿](heat.md)的 $P,L$。给定 $0<a<b<\infty$，当 $a m\le y_3\le b m$ 且水平坐标最大范数至多 $b m$ 时，
$$
  \boxed{\qquad
    \operatorname{Cov}_H(\varepsilon_0,\varepsilon_y)
                        \asymp_{a,b} m^{-3}P(1,m) .
      \qquad}                                                       \tag{1}
$$
下面先从总响应找出一枚内点，再以全格的热正锥传到任意内点。两份正锥的反向检验在格面上要乘以真实边际的密度比。

## 一枚好点

用 $C(y)=\operatorname{Cov}_H(\varepsilon_0,\varepsilon_y)$，本节内点键取平行 $e_1$。有
$$
 \begin{aligned}
          c_\partial \sum_{y_3\ge m} C(y)
                       &=d_{m-1}\,[1+O(m^{-\eta})]\asymp P(1,m),\\
          \sum_{|y|_\infty\ge Km} C(y)
                       &\le C_0 P(1,K m).
 \end{aligned}                                                       \tag{2}
$$
为免在[高处式](tail.md)里使用大 $R$ 的磁积系数下界，单独核对短键情形。在高度 $h$ 将短键减全格均值，投到半径 $h/4$ 完整面。上确界至多 $C P(1,h)$，代入[整层标定 (7)](../front.md)如高处稿 (4)，每层误差为 $O(P(1,h)h^{-1-\eta})$。求和望远镜即为首式，$d_{m-1}$ 的两侧界只用该稿首节的整盒删除。对 $B\le 1+|y|_\infty<2B$，以 $l=1+y_3$，同该稿 (5) 的两侧投影，
$$
            C(y)\le C B^{-3}P(1,l)(l/B)^3
                                  \le C' B^{-3}P(1,B).
$$
$l$ 有界时只需先用原短键的有界性再用贴壁三次。按二幂求和得第二式。

由[准乘](../../../20261211-tangent-uniqueness/thermal/product.md)与[热上幂](../../../20261211-tangent-uniqueness/thermal/wedge.md)先固定充分大 $K$，使第二项至多为首项和的一半。于是有一枚 $m\le y_3\le Km$、$|y|_\infty\le Km$ 的点满足
$$
                          C(y)\ge c_* m^{-3}P(1,m).                 \tag{3}
$$
(1) 的上界由两侧分别投影直接可得，键向任意。

## 反向消息

先将 $[a,b]$ 放大到包含 $[1,K]$ 的一个固定区间，再把 $a$ 减半、$b$ 加倍。取[全格热正锥](../../../20261211-tangent-uniqueness/thermal/cone.md)的固定整数公比 $D$。对其中任一 $y'$，取 $s=D^j$ 为不超过 $am/8$ 的最大这种幂。以 $y'$ 为中心，半径 $s$ 及其内部全部图与全格一致，$s\asymp m$。记 $\pi_j^H,\pi_j$ 为双副本在该格面 $\Sigma_j$ 上的半空间和全格边际，令
$$
                W=m^3 E_H[\mathcal I\varepsilon_0\mid\Sigma_j]\,
                                   \frac{d\pi_j^H}{d\pi_j},\qquad
          \mathcal I F=(F(\sigma)-F(\tau))/\sqrt2 .
$$
则
$$
               W\in\mathscr C_j^-,\qquad \|W\|_\infty\le C .        \tag{4}
$$
对条件均值使用[贴壁偶通道三次](../../surface/third.md)与底键至格面的正比例距离。对密度比，在半径 $2s$ 的完整面给出任意外图样。内部格面记录相对于全格边际有一致上盖，由[分片端面赔率](../../../20261211-tangent-uniqueness/box/posterior.md)在分离比例固定时给出。再混合外图样并取两副本。正锥归属也可直接在有限宿主验证。格面边统一分给内侧，两图内因子 $u_j$ 相同。将 $W$ 乘全格外因子 $v_j$ 后，余下的是正数乘半空间在外侧插入 $\mathcal I\varepsilon_0$ 的配分。固定域标，分歧域和一致域均取奇个标记，所有符号 Fourier 系数非负。自由耗尽并取外因子比值，仍在相同闭锥中。

对任何格面以内的单副本 $F$ 有精确式
$$
       \left\langle E_0[\mathcal I F\mid\Sigma_j],W\right\rangle_{\pi_j}
                      =m^3 \operatorname{Cov}_H(F,\varepsilon_0).   \tag{5}
$$
$E_0$ 为全格期望。因给出格面后内部的条件律共用，半空间的内外两块在给定面时独立，所以 (5) 不需要在两张图的外部另作比较。

## 固定距离的一步传播

设某枚旧键 $\varepsilon_y$ 有 (3)，且 $|y-y'|_\infty\le s/(4D^2)$。在 $y'$ 的 $\Sigma_{j-2}$ 上取
$$
                Q=E_0[\mathcal I\varepsilon_y\mid\Sigma_{j-2}].
$$
由[全格偶上盖](../../../20261211-tangent-uniqueness/thermal/even.md)及固定倍率比较，$\|Q\|_\infty\le C P(1,m)$。由 (5) 和 (3)，
$$
                   \|T_{j-2,j}^* W\|_2\ge c(c_*)>0 .               \tag{6}
$$
现在取 $i=j-l$，$l\ge4$ 为待选的固定整数。将新键投影到 $\Sigma_i$，
$$
              Z_i=\frac{E_0[\mathcal I\varepsilon_{y'}\mid\Sigma_i]}
                                      {P(1,D^i)} .
$$
对任一新键向，$Z_i\in\mathscr C_i^+$、$\|Z_i\|_\infty\le C$，且
$$
                   \|T_{i,i+1}Z_i\|_2\ge c_1>0.
$$
最后一式用[双臂分离 (1)](../../../20261211-tangent-uniqueness/thermal/separation.md)对 $\Sigma_{i+1}$ 以外两枚相距该半径固定倍数的磁标作检验。磁积按该半径的 $q$ 归一后，从外侧投影到 $\Sigma_{i+1}$ 有固定上确界。准乘及固定倍率比较给所需下盖。阈值和上盖与 $l$ 无关，只要求 $D^i$ 充分大。

因 $T^*$ 是收缩，(6) 也给 $W$ 反传一步的范数下界。由[固定长严格配对](../../../20261211-tangent-uniqueness/thermal/strict.md)，可按 $c_*$ 选择充分大的固定 $l$，使 $\langle T_{ij}Z_i,W\rangle\ge c'(c_*)>0$。代入 (5)，
$$
      \operatorname{Cov}_H(\varepsilon_0,\varepsilon_{y'})
          \ge c'(c_*) m^{-3} P(1,D^i)
          \ge c''(c_*) m^{-3}P(1,m) .
$$
此处 $D^i/m$ 可以极小，但在定下 $l$ 后有固定正下界。

关键是一步可移动的距离 $s/(4D^2)$ 不依赖 $c_*$ 或 $l$。沿矩形区域内的格路只需有界步数即可由 (3) 到达指定点。各步常数可以依次缩小，全部有限次选择后统一提高 $m$ 的起始门槛。故得到 (1)。

## 高度的一格变化

对水平短键，置
$$
        k_h=\sum_{y_3=h}\operatorname{Cov}_H(\varepsilon_0,\varepsilon_y).
$$
由首节逐点上盖，当水平距离 $B$ 远大于 $h$ 时有 $C B^{-3}P(1,h)(h/B)^3$，故平面求和至多 $C P(1,h)/h$。在水平距离至多 $h$ 内用 (1) 得反向。代入 (2) 证明中的单层标定，得到
$$
       d_{h-1}-d_h=c_\partial k_h[1+O(h^{-\eta})]
                              \asymp d_h/h .                         \tag{7}
$$
这控制一层的相对变化，尚未确定 $h(d_{h-1}/d_h-1)$ 的极限。

## 任一固定远点读取全部角分布

给定 $|x_j|_\infty\le C_0R$、点距均可比于 $R$ 的偶磁积 $A=\prod_j\sigma_{x_j}$。把整个构形平移到 $y$，得到 $A^y$。$y$ 满足 (1) 的几何条件，$m/R$ 充分大。则
$$
 \boxed{\qquad
   \frac{\operatorname{Cov}_H(\varepsilon_0,A^y)}
        {\operatorname{Cov}_H(\varepsilon_0,\varepsilon_y)}
               =L(A)\left[1+O((R/m)^\zeta)\right] .\qquad}          \tag{8}
$$
确实，将 $A^y$ 先投到半径 $O(R)$ 的完整包围面，上确界至多 $C g_R^n$，保留热系数。再将 $A^y-L(A)\varepsilon_y$ 的全格中心化版本投至半径 $c m$ 的完整面，按[热秩一](../../../20261211-tangent-uniqueness/thermal/rank.md)，所得上确界至多 $C g_R^nP(R,m)(R/m)^\zeta$。投影同样适用于半空间。与底键作协方差再多得 $C m^{-3}$，由贴壁三次。使用 (1)、[分离热系数](heat.md)及准乘，误差正是 (8) 所列。若把 $H$ 换成全格，改用任意距离可比于 $m$ 的 $y$，第二端估计相应换成 $C P(1,m)$ 和[短键协方差](../../../20261211-tangent-uniqueness/thermal/product.md)的 $P(1,m)^2$ 下盖，亦得 (8)。

因而在[热角判据](angular-heat.md)中，可只用一枚固定的自由表面键、一份有界直径的壳中所有形状，以及一个与形状无关的平移。例如，$m=\lceil R^2\rceil$、$y=m e_3$，权取 $\operatorname{Cov}_H(\varepsilon_0,A^y)$ 即可，正的共同分母在角分布中自行消去。整个操作无须对高度或横向位移求和。
