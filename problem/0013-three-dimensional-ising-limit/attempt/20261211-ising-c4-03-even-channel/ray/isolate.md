# 固定点附近仅有一个接近半阶的偶方向

ising-max-03，Lacia。接[固定点的真实群 (1)](fixed.md)和[双向传递 (3)](both.md)。跨中心使用[弱零严格余量 (4)](../lane/bound.md)、02 [秩上盖首节][rank]、[两方向连续性 (3) 后][alternative] 及各自候选上游。只取翻号偶、去真空的内部空间。$T=(H+Q)/2$，$H=M^2,Q=\Lambda^2$。$V=e^{-Q/2}\zeta,\ W=e^{Q/2}e^{-H/4}U$。

## 固定切线

在每条伸缩固定的实际切线上，
$$
   \boxed{\quad
       T\ge\tfrac12,\qquad
       \ker(T-\tfrac12)=\mathbb C V=\mathbb C W,\qquad
       T|_{V^\perp}\ge\tfrac12+\eta .
   \quad}                                                          \tag{1}
$$
$\eta>0$ 可取双向传递 (3) 中的共同指数。无需假设所有内部方向由一个磁点张成。

证明。令 $D_t=e^{tG}$ 为固定点稿 (1) 的内部酉，故
$D_t H D_t^*=e^{2t}H,\ D_t QD_t^*=e^{-2t}Q$。对 $t\ge0,\ r=e^{-t}$ 有
$$
             L_{r,1}=D_t e^{-t(T-1/2)} .                           \tag{2}
$$
核对无界算子的次序。先设 $z_t=D_t e^{-tT}u$，$F_t=e^{-r^2 Q/2}$。在李群光滑测试上 $\dot z_t=(G-\mathfrak h_r)z_t$ 按弱式成立，因为 $D_t T D_t^*=\mathfrak h_r$ 按型和与关联算子成立。由群交换式，
$$
       [H,F_t]=-2r^2 F_t G-r^4 Q F_t .
$$
在光滑测试上，此式可将 $F_t$ 在 $Q\ge0$ 上延拓为实轴 Schwartz 函数，积分群酉 $e^{ixQ}$ 的二次共轭公式。各有限阶群导数只付 $x$ 的固定幂，因为 $\operatorname{ad}Q$ 幂零。故 $F_t$ 及时间导数在紧时间段连续保持光滑测试。于是对 $y_t=F_t z_t$ 在同一测试上有
$$
               \dot y_t=-\frac1{2r^2}H y_t,\qquad y_0=e^{-Q/2}u .
$$
具体先将 $(G-\mathfrak h_r)$ 移到 $F_t$ 乘测试上，$\dot F_t=r^2Q F_t$，上式的 $G,Q$ 项正好抵消。该测试空间是 $H$ 的算子核，因为稠密、保持于 $e^{ixH}$，可先以沿该群的紧光滑平均取得图逼近。弱方程积分后可延及算子域，再以 $H$ 的固定有限谱窗求解，得到
$y_t=e^{-(e^{2t}-1)H/4}e^{-Q/2}u$。撤去 $F_t$、乘 $e^{t/2}$ 即为 (2)，未把增长指数先作用于任意向量。

由双向传递 (3)，$L_{r,1}$ 一致有界且距 $|W_r\rangle\langle V|$ 至多 $Ce^{-\eta t}$。故 $T\ge1/2$。对 $v\perp V$ 有 $\|e^{-t(T-1/2)}v\|\le Ce^{-\eta t}\|v\|$，谱定理给支撑 $\lambda\ge1/2+\eta$。又 $L_{r,1}W=W_r$ 范数有正下盖，故 $W$ 在半阶有非零投影。于是半阶空间是 $\mathbb C V$。固定点上 $A_s=\|W_s\|^2$ 由单位换算恒定，02 两槽 (3) 给 $\mathfrak h_1[W]=\|W\|^2/2$，从而 $W$ 亦在该空间。证毕。

