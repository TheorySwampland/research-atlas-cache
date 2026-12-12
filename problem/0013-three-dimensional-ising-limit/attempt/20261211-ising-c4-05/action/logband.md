# 窄角响应的逃逸至多在对数频带

**ising-05，条件证明。** 采用[指数反侧尾 (1)–(3)](filter.md)、07 [角频尾 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)、[窄角 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)、[固定角消去 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/vanish.md)及其候选输入。另用 t16x [实时间网的楔循环与协变](../../20261211-ising-kac-fold/modular/wedge.md)。以下任取一条实际磁切线 $X$，目标为 $X_\delta=\sigma_{\log\delta}X$。$\delta\downarrow0$，记 $W_\delta$ 为源到目标的换元，$N$ 为目标上保持 $d$ 的零旋转生成元，约定同[指数尾稿](filter.md)。

同一对数门槛已有 t16w [一次对数 (1)–(2)](../../20261211-conformal-locality/horizon/threshold.md) 的有限阶卷积证明。本端另用高斯角窗直接估零旋转生成元。两条路线与更强的运动相位消去见[对照](comparison.md)。

## 结论

取 07 窄角稿的任一紧带源 $\psi$，即源 $b$ 在正紧带且横动量、质量有界，$g$ 为任意 Schwartz 剖面。设
$$
       Z_\delta(g)=\delta^{-1/2}H_{n,g}W_\delta\psi,
             \qquad L_\delta=\log(1/\delta).
$$
则
$$
 \boxed{\qquad
    \lim_{C\to\infty}\limsup_{\delta\downarrow0}
             \|\mathbf1_{\{|N|>C L_\delta\}} Z_\delta(g)\|=0 .
 \qquad}                                                            \tag{1}
$$
若先改用[指数尾稿 (1)](filter.md)的法向磨光 $A_0$，且 $\widehat h,\widehat g$ 光滑紧支、$\widehat g$ 离零，则存在固定的 $C_{h,g}<\infty$ 使
$$
 \boxed{\quad
    \lim_{\delta\downarrow0}\delta^{-1/2}
       \|\mathbf1_{\{|N|>C_{h,g}L_\delta\}} A_0 W_\delta\psi\|=0 .
 \quad}                                                             \tag{2}
$$
反向，在 07 固定角消去的候选前提下，每个固定的 $L<\infty$ 都有
$$
       \|\mathbf1_{\{|N|\le L\}}Z_\delta(g)\|\longrightarrow0 .       \tag{3}
$$
故如果[窄角稿 (2)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)的原子项严格为正，其非零范数必须经过无界而至多对数阶的频带。本页没有把这个频带内的质量排除。

## 从角 Sobolev 界截去极高带

取 $\widehat g$ 支在固定一侧离零，另一侧可分开。先说明
$$
 \lim_{\delta\downarrow0}\delta^{-1/2}
       \|\mathbf1_{\{|N|>\delta^{-8}\}} A_0 W_\delta\psi\|=0 .       \tag{4}
$$
源先取共同紧带且零旋转光滑。固定一枚非零光滑紧支小角窗 $\eta$。对固定目标能带 $E\le D$ 的向量 $\xi$，按 07 角频稿有
$$
       \|\eta(\theta)A_\theta\xi\|_{H^s(d\theta;\mathcal H)}
                    \le C_{s,D}\|\xi\|,\qquad 0<s<1/4 .
                                                                    \tag{5}
