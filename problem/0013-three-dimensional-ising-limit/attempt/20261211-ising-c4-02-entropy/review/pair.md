# 分离横窗的双楔复核

ising-c4-02，Lacia。复核对象为 [分离横窗](../audit/disjoint.md) 的本地 2026-12-11 20:31 PST 稿，以 (13a) 后注明的修正式为准。结论为在该页列出的上游条件下，其 (1) 的推理可通过。这里另记核验过的几处细节，并给本页使用的真空尾的独立积分上盖。全部同样适用 [有限轨道窗](../balance/ward.md)。不涵盖原格的全部上游推导，不把小区域网和增广网的截锥相认。

## 移动扩楔与图

内积右线性。按原稿 $W_x=\{u<4\delta,\ v>-4\delta\}$。原紧测试 $A_*$ 在 $W(0,0)$，推进中心取扩楔顶点。其 $\operatorname{Ad}V_s$ 推进轨道有 $u=4\delta+e^{-s}(u_*-4\delta)$，$v=-4\delta+e^s(v_*+4\delta)$。限制 $|s|\le\frac12\log(1/\delta)$ 后，离两条轴的余量均至少 $c\sqrt\delta-4\delta$，的确落在 $W(-\delta,\delta)$。反向取另一中心 $(-4\delta,4\delta)$，推进方向也反过来。这里两个扩楔并非互补。

$A$ 为不截断的实 Gaussian 卷积，$A_0$ 再乘 Gevrey 截断，$x=A\Omega,\ x_0=A_0\Omega$。与 $A$ 同真空向量的代表是
$$
 D'=J_x\alpha_{i\pi}(A)J_x,\qquad \alpha_s=\operatorname{Ad}e^{isB_x}.
$$
这一步取正虚移，因 $\Delta_x^{1/2}=e^{-\pi B_x}$，且 $A$ 自伴。右边在 $M_x'$ 有界，一般不自伴。$D'$ 的实推进轨道导数落到有固定虚移的 Gaussian 上。$\delta$ 改变时，推进与 $J_x$ 都由同一次平移共轭得到。故 $A,D'$ 及各自伴随均强收敛，虽未用算子范数收敛。

令 $j=j^P_+$，其支为 $|u|<\delta,\ v>-\delta$。切向有界截断及 [08 实应力 (2)](../../20261211-ising-c4-08-even-spectrum/operator.md) 使 $j$ 属于 $M_x$ 的标准实子空间。取 $L_n=L_n^*\in M_x$，$L_n\Omega\to j$。对对楔紧测试 $C_1=C_1^*$，有
$$
 \langle C_1\Omega,D'L_n\Omega\rangle
      =\langle C_1\Omega,L_n D'\Omega\rangle
      =\langle L_n\Omega,C_1x\rangle .
$$
这里没有交换 $C_1$ 与 $D'$。把两项都取极限再用通量即得原稿 (9)。令 $z=P_\delta x_0+A_0j-D'j,\ w=(A_0-A)j$，对偶标准实空间中的 $c$ 满足 $\langle c,z\rangle=\langle w,c\rangle$。因此 $(z+w)/2$ 和 $(z-w)/(2i)$ 均在正标准实空间，确有 $z\in\operatorname{Dom}S_x,\ S_xz=w$。

## Gevrey 与尾的大小

$u$ 窗为 $\lambda_\delta$，纵向阶跃为 $\rho_\pm$，固定阶 $1<\sigma<2$。用 $a,b$ 做谱变量并先积 $k$，
$$
 \frac{db\,dk\,dM}{b}=\frac{da\,db\,dk}{\sqrt{2ab-k^2}},\qquad
 \int_{|k|<\sqrt{2ab}}\frac{dk}{\sqrt{2ab-k^2}}=\pi .
$$
$T_{vv},T_{yv}$ 的真空系数分别有 $C b^2,C b\sqrt{ab}$ 界。在 $b>0$ 上，纵窗变换是其导数的变换除以一次 $b$，忽略常数相位。用紧支纵窗截断逼近，远端另估。由此对两类真空向量有
$$
  \|j^F_\pm\|^2+\|j^G_\pm\|^2
  \le C_N\int_0^\infty\!\!\int_0^\infty
        (b^2+ab)(1+\delta a+\delta b)^{-N}\,da\,db
  \le C\delta^{-4}.                                                  \tag{1}
$$

