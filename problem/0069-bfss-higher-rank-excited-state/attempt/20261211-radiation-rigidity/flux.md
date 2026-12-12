# 边界列的通量与唯一性

[入口](ATTEMPT.md) · Lacia · atlas-69

固定 $E>0$，$\lambda=\sqrt E$ 或 $-\sqrt E$。取[三轴拼接](join.md)中的实轴单号展开
$$
v=\Xi w(E+i0)+e,\qquad
w(z)=(S_\oplus-\zeta(z))^{-1}b,\qquad e\in L^2_{-q},
\quad q=1/4,\quad \zeta(E+i0)=\lambda .
\tag{1}
$$
$b$ 为相应的固定边界源，阈值处按[正阈值接入](edge.md)保留较强的原子权。记
$$
G=M_+(E)(S_\oplus(E)+\lambda)\Gamma_\oplus^+(E)b.
$$
令 $\theta$ 是从一到零的实径向截断，在一以内为一、二以外为零，$\theta_R=\theta(|X|/R)$。则
$$
\boxed{\quad
\lim_{R\to\infty}\langle v,i[Q,\theta_R]v\rangle
       =-\frac{\pi}{\lambda}\|G\|^2 .
\quad}
\tag{2}
$$

## 单号公式

$i[Q,\theta_R]$ 是支撑在 $R\le|X|\le2R$、范数 $O(1/R)$ 的矩阵乘子。由[球内尺度比较](mean.md)，(1) 在该壳上为 $O(\sqrt R)$，$e$ 项可略去。对 $\delta>0$，以 $\Xi w(E+i\delta/R)$ 代替 (1)，在通量中的误差满足先取 $R\to\infty$ 的上极限再令 $\delta\downarrow0$ 时趋零。

固定 $\delta$，用[定能量比较 (2)–(3)](mean.md)中的光滑慢数据 $g$，使能壳误差小于 $\epsilon$。可额外要求目标壳上的数据在 $S_\oplus(E)$ 的 $\lambda$ 极化内，因为待近似的 $(S_\oplus(E)+\lambda)\Gamma_\oplus^+(E)b$ 在此极化，且投影在所选速度片上光滑。$M_+(E)$ 交织通道壳上的自由超荷，因[子波算子](pair.md)交织 $Q_2$，故 $\widehat{M_+g}(E)$ 也在同一极化。近似数据可取固定有限子原子和正则紧速度支撑，在所有刚开通的端点方向取零。重建后的壳上 $L^2$ 误差除以 $\sqrt R$ 的上极限至多为 $C\epsilon/\sqrt\delta$。再将光滑输入的比较换为**未修正**的实际通道真空列乘自由出射预解式 $R_{\rm ch}(E+i\delta/R)M_+g$。误差在同尺度趋零，因[时间误差 (3)](mean.md)的证明同时给重建演化与该未修正列的 $o(t^{-1/2})$ 比较，指数积分即可。无需在此使用物理预解式的极限吸收。

对每个这样的自由通道，总能量为 $e+|p|^2/2$，$\kappa=\sqrt{2(E-e)}>0$，三单体时 $e=0$。慢维数 $D$ 为九或十八。令 $\xi$ 为 $M_+g$ 的对应能壳向量，按 $dE$ 归一化。对慢位置 $r\omega$，$R\asymp r$，自由出射项为
$$
c_D\sqrt{2\pi/\kappa}\, r^{-(D-1)/2}
  e^{i\kappa r-\delta r/(\kappa R)}\xi(\omega)
       +o_\delta(R^{-(D-1)/2}),\qquad |c_D|=1 .
\tag{3}
$$
可由标量 Helmholtz 基本解与 Schwartz 输入卷积得到。为核对常数，单位 Fourier 变换下径向极坐标积分在出射方向的角驻相因子为 $(2\pi/(\kappa r))^{(D-1)/2}$ 乘单位相位，径向简单极点给 $2\pi i/\kappa$，余测度为 $\kappa^{D-1}$。能壳归一向量是 $\kappa^{(D-2)/2}$ 乘单位 Fourier 值。$\sqrt{\kappa^2+2i\delta/R}=\kappa+i\delta/(\kappa R)+O_\delta(R^{-2})$。亦可先对有界位置输入取基本解远区展开，再用 Schwartz 尾控制。对固定光滑数据 (3) 足以给壳上除以 $\sqrt R$ 的小量。

不同三体与二分的慢出射方向支撑分离，二分中子位置的大尾以先固定子半径再取大控制。在固定内部半径上，物理 $|X|$ 与外半径之比趋一，$Q$ 的径向主系数与自由中心超荷的方向系数相同至 $o(1)$，因为其表达为沿单位配置的 Clifford 线性组合，真空列在法宽有界的管中等距。三体同理。子不同能量间的交叉消失，因外 Clifford 方向系数保持内部能量及其分次。子有限半径截断后取极限再去掉截断，误差由 $R^{-1}\|R_{\rm ch}(E+i\delta/R)M_+g\|^2$ 一致有界及子尾小量控制。若固定内部半径而慢半径不在所需环带，物理截断导数为零，故 (3) 足够。

写 $C(\omega)$ 为通道超荷对外径向动量的系数，由平方关系
$\{S_{\rm ch}(\kappa\omega),C(\omega)\}=\kappa I$。
在 $\lambda$ 极化上 $C(\omega)$ 的压缩即 $\kappa/(2\lambda)$。因此每个通道对 (2) 的贡献为
$$
\frac{\pi}{\lambda}\int_1^2\theta'(s)e^{-2\delta s/\kappa}\,ds\ \|\xi\|^2 .
$$
固定 $E$ 时只涉及有限个不同的正速和，零速端点取零。先令 $R\to\infty$，再令 $\epsilon\to0$，最后 $\delta\downarrow0$。由 $\int\theta'=-1$ 得 (2)。若 $G=0$，由[平均增长 (1)](mean.md)及 (1) 的误差可知 $v$ 在球内为 $o(\sqrt R)$。

## 两号解的唯一性

假设 $u$ 局部 $H^2$，$(H_3+B-E)u=0$，$B$ 为[逐点公式](stationary.md)中的有限秩改动；两项
$v^\pm=(1\pm Q/\sqrt E)u/2$ 均有 (1) 的实轴上侧展开。则
$$
(Q\mp\sqrt E)v^\pm=\mp B u/(2\sqrt E).
$$
对每个单号，通量左边等于
$-2\operatorname{Im}\langle \mp B u/(2\sqrt E),\theta_R v^\pm\rangle$
（第一项反线性）。用正号减负号，再取 $R$ 覆盖紧支撑，右端为
$(1/\sqrt E)\operatorname{Im}\langle B u,u\rangle=0$。
由 (2)，$\|G^+\|^2+\|G^-\|^2=0$。所以 $u$ 有 $o(\sqrt R)$ 的球范数。按[零平均增长的平方可积性](rellich.md)，$u$ 是定义域中的真本征向量或零。故在没有该能量本征向量的约化空间内，此类上侧解至多一个。此论证也适用于两个同一紧源的上侧解之差，不要求预先知道两条逼近路径的通道系数相同。