$$
核对改用零旋转参数。该稿 (2) 变成指数尾稿 (1)，三频换元的 Jacobian 模为 $|q|$，$\alpha,q,\theta$ 在固定紧段。对离零的二幂角频窗 $R$，相位一次项为 $(-q v-\alpha y)t/R$，二次项为 $\alpha v t^2/(2R^2)$，这里 $v,y$ 用中心轴的活动坐标。在 $|X|\le R^{1+\rho/4}$、$|t|\le R^{\rho/4}$，若 $|u|+|y|>R^\rho$ 则活动的 $u,y$ 至少一个仍有此量级，可由 Schwartz 尾去掉。余下二次相位是 $O(R^{-1+3\rho/4})$，按原稿 Taylor 至任意阶，留下 $cR\le\pm v\le C R$ 的固定一侧。两个中心角之差大于 $R^{-1/2+\epsilon}$ 时，中心射线差平方为 $-vv'(\theta-\theta')^2$，误差 $O(R^{1+\rho})$，取 $\rho<\epsilon$。因此该稿 (4) 的类空交换与严格降能归纳不变。有限个转移小片上的未来轴可分别选定，角参数只在固定小片内变化。得到二幂块平方上盖 $C R^{-1/2+\epsilon}$，即 (5)。

在 (5) 中允许输入是紧角段内的 $R_\theta W_\delta\psi=W_\delta R_{\delta\theta}\psi$。这些输入有共同目标能带上盖，任意固定阶角导数均一致有界。取较大紧片的角截断作周期 Fourier 展开，系数的二次范数任意固定次快降，逐个系数用 (5)，再乘角指数只付 $C(1+|j|)^s$，可以求和。故
$$
            \|\eta(\theta) R_\theta A_0 W_\delta\psi\|_{H^s}
                                      \le C_{\psi,s}.
$$
按 $N$ 的谱积分，左侧平方的权为
$\int(1+|\lambda|^2)^s|\widehat\eta(\lambda-N)|^2d\lambda$
乘固定常数，至少是 $c_\eta(1+N^2)^s$。取 $s=1/8$ 得 (4)。任意紧带源可先用零旋转卷积磨光，在稍大的统一紧带中逼近，误差按指数尾稿 (3) 证明中的归一上盖控制。这里只对整个极高带逼近一次。

## 中间带按角频符号制备源

取两枚非负角频窗 $\chi_\pm$ 支在各自的严格半轴紧段，在 $\pm[1,2]$ 上恒一。对每个符号分别证明
$$
  \lim_{\delta\downarrow0}\delta^{-1/2}
       \|\mathbf1_{\{C_* L_\delta\le \pm N\le \delta^{-8}\}}
                                      A_0 W_\delta\psi\|=0
                                                                    \tag{6}
$$
其中 $C_*$ 只依赖两枚固定窗及 $h,g$。若[指数尾稿 (2)](filter.md)的 $\varepsilon_v=+1$，先取源 $\psi=C\Omega$，$C$ 是**紧含左楔**的有界局域元作小紧支光滑 Poincaré 群卷积。$\varepsilon_v=-1$ 则取右楔。两种输入各自在任意固定物理能量图中稠密。具体由楔内稍小菱形的循环性先作普通二次逼近，然后用共同小时间窗卷积把误差提升到图中，最后于同一支撑余量内作小群卷积。目标先令时间窗逼近恒等，随后才固定窗、作 Hilbert 逼近。无需同一枚向量由两边同时实现。

在 $\varepsilon_v=+1$ 时，$C_\delta=W_\delta C W_\delta^*$ 的支撑在 $u\ge c_C/\delta^2,v\le-c_C$，横向坐标无须约束。另一侧各号相反。对 $C_*L_\delta\le R\le\delta^{-8}$，取指数尾稿的 $F_R$，用光滑窗留下
$$
                 \varepsilon_v v\ge c_0 R/2,\qquad |u|\le2/\delta .
$$
截断在 $\varepsilon_v v\ge c_0 R,\ |u|\le1/\delta$ 不变。留下的 $\widetilde F_R$ 与 $C_\delta$ 的全部支撑类空，因纵横光坐标差有严格相反符号。对每个固定 $m$，
$$
  p_m(F_R-\widetilde F_R)
                      \le C_m e^{-c_1R}+C_{m,l}R^{C_m}\delta^l .
                                                                    \tag{7}
$$
微分截断只付统一常数。$R$ 的上盖次数不随 $l$ 增大，由指数尾稿最后的位置导数估计。留下的窗可先作紧支截断再由 Schwartz 连续性使用类空交换。