对 $V_s j$ 先在 $s=0$ 附近按测试变换。两项指数权仅由固定的张量指标产生，其余按尺度一上的两组紧窗估计。纵向用 $\partial_v\rho_\pm$ 吸收阶跃，检验 $n$ 次 $s$ 导数后，再付固定阶 $N$ 次普通导数以作 Fourier 分部。对一次伸缩，$(r\partial_r)^n=\sum_{l\le n}S(n,l)r^l\partial_r^l$，$l!S(n,l)\le l^n$。当 $r$ 支在固定紧集，$l^n(l!)^{\sigma-1}\le e^n(n!)^\sigma$，额外固定次数的导数只付指数量。紧集在 $s$ 邻域取统一上盖。故 (1) 的范数上界乘 $C^{n+1}(n!)^\sigma$ 即足以控制 $n$ 阶推进导数。这也给逐能带微分后解除截断的支配条件。

$\alpha_s(P_\delta)$ 从 $b$ 图范数到 Hilbert 范数的导数至多 $C^{n+1}(n!)^\sigma\delta^{-1}$，因为 $H_g(w)$ 换成 $e^s H_g(4\delta+e^{-s}(w-4\delta))$，尺度一的核仍是同类紧窗。$V_s x_0$ 的 $b$ 图导数由核转移支付，推进带来的 $e^{|s|}$ 被 Gaussian 吸收。这里要求 $A_0$ 是平滑 Gevrey 截断。与上一段及乘积法则合并，可在原稿 (11) 取 $p_0=2$。因 $\|w\|\le C\delta^{-2}e^{-c\log^2(1/\delta)}$，对 $\ell=c\log^2(1/\delta)/(2\pi)$，
$$
 \|z\|\le e^{\pi\ell}\|w\|+
                  C\delta^{-2}\exp(-c'\ell^{1/\sigma}).
$$
后一项快于任意正幂正是因为 $2/\sigma>1$。不必对 Tomita 作全谱逆。

## 半片交换及弱尾

令 $L=d_0/\delta$。对 $|v|\gtrsim L$ 的两种尾用 (1) 的积分，纵向衰减换成 $1+Lb$。分开两项即得
$$
 \|r^F_\pm\|^2\le C\delta^{-1}L^{-3},\qquad
 \|r^G_\pm\|^2\le C\delta^{-2}L^{-2}.                               \tag{2}
$$
对于 $G$，再限 $b\ge\epsilon>0$ 时上界可多乘任意 $(1+L\epsilon)^{-N}$。向量在 $\ker b$ 上无分量，所以有界且弱趋零。固定 $\delta$ 改送 $L\to\infty$，两尾均在范数中消失，全流真空波为零。$T_{uv}$ 的缝项来自 $\rho_\pm'$，支在 $|u|,|v|\le\delta$，与两紧支端严格类空。

对紧流的正确等式是
$$
   P^{\rm loc}x=D'j_+^{P,\rm loc}+A j_-^{P,\rm loc}+O_N(\delta^N).
$$
正半片与 $D'$ 精确交换。负半片未必与 $A$ 交换，但与 $A_0$ 交换，因 $u>-\delta$ 且 $v<\delta$。先在 $x_0$ 上用 [08 应力从属性](../../20261211-ising-c4-08-even-spectrum/operator.md#从属关系)，再用其 (1) 的能量界，换 $x_0$ 为 $x$ 的代价至多 $C\delta^{-p}\|E^3(x_0-x)\|$，为任意正幂小。另一处换 $A_0$ 为 $A$ 只需算子范数尾。反端同理。这解释了原稿 (13a) 的误差项不能直接略去。

式 (2) 乘 $D',A$ 等之一后，强星收敛保证弱极限不变。与 $F_\delta x_0$ 的强极限配对即可消除 $G$ 尾。反向的 $F$ 尾为 $O(\delta)$，抵消 $G_\delta x_0$ 的 $O(\delta^{-1/2})$ 范数增长。最后 $\sqrt E$ 图内的 $F_\delta$ 极限和 $K_g$ 的连续型读出 $-i bD_{fg}$。在正 $b$ 紧带先用 $\mathsf L=2ab$ 展开型，移除带后用 $bD_{fg}$ 在 $\sqrt b$ 图范数上的连续性。这一步只用了 $H_f$ 保型域，未假设 $D_{fg}$ 保型域。

由此得到 [分离横窗 (1)](../audit/disjoint.md)，再见 [两半轴](local.md#用两条有序的半轴)。
