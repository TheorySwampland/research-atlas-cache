# 局部读数随中心向相反方向平移

为[光滑复合式](smooth.md)准备估计。沿用主端[平面远磁荷](../plane/charge.md)及[原复合式](../plane/compose.md)的输入，另用 t13s [镜奇磁首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)。这里不要求尺度律或者回返。允许场律随 $h$ 变化，统一按固定高斯体窗方差一定标。$\alpha,\beta$ 为全尺度磁幂的两端，
$$
        1/2<\alpha\le\beta<3/4,\qquad
     \frac{g(r)}{g(h)}\lesssim(h/r)^\alpha,\quad
         g(h)\lesssim h^{-\beta}\qquad (0<h\le r\le1).
$$

$X,Y$ 是同律独立的体切线，面窗上仍以 $D=X-Y,S=X+Y$ 表示。对于一个真面奇柱函数 $V$，写
$$
        p(V)=\mathcal L_X E_Y V(D),\quad
        d(V)=\mathcal L_X E_Y S(\nabla V(D)),\quad
        b(V)=\partial_s|_0\mathcal L_X E_Y V(D_s).
$$
这里 $D_s(w)=X(e^s w)-Y(e^{-s}w)$。由交换，这与[主端 $p,d,b$](../plane/compose.md)一致。

在中心 $z$、尺度 $h$ 上，设 $a_h$ 是 $X(h\cdot)$ 的参考标准差，$a_h\asymp g(h)$，$\widehat X=X(h\cdot)/a_h$。微观系数 $p_h,d_h,b_h$ 对 $\widehat X$ 计算。固定的 $V$ 取实光滑窗的有限维光滑函数，整体翻号奇，各阶正次导数有界。施加两张面坐标镜平均使 $V$ 在两镜下不变，三个系数均保持。假定 $p_h$ 一致离开零。置
$$
 \begin{split}
 U_h(z)&=\frac{a_h}{p_h}\,V\left(
                \frac{X(z+h\cdot)-Y(z+h\cdot)}{a_h}\right),\\
 J_{i,h}(z)&=\frac{a_h}{p_h}\,\partial_t|_0 V\left(
     \frac{X(z+t e_i+h\cdot)-Y(z-t e_i+h\cdot)}{a_h}\right),
                               \qquad i=1,2 .
 \end{split}                                                        \tag{1}
$$
$U_h$ 在交换两层下为奇，$J_{i,h}$ 为偶，二者都整体翻号奇。$J_{i,h}$ 关于穿过 $z$ 的第 $i$ 坐标镜为奇，因 $V$ 有该对称。微分只打在固定光滑窗上。Wick 给每一固定有限次范数的上盖 $C g(h)$ 和 $C g(h)/h$。

## 两项投影

令 $\mathscr E_r(z)$ 表距离 $z$ 至少 $r$ 的全部两层**体**记录。以下 $C_0 h\le r\le1$，$C_0$ 可固定充分大以包含 $V$ 的窗支撑。取一枚固定光滑径向概率面窗 $\rho$，记
$$
  U^0_h(z)=D(\rho_{h,z}),\qquad
  J^0_{i,h}(z)=\partial_{z_i} S(\rho_{h,z}).
$$
对某个 $\epsilon>0$ 有
$$
 \boxed{\begin{aligned}
 \left\|E[U_h-U^0_h\mid\mathscr E_r]\right\|_\infty
                              &\lesssim g(r)(h/r)^\epsilon,\\
 \left\|E[J_{i,h}-J^0_{i,h}\mid\mathscr E_r]\right\|_\infty
                              &\lesssim \frac{g(r)}r (h/r)^\epsilon.
 \end{aligned}}                                                     \tag{2}
$$
不相减时各自也有去掉 $(h/r)^\epsilon$ 的上盖。

第一式是[两层平滑](../../20261211-tangent-uniqueness/transport/tree.md)的局部步骤。下面一起核对两项，特别说明第二项的磁偶极定标。平移到 $z=0$。对任一单层支在 $C h$ 内的实读数 $B$，按 t13s [图样比较 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)，其内记录给出 $r$ 外部后的条件密度对无条件律的偏差 $\delta_X$ 满足
$$
                \|\delta_X\|_\infty\le C g(r)/g(h).
$$
在内记录变量上对第 $i$ 坐标镜取奇部，另有
$$
       \|\delta_X^{\rm odd}\|_\infty
                   \le C (h/r)g(r)/g(h) .                          \tag{3}
$$
由 t13s [镜奇磁首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)首行的磁项即可对翻号奇部分使用；翻号偶部分可用 t13t [镜奇界 (1)](../../20261211-conformal-locality/fold/vector.md)中更小的 $g(r)^2/g(h)^2$。先对内、外部有界连续柱函数传格极限，绝对一阶矩界按单调类给出密度界。$Y$ 的密度类似。两层同时条件后是乘积密度。在 $\delta_X\delta_Y$ 这一项，$U_h$ 只付 $C g(h)[g(r)/g(h)]^2$。$J_{i,h}$ 关于两层同时反射为奇，乘积中必取一份镜奇部，故只付 $C(g(h)/h)(h/r)[g(r)/g(h)]^2$。两项都有严格幂余量。常数项由翻号为零。

