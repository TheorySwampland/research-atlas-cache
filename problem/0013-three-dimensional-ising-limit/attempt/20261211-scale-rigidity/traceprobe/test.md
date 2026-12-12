# 一枚缩盘的逆能量权检验

固定原题三维最近邻单位耦合、精确临界、零场无限体积自由态。沿用[缩盘时间轴](tiny.md)、[条件质量矩](multiplier.md)、[单磁反演](inversion.md)、[类时相位](phase.md)和各自的候选前提。以下给出单一方向的等价判据。检验只用点波、真实盘图第一块和同一条切线的二点，无需给定磁维数。

设 $K(1)=1$，$\psi_{t,x}=\Psi(i t,x)$，$\psi_t=\psi_{t,0}$，$t>0$、$x\in\mathbb R^2$。在 $L^2(S(E)dE)$ 中按[时间轴稿](tiny.md)定义投影 $E_1^S$，其中 $K(t)=\int_0^\infty e^{-tE} S(E)\,dE$。所投空间是 $E\mapsto \int_0^1 J_0(2\sqrt{Er})f(r)dr$ 的闭张成，$f$ 可在零处非零，光滑紧支于 $[0,1)$。置
$$
 \begin{split}
     D_X(s;t,x)&=
       \frac{\langle\psi_{t,x},(1+e^{-\pi/s}\Delta_{D_s})^{-1}
                                            \psi_{t,x}\rangle}{K(2t)},\\
     d_X(r)&=\frac{\|E_1^S\psi_r\|^2}{K(2r)}.
 \end{split}
$$
$D_s$ 为时间零、原点中心、半径 $s$ 的增广开盘。$\psi_r$ 在时间轴表示中为 $e^{-rE}$。

**判据。** 完整 C 等价于对每枚实际切线 $X$，各有一列 $s_j\downarrow0$ 使
$$
       \boxed{\qquad
         \limsup_j D_X(s_j;t,x)
                     \le d_X\big(t+|x|^2/t\big)\qquad(t>0,\ x\in\mathbb R^2).
               \qquad}                                             \tag{1}
$$
同一 $X$ 下各测试共用该列。只需在空间轴心 $x=0$ 和时空参数的可数稠密族上检验。实际模型上的上盖尚待证。

取 (1) 这列上的一个弱算子聚点 $R_1$。在 $x=0$ 处，[时间轴夹逼 (6)](tiny.md)给出反向，故 $R_1-E_1^S\ge0$ 消去所有 $\psi_t$。这些波在时间轴磁空间张成稠密。[质量乘子 (1)–(3)](multiplier.md)便给 $K(r)=r^{-2d}$。

这时对任一 $\lambda>0$，$E_\lambda^S$ 正是[单磁反演 (1)](inversion.md)中 $C_\lambda^\sigma$ 限到时间轴磁子空间。确实对该子空间单用 $(-s,s)$ 的轴图，[区间模群 (3)](penalty.md)有同一分式作用，故 $(s/\pi)\log\Delta_{0,s}$ 也在时间轴热波上等于 $\mathsf I H\mathsf I-s^2H$，此处 $\Delta_{0,s}$ 专指该幂权的时间轴模算子。热波张成是第一项的算子核，因 $\mathsf I\psi_t=t^{-2d}\psi_{1/t}$。其强预解极限和[缩盘时间轴 (1)](tiny.md)识别同一投影。因此
$$
               d_X(r)=\frac{1}{\Gamma(2d)}
                         \int_0^{2/r}e^{-u}u^{2d-1}\,du .
$$
[单磁反演 (1)–(2)](inversion.md)给 (1) 右边在全部 $x$ 处的反向。由正差 $R_1-C_1^\sigma$，它消去全部 $\psi_{t,x}$，后者在单磁空间稠密。因此
$$
                   \Pi_\sigma R_1=C_1^\sigma .
$$
可数稠密测试足够，因为正热时内紧集上的点波范数连续。

在换元场 $X_{[\lambda]}$ 上用单位门槛的结论，换回原场就是门槛 $\lambda$。具体在原场中 $s$ 改为 $\lambda s$，图权 $e^{-\pi/s}$ 不变。按[相位稿 (7)](phase.md)，每一门槛至少有一枚 $R_\lambda$ 满足 $\Pi_\sigma R_\lambda=C_\lambda^\sigma$。于是[相位稿 (1)](phase.md)只取 $A=1$ 便有严格支撑，因而得到完整 C。

反之 C 给出唯一切线，按方差归一及尺度流必为伸缩固定点。由[固定情形](inversion.md)单磁压缩总取几何下盖，故 (1) 是沿所有 $s\downarrow0$ 的等号。
