# 任意大高差的热浴标定与磁荷位移公式

**条件证明，ising-c4-05。** 用[精确标定 (1)–(2)](calibration.md)、[两高度分块余项 (1)](cross.md)、[改块系数 (2)、(6)](coefficient.md)、[任意实次局部重权 (1)](tilt.md)及[位移轮廓 (1)–(5)](profile.md)。磁荷 $\ell$ 使用 t13s [有号远端首项](../../20261211-tangent-uniqueness/higher/signed.md)。读数的单位与[标定稿](calibration.md)相同。

令 $N\ge n$，$F$ 为递增、绝对值至多一、支撑在 $x_3\ge n$、$|x|\le C_0 n$ 内的有限读数，$u_F=E_\eta F$。取 $v_i=\eta_i$。则存在统一 $\delta>0$ 使
$$
\boxed{\quad
 \begin{aligned}
 \mathcal D(T^N v_0,u_F)&=c_D\mathcal C(\sigma_{z_N},F)
                       +O_{C_0}\big(n^{-\delta}q_N/(N g_n)\big),\\
 \mathcal E(T^N v_0,u_F)&=c_E\mathcal C(\sigma_{z_N},F)
                       +O_{C_0}\big(n^{-\delta}q_N/(N g_n)\big).
 \end{aligned}\quad}                                               \tag{1}
$$
$c_D,c_E$ 与[同高标定 (1)](calibration.md)为同一常数。允许 $F=\sigma_{z_n}/g_n$，它可在清洁小盒中取有界递增预测。这里的关键是高度比 $N/n$ 没有上限，故可对固定 $n$ 先送 $N$ 到无穷。

## 一枚递增远点的相对改块