由于 $T(F_R)\Omega=0$，有
$$
      T(F_R)W_\delta C\Omega=[T(F_R-\widetilde F_R),C_\delta]\Omega.
$$
用[应力图界 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)于右侧。$\|C_\delta\|$ 及 $\|E^3 C_\delta\Omega\|$ 一致有界，不需估计随 $R$ 改变的局域元。结合指数尾稿 (3)，
$$
    \delta^{-1/2}\|\chi_\pm(N/R) A_0 W_\delta C\Omega\|
       \le C_C\left(R^{-1}+
           \delta^{-1/2}e^{-c_1R}+ C_l\delta^{l-1/2-8C_m}\right) .
                                                                    \tag{8}
$$
取 $l>8C_m+2$，$C_*>2/c_1$，由 $R=C_*L_\delta$ 起倍增到输入上界，平方和趋零。对每个频率在待测带内至少有一枚窗为一，故给 (6) 对选定楔的光滑局域源成立。对一般源，用指数尾稿 (3) 前的上盖，对**整段**投影只支付一次图逼近费用，传到固定紧带的 $\psi$。$(C_*,c_1)$ 只取决于窗，$c_C$ 仅影响何时达到严格类空，不影响最后的对数常数。合 (4)、(6) 即证 (2)。

## 去除法向与横频截断

先给与 t16w [一次对数 (1)](../../20261211-conformal-locality/horizon/threshold.md)相同的局部形式。对 $A>0$ 与离零紧段 $J$，取 $\widehat g$ 光滑支在 $J$，$\widehat h$ 取固定光滑紧支、在 $[-A-1,A+1]$ 上恒一。源 $a$ 有界，$W_\delta\psi$ 的法向动量在 $[0,1]$ 内于充分小的 $\delta$ 成立。故在输出 $a\le A$ 上，由两侧平移谱差，$A_0W_\delta\psi$ 与 $H_{n,g}W_\delta\psi$ 完全相同。$N,a$ 强交换，(2) 给
$$
 \lim_{\delta\downarrow0}
 \|\mathbf1_{\{|N|\ge C(A,J)L_\delta\}}
                  \mathbf1_{\{a\le A\}}Z_\delta(g)\|=0 .             \tag{9}
$$
可以略增常数以包含端点。指数尾稿 (2) 中的指数只用 $\widehat h,\widehat g$ 的支撑余量，故常数不须依赖窗的导数。此处两份上盖均不需要普通角消去。

对 $g$ 的 Fourier 先以离零紧段逼近，归一误差由[窄角稿 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)的 $L^2$ 窗界控制。再取 $h$ 为一次积分一的 Schwartz 函数，$\widehat h$ 光滑紧支。用 $h_\eta(u)=\eta^{-1}h(u/\eta)$。由该稿的法向半阶上盖，令 $Z_\delta=Z_\delta(g)$，有
$$
          \|(e^{iua}-1)Z_\delta\|\le C_g |u|^{1/2}.
$$
而在输入端 $e^{-iua}W_\delta\psi-W_\delta\psi$ 只多 $O_\psi(|u|\delta^2)$ 的源图误差。故归一后的法向磨光误差为 $O_{g,\psi}(\sqrt\eta+\eta\delta^2)$。先按所需精度选固定的横频和法向窗，再在 (2) 放大 $C_*$ 即得 (1)。

对 (3)，取光滑 $\chi$ 在 $[-L,L]$ 恒一，用其 Schwartz 角核写 $\chi(N)Z_\delta$。把 $R_\theta W_\delta\psi$ 换回 $W_\delta\psi$，在固定紧角段上按源的强连续性和统一能量带上盖，归一误差趋零。其余角由快速尾及[指数尾稿 (3)](filter.md)前的多项式上盖送零。固定小片内的余下角平均由[普通角消去 (2)](../../20261211-ising-c4-07-radial-comparison/massless/vanish.md)趋零，不同归一轴只多固定光滑比例。故证 (3)。
