# 从真面能量尾到整个远区代数上的时间平移

在一枚实际切线上取 t16w [锐时势 (2)、(5)](../../../20261211-conformal-locality/escape/clock/potential.md)、[局部时间 (1)–(3)](../../../20261211-conformal-locality/escape/clock/time.md)与 t16x [实时间网](../../../20261211-ising-kac-fold/modular/wedge.md)为候选输入。以下的估计只需这些输入中的真面结构。应用于 t16w [全角梯度及 Lorentz 模 (2)、(5)](../../../20261211-conformal-locality/light/angle.md)时，$z$ 可以是该稿的归一光向二阶波。与 08 [远角锥 (3)](../../../20261211-ising-c4-08-even-spectrum/screen/remote.md)的区别是这里没有角度限制，且在有幂次梯度尾时能容许随距离增大的时间窗。该限制本身仍不能排除[低频反测](infrared.md)。

## 共同的局部时钟

记 $A$ 为物理时间生成元，$\alpha_s=\operatorname{Ad} e^{\mathrm i s A}$。令 $\mathcal N_L$ 为所有闭包紧含
$$
           \{(t,x)\colon |x|>|t|+L\}
$$
的局部小菱形代数生成的 von Neumann 代数。$x\in\mathbb R^2$，菱形可取中心在 $(t,x)$ 的轴向小菱形，半径 $d<|x|-|t|-L$。特别允许在远处的**不同方向**上同时操作。对 $L\ge1$ 及 $\|z\|\le1,\ z\in\operatorname{Dom}\sqrt A$，令
$$
  h_L(z)=L^{-1}+\int_{|y|>L/4}|D_y z|^2\,d\mu,\qquad
  \omega_z(C)=\langle z,C z\rangle .
$$
有
$$
  \boxed{\quad
  \sup_{C\in\mathcal N_L,\ \|C\|\le1}
       |\omega_z(\alpha_s C)-\omega_z(C)|
                    \le C_0\sqrt{|s|h_L(z)}
                                      \qquad (|s|\le L/4).
  \quad}                                                          \tag{1}
$$
这里只是态在远代数上的误差。算子 $C$ 不必对平移可微。

先只生成有限个小菱形。取 $N\ge 10L$ 足够大，使各菱形在整个区间平移后位于面环 $O=\{L/2<|y|<N\}$ 的因果内区，即每一点 $(t,x)$ 满足 $\operatorname{dist}(x,O^c)>|t|$。取径向 $0\le f\le1$，在 $3L/8\le |y|\le 2N$ 上为一，在 $|y|\le L/4$ 或 $|y|\ge3N$ 为零，内外两端各以本身长度换元。于是
$$
   \operatorname{dist}(O,\operatorname{supp}\nabla^2 f)\ge L/8,
                 \qquad \|\nabla^2 f\|_1\le C .
$$
锐时势稿 (2) 适用于有界开片，给出一个实乘法 $V_{f,O}$，$\|V_{f,O}\|_\infty\le C/L$。取局部时间稿的 Friedrichs 算子，置
$$
                    H=L_f-M_{V_{f,O}}+C/L\ge0 .
$$
它实现整段上所有这些菱形的物理时间平移。为说明开环的使用，对每个菱形中心先在 $O$ 中取以相同水平位置为心的圆盘，半径大于该菱形的半径加中心在全段中的最大绝对时间。这由严格的内区条件保证。对该盘用局部时间稿的证明，取**同一枚** $V_{f,O}$，因为需对易的外乘子只读 $O^c$，故也只读该盘以外；$f$ 在该盘附近恒一。于是该稿 (2)、(3) 适用，所得实现与选择哪一枚小盘无关。再用共轭的乘法性和正规性，给这些菱形生成的整个代数。这里不要求不同大小的外截断给相同的 $H$。

有 $\langle z,H z\rangle_{\rm form}\le C h_L(z)$，所以
$\|(e^{-\mathrm i s H}-1)z\|\le C\sqrt{|s|h_L(z)}$，得 (1)。右侧不依赖 $N$。对有限组生成的代数取有向并，再按单位球的强稠密性即给 $\mathcal N_L$。