剩下只含一份偏差的两项，各自只须处理单层边际。记
$$
   V_h^X=E_Y U_h(0).
$$
它的磁荷为一，确实按空间和单位换元，$\mathcal L_X E_Y V((X(h\cdot)-Y(h\cdot))/a_h)=p_h/a_h$。另由 $Y$ 的独立平移不变性，
$$
    E_Y J_{i,h}(0)=\partial_t|_0\tau_{t e_i} V_h^X ,
$$
其中 $\tau$ 将全部测试支撑平移。$Y$ 层在 $U_h$ 上与 $X$ 层相差负号，在 $J_{i,h}$ 上相同。故 $U_h-U^0_h$ 的单层边际磁荷均为零，应用[有号首项](../../20261211-tangent-uniqueness/higher/signed.md)得 (2) 首行。对镜奇的 $E_Y(J_{i,h}-J^0_{i,h})$，要把一阶偶极消去。

## 镜奇消去

取[角导数 (2)](dipole.md)的远窗 $J_{i,L}$ 及分母 $p_L(0)$，在本节把远窗改名为 $B_{i,L}$，以免和 (1) 冲突。对任一固定局部单层可积读数 $F$，若 $\partial_t|_0\tau_{te_i}F$ 存在于二次空间，则
$$
       \lim_{L\to\infty}\frac{E[B_{i,L}\,\partial_t|_0\tau_{te_i}F]}
                              {p_L(0)}
                         =\mathcal L_X F .                         \tag{4}
$$
这里只用平移，把位置导数反向移到远端窗上。所得远窗密度为 $\partial_i(-V_i\cdot\nabla\varphi_L)$，$V_i(x)=x_3e_i-x_i e_3$，绝对质量 $O(L^{-1})$。它对 $K(|x|)$ 的积分恰为 $p_L(0)$。可先对双点函数应用同时旋转，再微分近点的第 $i$ 坐标；或分部积分并用 $V_i\cdot\nabla K=0$。由[远端相对估计 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)及 $p_L(0)\asymp K(L)/L$ 即有 (4)。这一步不需要对一般光滑 $F$ 预先延拓单面梯度公式。

为说明 (4) 足够，取单层镜奇、翻号奇的 $B$，支在半宽 $C h$ 内，$\|B\|_1\le C g(h)/h$，且 $E[B B_{i,L}]/p_L(0)\to0$。以 $P_h=\partial_{z_i}|_0 X(\rho_{h,z})$ 作同型参考。令 $W$ 为 $r$ 外任意可积单层读数。由 t13s 镜奇首项的最后一行，
$$
 \begin{split}
 &\big| E[B W]E[P_h B_{i,L}]-E[P_h W]E[B B_{i,L}]\big|\\
 &\qquad\le C\frac{g(r)}r (h/r)^\epsilon E|W|\,
                                       \frac{g(L)^2}{L}\quad (L\gg1) .
 \end{split}                                                        \tag{5}
$$
具体先在原格写行列式，两个配对都保留同一镜奇磁首项时行列式为零，余项按两个距离各自的幂支付。与 $B_{i,L}$ 的配对多付其一次范数 $O(g(L))$。内端和参考读数的尺度上盖均为 $C g(h)/h$，可对每组固定 $h,r,L$ 传递。外读数先用有界连续柱读数再延拓。由 (4)，$E[P_h B_{i,L}]/p_L(0)\to1$。故 (5) 除以 $p_L(0)$ 送远给所要的单层投影界。应用于 $B=E_Y(J_{i,h}-J^0_{i,h})$，恰由 (4) 和两个平移前读数的磁荷相同消去主项，证毕。

## 积分读数的二次界

置 $L_h(f)=\int f(z)U_h(z)\,d^2z$。$f$ 支于固定紧片且有界。由 (2) 第一行，若两中心距 $s\gg h$，在两处用互不相交、半径固定小倍 $s$ 的体壳作条件预测，残差的协方差至多 $C g(s)^2(h/s)^{2\epsilon}$。两次替换用 t13s [开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)。近对用 $C g(h)^2$。缩小 $\epsilon$ 使 $2\beta+2\epsilon<2$，即得
$$
        \left\|L_h(f)-D(\rho_h*f)\right\|_2
                               \le C\|f\|_\infty h^\epsilon .       \tag{6}
$$
对任意固定有界紧支 $f$，$D(\rho_h*f)-D(f)\to0$ 于二次空间，可用面积二次范数逼近以及面内二点的行和界。这些界允许切线变化。对 $z$ 所在任意半宽 $r$ 方片或环带 $B$，$h\le r\le1$，用 (2) 的未减项同理有
$$
         \|L_h(f\mathbf 1_B)\|_2
                    \le C\|f\|_\infty r^2 g(r).                    \tag{7}
$$
$U_h^0$ 对应的 $L_h^0$ 也有 (6)–(7)。$r\asymp h$ 时 (7) 对任一固定有限次范数成立，此时直接用 Minkowski。对中心 $z$ 平移的一组截断窗，在 (6) 后去掉 $\rho_h$ 的误差对 $z$ 一致，因为这些固定形状的截断窗在面积二次空间中构成紧族。