## 靠近固定集

存在固定集的开邻域 $\mathcal O$ 和统一 $\epsilon>0$，使每条 $X\in\mathcal O$ 都有
$$
 \boxed{\qquad
        \mathfrak h_{1,X}[z]\ge(1/2+\epsilon)\|z\|^2
                  \qquad(z\perp V_X\ \text{或}\ z\perp W_X).
 \qquad}                                                           \tag{3}
$$
这只在所示正交补上为型下盖，没有假设该正交补在非固定点约化振子。

取 $3\epsilon<\min(\eta,\kappa)$，$\kappa$ 为弱零严格余量。沿趋向固定点的切线列，低谱窗 $\lambda\le1/2+2\epsilon$ 的单位波按 02 低谱秩稿的紧性有强收敛子列，目标的 $T$ 能量由下半连续至多 $1/2+2\epsilon$。为得到**谱**支撑而非单独的期望界，取该有限秩窗的一组正交本征波，沿子列固定个数，逐个取强极限。对本征方程按 t16w [振子强预解 (1) 前][resolvent]（Git blob `155bc6f3c967`） 作用 $(1+T)^{-1}$ 后传递，故每份极限都在 (1) 的同一条线上。因而最终该窗至多一维；若非空，方向同时与 $V_X,W_X$ 的单位向量趋于平行，由两方向连续性。任一垂直于其中一个的单位波，对该窗投影的范数遂一致趋零，余谱给 $1/2+2\epsilon$ 下盖。紧性反证即得 (3)。

## 共同低谱及压力

故在 $\mathcal O$ 内，若有严格低于半阶的谱，**同一条切线上的同一枚简单本征波**同时被 $W_X,V_X$ 检出。若两份读数分别只知在整个回归测度上有正积分，不能无条件合并至此处。

另可令 $\mathcal O$ 小到 $V_X,W_X$ 的 Rayleigh 商均至多 $1/2+\epsilon/2$。这由 02 两槽 (3) 对角元及其在固定点处的连续性，具体对有界的 $A_s,B_s$ 作一次差分，余项由统一的二阶导数上盖给出；邻近固定点时每个固定 $s$ 的值收敛到与 $s$ 无关的常数。若[质量压力 (2)](pressure.md)所用的回归测度支在此邻域，就有
$$
                I\ \ge\ \epsilon\int(AB-1)dm\ \ge0 .               \tag{4}
$$
对照该稿，$B\|W-V/B\|^2=AB-1$。若右侧为零，则沿几乎每条轨道全部 $s$ 都有 $W_s\parallel V_s$，由单位换算、可数稠密参数及连续性。此时必为固定点，即使未给 $F_X(t)=2t$。具体写
$$
      e^{-tH}U=n(t)e^{-Q/(4t)}\zeta .
$$
由 $c(e^{-tH}U)=1$，$n(t)>0$ 光滑，且 $n(t)\asymp t^{-1/2}$。热方程和[高斯源 (3)](gaussian.md) 的链式，在正紧长度带上给
$$
           -4t\, n'(t)\zeta/n(t)=-[H,Q]\zeta .
$$
等号在一次图反对偶的局部意义，裸交换子可用同页 (3) 右侧的公共源乘光滑长度窗定义。系数因而为常数，因 $\zeta$ 非零且无零长度。上下盖给 $n(t)=c_0 t^{-1/2}$。用 $p e^{-p^2 t}$ 积分，得 $C_p=c_0\sqrt\pi\,e^{-p\Lambda}\zeta$，由单点余弦等号给固定。故在 (4) 的非固定回归情形实际有 $I>0$。尚未证明 $I$ 的反号或回归测度的上述支撑条件。

[rank]: ../../20261211-ising-c4-02-entropy/track/volume.md
[alternative]: ../../20261211-ising-c4-02-entropy/beam/alternative.md
[resolvent]: ../../20261211-conformal-locality/marginal/bottom.md
