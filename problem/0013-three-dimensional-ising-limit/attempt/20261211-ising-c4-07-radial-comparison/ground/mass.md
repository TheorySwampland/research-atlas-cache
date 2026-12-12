# 首态的二次位置能量有额外正幂

本端 ising-c4-07，Lacia。采用[远环 (1)–(6)](annulus.md)及其候选前提。另用[首态任意阶矩 (1)](power.md)、[记录平均 (3)–(4)](average.md)、[03 小片负矩 (1)](../../20261211-ising-c4-03-even-channel/mass.md)和 t16v [尺度密度 (1)–(3)](../../20261211-tangent-uniqueness/harnack/rotation/density.md)。延续 $G=Dv\ge0$，$w_y=1+|y|^2$，$Bv=\lambda v$ 及 $J_R$ 的记号。固定实际切线，以下常数对实际切线一致。

**结论。** 存在 $\delta>0$ 使

$$
   \boxed{\qquad \int w^{1+\delta}|Dv|^2d\mu\le C .\qquad}         \tag{1}
$$

这里没有假设 $v$ 在正高度有支撑。办法是先对一环的梯度取非负平均。该平均的一次矩小，固定比例的二次时钟平滑后仍有小的一次矩，配合标量熵耗散，在磁窗分部积分中也支付得起平滑后的导数。最后再用位置跳能量从一枚平均恢复环上二次量。

## 一枚环平均

仍用[远环稿](annulus.md)的尺度 $R$ 正磁窗 $h_R$ 和新参考 $M',D',G'$。记 $m=R M'(J_R)$，定义非负面记录量

$$
               W=\frac{R^{3/2}}{1+m}\int_{J_R}G'_y M'(dy).
$$

有对每个 $\epsilon>0$ 的估计

$$
 \boxed{\qquad
       \|W\|_2\le C,\qquad E W\lesssim_\epsilon R^{-1+\epsilon},
       \qquad \|\sqrt B W\|^2\lesssim_\epsilon R^{1+\epsilon}.
       \qquad}                                                       \tag{2}
$$

第一式由位置积分的 Cauchy 和 $\int_{J_R} G'^2d\mu'\le C R^{-2}$。对第二式用两份非负梯度，

$$
           E W \le C R^{-1/2}\int w G b_R d\mu
                = C R^{-1/2}\lambda\langle v,h_R\rangle ,
                    \qquad b_R=D h_R .
$$

其中 $C$ 可固定使不等式成立。$h_R$ 是 $P_{c R}$ 作用在剩余正高度预测上，该预测的二次范数一致有界。因此只需 $\|P_{cR}v\|^2\lesssim_\epsilon R^{-1+\epsilon}$。这一估计直接由[二次型的 Fourier 表示 (1)](../../20261211-scale-rigidity/lacunary/trap.md)。记转至零点标架的 $Dv$ 的 Fourier 变换为 $\Phi(p)$，则 $\|\Phi\|_{H^1}\le C$，物理锥上 $A\ge|\mathbf P|$。于是

$$
       \|P_{cR}v\|^2\le
         \int e^{-2cR|p|}|p|^{-1}\|\Phi(p)\|^2d\bar p
                              \lesssim_\epsilon R^{-1+\epsilon}
$$

由二维 $H^1$ 嵌入每个固定有限 $L^q$（$q\ge2$），再对带指数因子取任意略小于二的积分幂即可。向量值时对 $\|\Phi(p)\|$ 用标量嵌入。也可用[小半径点预测 (2)](../exterior/record.md)。

对第三式，写 $q_0=W/\sqrt R$，$C_R=c'_{H_R}$，则

