# 近端接缝在所有法向阶消失

本端 Lacia，条件证明。使用[同轴稿 (6)](axis.md#混合两楔趋近同一零面)、[频带稿 (1)](order.md#结论)、[法向稿 (1)–(2)](jet.md#法向读数)、02 [二次端点层 (1)、(3)](../../20261211-ising-c4-02-entropy/front/thin.md)及其候选上游。本页只在左外段写，即 $\operatorname{supp}h<I<J$ 且三者间有严格正距。右外段可取反射。$\vartheta<s<1/2$，$\vartheta=2\beta-1$。

## 两个结论

固定实 $h$ 及 $l\ge0$，将 $T^{[l]}$ 对磁窗 $\eta(y,z)$ 和剪切测试 $g(Y)$ 的联合分布记为 $T^{[l]}(y,z,Y)$。先有一条不要求混合实性的上盖。取 $\epsilon>0$ 充分小使
$$
           p_l=s+(1/2+\epsilon)(2l+\sigma)<l+1 .
$$
对 $R\ge2$ 有
$$
 \boxed{\qquad
    \left|T^{[l]}\!\left(\eta(y,z)e^{-R(Y-y)}\right)\right|
              \le C_{l,\epsilon}R^{p_l}\|\eta\|_{L^2(I\times J)} .
     \qquad}                                                        \tag{1}
$$
这里指数测试在 $Y\ge y$ 使用。对每个固定 $R$ 都可先用光滑窗截到闭凸包稍外。分布及其支撑由[法向稿 (2)](jet.md#法向读数)和将磁窗任意缩进小区间得到，
$$
              \operatorname{supp}T^{[l]}\subset\{y\le Y\le z\}.
$$
用紧片上 Fourier 级数可将张量测试延拓到一般联合测试。

第二条有额外条件。假设对每个严格分离小片 $I'<J'$、支在 $I'\times J'$ 的每个实磁窗 $\eta$，以及 $Q$ 的支撑严格介于 $-J'$ 和 $-I'$ 之间时，[同轴稿 (6)](axis.md#混合两楔趋近同一零面)中 $\tau^l$ 的系数为零。这里只要求这一阶。例如若这些开片都有 $J_Q(\tau)=O_N(\tau^N)$ 对全部 $N$ 成立，则每阶都满足。于是
$$
 \boxed{\qquad
        T^{[l]}(y,z,Y)=
          \sum_{j=l+1}^{2l} b_j(y,z)\,
                              \partial_Y^j\delta(Y-z).
       \qquad}                                                      \tag{2}
$$
系数按分布读。特别 $l=0$ 时整份 $T$ 必为零。任意 $l$ 的近端 $Y=y$ 均无接缝。右外段的远端换成 $Y=y$。在 $l\ge1$ 还没有消去 (2) 的远端项。

## 小质量支付的次数

以
$$
     U_R(k)=\int \eta(y,z)e^{-R(Y-y)}e^{-ikY}
                                    \zeta_{y,z}(Y)\,dY\,dy\,dz
$$
记测试波，$k$ 为实数。若 $1\le A\le R$，有
$$
     \|\mathbf1_{\{M\le A\}}U_R(k)\|
          \le C R^s (1+|k|)^C \|\eta\|_2 .                            \tag{3}
$$
由 02 [二次端点层 (1) 的负图证明](../../20261211-ising-c4-02-entropy/front/thin.md#窄层在负阶图中的代价)，取 $\delta=1/R$，$H(t)$ 在 $t\ge0$ 为 $e^{-t}$，在负侧平滑截断。该稿使用紧窗，此处可再乘 $t/L$ 的平台截断令 $L\to\infty$。证明中所需 $H((z-y)t)$ 的有限阶端点导数、一次 $t$ 导数及用于梯度的 $\sqrt{|t|}$ 因子仍有共同上盖。或者在 $t\ge0$ 按单位段分拆，段费用按指数可和。输出实频 $k$ 对覆盖 $Y$ 段的固定测试仅付 $1+|k|/R$ 的固定幂。故得 (3)。同理在 $A\ge R$ 右侧用 $A^s$。低质量 $M\le R^{1/2+\epsilon}$ 处直接用 $\mathscr R$ 酉性和 $D^l\le C_l A^{2l}(1+|k|)^{2l}$，$D=M^2+k^2$。取 $A=R^{1/2+\epsilon}$，配 $\widehat h(k)w$ 积分，得 (1) 的次数。

## 先丢掉最高质量带

以下令 $\|\eta\|_2\le1$。在 $M\asymp A$ 的正质量带上，取 $A\ge R$。将 $e^{-R(Y-y)}$ 在 $Y-y<0$ 一侧平滑截断到宽 $O(1/R)$，正侧乘一枚覆盖全部横距的固定紧窗。所得 $H_R(Y-y)$ 的每一固定阶半范数只付 $R$ 的固定幂。由支撑可取截断在 $Y-y\ge-1/R$ 时和原函数完全相同。Fourier 反演后，每一项用磁窗 $e^{-iry}\eta$，二次范数不变。对外段的[移频余项](slant.md#从移频到任意窗)及[法向附加质量幂](jet.md#质量上端与低阶矩)取固定的逆二次幂，得该带贡献至多
$$
                           C_l A^{-2}R^{C_l}.
$$
此处原波的角尾及实轴上盖均只用磁窗二次范数，故实调制 $r$ 不另付磁窗导数。取充分大固定 $L$ 后，$M>R^L$ 的全部费用有界。外段允许用锐质量带，故下文只需
$$
                    R^{1/2+\epsilon}< M\le R^L .
$$
将其分成倍壳 $A\le M\le2A$，末端允许取子带。

## 角的两段

因输出在左外段，只读 $j>0$，见[外段逐角分离](jet.md#外段逐角分离)。取充分小固定 $c_0>0$，使 $2c_0$ 小于 $\operatorname{supp}h$ 到 $I$ 距离的一半。在 $0<j<c_0 M$，只靠几何距离即可。具体先将 $\mathscr R$ 的反射 $\mathfrak r$ 提出。取固定光滑紧窗截到 $|k|\le 2A$，在 $|k|\le A$ 为一。其余用 (3) 及 $\widehat h$ 迅降，费用任意逆 $A$ 幂，因为 $R\le A^2$。在截断段换 $k=A x$，对 $Y\in[\inf I,\sup J]$、$y_0\in\operatorname{supp}h$，核的相位为
$$
              A x(y_0-Y)+j\,\arg\frac{A x-iM}{A x+iM}.
$$
导数绝对值至少 $c A$，因为角项的导数至多 $2Aj/M$。每阶正阶导数至多 $C_n A$。因此对 $x$ 任意次分部，核及其每个固定阶 $Y$ 导数在上述闭段略外仍为任意逆 $A$ 幂，$D^l$ 只付固定幂。估计在联合质量和自旋谱上为算子范数。把该核乘固定 $Y$ 截断后作 Fourier 反演，用 (3) 的多项式上盖，配 $w$ 及 $h(y_0)$ 就得到本段任意逆 $A$ 幂。

在 $j\ge c_0M$，关键是进入 $\mathscr R(k)$ 前读的是 $-j$。写
$$
     \widetilde U(q)=
        \int \eta(y,z)e^{-iq(Y-y)}\zeta_{y,z}(Y)\,dY\,dy\,dz .
$$
用 $\eta_k=e^{-iky}\eta$ 代替 $\eta$，则 $U_R(k)=\widetilde U_{\eta_k}(k-iR)$。按[02 整函数上盖 (3)](../../20261211-ising-c4-02-entropy/front/thin.md#低频圆盘中的指数衰减)，在下半平面其 $M\le2A$ 投影范数至多 $C(1+A+|q|)^C$。此上盖对所有 $\eta_k$ 一致。又由[换轴式 (1)](cusp.md#约定和可测的量)，在 $q=k-iR$ 上
$$
      \mathbf1_{\{S=-j\}}\widetilde U_{\eta_k}(q)
        =\left(\frac{q+iM}{q-iM}\right)^j
                      \mathbf1_{\{S=-j\}}\mathfrak r
                                             \widetilde U_{\eta_k}(q).
$$
按 $q$ 的整延拓使用，横移相位是两边相同的标量。对 $|k|\le A$，乘子的模上盖为
$$
      \exp\left(-\frac{2jRM}{k^2+(R+M)^2}\right)
         \le \exp\big(-c\min(R,A^2/R)\big).
$$
所以在全部所余倍壳，这段有 $e^{-c R^{2\epsilon}}$ 乘 $R$ 的固定幂的上盖，取 $\epsilon<1/2$。大于 $A$ 的实频仍用 (3) 及 $\widehat h$ 的迅降。合并即证 (1)。当测试在 $Y=z$ 附近时，应将 $q$ 移到另一半平面，这个角符号不再提供同样的指数。

## 对角分布的次数

对 $Y$ 取 $T^{[l]}$ 的 $l+1$ 次紧支原函数 $B_l$。其存在来自[法向稿 (1)](jet.md#法向读数)的低阶矩全灭。具体可与 $Y_+^l/l!$ 卷积，这里仅在 $Y$ 变量作卷积。每个固定磁窗的支撑保在磁端闭凸包内，缩小测试片后即有联合支撑 $y\le Y\le z$。在开片条件中分部 $l+1$ 次，$T^{[l]}$ 对 $G_{l+1}Q(-Y)$ 的读数正是 $B_l$ 对 $Q(-Y)$ 的读数。故 $B_l$ 只支在 $Y=y$ 和 $Y=z$ 两张图上。局部各是一份有限阶的法向点导数和，按 $Y-y$ 或 $Y-z$ 作 Taylor 截断即可。因此
$$
      T^{[l]}=\sum_{j\ge l+1}a_j(y,z)\partial_Y^j\delta(Y-y)
             +\sum_{j\ge l+1}b_j(y,z)\partial_Y^j\delta(Y-z)
$$
局部有限。用 (1) 的测试，第二组因 $z-y$ 有正距而指数小，第一组成为次数从 $l+1$ 开始的多项式。因 $p_l<l+1$，每一 $a_j=0$。

最后取 $e^{ir(Y-z)}\eta(y,z)$ 作测试。由[法向稿 (2)](jet.md#法向读数)，有
$$
       |T^{[l]}(e^{ir(Y-z)}\eta)|
                      \le C_l(1+|r|)^{2l+\sigma+\vartheta}\|\eta\|_2.
$$
确实固定 $r$，把 $e^{-irz}$ 吸入磁窗。对 $Y$ 端乘固定光滑紧窗在支撑附近为一，故 Fourier 值可用固定迅降核卷积后取值。对 $|r'|\le2(1+|r|)$ 用该稿的二次频带界，对外段按倍壳求和。此测试只余第二组的多项式，$\sigma+\vartheta<1$，故次数至多 $2l$，证 (2)。
