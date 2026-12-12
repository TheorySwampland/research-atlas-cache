# 整块更新的远响应系数

**条件证明，ising-c4-05。** 采用[重权极限及有号乘子 (1)–(2)](tilt.md)、[半环收缩](../annulus.md)、[振幅相乘 (7)–(9)](../second.md)、ising-c4-03 的[有号梯度上盖 (4)–(5)](../../20261211-ising-c4-03-even-channel/annealed.md)及 t13s 的[任意场分离密度 (3)](../../20261211-tangent-uniqueness/box/posterior.md)。均沿用这些稿件的候选输入。

取零层真记录 $\eta$，其下一层为 $\xi$，给定 $\xi$ 后 $\eta$ 的律是 $\nu_\xi$。在零层取 $B=i+\{0,\ldots,L-1\}^2$，以左下角 $i$ 为原点计算半径。令
$$
       f(\eta)=E_\eta F,\quad g(\eta)=E_\eta G,\quad
       J_i(F)=\Gamma_\eta(\sigma_{u_i},F),\qquad u_i=(i,1).
$$
$F,G$ 在开上半空间，支撑距 $(i,0)$ 至少 $d$，上确界范数至多一。记
$$
    C_B(f,g)= E_{\xi,\eta}\operatorname{Cov}_{\nu_\xi}
                                 (f,g\mid\eta_{B^c}).
$$
存在只依赖原模型与 $L$ 的 $\lambda_L\ge0$ 以及固定有限 $D$ 和 $\epsilon>0$，使
$$
 \boxed{\quad
       C_B(f,g)= L^2\lambda_L E_\pi[J_i(F)J_i(G)]
                      + O(L^D d^{-3-\epsilon})\qquad(d\ge C L).
 \quad}                                                            \tag{1}
$$
这里 $i$ 的选择与网格尺度无关。$D$ 可在下文逐次增大，$\epsilon$ 可缩小。后续[整面标定](calibration.md)将证明 $\lambda_L$ 有正的全极限。

## 给定一次块改动