## 可变的时间分辨率

令 $C_j\in\mathcal N_L$ 为任意列收缩，即 $\sum_j C_j^* C_j\le1$。取 Schwartz 核 $k$ 使 $\widehat k(\omega)=\int e^{\mathrm is\omega}k(s)\,ds$ 支在 $\omega\le-1$。对 $T>0$ 写
$$
       C_j[T]=\int T^{-1}k(s/T)\alpha_s(C_j)\,ds .
$$
则每个固定 $m$ 有
$$
     \boxed{\qquad
       \left(\sum_j\|C_j[T]z\|^2\right)^{1/2}
              \le C_k\sqrt{T h_L(z)}+C_{k,m}(T/L)^m .
               \qquad}                                             \tag{2}
$$
对有限组生成代数内的有限列使用上一步的 $H$，将所有时刻的时间平移都换成它的共轭。$|s|\le L/4$ 完全一致，其余由列范数和 Schwartz 尾支付。对于换过的列，谱转移使 $H<1/T$ 的部分没有输出，见在两槽上以 $H$ 谱积分时的乘子 $\widehat k(T(E_{\rm out}-E_{\rm in}))$。可先取两槽紧谱投影，在有正余量的矩形分割上用有限和及时间矩传递。$H\ge1/T$ 的输入范数至多 $\sqrt{C T h_L(z)}$，余下列范数至多 $\|k\|_1$。对有限列在矩阵单位球上强逼近后再穷尽即可。更一般的转移核可以先乘一个绝对可积的空间平移核，限于 $|\Delta x|<L/4$，将 $L$ 的几何余量相应扣除。

## 有小推进模的空间平移

写 $\tau_p$ 为时空平移共轭。设一列 $z_j$ 满足
$$
 \limsup_j h_L(z_j)\le C L^{-\epsilon},\qquad
 \limsup_j \sup_{|b|\le\theta}\|(U_b-1)z_j\|\le C\theta
                \quad(0<\theta\le1/8),\qquad 0<\epsilon\le1 .       \tag{3}
$$
$U_b$ 为所需坐标轴的实 Lorentz 推进，参数是快度。则对 $|p|\le c L^\epsilon$，
$$
    \boxed{\qquad
      \limsup_j\sup_{C\in\mathcal N_L,\ \|C\|\le1}
       |\omega_{z_j}(\tau_p C-C)|
                           \le C' (|p| L^{-\epsilon})^{1/3}.
             \qquad}                                                \tag{4}
$$
常数允许依赖 (3) 的两项上盖。证明不需要变换过的态仍有 (3) 的能量尾。对单个水平坐标位移 $x$，取 $s=x/\sinh\theta$。先沿推进后的时间单位方向走 $s$，再沿原时间方向走 $-s\cosh\theta$。第一段由协变性转回原方向，状态换回 $z_j$ 付 $O(\theta)$。几何上小推进把远区送入 $\mathcal N_{c_1 L}$ 对应区域，因为空间长度减绝对时间至少乘 $e^{-\theta}$。对推进后的倾斜菱形仍可使用同一时钟，具体说明见下段。第二段测量区域的余量仍为 $c_2 L$，只需 $|s|\le c_3L$。由 (1)，总误差至多 $C(\theta+\sqrt{|x|L^{-\epsilon}/\theta})$。选择 $\theta=(|x|L^{-\epsilon})^{1/3}$ 即得，较大的常数范围用平凡上盖。两轴逐次位移和一次普通时间位移只改固定几何常数。

这里只需对有限组生成元同时取外截断。若变换后某菱形没有同一圆盘的轴向菱形包住，可直接在局部时间稿中检查两项支撑。对任一时刻的整个倾斜菱形，$\chi_R-f$ 的零时支撑与它严格类空分离，因零面上一切外点都满足这个条件。故局部时间稿在 (2) 前用小宽度磨光的应力仍对易。相同理由给对 $O$ 外的每个有界面乘法的对易，因为它们由外面的局部乘法生成，圆周边界的面迹可以忽略。平滑酉、型域延拓与实时间求导逐字沿用该稿 (2)–(3)，不需假设大菱形代数具有额外的可加性。
