# 相接检验可用的统一井球

[入口](ATTEMPT.md) · Lacia · atlas-69

按[短根局部坐标](thin.md)，$\epsilon=\sqrt s,\ r=\epsilon^{13/4}$。使用[平坦权结论 (3)](flat.md)及[正井相位](phase.md)。这里证明存在与充分小 $\epsilon$ 无关的 $c>0$，在截面实位置 $|x|<c r$ 有
$$
 \|e^{S/h}u_h\|_{L^2}\le C_{\epsilon,\lambda}e^{\lambda/h}
 \quad(\lambda>0).
\tag{1}
$$
且只要在此球中某个实点，$e^{S/h}u_h$ 的**零动量**有严格的解析微局部增益，就可回传至井心真实质量的矛盾。真实场取未放大的原归一场。

## 换相位时的定量余量

取[相位变换 (2)](phase.md)的 $W$，取样中心 $\mathcal X$，自然权 $\Psi$。在半径 $c_1 r$ 的小片，(5) 的范数界给
$$
 I(z)\le\Psi(z)-c_2\min(|z|^2,r^2),\qquad
 I(z)=\limsup_{h\to0,z'\to z}h\log\|W_h(z')\|_{\mathcal V_h}.
\tag{2}
$$
这里 (5) 指[平坦权全局归一](plateau.md)。确实在 $W$ 中插入普通 $T^*T$。与实 Gaussian 包的配对核模长在除去 $\Psi$ 后至多为固定幂乘
$$
 \exp\big(-c_3 |Z-\mathcal X(z)|^2/h\big)
$$
在相距不超过 $c_4\rho$ 时成立，其中 $\rho\asymp\epsilon^{5/2}$。先用实位置严格凹性，再将实积分沿动量差的小倍数作虚移，如[实传播核 (7)](packet.md)。虚移及横向 Taylor 余量仅用 $S''$ 一致有界及固定倍 $\rho$ 解析半径。更远时取虚移长度截顶于小倍 $\rho$，或直接用位置距离，给 $c_5\rho^2$ 余量；高频截断可按[原微分检验](contacttest.md)取在位置缓冲内，以 $N=\lfloor c_6\rho^2/h\rfloor$ 次分部控制平方可积尾。也可以先把输入按动量分成一个任意大的固定球及外部，用[高频估计](analytic.md)控制外部。由 $F\ge c_7\min(|Z|^2,r^2)$ 及 $\mathcal X$ 的一致逆得 (2)。尚未把普通 Gaussian 的增益直接当成全场最优相位。

## 把上界降到零

用[相接井的权](touch.md)
$$
 \Phi=\Psi-G(\Psi),\qquad
 G'(t)=(1-\lambda)\exp\left(
       -\theta\int_0^t\frac{\chi(s/\rho_1)}s\,ds\right),\qquad G(0)=0 ,
\tag{3}
$$
其中 $0<\lambda<1/2,\ 0<\theta<1/3$，$\chi$ 从 $[0,1]$ 上的零过渡到 $[2,\infty)$ 上的一。令 $\rho_1=\tau r^2$。在 $c_1 r/2\le |z|\le c_1 r$，$G(\Psi)\lesssim \tau^\theta r^2$。故可选一次小的 $\tau>0$，使 (2) 在整个边带有严格余量。取 $\alpha=G'(\Psi)$，由 $\Psi$ 的二阶近似和 $|tG''|\le\theta G'$ 得
$$
 \operatorname{Hess}_{\mathbb R}(G\circ\Psi)\ge c_8\alpha I .
$$
上述常数均可独立于 $\epsilon,\lambda$ 选择。

若 $I-\Phi$ 取正最大值，则该点不在零，也不在外带。按[直接二阶检验](contacttest.md)，必须有一个零主式。缓冲条件由 (2) 及原自然权界保证，因最大点至比较球的外缘有固定倍 $r$ 的余量。[相位式 (3)](phase.md)排除三角。若为单边，记 $V=a_{N,\zeta}, B=a_{N,z}$，下标零表示在自然图上。由[同文 (4)](phase.md)
$$
 |V-V_0|+|B-B_0|\lesssim\alpha r\epsilon^{-2}.
$$
故用自然图上的实 Hamilton 恒等式，
$$
 \operatorname{Re}(-i B\cdot V)-\operatorname{Hess}_{\mathbb R}\Phi[V,V]
   \ \ge\ c\alpha\epsilon^{-1}-C\alpha r\epsilon^{-5/2}>0 .
$$
同样矛盾。于是 $I\le\Phi$。令 $\lambda\downarrow0$ 得
$$
 I\le0\qquad (|z|\le c_9 r)
\tag{4}
$$
因为在 $\Psi<\tau r^2$ 有 $G(\Psi)=(1-\lambda)\Psi$。

## 反演和回传

对实 $x$ 写 $z=x+i y$。在 $|x|\le c_{10}r$，核在 $x$ 附近的 Fourier 反演量为 $e^{-y^t\Lambda y/h}W_h(x+i y)$，见[相接引理的反演](touch.md)。小 $|y|\le c_9 r/2$ 直接用 (4)。对更大的 $|y|$，自然权减去 $y^t\Lambda y$ 至多 $C |x|^2$，且 (2) 的证明仍给一个固定的 $c_{11} r^2$ 余量。确实实临界位置只依赖 $x$，在 $O(c_{10}r)$ 内。相应动量
$-2\Lambda y-\operatorname{Im}dS(x_0)$
在 $c_{10}$ 充分小时离零至少固定倍 $r$。前面的配对核估计仅需移动动量中心，实位置凹性和虚移预算均不变；所以对 $c_9 r/2\le |y|\le M_\epsilon$ 有同一增益。也可直接对任意大 $|y|$ 作如下估计。置 $d=\min(|\mathcal X(z)|,r)$，在 $|Z|\ge d/2$ 的输入上用 $F\ge c d^2$ 和测试核的 $L^2$ 界，在 $|Z|<d/2$ 上有位置或动量距离，虚移取小倍 $d$ 即可。得 $e^{(C|x|^2-c r^2+o(1))/h}$ 的一致界。另对 $e^{-y^t\Lambda y/h}W_h(x+i y)$ 作固定 $36$ 次分部积分，利用[慢导数控制](analytic.md)和真实位置核的峰值得 $C_\epsilon h^{-C}(1+|y|)^{-36}e^{C|x|^2/h}$。两界取几何平均即得十六维可积的 $(1+|y|)^{-18}$ 和严格指数余量。故在 $C c_{10}^2<c_{11}/2$ 时有 (1)。

若有充分小实点 $x'$ 的加权零动量增益，则取 (1) 所在球内的固定缓冲。$W$ 在 $z=x'$ 是对 $e^{S/h}u_h$ 的普通 Gaussian，增益在小复片上仍严格。实缓冲以外，在更小的 $|x'|\le c r$ 上用 (1) 与 Gaussian 距离，或在 (1) 之外直接用
$\operatorname{Re}S(X)-(x'-X)^t\Lambda(x'-X)\le-c'|X|^2$，取 $c$ 相对 $c_{10}$ 充分小即得。由 (4) 逐球用全纯三球不等式直到井心，得那里 $W$ 的严格增益；对其它 $y$ 用 (4) 配合严格的 $-y^t\Lambda y$ 或刚才的大动量余量。于是井心有真实位置增益，和[集中](exterior.md)矛盾。这里 $c$ 统一，而最后矛盾所用的增益率和三球步数都允许依赖 $\epsilon$ 及所选交点。