平移至 $i=0$。给 $\eta,\eta'$ 在 $B^c$ 相同，记 $\Delta f=f(\eta)-f(\eta')$。仍用 $X_N=\sigma_{z_N}/g_N$，$W_N=J_0(X_N)$。定义
$$
      c_B(\eta,\eta')
         =\lim_{n\to\infty}\frac{E_\eta X_n-E_{\eta'}X_n}{W_n(\eta)}.
                                                                    \tag{2}
$$
极限存在且有一致估计
$$
 \begin{aligned}
 |c_B|&\le C L^D,\\
 \left|c_B-\frac{E_\eta X_n-E_{\eta'}X_n}{W_n(\eta)}\right|
                   &\le C L^D (L/n)^\gamma &&(n\ge C L),\\
 \left|\Delta f-c_B J_0(F)\right|
                   &\le C L^D (L/d)^\gamma W_N(\eta),
              \qquad |J_0(F)|\le C W_N(\eta) &&(N=\lfloor c d\rfloor).
 \end{aligned}                                                       \tag{3}
$$
$c>0$ 足够小固定，$C$ 可选足够大。$W_n$ 只用改动前的 $\eta$。

为证 (3)，取 $s\asymp L$ 大于 $2L$ 和半环稿门槛，在 $\Sigma_s$ 上写 $A_n(w)=E_\eta[X_n\mid w]$、$B_F(w)=E_\eta[F\mid w]$。它们和外传递对两张底面完全相同。以 $\mathcal J(U)=\Gamma_\eta(\sigma_u,U(\Sigma_s))$，$\mathcal L(U)=E_\eta U(\Sigma_s)-E_{\eta'}U(\Sigma_s)$ 作用于壁函数。$\mathcal J$ 对递增函数非负，$\mathcal L$ 消常数且 $|\mathcal L(U)|\le\operatorname{osc}U$。由分隔及[振幅相乘 (7)–(9)](../second.md)，
$$
        \mathcal J(A_n)=W_n,\qquad
        \operatorname{osc} A_n\asymp W_n/a_u^\eta(\lfloor c_0s\rfloor)
                                         \le C L^D W_n .
$$
振幅的粗下盖 $a_u^\eta(t)\ge c t^{-D}$ 由[贴壁 (1)](../wall.md)和清洁高度每四倍的有限步 Harnack 迭代而得，有界起始段用有限能。小 $c_0$ 固定不变。

取 $n,m\ge C L$。从半径为 $\min(n,m)$ 的小固定倍的壁开始，用同一[半环 (2)](../annulus.md)向内传递 $A_n,A_m$ 的两枚预测。到 $\Sigma_s$ 时，单边梯度比在 $[a,a(1+C(L/\min(n,m))^\gamma)]$ 内。用 $\mathcal J$ 夹住 $W_n/W_m$ 也在此区间。故 $A_n/W_n-A_m/W_m$ 的任意单边差都由 $C(L/\min(n,m))^\gamma$ 乘 $A_n/W_n$ 的相应单边差上盖。沿有序路径求和，振幅至多 $C L^D (L/\min(n,m))^\gamma$。用 $\mathcal L$ 得 (2) 及 (3) 前两行。

对一般 $F$，用[有号梯度上盖 (4)–(5)](../../20261211-ising-c4-03-even-channel/annealed.md) 的同一递增正负组合，从 $N$ 的小固定倍传至 $\Sigma_s$。得 $|a|\le C$，使
$$
          C(s/N)^\gamma A_N\ \pm(B_F-a A_N)
                       \quad\text{都递增}.
$$
故 $|\mathcal J(B_F)-a W_N|\le C(s/N)^\gamma W_N$，$|\mathcal L(B_F)-a\mathcal L(A_N)|\le C(s/N)^\gamma\operatorname{osc} A_N$。代入 (3) 前两行即得末行。

## 远底图样可截断

若两对输入在水平 $Q_t$ 内逐一相同，两对各自满足只改 $B$ 的要求，则
$$
          |c_B(\eta,\eta')-c_B(\widetilde\eta,\widetilde\eta')|
                                  \le C L^D t^{-\epsilon}.          \tag{4}
$$
取 $n=\lfloor t^\tau\rfloor$，$\tau>0$ 足够小。若 $n<C L$，增大 $D$ 用粗上盖即可。给 $X_n$ 在自身半宽 $n/8$ 的清洁小盒壁作条件预测，所得函数有统一上确界，定义与底面无关，可原样算 $E_\eta X_n$ 与 $W_n$。更改远处的实场只造成 $O((n/t)^\alpha)$ 绝对差，由[端组赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)及全格幂比较。$W_n\ge c n^{-D_0}$ 对某固定 $D_0$ 成立，同上面的振幅粗下盖。故两份有限 $n$ 商之差为 $O(L^D n^{D_0}(n/t)^\alpha)$。取 $\tau$ 使 $\tau D_0<\alpha(1-\tau)$，再用 (3) 证明 (4)。

从真联合律取 $\xi,\eta$，给定 $\xi,\eta_{B^c}$ 后，独立重抽 $\eta'_B$，补成 $\eta'$。置
$$
             H_B(\eta)=\tfrac12 E[c_B(\eta,\eta')^2\mid\eta] .
$$
有 $0\le H_B\le C L^D$，且
$$
        \sup_{\eta=\widetilde\eta\text{ 于 }Q_t}
          |H_B(\eta)-H_B(\widetilde\eta)|\le C L^D t^{-\epsilon}.
                                                                    \tag{5}
$$
说明外层平均不会破坏局域性。取 $m=\lfloor\sqrt t\rfloor$。在 $m\ge C L$ 时，若 $\eta,\widetilde\eta$ 在 $Q_t$ 内相同，则给这两张零层后 $\xi$ 在 $Q_m$ 内的记录律只差相对 $O((m/t)^\alpha)$。这是下半空间的任意实场密度比较。再固定 $Q_m$ 内的 $\xi$，$\eta'_B$ 的条件表对 $Q_m$ 外的 $\xi,\eta$ 改动至多有相对 $O((L/m)^\alpha)$ 误差，仍用同一比较。确实只剩 $B$ 和开上半空间自由，零层其余钉点对上方只施加第一层实场，$\xi$ 只在 $B$ 正下方有垂直键。可先把 $\xi$ 在 $Q_m$ 外以及 $\eta$ 的远区逐图样固定再比较。结合 (4) 得 (5)。$m<C L$ 用粗上盖并增大 $D$。所有条件核取任意图样的半空间版本。

## 积分

由独立重抽，$C_B(f,g)=\tfrac12 E[\Delta f\Delta g]$。用 (3) 和 $E_\pi W_N^2\lesssim d^{-3}$，
$$
 C_B(f,g)=E_\pi[H_B J_0(F)J_0(G)]+O(L^D d^{-3-\epsilon}).
$$
将 $H_B$ 在 $Q_{\lfloor\sqrt d\rfloor}$ 外固定图样。替换误差由 (5) 与 $|J_0(F)J_0(G)|\lesssim W_N^2$ 控制。按[局部乘子 (2)](tilt.md)把它换为 $\omega_2$ 下的平均，再用 (5) 恢复全值，即得 (1)，其中
$$
                        \lambda_L=L^{-2}E_{\omega_2} H_B .           \tag{6}
$$
平移至任意锚点 $i$ 时 $\omega_2$ 也随同平移，故 $\lambda_L$ 只依赖块宽。
