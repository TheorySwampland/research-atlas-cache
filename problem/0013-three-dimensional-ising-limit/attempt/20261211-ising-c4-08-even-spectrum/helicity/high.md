# 高能恒等式候选

交接时保存的推导，尚未独立复核。前提为 [exclude](exclude.md) 所用的完整逐质量等式、[trace](../ward/trace.md) 的条件，另设 $Cd=0$、$C:\operatorname{Dom}\sqrt A\to\mathcal N$ 有界，$x=|y|$ 的 $d$ 角边缘三阶矩有限。此处不要求 $A,C$ 强对易。以下按 $\|d\|=1$ 归一。记 $\mathsf M$ 为物理质量，$M$ 为输入质量，$\lambda=\sqrt\kappa$，$P=J_dJ_d^*$ 为 $d$ 的 Hankel 通道，$H=1+\mathsf M^2$。用原记号 $Z=\sqrt{\pi/2}\,d/\lambda,\ N=\nu(1)Z,\ Y=\lambda^2 Z_1,\ HV=v_1$。令

$$
 F=(1-P)N,\quad z=(1-P)Z_1=-(1-P)v_1,\quad
 t(M)=M^2J_d^*N-1,\quad J_0=\|\mathsf M N\|^2.
$$

待核验的结论为

$$
 \|\mathsf M^2 F\|^2+\|t\|^2=4\|Cz\|^2-2B-J_0,\qquad
 \|Cz\|^2\ge \frac{\pi^2+16}{24}B.
$$

## 归一与位力

$P$ 约化质量且 $PJ_t=J_d,\ PJ_w=0$ 时，
$PZ_1=\sqrt{\pi/2}\,d(1+\lambda^{-1})e^{-\lambda}$。故
$2B=\langle Z,Y\rangle=(\pi/2)\int(1+\lambda)e^{-\lambda}d\lambda=\pi$
（恢复归一即 $B=\pi\|d\|^2/2$）。用 $A_0=\|\lambda Z_1\|^2=\pi D/4$，有
$T=\|z\|^2=2A_0-B/2,\ \|\lambda z\|^2=A_0-5B/4=T/2-B$。
置 $u(s)=e^{s/2}z(e^s),\ p=-i\partial_s$。由 $Z_r=rZ_1(r\lambda)$ 及
$\|v'_1\|^2=A_0$，减去 $d$ 通道的导数平方范数 $B/4$，得到
$\|(ip+1/2)u\|^2=T/2$，即 $\|pu\|^2=T/4$。

在正长度上 $Hz=0$ 给出
$[P_p-1+2i(p+C)+e^{2s}]u=0,\ P_p=p^2+2pC+A$。
用 $pu$ 配对取虚部，得到
$-\|\lambda z\|^2+2\|pu\|^2+2\Re\langle pu,Cu\rangle=0$。
这里需复核弱解到算子域的过渡，预期用 trace 的 $pu,Cu,\lambda^2u\in L^2$ 及 Fourier 后逐纤维自伴性。于是
$\Re\langle pu,Cu\rangle=-B/2$。由 trace (6) 得

$$
 \|H(1-P)Y/2\|^2=4\|(p+C)u\|^2=T-4B+4\|Cz\|^2 .
$$

## 截断相减

令 $n=J_d^*N=E[x\log((M+x)/|M-x|)/(2M)]$，
$w=n-1/(1+M^2)$。三阶矩给 $t\in L^2$ 且 $\int_0^R t\to0$，见 [spin](spin.md) 原函数。由 $E x=2/\pi$，$\int n=(\pi^2/4)E x=B$，故 $\int w=0$。
$d$ 槽中 $J_d^*HY/2=1+a,\ a=(3M^2-1)/(1+M^2)^2$，
$J_d^*H(N-V)=1+t+w$，且 $\int (2a+a^2)=5B/2$。
在逐质量范数等式两侧同截 $M<R$ 并消去常数，得

$$
 \|HF-(1-P)v_1\|^2=T-4B+4\|Cz\|^2+5B/2-\|t+w\|^2 .
$$

这先给 $F\in\operatorname{Dom}\mathsf M^2$。交叉项 $\langle HF,v_1\rangle=0$ 的待核验理由是用 02 的余弦截断 $H_0(\epsilon M)$，把 $H$ 移到截断后的 $v_1$，所得 $J_tH_0-J_w M H_0$ 在 $\lambda>c\epsilon$ 恰为 $Z$，余下小区间范数 $O(\epsilon^{-3/2})$，而 $F(\lambda)=o(\lambda)$ 来自条件一、二阶矩。于是
$\|HF\|^2+\|t+w\|^2=4\|Cz\|^2-3B/2$。
设 $n_*=F+J_dw$，由 $J_0+\|N\|^2=2B$ 得 $\|H^{1/2}n_*\|^2=B$。
用 $t=M^2 w-(1+M^2)^{-1}$ 展开，左侧减去 $\|\mathsf M^2F\|^2+\|t\|^2$ 恰为
$2B-\|n_*\|^2-2\Re\langle J_d(1+M^2)^{-1},n_*\rangle=B/2+J_0$，得首式。

## 角核下界

依 [lift](../ward/lift.md) 与 [gain](../ward/gain.md) 的投影，核为
$K(M,y)=y(A_*(M/x)-1)+i h_y(M)$，
$A_*(u)=(u/2)\log((1+u)/|1-u|)$，
$h_y(M)=(\pi M/2)1_{|M|<x}$。有 $E[yK]=t$，故加入 $\|t\|^2$ 复原全局 $y$ 投影，留下条件方差下界
$\int_0^\infty E|K-E_\omega K|^2dM$。
实部为 $\operatorname{sgn}(y)$ 乘 $h_y$ 的全轴 Hilbert 变换。对同条件独立样本 $y,y'$ 用 Plancherel，方差积分恰为

$$
 \frac{\pi^2}{6}\left(E x^3-E[1_{yy'>0}\min(x,x')^3]\right).
$$

条件均值零、二阶矩一给第二项至多
$E[xx'(x+x')1_{yy'>0}]/2=E x/2=1/\pi$。
第一项至少 $1/E x=\pi/2$。代入首式和 $J_0\ge B$ 得声称常数。仍需复核 lift 的投影约定及域假设，且尚无一般 $C$ 下相反上界。
