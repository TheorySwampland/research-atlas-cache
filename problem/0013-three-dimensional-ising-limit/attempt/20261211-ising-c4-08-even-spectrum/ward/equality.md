# 在增广截锥上识别二阶矩

**候选加强。** 固定任意伸缩不变概率，在 [algebra (1)](algebra.md) 的增广网和其全部候选前提下，若再用 [screen (5)](../screen.md) 的严格大于一的偶投影界，则
$$
                 \boxed{\qquad Q=Q_*,\qquad h=\kappa .\qquad}       \tag{1}
$$
此项额外论证需要[法向半阶估计](domain.md)和[抛物线远盖](cap.md)。前面的[有界剖面公式](measure.md)与[两光线色散](dispersion.md)不依赖这一加强。这里没有由二阶矩识别推出余项系数为零。

## 差的局域作用

写 $p(y)=y^2$，$L=Q-Q_*=b(h-\kappa)$，共同强交换谱演算如 [domain](domain.md)。取 $g_j=y^2/(1+y^2/j)$，则 $g_j\uparrow p$。由 [measure (1)–(2)](measure.md)，$H_{g_j}\uparrow Q_*$，其中一阶矩为零消去交叉项。对任意 $s\ge0$，
$$
 \operatorname{Ad}(e^{isQ_*})\mathcal M(W)\subset\mathcal M(W),\qquad
 \operatorname{Ad}(e^{is L})\mathcal M(W)\subset\mathcal M(W).          \tag{2}
$$
第一式是 $H_{g_j}$ 的正向包含取强极限。第二式用 $W_{s p}\subset W_{s g_j}$，以 $e^{-isH_{g_j}}$ 共轭后取强极限。三者均固定真空，均被 $J_W$ 保持为生成元，对推进均为一次权。由它们和 $b$ 的强对易可见，对任意 $\alpha,c>0$ 和 $|s|<\alpha/2$，
$$
    \operatorname{Ad}(e^{isL})\mathcal M(W_{\alpha p+c})
                            \subset\mathcal M(W_{\alpha p/2+c}).
$$
正 $s$ 直接用 (2)，负 $s$ 将抛物线系数减去 $|s|$，再用 $e^{i|s|Q_*}$ 的向内包含。反射给对侧同一结论。

## 光线变分

取 $A,C$ 是右、左楔内紧局域、Poincaré 群光滑的有界 Hermitian 算子，翻号齐次。翻号保持整个网和真空，故保持 $L$，奇偶性不同的配对为零。以下取相同奇偶性。$A,C$ 的支撑可先取在上一节截锥及其反射内部。记 $Z=CA\Omega$。由 [domain (3)、(7)](domain.md)，
$$
       A\Omega,C\Omega\in\operatorname{Dom}L,\qquad
       L A\Omega,L C\Omega\in\operatorname{Dom}\sqrt a .
$$
另有 $Z\in\operatorname{Dom}L$。事实上令 $A_s,C_s$ 是由 $e^{isL}$ 共轭的两个算子，前节保证小参数下 $C_s$ 与 $A$ 对易。将
$$
     e^{isL}Z-Z=C_s(A_s\Omega-A\Omega)+A(C_s\Omega-C\Omega)
$$
除以 $s$ 即有强导数，并得 $iLZ=C iL A\Omega+A iL C\Omega$。未假定 $Z$ 本身局域于单个楔。

现在对 $L$ 按[通量 (2)–(3)](flux.md) 作同一变分。该步只用上述分隔、域和仿射关系，故给
$$
 \begin{aligned}
       \langle C\Omega,L A\Omega\rangle
           &=\mathcal I(j_{\theta_-F_R}\Omega,iL Z)
                  -\mathcal I(j_{F_R}\Omega,C iL A\Omega)\\
           &\quad+\mathcal I(j_{(1-\theta_--\theta_+)F_R}\Omega,
                                                           C iL A\Omega).
 \end{aligned}                                                      \tag{3}
$$
第二项由 [charge (6)](charge.md) 在 $R\to\infty$ 弱趋零，第三项由法向半阶域和[薄层界](flux.md#三维薄层) 在 $\delta\downarrow0$ 时趋零。

首项先按 $R b$ 取光滑二幂分割。因全流向量和 $L Z$ 都是 Hilbert 向量，原配对的分割级数收敛。每个带上先用 [flux (5)](flux.md) 分部，在固定带内 $b$ 可逆，故该式给出流向量本身的边界差。纵向截断解除时只与 $iL Z$ 配对，随后才移 $L$。法向面满足
$$
       \|L B_{R,\delta}\|\le\|bh B_{R,\delta}\|
                                    \le C_R \delta^{3/4}.
$$
最后一界即 [flux (6)](flux.md) 证明中分偏振的微分算子界，$B_{R,\delta}$ 本身对固定 $\delta$ 平方可积，$b\downarrow0$ 处由 $dM$ 积分给 $O(\sqrt b)$。故面项相加后趋零。远盖逐带把 $L$ 移到第一槽用 [cap (2)、(7)](cap.md)，其配对绝对可和，在 $\delta\downarrow0$ 后再令 $R\to\infty$ 时趋零。这里 $C A$ 恰是紧局域、自伴、翻号偶的乘积，符合该稿角窗估计。因而 (3) 给
$$
                        \langle C\Omega,L A\Omega\rangle=0.
$$
左楔上述向量的复张成 Hilbert 稠密，可先取有界磁生成测试及其有界中心权，再取小群卷积，分奇偶部分即可。故 $L A\Omega=0$。右楔同样稠密，由闭性得 $L=0$，在 $b>0$ 表示中即 $h=\kappa$。

**范围。** 此处识别的是增广网中的完整非负截锥模差。它与 [net](../net.md) 原始较小实空间所给算子的相同性未使用，也未证明。三维的特殊之处在 [cap (6)](cap.md) 的可和估计，既用 $dM$ 的质量密度，又用一维角窗内的平方根增益。若仅有一次而无严格大于一次的偶投影界，则该稿最后的低能二幂和无法按原式消去。