$$
 D'_z W=\frac{R^{3/2}}{1+m}\int_{J_R}
      [D'_zG'_y+2(G'_y-q_0)C_R(y,z)] M'(dy).
                                                                    \tag{3}
$$

先将 $G'$ 截至固定高度，按[记录平均 (4)](average.md)证式。第一项的带 $w_z$ 平方范数至多
$C R^2\int_{y\in J_R} w_z |D'_z G'_y|^2d\nu'\lesssim_\epsilon R^{1+\epsilon}$
由[远环 (1)](annulus.md)。在第二项有

$$
 \int_{J_R}|G'-q_0|^2dM'\le4\int_{J_R}|G'|^2dM'.
$$

把[记录平均 (3)](average.md)换成 $R$ 单位，那里固定片可取覆盖这枚归一化环的固定紧片。由 $w_z\le R^2(1+|z/R|^2)$ 和每次 $M'$ 积分所付 $R^{-1}$，有

$$
  \int w_z \left(\int_{J_R}|Z_y C_R(y,z)|M'(dy)\right)^2 M'(dz)
                        \le T^2\int_{J_R} |Z|^2dM'
$$

其中 $T$ 有统一各阶矩。故该项的带权平方范数至多
$C R^3 E[T^2\int_{J_R}|G'|^2dM']\lesssim_\epsilon R^{1+\epsilon}$
由[交换子 (4)](frequency.md)。这也给撤去截断时的可积支配，第一项按记录导数的链式收敛。$B$ 用最大型域，故得 (2)。

## 对一次矩小的输入作平滑

设 $\tau>0$，$q=(1+\tau B)^{-1} W$。预解式保正、保平均，是二次压缩，且

$$
 \begin{split}
    \|W-q\|_2 &\le \sqrt\tau\|\sqrt B W\|,\\
    \int w |D q|^2/q\,d\mu
                     &\lesssim_\epsilon \tau^{-1} R^{-1+\epsilon}.
 \end{split}                                                        \tag{4}
$$

分式在 $q=0$ 取零。首行由谱定理。次行用标量预解式配对 $\log(q+b)$，$0<b\le1$，这是型域测试。函数 $s\mapsto(s+b)\log(s+b)$ 的凸性给

$$
     \tau\int\frac{w|D q|^2}{q+b}d\mu
         \le E[(W+b)\log(W+b)]-E[(q+b)\log(q+b)] .
$$

因 $E W=E q$，常数线性项消去。送 $b\downarrow0$，用二次可积、梯度在等值集的局部性和单调收敛。对 $q$ 用 Jensen；对 $W$ 用
$s\log s\le C_\theta s^{1+\theta}$ 及 $E W^{1+\theta}\le(E W)^{1-\theta}(E W^2)^\theta$，$\theta>0$ 可任意小。按 (2) 得 (4)。

还有

$$
      \left\|\int w^{-1}|b_R|^2dM\right\|_{L^j(\pi)}
                             \le C_j R^{-2p},\qquad j\ge1,          \tag{5}
$$

其中 $1<p<3/2$ 是严格自由壁幂。确实 $S\le R$ 时在 $J_S$ 有 $b_R\lesssim (S/R)^p b_S$，质量 $M^{H_S}(J_S)$ 的各阶范数为 $O_j(1/S)$。乘 $S^{-2}$ 求和，$\sum_{S\le R}S^{2p-3}$ 在二幂上有界。其余位置只付 $C_j R^{-3}$。

## 用全磁窗分部

取 $\tau=R^{-1-\gamma}$，$\gamma>0$ 固定小。由 $G,b_R,q\ge0$，可将积分放大到全平面，得到

$$
 \begin{split}
 E[Wq]&\le R^{3/2}\int G\,b_R q\,d\mu\\
      &= R^{3/2}\left(E[vq A h_R]
                      -\int v b_R D q\,d\mu\right).
 \end{split}                                                        \tag{6}
$$

右边首项含外因子至多 $C_\epsilon R^{-1/2+\epsilon}$，因 $\|A h_R\|_\infty\le C/R$，$v$ 有各阶矩，$E q\le C_\epsilon R^{-1+\epsilon}$，$\|q\|_2\le C$。次项在括号内由 Cauchy 上盖于

$$
   \left(\int w |D q|^2/q\,d\mu\right)^{1/2}
     \left(E\left[v^2 q\int w^{-1}|b_R|^2dM\right]\right)^{1/2}
     \ \lesssim_\epsilon\
          \tau^{-1/2} R^{-1-p+\epsilon} .
$$

这里第二因子用 (5) 和 $v$ 的任意固定高矩，将 $q$ 留在指数任意接近一的 $L^j$，再作一、二次范数插值。分部可先对两标量各作高度截断，用截断乘积测试 $A h_R$，对左边的正项单调收敛；两项右边分别由已给可积上盖去掉截断。因此

$$
        E[Wq]\lesssim_\epsilon R^{-1/2+\epsilon}
                            +R^{1-p+\gamma/2+\epsilon}.
$$

由 (2)、(4)，$|E[W(W-q)]|\lesssim_\epsilon R^{-\gamma/2+\epsilon}$。取 $0<\gamma<2(p-1)$，再取充分小的 $\epsilon$，便有 $\|W\|_2^2\le C R^{-\delta_1}$，某个 $\delta_1>0$。正幂余量正来自 $p>1$。在 (6) 中保留全磁窗是为了只用 $A h_R$ 的上确界，局部化其速度后没有直接得到这种上盖。


## 恢复位置二次量

前面至 $\|W\|_2^2\le C R^{-\delta_1}$ 的证明对任意固定倍加宽的环仍成立。令 $\widetilde J_R$ 为加宽一倍后的环，$\widetilde W$ 为对应的变量。因 $R M'(\widetilde J_R)$ 有统一各阶矩和[交换子 (4)](frequency.md)，有

$$
       E\left[\left(\int_{\widetilde J_R}G' dM'\right)^2\right]
                                   \le C R^{-3-\delta_2}
                                                                    \tag{7}
$$

对某个 $\delta_2>0$ 成立。具体地，$\widetilde W^2\le R^2\int_{\widetilde J_R}G'^2dM'$，所以 $\widetilde W^2$ 乘 $(1+R M'(\widetilde J_R))^4$ 后的期望至多为任意小正幂。与不乘时的上盖作 Cauchy 即得。

在 $R$ 单位下取网格边长 $h=R^{-\rho}$，$\rho>0$ 固定小，用 $O(h^{-2})$ 枚小方片 $Q$ 覆盖 $J_R$ 且包含于 $\widetilde J_R$，重叠数有界；仅需 $R$ 充分大。记 $\widehat M=R M'$ 在新坐标下的像，$a_Q$ 为 t16v [尺度密度 (1)](../../20261211-tangent-uniqueness/harnack/rotation/density.md)在该中心、尺度 $h$ 的参考协方差。由同稿逐面比较有 $a_Q\ge c h^D$（某个 $D<\infty$），$k'\ge c a_Q^{-2}$ 在每个 $Q\times Q$ 上。后者对远小于 $h$ 的距离也成立，由小尺度协方差与同中心 $h$ 协方差的逐面比较。$h\,\widehat M(Q)/a_Q^2$ 的负矩一致，按[03 小片 (1)–(2)](../../20261211-ising-c4-03-even-channel/mass.md)先在原格比较到当地尺度的参考质量，再传极限。因此除去概率至多 $C_L h^L$ 的记录，对所有这些 $Q$ 同时有

$$
        \widehat M(Q)\ge h^{-1/2}a_Q^2,\qquad
        \inf_{Q\times Q} k'\,\widehat M(Q)\ge c h^{-1/2}.
$$

这里下确界取相应测度的本质下确界，$L$ 可任意大。平均前的 $\widehat M(Q)$ 下盖也可放宽为 $c h^{2D}$。逐片作均值、方差分解，$G'\ge0$ 允许将每片一次积分平方的和扩大到加宽环的一次积分平方乘重数常数。因此在上述记录上有

$$
 \begin{split}
   \int_{J_R} G'^2 dM'
       &\le C R h^{1/2}
           \iint_{\widetilde J_R^2} k' |G'_y-G'_z|^2 M'(dy) M'(dz)\\
       &\qquad + C R h^{-2D}
                  \left(\int_{\widetilde J_R}G'dM'\right)^2 .
 \end{split}
$$

第一项用[远环 (1)](annulus.md)，第二项用 (7)。坏记录上由[交换子 (4) 的证明](frequency.md#逐面质量的轻微加权)，$\int_{J_R}G'^2 dM'=\int_{J_R}G^2dM$ 在某个指数严格大于一的空间中有固定多项式范数上盖，故 $L$ 可取大至使坏记录费用低于 $R^{-3}$。总得

$$
       \int_{J_R}G^2d\mu\lesssim_\epsilon
               R^{-2+\epsilon}h^{1/2}
                   + R^{-2-\delta_2}h^{-2D}+R^{-3}.
$$

先取 $2D\rho<\delta_2$，再取 $\epsilon<\rho/2$，得到比 $R^{-2}$ 多某个固定正幂，按二幂求和即证 (1)。
