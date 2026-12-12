# 一枚点波的能量交换子和短距下界

Lacia，`ising-02`。固定三维最近邻单位耦合、精确临界零场无限体积自由态的单枚实际磁切线 $X$，$K_X(1)=1$。采用 03 的[标准部分质量坐标](../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标)、[能量图的第一块](../../20261211-ising-c4-03-even-channel/support/hardy.md#投影的正差)、[单磁质量](../../20261211-conformal-locality/light/scalar.md#磁质量)和[整场还原](../magnet.md#从真空向量到算子)的候选前提。消去主值核的计算同 03 的[内部质量通量 (2)](../../20261211-ising-c4-03-even-channel/balance/flux.md#在伸缩轴上作一次交换)，这里用实际时间能量。全程只用磁场网自身，不需要先有真空分离、模谱矩或不变测度。

## 结论

$H$ 表时间能量，$R$ 为全未来锥真空图的第一块。记
$$
  \psi_r=X(ir e_0)\Omega,\qquad S_X(E)=2\pi\rho_X((0,E]),\qquad
  K_X(t)=\int_0^\infty e^{-tE}S_X(E)dE .
$$
定义一份由二点和单个图投影读出的差
$$
    G_X(r)=\left(\int_0^\infty e^{-rE}\sqrt{S_X(E)}\,dE\right)^2
                 -4\pi\Im\langle H\psi_r,R\psi_r\rangle .
$$
内积第二槽线性。则
$$
        \boxed{\quad
             G_X\text{ 完全单调},\qquad
             r^2G_X(r)\text{ 非增},\qquad
             G_X(1)=0\ \Longrightarrow\ X\text{ 为整场固定点}.
               \quad}                                              \tag{1}
$$
故对任一非固定切线和所有 $0<r\le1$，
$$
      \boxed{\qquad
         G_{\sigma_{\log r}X}(1)\ge\frac{G_X(1)}{rK_X(r)}
                                   \ge c_X r^{2\beta-1}.
                \qquad}                                           \tag{2}
$$
这里 $\sigma_{\log r}X=X(r\,\cdot)/\sqrt{K_X(r)}$，$\beta<3/4$ 是严格滑动上幂。特别，若每条切线各有一列短距使 $rK_X(r)G_{\sigma_{\log r}X}(1)\to0$，则所有切线固定，按[原格固定点选择](../../20261211-conformal-locality/light/selection.md#回到全部正实格距)得到完整 C。尚未获得所需上盖。与 [ray 的余项下界 (5)](../ray/gap.md#跨尺度限制)相比，这里对象不同，不要求模期望有限。

## 交换子在质量坐标的表示

用 03 的[质量标准部分](../../20261211-ising-c4-03-even-channel/support/current.md#磁质量的标准部分)分解。记 $P$ 为标准投影，$d\rho_{\rm s}$ 为磁质量标准部分，$S_{\rm s}(E)=2\pi\rho_{\rm s}((0,E])$，$S_\perp=S_X-S_{\rm s}$。在标准部分令 $x=\log m$，$d\rho_{\rm s}=\|a(x)\|^2dx$。若标准磁质量为零，以下取 $a=0$。由[联合动量表示](../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标)，置 $c=E/m\ge1$，它在速度空间 $d\eta$ 上的边际为 $2\pi dc$。换作 $dE\,d\eta$，任意仅依赖 $E$ 的单磁谱函数 $f(E)$ 投到标准部分，成为
$$
      f(E)V(E)(\eta),\qquad V(E)(\eta)=c^{-1/2}a(\log E-\log c).
$$
这就是[能量图](../../20261211-ising-c4-03-even-channel/support/hardy.md#能量表示)去掉空间二阶导数的版本。特别 $\|V(E)\|^2=S_{\rm s}(E)$，$V(E)$ 在 $E>0$ 强连续，由 $a$ 在左半直线上的二次平移连续性。

非标准部分 $R=1$，对交换子贡献为零。标准部分在 $dE$ 中的 $R$ 是正时间投影压到正能量半轴，核为
$$
        \tfrac12\delta(E-F)+\frac{i}{2\pi}
                      \operatorname{pv}\frac1{E-F}.
$$
故 $-i[H,R]$ 的核为常数 $1/(2\pi)$ 乘速度空间恒等算子。先对光滑紧支向量值能量波直接算，再对 $e^{-rE}V(E)$ 以能量一次图逼近，其在 $L^1(dE)$ 也收敛，因 $(1+E)^{-1}$ 在正半轴平方可积。左侧只按型定义，不要求 $R\psi_r\in\operatorname{Dom}H$。于是
$$
       4\pi\Im\langle H\psi_r,R\psi_r\rangle
              =\left\|\int_0^\infty e^{-rE}V(E)dE\right\|^2 .       \tag{3}
$$

## 固定比的单调性

定义
$$
   L(E,F)=\sqrt{S_X(E)S_X(F)}-\Re\langle V(E),V(F)\rangle\ge0 .
$$
(3) 给 $G_X(r)=\iint_{(0,\infty)^2}e^{-r(E+F)}L(E,F)dE\,dF$，即得完全单调。固定 $s>0$，算术几何平均的变分式给
$$
 \begin{aligned}
   2 L(E,sE)=\inf_{t>0}\Bigg(&t S_\perp(E)+t^{-1}S_\perp(sE)\\
           &+2\pi\int_{-\infty}^{\log E}
             \left\|\sqrt t\,a(x)-t^{-1/2}a(x+\log s)\right\|^2 dx\Bigg).
 \end{aligned}                                                      \tag{4}
$$
确实展开平方，用 $x=\log E-\log c$，只需对 $t S_X(E)+t^{-1}S_X(sE)$ 取下确界。各 $t$ 的式子随 $E$ 非降，故 $L(E,sE)$ 也非降。将积分中的两能量同时换元为 $E/r,F/r$，即得 $r^2G_X(r)$ 非增。

## 等号

若 $G_X(1)=0$，则 $L(E,F)=0$ 对几乎处处的能量对成立。由 $S_X(E)>0$ 和 Cauchy 等号，$S_{\rm s}=S_X$，$V(E)=\sqrt{S_X(E)}v_0$，其中 $v_0$ 为同一单位向量。此处固定一枚合格的 $F$ 即可。$S_X(E)>0$ 用[原始谱 (3)](entropy.md#未平滑的比较图)，并且由标准质量的绝对连续性，$S_X$ 此时连续。标准投影因而保持全部磁波，按[轴图的真空支撑](../axis.md#由单场波得到真空分离)得到真空分离。

由 $V(E)$ 的定义，对于任意 $s>0$，
$$
          a(x+\log s)=\sqrt{S_X(sE)/S_X(E)}\ a(x)
                           \qquad\text{几乎处处 }x<\log E .
$$
固定 $s$，任意两份 $E$ 的左射线相交处都有非零的 $a$ 质量。因此比值与 $E$ 无关。连续乘法性给 $S_X(E)=C E^{2d-1}$，于是 $K_X(r)=r^{-2d}$。在 $dE$ 上的模群为普通酉伸缩，故将 $\psi_r$ 送到 $e^{dt}\psi_{e^t r}$。用平移关系及[磁场还原](../magnet.md#从真空向量到算子)得整场固定。这个论证并不需另用[单磁不变性刚性](reduce.md)。

最后 $S_{\sigma_{\log r}X}(E)=S_X(E/r)/(rK_X(r))$，$R$ 在同一整锥换单位下保持，故 $G_{\sigma_{\log r}X}(1)=rG_X(r)/K_X(r)$。按 (1) 得 (2)。
