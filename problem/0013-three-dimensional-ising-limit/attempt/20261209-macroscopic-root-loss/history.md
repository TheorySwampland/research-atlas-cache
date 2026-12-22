# 振幅有旧峰时的半径

写 $W(t)=t^{3/2}q(t)$。这里还可处理一个允许旧峰和当前谷值相差无界倍数的情形。假设存在固定 $K$，对所有充分大 $r$ 有

$$
 \sup_{\sqrt r\le t\le r^2}W(t)\le K\inf_{\sqrt r\le t\le r^2}W(t).
                                                                    \tag{11}
$$

对 (11) 或[伸缩指数假设 (4)](profile.md)，取整数 $1\le s\le c_0R$。定义

$$
 v(s,R)=\min\left(1,\frac{J_R+
      \sum_{s\le t\le R,\ t\ {\rm 二幂}}J_t}{B_R}\right).
$$

则以下比较逐锚成立，常数与 $s,R,x$ 无关，

$$
 \begin{split}
 \nu_{x,R}(\rho_x\ge s)&\asymp
 \nu_{x,R}(N_s\ge c u_s)\asymp v(s,R),\\
 E_{\nu_{x,R}}N_s^2&\le C v(s,R)u_s^2 .                            \tag{12}
 \end{split}
$$

在 (11) 下旧稿已知 $d_R\asymp J_R/B_R$。现在固定比例处的原根概率也与这个比值线性可比。更内侧的尺度用同一个 $B_R$ 作比较量。在任何满足 (11) 及 $B_R/(J_R\log R)\to\infty$ 的尺度列，$\log(1+\rho_x)/\log R\to0$ 依原联合概率成立。确实对每个固定 $0<\theta<1$，其末段 $R^\theta\le t\le R$ 上 $J_t\asymp_{\theta,K}J_R$，(12) 给 $O_{\theta,K}(J_R\log R/B_R)$。这说明此前的好列幂半径结论不能无条件搬到同一模型的任意所选宽度。[原条件与同宽四阶 (10)–(12)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md)

## 每一壳使用它自己的平方泡

记 $w_t=J_t/B_t$。对非负整簇读数 $A$，沿用[平衡荷与条件矩 (6)–(10)](profile.md)的 $M_t$ 和有限 $K'\subset C_x$。在两种假设下均有

$$
 E_{00}\!\left[A\sum_{y\in K':\,t\le|y-x|_\infty<2t}e_{K'}(y)\right]
       \le C M_t w_t .                                               \tag{13}
$$

在 (4) 下这正是 (7)。在 (11) 下，距锚 $t$ 的壳站 $y$，给定 $y\in C_x$ 后，其 $\sqrt{|y-x|_\infty}$ 邻域内的同簇磁势低于 $c B_t$ 的概率至多为 $C_P(\log t)^{-P}$，任意固定 $P$ 均可用。其证明以 (11) 在各局部幂段上累计真实两同端源的势，再以确定出口收回指定的 $y$。对达标的 $y$，把平衡荷乘实际势并除 $c B_t$，再把和交换给提供该势的真站。所有真站均在固定倍扩环，且 $C_* e_{K'}\le1$。因此它们收到的总荷至多为扩环站数除 $c B_t$。乘 $A$ 后的均值至多 $C M_t J_t/B_t$。对低势例外，在 $y\in C_x$ 下作 Cauchy–Schwarz，以 $G(x,y)^2$ 求和并用逐站荷上界。费用至多 $C_PM_t J_t(\log t)^{-P/2}$。由 (11) 在 $\log t$ 轴上迭代，$B_t$ 至多为一个固定的对数幂，故取足够大 $P$ 即得 (13)。所有有界半径通过调整常数处理。[指定端低势尾与磁谱投影的假设核对，(12) 后](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md)

两种假设均给固定倍径内 $G(0,y)\asymp h_t$、$B_{2t}-B_t\asymp J_t$，且对每个 $\zeta>0$，

$$
  w_v/w_t,\ w_t/w_v\le C_\zeta(v/t)^\zeta\qquad(v\ge t\ge1).
$$

对 (4) 可直接用 $w_t\asymp1/m_t$。对 (11)，原稿的 (12) 式使 $J_v/J_t$ 及其倒数至多为 $C(1+\log(v/t))^p$，适当放大 $p$。逐壳加总并用 $J_t\lesssim B_t$，$B_v/B_t\le C(1+\log(v/t))^{p+1}$。同理两种假设的 $h_t$ 具有空间幂 $-3/2$ 加任意小幂误差的倍径比较，故[条件四矩和六面估计 (10)](profile.md) 对 $A=\mathbf1_{\rho_x\ge s}$ 和 $A=N_s^2/u_s^2$ 均可用。

把 (13) 代入真实删损投影 (6)，对每个二幂 $t$ 合计容纳它的 $j$。得到上界

$$
 E_{\nu_{x,R}} A
  \le C\left(w_s+w_R+
                 \sum_{s\le t\le R,\ t\ {\rm 二幂}}w_t\right).
$$

确实 $t<s$ 时用 $M_t\lesssim(t/s)^\eta$，$t>R$ 时外投影权合计至多 $C(R/t)^{1/2}$，两端均可用 $\zeta<\min(\eta,1/2)$ 的几何级数。锚点单独用 (10) 支付。另有 $E_\nu A\le C$，由概率上界或原根二矩得到。若 $B_s\ge B_R/2$，中段所有 $B_t$ 与 $B_R$ 可比。靠 $s$ 的第一个二幂支付 $J_s$。若 $B_s<B_R/2$，中段的 $J_t$ 之和连同端壳至少为 $cB_R$，用 $E_\nu A\le C$ 即可。故上界为 $Cv(s,R)$，端点取整由固定倍径比较吸收。

反向，[原一访下界 (2)](annulus.md)给 $E_\nu N_s\ge c v(s,R)u_s$。其中试探环剪去的固定数目内壳可由相邻的第一个完整壳支付，若整个区间很短则由 $J_R$ 支付。用已经证明的半径上界扣掉 $0<N_s<c'u_s$ 的一阶贡献，再用已证二矩，即得 (12) 的两个概率下界。该证明也把 (4) 的尖估计从 $\sqrt R$ 向内延伸到所有格距。