令 $B$ 是宽度 $L$、锚点 $i$ 的方块，$A$ 为到 $i$ 距离至少 $d\gg L$ 的递增外读数，$u_A=E_\eta A$，$J_i(A)=\Gamma_\eta(\sigma_{u_i},A)$。若 $\eta,\eta'$ 在 $B^c$ 相同，则
$$
   u_A(\eta)-u_A(\eta')
        =\{c_B(\eta,\eta')+O(L^D d^{-\epsilon})\}J_i(A).            \tag{2}
$$
这比[块系数 (3)](coefficient.md)的绝对版本适用于更小的响应。确实用该稿的 $\mathcal L,\mathcal J$，在 $\Sigma_s$ 上取 $s\asymp L$，把 $A$ 与 $X_m$ 的预测分别除以各自 $\mathcal J$。取 $m\to\infty$。按[半环 (2)](../annulus.md)，两份归一预测之差的每个单边梯度至多为后者该梯度的 $C(L/d)^\gamma$ 倍，因 $\mathcal J$ 在正锥上非负。后者的总振幅至多 $CL^D$。故其差作用 $\mathcal L$ 有同样上盖，证明 (2)。$J_i(A)=0$ 时为常数情形。

给定 $\xi,\eta_{B^c}$ 独立重抽 $B$。在 (2) 中先后代入 $\sigma_{z_N},F$。令 $r_i=n+|i|$，两读数距锚点均至少 $c_{C_0}r_i$。以 $H_B$ 为[块系数稿](coefficient.md)中 $c_B^2/2$ 给定 $\eta$ 后的均值。由非负性，
$$
 \begin{split}
 C_B(T^N v_0,u_F)
  &=E_\pi[H_B\,J_i(\sigma_{z_N})J_i(F)]\\
  &\quad+O(L^D r_i^{-\epsilon})
                     E_\pi[J_i(\sigma_{z_N})J_i(F)] .
 \end{split}
$$
两个协方差的乘积正是[重权极限 (1)](tilt.md)所允许的总幂二。将 $H_B$ 在 $\sqrt{r_i}$ 外截断再恢复，用[整块 (5)–(6)](coefficient.md)，得到
$$
 C_B(T^N v_0,u_F)=
      \big[L^2\lambda_L+O(L^D r_i^{-\epsilon})\big]
                             E_\pi[J_i(\sigma_{z_N})J_i(F)] .
                                                                    \tag{3}
$$
同一论证对[热浴乘子](calibration.md) $h_i$ 给每站系数 $c_E+O(r_i^{-\epsilon})$。在 (3) 和热浴式中直接用实际协方差作误差单位，无须将两端的二次范数相乘。

## 两高度总和

由[轮廓 (4)–(5)](profile.md)及 $\kappa_i\asymp1$，
$$
            \sum_i E_\pi[J_i(\sigma_{z_N})J_i(F)]
                                   \le C_{C_0}\,q_N/(N g_n).
$$
热浴式直接求和。物理传递用[两高度分块 (1)](cross.md)除以 $g_n$，再按锚点概率 $L^{-2}$ 平均 (3)，用 $|\lambda_L-c_D|\le C L^{-\theta/2}$，最后取 $L=\lfloor n^\tau\rfloor$，$\tau>0$ 足够小。即得 (1)。

## 远高度送到无穷

定义 $\bar\omega_i=\omega_{1,i}$，即 $J_i(\sigma_{(i,N)})$ 归一重权的局部极限，未乘单站系数 $\kappa_i$。则
$$
 \boxed{\quad
   \ell(F)=c_D\sum_i E_{\bar\omega_i} J_i(F)
                           +O_{C_0}(n^{-\delta}/g_n).
 \quad}                                                            \tag{4}
$$
$\ell(F)$ 是关于原三维自旋的磁荷。也可在右边写成 $c_D\sum_i E_{\bar\omega_i}[\kappa_i^{-1}D_i u_F]$。此式是渐近的，未声称在微观尺度给全部函数精确的梯度表示。

核对左端极限。给定零层及其下一层后用反射，
$$
      \mathcal D(T^N v_0,u_F)=E[(\sigma_{-z_N}-\sigma_{-z_{N+2}})F].
$$
对固定 $n,F$，置 $e_N=E[\sigma_{-z_N} F]-q_N\ell(F)$。由有号磁首项，$|e_N|\le C_F q_N N^{-\gamma}$，其中把远端磁点在自身清洁盒壁上预测以获第二个 $g_N$ 因子。为对二步差保留相对误差，写 $e_N=\langle T^N v_0,u_F-\ell(F)v_0\rangle$。$T$ 为正自伴压缩，对任意整数 $m$，
$$
          |\Delta^m e_N|\le C_{m,F} N^{-m}g_N ,
$$
由在一半高度上用谱乘子 $(1-t)^m t^{\lfloor N/2\rfloor}$，另一半高度用轴向二点。这里 $\Delta$ 为单位前差。取 $H=\lfloor N^{1-\gamma'}\rfloor$，$0<\gamma'<\min(1,\gamma)$。按整数点 $N+jH$，$0\le j<m$，用 $m-1$ 次插值计算 $e_{N+2}-e_N$。样本系数为 $O_m(H^{-1})$，余项至多 $C_m H^{m-1}\sup_{[N,N+mH]}|\Delta^m e|$。后者可直接用差分 Newton 展开到 $m-1$ 阶，每个采样处误差 $O_m(H^m \sup|\Delta^m e|)$ 再乘系数，$m\ge3$ 时 $N,N+2$ 本身没有余项。取 $(m-1)\gamma'>b$，$b<3/4$ 为滑动幂上指数，得到
$$
             e_N-e_{N+2}=o_F(q_N/N).
$$
又 $q_N-q_{N+2}\asymp q_N/N$，故左端除以该差后趋于 $\ell(F)$。

对每个固定 $i$，$J_i(\sigma_{z_N})$ 与 $J_i(\sigma_{(i,N)})$ 的比趋一且图样一致，由[两标记 (2)](ratio.md)的清洁端平移比较。后一项的均值是 $q_{N-1}-q_{N+1}$，与 $q_N-q_{N+2}$ 的比趋一，来自二阶谱差上盖 $O(q_N/N^2)$。于是 $E_\pi[J_i(\sigma_{z_N})J_i(F)]/(q_N-q_{N+2})\to E_{\bar\omega_i}J_i(F)$，因 $J_i(F)$ 连续。可逐项求和，确实
$$
      \frac{E_\pi[J_i(\sigma_{z_N})J_i(F)]}{q_N-q_{N+2}}
               \le C_{C_0}\frac n{g_n(n+|i|)^3}
                           \qquad(n+|i|\le N)
$$
由[轮廓 (1)、(4)](profile.md)的有限高度版本。余区在固定 $n$ 时总和趋零，见该稿 (5) 后的 Cauchy 尾界。将 (1) 除以轴向差再送 $N$ 即得 (4)。

## 单站的位移

令
$$
            J_n(i)= c_D E_{\bar\omega_i}
                            \Gamma_\eta(\sigma_{u_i},\sigma_{z_n}).
$$
则从 (4)、$\ell(\sigma_{z_n})=1$ 及[位移轮廓 (1)](profile.md)得
$$
 \boxed{\qquad J_n(i)\asymp \frac n{(n+|i|)^3},\qquad
                         \sum_i J_n(i)=1+O(n^{-\delta}).\qquad}    \tag{5}
$$
特别上尾和下尾均为 $n/R$ 量级，$R\ge n$。这给出同一原格上的确定性归一与两侧估计。没有宣称上面的 $J_n$ 是只看平面位置的卷积半群，也没有证明 $n^2 J_n(\lfloor nx\rfloor)$ 的跨倍率极限。
