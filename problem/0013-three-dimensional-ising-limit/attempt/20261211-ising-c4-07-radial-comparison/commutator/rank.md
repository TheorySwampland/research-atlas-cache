# 可由有限散度逼近的方向

本端 ising-c4-07，Lacia。本页供[多点绝对连续](density.md)使用。下面给出适合本题的欧氏测度秩论证，以免在应用中隐含要求散度有统一的变分上盖。

## 命题

$\sigma$ 是 $\mathbb R^n$ 上有限正 Borel 测度。定义闭线性空间
$$
 \mathcal A_\sigma=\overline{
    \{v\in L^1(\sigma;\mathbb R^n):
               \operatorname{div}(v\sigma)\text{ 是有限测度}\}
                          }^{\,L^1(\sigma)} .
$$
给定其中的可数份 $v_i$，则
$$
 \boxed{\quad
    \operatorname{span}_{\mathbb R}\{v_i(y):i\ge1\}\ne\mathbb R^n
                  \quad\text{对 }\sigma^{\rm sing}\text{ 几乎每个 }y .
      \quad}                                                        \tag{1}
$$
上标表示对于 $n$ 维 Lebesgue 测度的奇异部分。

每份取一列具有有限散度的逼近，按子列逐点收敛，再取共同满测集。因此只须对 $n$ 份有限散度的行向量组成的矩阵 $A$ 证明秩亏，理由为有限维子空间闭合且有限行选择只有可数种。记 $\operatorname{Div}$ 为逐行散度，$\nu=\operatorname{Div}(A\sigma)$ 为向量测度。

## 放大一个奇异点

若 (1) 失败，可在 $\sigma$ 的奇异部分取一点 $y$，使 $A_0=A(y)$ 可逆，且当 $r\downarrow0$，
$$
  \frac{1}{\sigma(B_r)}
      \left(\int_{B_r}|A-A_0|d\sigma+
              \sigma^{\rm ac}(B_r)+ r|\nu|(B_r)\right)\to0,
       \qquad r^n/\sigma(B_r)\to0 .
$$
这里 $B_r=B(y,r)$，采用有限 Radon 测度对球的微分定理，对 Lebesgue 测度先在一个有界邻域取值。取 $r_j\downarrow0$ 使 $\sigma(B_{2r_j})\le 2^{n+1}\sigma(B_{r_j})$，否则沿二幂半径迭代与末式矛盾。

将坐标变为 $(x-y)/r_j$，以 $\sigma(B_{r_j})$ 除推前的 $\sigma$、$A\sigma$，得 $\sigma_j,A_j\sigma_j$。在原点半径二球内，$\operatorname{Div}(A_j\sigma_j)$ 的变分趋零，$\|(A_j-A_0)\sigma_j\|_{\rm TV}\to0$。取光滑非负截断 $\chi$ 支于此球，在单位闭球上一。置 $m_j=\chi\sigma_j$。由
$\nabla m_j=A_0^{-1}\operatorname{Div}(A_0m_j)$，乘积法则给
$$
    \nabla m_j=\operatorname{Div}E_j+\lambda_j,\qquad
    \|E_j\|_{\rm TV}\to0,\qquad
        \sup_j(\|m_j\|_{\rm TV}+\|\lambda_j\|_{\rm TV})<\infty .      \tag{2}
$$
可取 $E_j=A_0^{-1}(A_0-A_j)m_j$，$\lambda_j=A_0^{-1}\operatorname{Div}(A_j m_j)$。所有测度支在同一紧集。

每个 $m_j$ 在单位球内的奇异部分质量至少 $1-o(1)$。取零 Lebesgue 测度紧集承载其中至少 $1/2$ 的质量，再取一个 Lebesgue 测度至多 $1/j$ 的有界开邻域，均可限于半径二球。给 (2) 各项同时卷积一份足够窄的非负光滑紧支近似单位，使 $m_j$ 卷积后仍在该邻域有至少 $1/2$ 的质量。沿用符号，此后各项为光滑紧支函数。$m_j\ge0$ 且在固定紧集上不一致可积。

## 局部的一致可积性

令 $G$ 是 $1-\Delta$ 的逆核，即
$$
 G(x)=\int_0^\infty e^{-t}(4\pi t)^{-n/2}e^{-|x|^2/(4t)}dt .
$$
$G,\partial_iG\in L^1$，后一项由热核导数的一次范数为 $C_n t^{-1/2}$ 得到。对 (2) 作一次散度并取逆，
$$
 m_j=h_j+t_j,\qquad
 h_j=G*m_j-\sum_i\partial_iG*\lambda_{j,i},
 \qquad t_j=-\sum_{i,k}\partial_i\partial_kG*E_{j,ik}.
$$
$h_j$ 一致可积，因将每个一次可积核以有界函数作一次范数逼近，误差用 (2) 一致控制。$t_j$ 在分布中趋零，由 (2) 把两个导数移到光滑测试即可。并且 $t_j$ 依 Lebesgue 测度趋零，由下节的弱型估计。由 $m_j\ge0$，$t_j$ 的负部受 $|h_j|$ 控制，故局部一次范数趋零。于是正部也局部一次范数趋零，取在给定紧集上为一的非负光滑紧测试读分布极限即可。这使 $m_j$ 局部一致可积，与上节相矛盾。

## 核的弱型估计

这里给所用的具体估计。对 $T f=\partial_i\partial_kG*f$，光滑紧支 $f$ 和 $\tau>0$，
$$
               |\{|T f|>\tau\}|\le C_n\|f\|_1/\tau .              \tag{3}
$$
Fourier 乘子模至多一，故 $T$ 二次范数有界。在原点以外核 $K=\partial_i\partial_kG$ 满足
$|\nabla K(x)|\le C_n |x|^{-n-1}$，因为三阶热核导数至多 $C_n t^{-(n+3)/2} e^{-|x|^2/(8t)}$，对 $t$ 积分即可。

在二进立方网格取所有 $|f|$ 平均超过 $\tau$ 的极大立方体 $Q$。它们不交，总体积至多 $\|f\|_1/\tau$，各平均不超过 $2^n\tau$。令 $g$ 在每个 $Q$ 上取 $f$ 的平均，外面取 $f$，则 $\|g\|_2^2\le 2^n\tau\|f\|_1$。对 $Tg$ 用二次上盖。其余各项 $b_Q=(f-g)\mathbf1_Q$ 积分为零，$\sum_Q\|b_Q\|_1\le2\|f\|_1$。在每个 $Q$ 的固定充分大同心放大之外，从核减去中心值 $K(x-c_Q)$。由上述梯度界，
$$
    \int_{|x-c_Q|>2\operatorname{diam}Q}|T b_Q(x)|\,dx
                               \le C_n\|b_Q\|_1 .
$$
这里卷积支撑分离，无须指定原点的分布项。可先取有限和，再用二次收敛及 Fatou。放大后的总体积仍受 $C_n\|f\|_1/\tau$ 控制，余处用一次上盖，得 (3)。

此证明只需要各方向分别在 $\mathcal A_\sigma$ 内，近似列的散度常数可以趋于无穷。
