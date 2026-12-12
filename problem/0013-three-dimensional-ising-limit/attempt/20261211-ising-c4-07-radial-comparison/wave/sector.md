# 任意固定纵深的晚楔逼近

本页使用 [c4-08 的增广楔代数](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 与 [c4-02 的法向能量型](../../20261211-ising-c4-02-entropy/metric.md)。本页只需楔的模群与平移谱。采用 $2du\,dv-dy^2$，动量为 $a,b,k$，$2ab=M^2+k^2$。在 $b>0$ 的部分写
$$
 \mathcal H_1=L^2(db/b;\mathcal H_0),\qquad
     (e^{isB}w)(b)=w(e^s b),\qquad
 \mathsf L=2ba\ge0.
$$
其中 $\mathsf L$ 只作用于 $\mathcal H_0$。设 $W_{V,l}=\{u<-l,\ v>V\}$，$l,V\ge0$。记 $E=1+a+b$，$\mathcal H_m=\operatorname{Dom} E^m\cap\mathcal H_1$，下文为免 $\mathcal H_1$ 与 $m=1$ 的图域混淆，图范数专写作 $\|\cdot\|_{(m)}$。设 $\Omega$ 为真空向量。

## 命题

固定整数 $m\ge1$ 与 $L,\epsilon>0$。存在一个在 $b>0$ 部分对 $\|\cdot\|_{(m)}$ 稠密的线性族 $\mathcal V$，使每枚 $\psi\in\mathcal V$ 对**任意固定** $l,V\ge0$、$0<\tau<1$，有位于 $W_{V,l}$ 内的有界局域算子 $A_\tau$，满足
$$
  \boxed{\displaystyle
 \|A_\tau\Omega-\psi\|_{(m)}\le C\tau^L,\qquad
 \|A_\tau^*\Omega\|_{(m)}\le C\tau^{-\epsilon}.
 }                                                               \tag{1}
$$
$A_\tau$ 可为紧含楔的一组有限个小菱形算子的有限和及乘积，再在保持几何余量的群邻域内光滑化。没有给予 $\|A_\tau\|$ 同样的上界。$\mathcal V$ 与 $l,V$ 无关。下面的常数可取
$$
                 C\le C_\psi\exp[C_\psi(1+l+V)^\gamma],            \tag{2}
$$
$\gamma>1$ 依所选参数而定。用这个证明不能同时把 $V$ 取成 $\tau$ 的固定负幂而保持 (1) 的速率。

## 解析扇形

取 $0<\theta<\pi$ 使 $L(\pi-\theta)<\epsilon\theta$。再选
$1<\nu<\pi/\theta$，令 $\gamma=\nu/(\nu-1)$。用实 $\xi$ 与 $\mathsf L$ 谱支在任意有界区间内的 $w\in\mathcal H_0$，取
$$
 \psi(b)=b^{i\xi}
  \exp[-e^{-i\nu\theta/2}b^\nu-e^{i\nu\theta/2}b^{-\nu}]w.          \tag{3}
$$
这些向量线性张成所需 $\mathcal V$。在任一固定 $\mathsf L$ 谱段，对 $\log b$ 用 Fourier 唯一性即得图稠密性。更具体地，若 $\zeta$ 图正交于所有 (3)，则 $b\mapsto\langle E(b)^m\zeta(b),E(b)^m\psi(b)\rangle$ 在 $\xi=0$ 时可积，其 Fourier 变换恒零。取可数稠密的 $w$ 即知该谱段中 $\zeta=0$。

先把目标相对于稍小的楔 $W_{V+1,l+1}$ 换到原点。置
$$
 T=\exp[i((V+1)b-(l+1)a)],\qquad \varphi=T^*\psi .
$$
$\varphi$ 在 $0\le\arg b\le\theta$ 上有全纯内部和强连续边界，任意固定 $\log b$ 多项式指数权均可积。确实 (3) 的指数模上界为 $\exp[-c(b_0^\nu+b_0^{-\nu})]$，$b_0=|b|$。平移相位在谱段 $\mathsf L\le J$ 上只花 $\exp[(V+1)b_0+(l+1)J/(2b_0)]$，用一半前项和 Young 不等式给 (2)。因此在 $\log b$ 变量上，$\varphi$ 及 $b^{\pm m}\varphi$ 都在 $e^{-\theta B}$ 的域内，图范数至多 (2)。可先用有限 Fourier 带验证虚平移，再解除截断。

## 谱截断及图范数

取 $N=c_0\log(1/\tau)$，其中 $L/\theta<c_0<\epsilon/(\pi-\theta)$。用整函数
$$
       F_N(z)=\pi^{-1/2}\int_{-\infty}^{z+N} e^{-t^2}\,dt .
$$
在 $|\Im z|\le m$ 上，$\Re z+N\ge0$ 时 $|1-F_N(z)|\le C_m e^{-(\Re z+N)^2/2}$，另一侧 $F_N$ 有相同上盖。令 $\varphi_N=F_N(B)\varphi$。对 $p=0,\pm m$ 和 $r=0,\pi$，谱截断与移权给
$$
 b^p e^{-r B}F_N(B)\varphi
     =e^{-r(B+ip)}F_N(B+ip)b^p\varphi .
$$
这是 $\log b$ 坐标 Fourier 变换的竖移。可在 $\varphi$ 的 Fourier 逆变换中移动直线，因扇形低、高端的超指数界使 Fourier 变换在每个固定高宽条带迅降，且 $e^{-r z} F_N(z)$ 在该带有界。$r=0$ 的近似误差用 $1-F_N$ 同理。取各个实谱点 $x$ 上 $(1-F_N(x+ip))e^{\theta x}$ 与 $e^{-(\pi-\theta)x}F_N(x+ip)$ 的一致界，得到
$$
 \|\varphi_N-\varphi\|_{(m)}\le C e^{-\theta N},\qquad
 \|e^{-\pi B}\varphi_N\|_{(m)}\le C e^{(\pi-\theta)N}.                \tag{4}
$$
$\mathsf L$ 谱段仍有界，$E^m$ 的代价由 $1+b^m+b^{-m}$ 支付。楔模共轭 $J_W$ 保持 $E$，故 (4) 给出 $T\varphi_N$ 及其 $W_{V+1,l+1}$ 的 Tomita 像所需的两项估计。这里必须用平滑谱截断，直接在 $B$ 上截去一段会破坏 $b$ 方向的指数权。

## 换成局域算子

先在普通 Tomita 图范数中以 $A\Omega,A^*\Omega$ 逼近该对。用楔内紧支局域算子生成的星代数作图核，可用有界强星逼近。对 $A$ 再取一枚支持在单位平移余量内的实光滑平移卷积。该卷积从 Hilbert 范数有界到 $\|\cdot\|_{(m)}$，同时作用于两个图坐标。先对目标向量选足够窄的卷积，再用普通图核逼近，误差可小于 $\tau^L$。需要时再作窄群卷积，同样在两个图坐标上趋于恒等，并留出几何余量。由 (4) 与 $c_0$ 的选择得 (1)。

本引理与 Reeh–Schlieder 的区别在于有伴随真空向量的定量代价，且可同时控制固定阶能量范数。它没有给出 $\psi$ 对所有晚楔都在完整 Tomita 域中。
