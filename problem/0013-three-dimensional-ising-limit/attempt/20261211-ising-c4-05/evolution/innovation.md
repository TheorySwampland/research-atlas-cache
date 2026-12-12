# 窄带中逐胞揭示的局部替身

**ising-c4-05 子研究，Lacia 的条件证明。** 采用[可和影响 (1)](seam.md)、[逐胞振幅 (3)](line.md)、[全记录相对影响](../oscillation.md)、[清洁中转](../relay.md)、03 [有序壁投影及相对换端 (5)–(6)](../../20261211-ising-c4-03-even-channel/annealed.md)和[中间一圈任意改变](../../20261211-ising-c4-03-even-channel/mixing.md#中间一圈任意改变)。其它格极限输入同[短带稿](coupling.md)。本页不要求有尺度律。先在原格证明，文中长度使用宏观单位。

## 记号及结论

在一条实际切线上，取一条或两条固定长度的平面带，宽 $2d$，中心线在 $x=0$，沿 $y$ 轴的开区间记为 $I$ 及可选的 $J$，两段有正距。沿公共网格按长 $d$ 分胞，末端短胞保留。带外记录为 $o$，本页只在 $I$ 带上自左至右揭示，若存在 $J$ 带则始终不揭示。$\mathcal F_i$ 记 $o$ 加上已给到第 $i$ 胞的记录，$\mathcal F_{i-}$ 只给它以前的胞。$y_i$ 表胞中心在平面上的位置，边缘用相应完整网格中心。

取固定正磁参考 $H$，可为 $A_1^0$，开正半空间中的支撑与两带均留正距。$A_s^i$ 为以 $y_i$ 为底心、中心高度 $s/2$ 的标准正磁窗。记
$$
 \begin{aligned}
  z_i&=E[H\mid\mathcal F_i]-E[H\mid\mathcal F_{i-}],&
  w_i&=\Gamma_\xi(A_{8d}^i,H),\\
  H_{\tau,i}&=A_{\tau d}^i,&
  w_i^\tau&=\Gamma_\xi(A_{8d}^i,H_{\tau,i}),\\
  z_i^\tau&=E[H_{\tau,i}\mid\mathcal F_i]
                         -E[H_{\tau,i}\mid\mathcal F_{i-}].
 \end{aligned}
$$
取 $\tau$ 充分大，$K$ 是比 $\tau$ 大的固定数。用 $Q_i$ 表水平半宽 $K d$ 的方片。令 $\mathcal F_i^{K},\mathcal F_{i-}^{K}$ 只给对应区域在 $Q_i$ 中的部分。定义
$$
       \lambda_i^{\tau,K}
       =\frac{E[H_{\tau,i}\mid\mathcal F_i^K]
                           -E[H_{\tau,i}\mid\mathcal F_{i-}^K]}
                   {E[w_i^\tau\mid\xi_{Q_i}]} .
$$
故对离两端超过 $2K$ 胞的完整胞，$\lambda_i^{\tau,K}$ 是**同一份**局部读数按胞平移，只依赖 $X,d,\tau,K$，与 $H,I,J$ 的选择无关。

存在固定的 $\eta>0,D<\infty$，使
$$
 \boxed{\begin{aligned}
    \|z_i\|_2&\le C d^{3/2},\\
    \left\|z_i-\frac{w_i}{w_i^\tau}z_i^\tau\right\|_2
                          &\le C d^{3/2}\tau^{-\eta},\\
    |\lambda_i^{\tau,K}|&\le C\tau^D,\qquad
    \|z_i-w_i\lambda_i^{\tau,K}\|_2
          \le C d^{3/2}[\tau^{-\eta}+\tau^D(\tau/K)^\alpha].
 \end{aligned}}                                                      \tag{1}
$$
$\alpha>0$ 取全空间接线幂。次序为先定 $\tau,K$，再令 $d$ 充分小。常数与 $\tau,K,d$ 无关。所有上盖对选定的固定几何一致。

## 比值在整条带上稳定

以 $r=\tau d$，$q_i=w_i/w_i^\tau$。先证对两带内部任意改动，
$$
             |\log(q_i'/q_i)|\le C\tau^{-\eta} .                    \tag{2}
$$
按[逐胞振幅的证明](line.md#逐胞振幅只需已给的底面)，对 $n$ 胞以外一枚胞改动，$w_i$ 的对数变化至多 $C n^{-p}$，$p>1$。对 $w_i^\tau$ 仍成立。确实 $nd\ll r$ 时用两层夹壁，$nd\gtrsim r$ 时用半宽 $c r$ 的近端半盒及外磁窗所在的清洁盒。两盒上的预测振幅积至多 $C w_i^\tau$。若 $nd\gg r$，改动胞到这两盒仍有距离至少 $c'nd$，所以相对费用继续用 $C n^{-p}$。故先改距 $i$ 超过 $\sqrt\tau$ 胞的全部记录，费用至多 $C\tau^{(1-p)/2}$。

对余下的近改动，在半宽 $C_0\sqrt\tau\,d$ 处给出半盒侧顶壁 $S$，覆盖全部未完成改动及 $A_{8d}^i$。$H,H_{\tau,i}$ 给定该壁和底面的预测 $V,W$ 只读壁及盒外底面。取全负至全正振幅比 $q_*=\operatorname{osc}V/\operatorname{osc} W$。由 03 [相对换端 (6)](../../20261211-ising-c4-03-even-channel/annealed.md#端点因子只需读近旁底面)证明中两枚递增外读数的半环传递，
$$
        (1+C\tau^{-\eta})q_* W-V,\qquad
                     V-(1-C\tau^{-\eta})q_* W
                     \quad\text{均递增于壁记录}.                  \tag{3}
$$
具体从半宽 $c r$ 到 $S$ 作半环传递，在输出端各自除以全振幅，任意相同有序差的比值偏离一至多 $(C_0\sqrt\tau\,d/(cr))^{\eta'}$ 的固定倍。两窗在最外壁的预测都是递增非常值函数，故不需远磁窗自身有与 $W$ 同量级的振幅。与 $A_{8d}^i$ 取条件协方差，用分隔及 FKG 得 $q_i=q_*(1+O(\tau^{-\eta}))$。近改动不改变 $q_*$，故证 (2)。在原格上比较与门槛无关，先对固定 $d,\tau$ 取充分细的格。

令 $\bar q_i=E[q_i\mid o]$。在整带补表时 $\bar q_i$ 固定。对任何距 $i$ 不超过 $\sqrt\tau$ 胞的 $j$，有
$$
      \operatorname{osc}_j(u_H-\bar q_i u_{H_{\tau,i}})
                                 \le C\tau^{-\eta} a_j(o) .         \tag{4}
$$
其中 $a_j$ 采用线标记稿的单位，故 $a_j\asymp w_j$。固定其它全部记录。任意有序的 $j$ 胞改动使 $S$ 的条件律随机增大。由 (3) 及 (2)，两个预测的增量之比在 $\bar q_i(1+O(\tau^{-\eta}))$ 内，若两者均零也适用相应不等式。单改动 $u_H$ 的振幅至多 $C a_j$，由[短带稿 (3)](coupling.md)。非有序改动由共同全负配置拆成两次有序改动。这一步使用任意有序差的相对余量，若只用 $S$ 上的全振幅上盖，会有 $\sqrt\tau$ 的额外幂次。

## 远胞费用

写 $a^\tau_j=E[\Gamma_\xi(A_{8d}^j,A_r^j)\mid o]$，与 $w_j^\tau$ 可比，见 (2) 中的远胞比较及线标记稿中的近端固定倍改动。对任意 $j$ 有
$$
       \operatorname{osc}_j u_{H_{\tau,i}}\le C a_j^\tau,\qquad
                     \|\bar q_i a_j^\tau\|_2\le C d^{3/2}.           \tag{5}
$$
第一项因 $H_{\tau,i}$ 高度至少 $c r$，以 $r$ 的小固定倍作外臂高度。把正磁窗先换成清洁有界代表，任意外读数 (1) 给改动估计。第二项须分开两段，不能把它们的二次上盖直接相乘。

由两段比较及 (2)，$\bar q_i$ 与 $\Gamma_\xi(A_r^i,H)$ 可比，后者二次矩至多 $C r^3$。$a_j^\tau$ 与只读半宽 $c_1r$ 底片的近端振幅可比，二次矩至多 $C(d/r)^3$，$c_1$ 可取任意充分小固定数。若 $|y_i-y_j|\le C_2 r$，把 $\bar q_i$ 的可比振幅取在 $2(C_2+1)r$ 以外，按[真实二次矩 (7)](../second.md#外点对内部图样的灵敏度)及 Harnack。若 $|y_i-y_j|>C_2 r$，取 $C_2$ 充分大，则把 $j$ 端半宽 $2c_1 r$ 的底面填成固定记录只改变 $\Gamma_\xi(A_r^i,H)$ 的有界倍数，按[远处改动 (3)](../../20261211-ising-c4-03-even-channel/product.md)。故两种情形均可在不改阶的情况下让两份振幅只读分离的记录，用全空间相对密度上盖分开即证。替身只用于不等式，最终保留的随机变量均为条件均值或条件协方差。

现在给定 $o$，用[冻结论证](seam.md#在已揭示的两小段之间求和)的单侧版。对定义在整份记录上的函数 $F$，有
$$
 |E[F\mid\mathcal F_i]-E[F\mid\mathcal F_{i-}]|
           \le C\sum_j (1+|j-i|)^{1-2p}\operatorname{osc}_j F ,
                                                                    \tag{6}
$$
右端振荡上盖只需关于所有允许补表一致。另一带未给出，仍列入右端。取 $F=u_H$，由 $\|a_j\|_2\le C d^{3/2}$ 得首个界。再取 $F=u_H-\bar q_i u_{H_{\tau,i}}$，距 $i$ 不超过 $\sqrt\tau$ 用 (4)，余下用 (5)。几何尾 $\sum_{n>\sqrt\tau}n^{1-2p}\le C\tau^{1-p}$，得
$$
                    \|z_i-\bar q_i z_i^\tau\|_2
                               \le C d^{3/2}\tau^{-\eta}
$$
允许缩小 $\eta$。由首个界 $\|\bar q_i z_i^\tau\|_2\le C d^{3/2}$，再用 (2) 换回 $q_i$ 即 (1) 次式。

## 固定近片

给定 $Q_i$ 中同样的部分记录，改变 $Q_i$ 外的其它条件只使 $H_{\tau,i}$ 的预测相差至多 $C(\tau/K)^\alpha$。先用同一清洁壳有界替换，再按共同实场赔率控制远端任意记录的相对比即可。同样，
$$
       |w_i^\tau-E[w_i^\tau\mid\xi_{Q_i}]|\le C(\tau/K)^\alpha ,
                  \qquad w_i^\tau\ge c\tau^{-D_0}.
$$
前者对两枚分离壳和其乘积使用相对表，后者是 03 点标记 (6) 的多项式界。故近片替换的比值误差至多 $C\tau^{2D_0}(\tau/K)^\alpha$。乘 $w_i$ 取二次范数，给 (1) 末式。

所有原格估计先在固定 $d,\tau,K$ 及有限组胞上作。按[真面与片迹](../../20261211-tangent-uniqueness/fk/subplane.md)分别传递条件预测、近端振幅及进一步条件均值。固定的正尺度有确定的有限上盖和正分母下盖，故允许有限乘积、比值及二次范数传递。不同格上相应的正磁概率窗用实现列的相同磁单位。由 (1) 可在切线中先增大 $\tau$，随后增大 $K$，然后取 $d\downarrow0$；上述论证不需要随格尺度增长的片迹传递。
