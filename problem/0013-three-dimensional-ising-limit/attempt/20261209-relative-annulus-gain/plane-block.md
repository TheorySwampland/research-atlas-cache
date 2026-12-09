# 两个固定倍率块的真实平面传递

记 $\mu$ 为三维最近邻临界 Ising 无限体积自由态，$G(x)=E_\mu[\sigma_0\sigma_x]$，$g(n)=G(ne_1)$，$p=3/2$，$A(n)=n^p g(n)$。以下涉及的距离均为原格距。

## 整张面的两枚磁源

把法向为 $e_1$ 的各格点面按平移识别。$\pi$ 是原态在一张面上的边缘律，$S(\zeta)=\zeta_0$ 读取该面中央自旋。$T$ 把下一张面上的函数变成给定当前整面的条件均值。在对称自由盒中，若面上的自旋取值为 $\zeta$，其边际权正比于面内玻尔兹曼权乘上左右两侧在 $\zeta$ 下的配分函数。给定整面，两侧独立。无限体积中，可先固定面自旋，在有限半盒远界夹以全正、全负。Ding–Song–Sun 的外场比较把有限站的均值差压在近面自由时两倍的正边界磁化之下，后者由原格临界唯一性趋零。因此真实无限面也分隔两侧，逐面条件化给出 $T^n$。反射对称性和键中面反射正性使 $T$ 成为 $L^2(\pi)$ 上的自伴非负收缩。[整面条件化的极限和反射证明 (R2)](../20261208-fast-decaying-interaction/right-transfer.md) · [Ding–Song–Sun，定理 1.1](https://arxiv.org/pdf/2107.09243#page=2)

有限自由横截面 $D$ 的双无限柱把这份边缘权写得更具体。令 $U(s)=\beta_c\sum_{z\sim z'\text{ 于 }D}s_zs_{z'}$（无向键计一次），$V(s,t)=\exp[U(s)/2+\beta_c\sum_{z\in D}s_zt_z+U(t)/2]$。设 $Vv=\lambda v$ 为归一化正 Perron 向量，$\sum_s v(s)^2=1$，则真柱面的边缘为 $v(s)^2$，一步核为 $V(s,t)v(t)/[\lambda v(s)]$。此式由两端自由、轴长趋无穷的矩阵幂得到，$D$ 耗尽横平面时各固定原距的两点趋于 $g$。

写 $h_t=T^t S$，内积和范数均取自 $\pi$。关于面相互成像的两枚原源各给同一个 $h_t$，故 $\|h_t\|^2=g(2t)$，且 $g(t)=\langle S,T^t S\rangle$。若 $\nu$ 是 $S$ 的 $T$ 谱测度，入口的磁权归一为 $\nu_R(dz)=z^R\nu(dz)/g(R)$。于是 $s(R)=g(2R)/g(R)=\int z^R\,d\nu_R$，下一入口恰为 $\nu_{2R}(dz)=z^R\nu_R(dz)/s(R)$。两次倍尺的总振幅比为 $2^{2p}\int z^{3R}\,d\nu_R$。

令 $P_w$ 为面上半宽 $w$ 的正方窗，$Q_w f=E_\pi[f\mid\sigma_{P_w}]$。这一步投影连同窗外依原边缘律积分。给定有限窗后，余下自旋仍满足铁磁 FKG 正关联，任意两个有界升函数 $f,h$ 因此满足

$$
\langle f,h\rangle-\langle f,Q_w h\rangle
=E_\pi[\operatorname{Cov}(f,h\mid\sigma_{P_w})]\ge0 .
\tag{P1}
$$

固定自旋取值的单调性使 $T$ 和 $Q_w$ 都保升。有限窗的条件律可先在自由盒计算，再对有限钉值事件取极限。

## 六个立方面付出多少边界损失

对 $1\le t\le w$，置 $x=-te_1,\ y=te_1$，$U=\mathbb Z^3\setminus P_w$。对窗自旋取条件均值，余图 $U$ 带有确定的实外场。由全协方差公式、反射和 Ding–Song–Sun 的截断两点比较，

$$
e(t,w):=\|(I-Q_w)h_t\|^2
=E_\mu[\operatorname{Cov}(\sigma_x,\sigma_y\mid\sigma_{P_w})]
\le G_U^{\mathrm f}(x,y)\le 6g(2w+2).
\tag{P2}
$$

第一处不等式可先在有限自由盒对每一种钉值应用，再耗尽。最后一处使用六面反射。$U$ 中从 $x$ 到 $y$ 的有序奇边骨架必须先离开立方 $[-w,w]^3$，否则经过中央面时会踩中已删除的窗。按首次到达 $[-w-1,w+1]^3$ 边界的面 $\Pi$、停点 $z$ 和前缀 $\gamma$ 分解两点权。该项为 $\rho_U(\gamma)G_{U-I_\gamma}^{\mathrm f}(z,y)$，其中 $\rho_U(\gamma)$ 是前缀的高温权，$I_\gamma$ 是停在 $z$ 前查过的全部键。窗所删的键及 $I_\gamma$ 的端点都位于 $\Pi$ 的近侧闭半空间。对刚抵达的面作反射 $\theta_\Pi$，单侧删键比较给 $G_{U-I_\gamma}^{\mathrm f}(z,y)\le G_{U-I_\gamma}^{\mathrm f}(z,\theta_\Pi y)$。同一前缀可在 $U$ 接往像源，其各续段在像源的实际骨架权中计数。放宽首达限制，每面的和至多为 $G_U^{\mathrm f}(x,\theta_\Pi y)\le G(x-\theta_\Pi y)\le g(2w+2)$。最后一步使用坐标轴对称与 Messager–Miracle-Solé（MMS）不等式，轴向两面的镜像与 $x$ 的距离恰为 $2w+2$。对每个固定 $t,w$，首达前缀在有限立方内查键，每条键至多查一次，前缀集合有限。可先在任一大自由盒停住前缀，再将每面的有限项分别沿关于该面对称的自由盒耗尽。前缀权是有限查键事件乘 $\tanh(\beta_c)^{|\gamma|}$，其极限和固定删键后的自由两点极限均与耗尽方式无关。[Ding–Song–Sun，推论 1.3](https://arxiv.org/pdf/2107.09243#page=2) · [Camia–Jiang–Newman，命题 1、2 及首达后接像源的计算](https://arxiv.org/html/2011.02814#S3)

## 把第一块的输出送入第二块

取整数 $R\ge1$ 及半宽 $3R\le w_1\le w_2$。记 $Q_i=Q_{w_i}$，定义 $q_0=g(R)$ 及

$$
F_1=Q_1T^RS,\qquad F_2=Q_2T^R F_1,\qquad q_i=\|F_i\|^2 .
\tag{P3}
$$

$q_1$ 传递的是位于 $-Re_1,Re_1$ 的原自旋。$q_2$ 传递的是位于 $-2Re_1,2Re_1$ 的原自旋，在第一坐标为 $-R,R$ 的面各接入同一份第一块输出，最后在中央窗配对。具体有 $q_2=\langle S,T^RQ_1T^RQ_2T^RQ_1T^RS\rangle$。按 (P1) 逐个消去乘积中的 $Q_i$，每次两侧都是升函数，故 $q_1\le g(2R)$，$q_2\le g(4R)$。

第二次接入还保有 $q_2\ge q_1^3/q_0^2$。窗含中央自旋，$q_1\ge\langle h_R,S\rangle^2=g(R)^2>0$。由于 $q_1=\langle F_1,T^RS\rangle$，对 $T^{R/2}F_1,T^{R/2}S$ 用柯西不等式得 $\langle F_1,T^RF_1\rangle\ge q_1^2/q_0$。半整数幂仅在此处按非负算子的谱定义。$Q_2F_1=F_1$ 给 $\langle F_1,F_2\rangle=\langle F_1,T^RF_1\rangle$，再用一次柯西即得。若再取嵌套窗，$F_3=Q_3 T^{2R}F_2$，同理从 $q_2=\langle T^RF_2,F_1\rangle$ 先得 $\langle F_2,T^{2R}F_2\rangle\ge q_2^2/q_1$，故 $q_3\ge q_2^3/q_1^2$。此递推只保证前一步磁比的平方。

实际损失可以保留 (P2) 的一次幂。写 $H=h_{2R}$，$\epsilon=(I-Q_1)h_R$，于是 $F_2=Q_2(H-T^R\epsilon)$。展开平方，用 $\langle H,T^R\epsilon\rangle=\langle (I-Q_1)h_{3R},\epsilon\rangle$，$\|T^R\epsilon\|\le\|\epsilon\|$，得到

$$
\begin{aligned}
0\le g(4R)-q_2
&\le e(2R,w_2)+2\sqrt{e(R,w_1)e(3R,w_1)}
                  +2\sqrt{e(R,w_1)e(2R,w_2)}\\
&\le 30g(2w_1+2).
\end{aligned}
\tag{P4}
$$

此处 $e(3R,w_1)$ 量化第一块截掉的磁源在下一块的真实配对。另有 $0\le g(2R)-q_1=e(R,w_1)\le6g(2w_1+2)$。

## 以上一个整数历史峰归一

设 $R\ge2$ 且 $A(s)\le A(R)$ 对所有整数 $1\le s\le R$ 成立。由 $g(n)=\langle S,T^nS\rangle$ 的正谱矩表示，$g(n+1)/g(n)$ 随 $n$ 单调不减。在 $s=R-1$ 代入峰条件，向前乘各相邻比，对所有整数 $k\ge1$ 有

$$
\frac{A(kR)}{A(R)}\ge k^p
          \left(1-\frac1R\right)^{p(k-1)R}.
\tag{P5}
$$

固定 $k$ 时右侧趋于 $k^p e^{-p(k-1)}$。首个倍尺所得渐近下界为 $(2/e)^{3/2}$，约 $0.631$。有限 $R$ 的修正保留在 (P5) 中。

令 $\chi_H=\sum_{\|z\|_\infty\le H}G(z)$。MMS 的内外轴比较给 $g(\|z\|_1)\le G(z)\le g(\|z\|_\infty)$。按方壳计数和峰条件，$\chi_R\le 1+C A(R)\sum_{s\le R}s^{2-p}\le C R^3g(R)$，其中常数可吸收 $A(R)\ge A(1)>0$。对 $\|z\|_\infty\le H/3$ 求和又得 $g(H)\le C\chi_H/H^3$。滑动尺度红外界给 $\chi_H/H^2\le C\chi_R/R^2$ 对 $H\ge R$ 成立。因此 $g(H)/g(R)\le C R/H$，常数仅依赖原临界模型。[MMS 及 Aizenman–Duminil-Copin，定理 5.6](https://arxiv.org/html/1912.07973v4#S5)

固定整数 $M\ge3$，取 $w_1=MR,\ w_2=2MR$。由 (P2)、(P4)，两个块相对 $g(R)$ 的损失均至多 $C/M$。对 $j=1,2$，以 $A(R)$ 计的振幅损失为 $2^{jp}[g(2^jR)-q_j]/g(R)$，故也为 $O(M^{-1})$。(P5) 对 $k=2,4$ 给真终点比的一致正下界，$M$ 足够大时两次 $\log[g(2^jR)/q_j]$ 亦为 $O(M^{-1})$。若取 $M$ 为二的幂，且远处 $A(2MR)\le(1+\eta)A(R)$，则 $g(2MR+2)\le(1+\eta)(2M)^{-p}g(R)$，两块的损失都改善为 $O((1+\eta)M^{-3/2})$。

若选择 $R=2^a\ge2$ 为二幂序列的历史峰，任取 $1\le s\le R$，向下取整数二幂 $u\le s<2u$ 得 $A(s)\le2^p A(u)\le2^p A(R)$，因此同一 $\chi_R$ 和边界损失估计继续成立。在 $R/2$ 处使用峰条件，凸性给 $g(R+h)/g(R)\ge[g(R)/g(R/2)]^{2h/R}\ge2^{-3h/R}$（整数 $h\ge0$），特别是 $A(2R)/A(R)\ge2^{-3/2}$。两种入口的常数都对 $R$ 一致。(P4) 估计从一次入口起两块的误差。跨任意多块累乘还要控制每个后续入口的源、误差以及 $T$ 对归一化磁源给出的严格余量。

## 从同一入口传到任意固定深度

对 $j\ge1$ 置 $s=2^jR$，在从 $0$ 到 $se_1$ 的两端，分别于法向距离 $R,2R,\ldots,s/2$ 的位置放窗。中央窗只放一次。按轴坐标递增记这些位置为 $t_1,\ldots,t_m$，其中 $m=2j-1$，半宽为 $w_i=M\min(t_i,s-t_i)$。取 $t_0=0$、$U_0=S$，真实递推为 $U_i=Q_{w_i}T^{t_i-t_{i-1}}U_{i-1}$，最后配上 $h_{s-t_m}$ 得 $q_j=\langle U_m,h_{s-t_m}\rangle$。由反射，这就是中央窗处的磁源平方，$j=1,2$ 时恰为 (P3)。对于两种历史峰入口，有

$$
0\le g(2^jR)-q_j\le\frac{C}{M}\,g(R)
\quad(j\ge1),\qquad
0\le\frac{A(2^jR)}{A(R)}-\frac{2^{jp}q_j}{g(R)}
\le\frac{C\,2^{pL}}{M}\quad(1\le j\le L).
\tag{P6}
$$

第一式的常数独立于 $j,M,R$。事实上 $e(t,w)\le E(w)=6g(2w+2)$ 对所有正整数 $t$ 成立。在 $t\le w$ 用 (P2)，在 $t\ge w+1$ 直接用 $e(t,w)\le\|h_t\|^2=g(2t)$。逐步比较 $U_i$ 与 $h_{t_i}$，每步收缩且对真向量的投影损失范数至多为 $\sqrt{E(w_i)}$，故 $\|U_i-h_{t_i}\|\le\sum_{a\le i}\sqrt{E(w_a)}$。由左向右逐个插窗，第 $i$ 次插入时右侧仍是完整的 $h_{s-t_i}$。内积改变量的绝对值为

$$
\big|\langle(I-Q_{w_i})T^{t_i-t_{i-1}}U_{i-1},\,
              (I-Q_{w_i})h_{s-t_i}\rangle\big|
\le\left(\sum_{a\le i}\sqrt{E(w_a)}\right)\sqrt{E(w_i)}.
$$

由 (P1) 知改变量的方向。其总和至多 $(\sum_i\sqrt{E(w_i)})^2$。每一档宽度 $M2^kR$ 最多用两次，且上节已证 $E(M2^kR)\le C 2^{-k}g(R)/M$。对几何级数求和即得 (P6)。所以对给定 $L,\eta$，可以预先选定与 $R$ 无关的 $M$ 使所有候选出口的振幅读数误差小于 $\eta/2$。第一式始终以初始 $g(R)$ 记账。若 $j$ 无界，第二式中的振幅因子 $2^{jp}$ 仍须支付。
