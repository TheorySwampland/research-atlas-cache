# 去掉应力首项后的位置矩严格超过 $5/2$ 阶

ising-max-03，Lacia。题定模型每条实际切线。用 02 [全偶首项 (1)][even]、[正长度 (1)–(3)][zero]、[剪切下盖 (1)][quotient]、本端[双频率尾 (1)](tail.md)及候选上游。对比 08 [一般联络的长度插值][slit] 所得 $7/3$ 以下矩，及 02 [迹的单次取样 (3)–(5)][moment]。以下不假定质量二阶图、伸缩不变概率或角算子与联络强对易。

## 三份局部读数

用 $L_l=\mathbf1_{\Lambda\le l}$，$E_u=\mathbf1_{M\le u}$。$Z$ 是[双频率稿](tail.md)的正长度剪切常波，$\zeta$ 是 $c$ 在各 $L_l$ 上的相容 Riesz 代表，即 $c(w)=\langle\zeta,w\rangle$。还有相容局部波 $W=J_w[1/M]$，在低质量端要先乘长度窗，定义如下。固定全偶首项允许的 $0<\eta<1/2$，置
$$
     \gamma=\frac1{4+2\eta},\qquad
     \sigma=3-2\gamma>\frac52,\qquad
     \sigma_0=3-4\gamma>2 .
$$
对 $A_l=\mathbf1_{l<\Lambda\le2l}$，$B_{l,R}=\mu(\mathbf1_{|x|>Rl})^{1/2}$，均有
$$
 \boxed{\begin{aligned}
     \| B_{l,R} A_l Z\|^2
                              &\le C l^{-1} R^{-\sigma},\\
     \| B_{l,R} L_l\zeta\|^2+\|B_{l,R} L_l W\|^2
                              &\le C l R^{-\sigma_0},
                         \qquad l>0,\quad R\ge1 .
 \end{aligned}}                                                      \tag{1}
$$
因此第一项的 $|x|/\Lambda$ 矩可取任意严格小于 $\sigma$ 的非负阶，按固定长度环理解。第二行在长度环上相应可取 $\sigma_0$ 以下的阶。$Z$ 没有在 $L_l$ 上使用普通范数。

## 两份有限频率的消项

先取 $l=1$。令 $0<a\le1$，$h_a(m)=a^2/(m^2+a^2)$，$b_a=\int h_a\,d\rho_2$。$c_0 a\le b_a\le C_0a$，常数共同。取全偶首项的伴随，在 $L_2$ 上有
$$
 \boxed{\begin{split}
     \|L_2(J_t h_a-b_a\zeta)\| &\le C a^{1+\eta},\\
     \left\|L_2\left(J_w\frac{M}{M^2+a^2}- W\right)\right\|
                                  &\le C a^\eta .
 \end{split}}                                                       \tag{2}
$$
在 $m\asymp u\le1$ 上，首项误差的算子范数至多 $C u^{1/2+\eta}$，乘第一行的输入窗范数至多再付 $C\sqrt u\min(1,a^2/u^2)$。$m\ge1$ 的和付 $C a^2$。第二行 $J_w$ 与 $U$ 正交，低端可把 $1/M$ 分片直接求和，每带至多 $C u^\eta$，定义 $L_2 W$。窗差多付 $\min(1,a^2/u^2)$，高质量的 $1/M$ 本身平方可积。相同定义适用于各有限长度带且相容。

令 $T_a=(Z_a+Z_{-a})/2=Z-J_t h_a$。由[双频率稿 (1)](tail.md)的对角，对 $aR\ge1$ 有
$$
             \|B_{1,R} Z_{\pm a}\|\le C a^{-1}R^{-3/2}.             \tag{3}
$$
取 $a=1$ 时将 $T_r$ 的非负核限制到 $|x|>R$，取 $r=1/R$ 后下盖为 $c R^3$，有限 $R$ 用长度矩即可。其余换单位，等价地用[密度 (2)](density.md)对角在该尾积分。

选固定 $k>2 C_0/c_0$，$a\le1/k$。在 $A_1$ 上，
$$
     Z=\frac{b_{ka}T_a-b_aT_{ka}}{b_{ka}-b_a}+O(a^{1+\eta}) .        \tag{4}
$$
因为组合中 $\zeta$ 的系数精确为零。系数一致有界，且 $B_{1,R}\le\Lambda/R$，所以
$$
      \|B_{1,R} A_1 Z\|
                   \le C\big(a^{-1}R^{-3/2}+a^{1+\eta}R^{-1}\big).
$$
同理 $T_a-T_{ka}=J_t(h_{ka}-h_a)$ 在 $L_2$ 上成立（零长度没有此剪切分量），可除 $b_{ka}-b_a$ 逼近 $\zeta$。用 $(Z_a-Z_{-a})/(2a)$ 逼近 $W$。二者的上盖均为
$C(a^{-2}R^{-3/2}+a^\eta R^{-1})$。取 $a=R^{-\gamma}$，有界 $R$ 代以粗界，得 (1)。零长度的消去也可直接用 $B_{1,R}=0$ 于该处，或 02 [换轴 (1)][vector]。一般 $l$ 用质量和长度反向换单位，$\zeta,W$ 的二次范数因子是 $l$，$Z$ 是 $1/l$。

## 可无穷的轨道测度

若 $m$ 为 02 [混合 (1)–(2)][mixed] 的伸缩不变测度，只假设该稿所给 $\int\sqrt b\,dm<\infty$，则
$$
        \int\|B_{1,R} A_1 Z\|^2 dm
                     \le C_m R^{-1-\sigma/2}.                       \tag{5}
$$
一份范数用 (1)，另一份用 $2 R^{-1}\|A_1 Z\|$，后者的 $L^1(dm)$ 由混合稿 (2) 有界。这给积分后严格超过 $9/4$ 的阶。有限不变概率直接用 (1)，其在 08 [径向表示 (1)–(2)][radial] 的泄漏角测度上给 $\sigma$ 以下的所有矩。两情形都未给三阶端点。

[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[moment]: ../../20261211-ising-c4-02-entropy/beam/moment.md
[slit]: ../../20261211-ising-c4-08-even-spectrum/helicity/slit.md
[radial]: ../../20261211-ising-c4-08-even-spectrum/radial.md
