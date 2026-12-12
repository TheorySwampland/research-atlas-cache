# 速度为零的撤场与精确尺度律

ising-04，Lacia。采用[定标速度 (1)–(3)](velocity.md)及其所引正场质量隙、[局部序的微分版 (1)](direction.md)、[任意边界影响](bias.md#恒源局部律)和[单层恒场压强](../band/scalar.md)。在一枚实际磁切线上工作。以下不需要非定常轨道测度。

## 结论

对任一实际磁切线 $X$，以下三条等价。

* 在全部紧支实光滑窗的充分小正步长上，$T_X$ 具有同一弱符号。允许步长门槛逐窗选。
* $T_X(f)=0$ 对所有实光滑紧支窗成立。
* 存在 $\alpha\le\Delta\le\beta$，使 $r^\Delta X(r\,\cdot)$ 与 $X$ 同律，对所有 $r>0$ 成立。

第一条到第二条见[同向判别](direction.md)。第三条到第二条因定标消除了场的正单位。余下从第二条推出第三条，需要把全空间的正恒源先消去。以下沿用[速度稿](velocity.md)的 $Z,z,\delta,u$ 和 $m_{z+f}$，$F$ 表未加场的 $Z$ 的恒源压强，$F'(z)=1$。记 $\mathcal D_\delta f=(3+\delta)f+x\cdot\nabla f$。第二条给
$$
          u\int (m_{z+f}-1)=\int m_{z+f}\,\mathcal D_\delta f .
                                                                    \tag{1}
$$

## 先确定常数

取非负光滑紧支 $\phi$，代入 $f(x)=\phi(x/L)$，除以 $L^3$，令 $L\to\infty$。在固定的 $y=x/L$ 区域内，
$$
                    m_{z+f}(Ly)\longrightarrow F'(z+\phi(y)).
$$
此式只需局部均值，亦可按密度上界读。以边长 $\sqrt L$ 的局部盒将总源夹在两个常值之间，常值相差 $O(L^{-1/2})$，再用任意外部边界比较即得。左侧无窗的尾也可传递。确实由 GHS，$0\le m_{z+f}-1\le C_{Z,z}*f$。在 $\phi$ 的支撑以外再多留一单位 $y$ 距离，积分尾至多付 $\|\phi\|_1$ 乘可积核 $C_{Z,z}$ 在距离 $L$ 以外的质量。

对 $y\cdot\nabla\phi$ 项分部积分，再取 $\phi$ 逼近一块常值 $a\ge0$ 区域的指标乘 $a$，得
$$
       3(F(z+a)-F(z))-(3+\delta)a F'(z+a)
                                       +u(F'(z+a)-1)=0 .
$$
在整个 $a>-z$ 上按正轴实解析延拓。写 $h=z+a$，送 $h\downarrow0$，用 $F(0)=F'(0)=0$，再从原式中扣掉该极限，
$$
       3 F(h)-(3+\delta)h F'(h)
                                 +[(3+\delta)z+u] F'(h)=0 .
$$
$0<F(h)\le h F'(h)$，故除以 $F'(h)$ 送零，得到
$$
                 \boxed{\qquad u=-(3+\delta)z .\qquad}             \tag{2}
$$
特别 $3+\delta>0$。这也说明校准后正恒源的数值 $z(s)$ 在零处导数为零。恒场压强已是精确幂，下一步不以此代替场律。

## 用一只扩大的零场区取消常源

取径向非增的 $0\le\chi\le1$ 光滑紧支，在单位球内为一。令
$$
      \chi_L(x)=\chi(x/L),\qquad f_L=-z\chi_L,\qquad
                              h_L=z+f_L .
$$
取任意非负紧支光滑 $g$。用 $f_L+g$ 和 $f_L$ 代入 (1) 相减，记
$\Delta_L=m_{h_L+g}-m_{h_L}\ge0$。由 (2)，
$$
 \begin{aligned}
   \int m_{h_L+g}\,\mathcal D_\delta g
       &=\int (u-\mathcal D_\delta f_L)\Delta_L\\
       &=-(3+\delta)\int h_L\Delta_L
                     +\int(\partial_{\log L} h_L)\Delta_L .
 \end{aligned}                                                      \tag{3}
$$
$h_L$ 在大球内恰为零，在最外部等于 $z$。这些积分都存在，由(1)中紧支扰动的响应尾界。记
$$
     A_L=\log E_{\mu_{Z,h_L}} e^{Z(g)},\qquad
                        A_0^{\rm free}=\log E_{\mu_Z} e^{Z(g)} .
$$
前一份律指从正恒源 $z$ 再乘局部权 $e^{Z(f_L)}$。按边界影响 $A_L\to A_0^{\rm free}$。用 GHS 对共同源强度 $\tau h_L$ 从零至一积分，
$$
             0\le\int h_L\Delta_L\le A_L-A_0^{\rm free}.
                                                                    \tag{4}
$$
确实共同外源非负，$g$ 非负，所以响应差沿 $\tau$ 非增。可先截 $h_L$ 在有限大盒，作有限不等式，对左侧用非负性和逐紧集收敛即可。最后一项 $\int(\partial_{\log L}h_L)\Delta_L$ 是 $d A_L/d\log L$，因为变化部分紧支。这里没有要求该项逐点趋零。

把 (3) 在 $\log L$ 到 $\log(2L)$ 积分后取平均。右侧由 (4) 和 $A_{2L}-A_L\to0$ 消失，左侧由任意边界影响趋零场施加 $g$ 后的均值积分。得到
$$
                  D\Lambda_Z(g)[\mathcal D_\delta g]=0
                     \qquad (g\ge0).                              \tag{5}
$$
沿 $g_r(x)=r^{-3-\delta}g(x/r)$ 积分 (5)，得 $\Lambda_Z(g_r)=\Lambda_Z(g)$。这表示 $r^{-\delta}Z(r\,\cdot)$ 与 $Z$ 的全部非负磁窗读数同律。对任意有限窗作正线性组合，按实指数矩、解析延拓与紧支逼近得完整场律相同。换回 $X$ 不影响结论。取 $\Delta=-\delta$，由二点缩放与滑动幂得 $\alpha\le\Delta\le\beta$。

**用途。** 非尺度切线在任意一个时刻都可用[两枚固定扰动的速度异号](direction.md#结论)检出。推论只在这一枚轨道上取得尺度律，未主张不同轨道已相等。
