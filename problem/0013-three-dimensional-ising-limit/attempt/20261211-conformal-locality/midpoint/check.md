# 真面公式与磁权公式的核对

范围限于[真面换算](../light/plane.md)与[磁权公式](../light/magnet.md)的计算和极限。特别是 08 的[通量公式](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)、02 的[增广网二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)、[参考标量波](../../20261211-ising-c4-02-entropy/scalar.md)与[模判据](../../20261211-ising-c4-02-entropy/charge.md)、06 的[线段延拓](../../20261211-c4-06-exterior-response/filter/segment.md)按候选输入。下文未重新检查从原格到这些输入的链条。

## 从通量到法向导数

令 $E^2=M^2+p^2+k^2$，$b=(E+p)/\sqrt2$，约定内积右线性，实时间平移相位为 $Et+px+ky$。在第一槽出现的 $v$ 正半轴变换是 $i/b$。有正阻尼时为 $(\epsilon-i b)^{-1}$，乘 $T_{vv}=b^2 c_T$ 后模由 $b|c_T|$ 支配。切口积分 $\int h''(c)e^{ipc}dc$ 给 $-p^2\widehat h(p)$。于是反对称内积的第一项因反线性给 $+i$，第二项相减再给 $+i$，除 $i\sqrt2$ 得 $\sqrt2\Re$。这核实了[真面 (2)–(3)](../light/plane.md#从通量到真面)的符号。

取 $P^2=p^2+k^2$。按守恒可直接写
$$
 \sqrt2\,\frac{T_{vv}}b
  =\frac{E+p}{E^2}T_{xx}+\frac{2k}{E^2}T_{xy}
       +\frac{k^2}{E^2(E+p)}T_{yy}.
$$
同时反转 $p,k$ 并取平均得 $T_{xx}/E+k^2 T_{yy}/(E(M^2+k^2))$。乘 $p^2$ 后用 $p^2 T_{xx}=E^2T_{tt}-2kE T_{ty}+k^2 T_{yy}$ 合并，得到[真面 (4)](../light/plane.md#守恒与两个低动量余项)。在该稿的静止振幅记号中，余项精确为
$$
 L=\frac{k^2 E^2(a-d)+2pk E M c_0}{P^2(M^2+k^2)} .
$$
横混合项允许因轴定向改变符号。令 $A=|k|E/(P\sqrt{M^2+k^2})$，则 $A\le1$ 且 $A\le |k|/P+|k|/\sqrt{M^2+k^2}$。两项分开受 $A^2$、$2A$ 乘振幅上盖。因 $k^2\widehat g_R(k)=R\,l(Rk)$，固定共同时间磨光后，误差向量的范数平方受常数乘
$$
    \int R^2 |l(Rk)|^2 |k|\,dk =\int |l(q)|^2 |q|\,dq
$$
控制。这里用 $\int k^2/P^2\,dp=\pi |k|$ 及 $\rho([0,L])\lesssim L$，谱中的 $d^2P/E$ 由余项前 $E$ 和共同时间窗支付。仅有弱收敛足够，因为截断相对时间得到的 $F_\delta$ 强趋于 $F$，而 $k=0$ 无谱质量。

对局部荷，$\Delta V=2h$，$V=\int |x-c|h(c)\,dc$，故右、左磁窗处的斜率差为 $2\int h$。根据[推进荷的单槽计算](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#单个锐时插槽)的恒定空间平移部分，局部动量与 $X(f)$ 的交换子为 $iX(\partial_x f)$。分部到磁核给 $-i\partial_x K$。再用 $\partial_tT_{tt}=\partial_x T_{xt}+\partial_y T_{yt}$，对空间测试分部又给一个负号，故
$$
 -2iJ_\gamma(V)=i (V'_1-V'_2)[\partial_{x_1}K]_{A,C}.
$$
于是 $-J_\gamma(V)$ 给正的二点导数项。逆质量项用 $q'(0+)=-\lim_{\epsilon\downarrow0}\langle E e^{-\epsilon E}\ell(f),F\rangle$，$k^2\widehat g_R$ 在原空间给 $-g_R''\to -2$，故贡献 $+2E[w_D(h)F]$。

对这一边界值，亦可直接套用 03 的[局部波方程初值 (4)–(6)](../../20261211-ising-c4-03-even-channel/wave.md)。该处内积槽次序与这里相反，且所记 $N(f)$ 等于 $-w_D(f)$。在实空间涂抹之后，带共同时间窗的真空波可先以固定紧支横窗处理。远带逐个由楔实子空间消去，质量函数 $-M^{-2}$ 先作有界实截断，去截断时由带 $E$ 的真空谱控制。此处的实偶相对时间窗使 $F_\delta$ 仍为实向量。固定共同时间宽后，相对时间趋零和横截断送无穷可交换。未用裸真面磁波属于模差型域。

## Mellin 系数和线段标度

沿用[磁权稿](../light/magnet.md)的 $\delta=d-1/2$，与上节相对时间宽的记号无关。设 $z$ 在右半平面。参考长度波的变换为
$$
 \int_0^\infty R^{1/2-i\xi}(2z)^{-\delta}
                      R^{d-1}e^{-R^2/(4z)}\,dR
   =2^{-i\xi} z^{(1-\delta-i\xi)/2}
                  \Gamma((1+\delta-i\xi)/2).
$$
用于右端时取 $z=z_1/(4b)$，用于左端时先取 $z=\bar z_2/(4b)$ 再共轭。因此两虚部同号，Mellin 因子为 $\exp(i\xi(\log z_2-\log z_1)/2)$。横向 Gaussian 积分后 $b$ 的幂为 $\delta-1/2=d-1$，系数
$$
        c_d^2\,2\sqrt\pi\,4^{\delta-1}\Gamma(d)
                            =\frac1{2\Gamma(\delta)}.
$$
在异侧紧支上 $\arg z_1-\arg z_2$ 与 $\pm\pi$ 保持正距，Gamma 乘积的指数衰减足以支付全部固定阶导数，先涂抹后去虚时阻尼一致。两幂 $(z_1+z_2)^\delta(z_1z_2)^{(1-\delta)/2}$ 的总相位趋 $i$，模为 $L[w(1-w)]^{(1-\delta)/2}$。于是旧坐标中参考减真实为 $i L r^{-2d}P(w)$。新 $v=(t+x)/\sqrt2$ 将模差乘 $\sqrt2$，这一因子与真面公式的分母相消。

参考项中 $\partial_c^2$ 给 $-2\partial_u$ 作用于内积核，等时处恰为 $\partial_{x_1}r^{-2d}$。扣去上段所得的差得到 $-r^{-2d}P''(w)/L$。另一方面固定两磁点时，[平面线段式](../shellflux/segment.md)的切口推前由 $c=x_2+L\ell/r$ 给 $r/L$。相消后是 $r\Lambda(r,rw)=-r^{-2d}P''(w)$ 的磁权平均。中点上对数比导数为 $4$，前幂的二阶导数与自身之比为 $-4(1-\delta)$，故 $-P''(1/2)$ 的被积权为 $4(1-\delta+\xi^2)$，严格正。

核验中未见上述系数、符号或极限次序需要修改。该计算给出非尺度情形的正号，仍待从模型性质独立排除该正号。
