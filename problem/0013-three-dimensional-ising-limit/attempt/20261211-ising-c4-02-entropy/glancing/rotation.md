# 径向约化时可检测的角微分

Lacia，ising-max-02。沿用本端 [径向代价 (1)–(6)](channel.md)、[相对位置 (1)](shape.md)、[角分布 (1)–(4)](circle.md)、[极限 (1)](resistance.md)（386d5316）的模型及全部候选前提。另用[位置强传递 (1)](../infinite/operator.md)（Git blob b5d5703e0595）、07 [乘积公式 (1)、(4)–(5)][power]（d58b13f0511a），后者的奇扇区适用范围与角分布稿相同。只在本稿取 $\mathfrak a_X(1)=0$ 的实际切线。记 $D=\sqrt{1+M^2},\ \mathcal V=\operatorname{Dom}D$，$J=MS$ 为反向零旋转的内部项，$U$ 为参数一的单磁预解波，$J U=0$。以下用 $r$ 代表真实长度 $\Lambda$，$Q=\Lambda^2$，$F=\mu(f),G=\mu(g)$，$f,g$ 为实光滑紧窗。

## 长度乘子

定义
$$
       B_G=\frac{\mu(x^2 g'-2xg)+Q\mu(g')}{2\Lambda} .
$$
只在正轴内紧段使用。任给 $h\in C_c^\infty(0,\infty)$ 有
$$
 \boxed{\qquad
       J(GhU)=h\,J(GU)-h' B_G U
                    \quad\text{于 }\mathcal V^* .
       \qquad}                                                     \tag{1}
$$
特别 $D^{-1}J(GhU)$ 是通常向量。这里 $h,h'$ 均作长度乘子。未假定 $G$ 保持整个自旋图。关键为 $hU$ 仍是单磁波，$J(hU)=0$。由[任意横窗 (1)](../pencil/profile.md)，$D^{-\theta}J(GU),D^{2-\theta}GU$ 是通常向量，$1/3<\theta<1$，常数一致。

写 $h(r)=a(r^2)$，$a$ 光滑紧支于正轴，用 $Q_L=\mu(x^2\chi(x/L))$，其中 $\chi$ 为实光滑紧截断，原点邻域恒一且 $0\le\chi\le1$。记 $h_L=a(Q_L)$。它们在 $\mathcal V$ 上共同有界且强趋于 $h$。确实 $q_L=x^2\chi(x/L)$ 可取 $\chi$ 为光滑函数的平方，因此 $|q_L'|^2\le C q_L$，故梯度平方 $\Gamma(h_L)\le C$。对 $h_L-h_K$，梯度平方共同有界且强趋零，因在每个共同谱点的概率测度上 $q_L'\to2x$ 于二次范数，$Q_L\to Q$。用[内部型 (1)–(3)](../review/internal.md)及链式，先对 $v\in\operatorname{Dom}D^2$ 以
$$
     \|D(h_L-h_K)v\|^2
       =\Re\langle D^2v,(h_L-h_K)^2v\rangle+
                              \langle v,\Gamma(h_L-h_K)v\rangle
$$
得结论，一般向量以共同图界逼近。

对共同图核 $v$，按 07 稿 (4) 及链式在 $G,h_L$ 上用混合式，另一端用 $U$。具体为
$$
  \langle JGv,h_L U\rangle
   +\langle h_L v,JGU\rangle
   -\langle Jv,G h_L U\rangle
      =\langle v,a'(Q_L)\mathcal B(g,q_L)U\rangle .
$$
此式先在 $U$ 槽也用图核，保持两项的 $J$ 在 $v$ 侧后逼近 $U$，最后只把第二项的 $J$ 移回去。没有用 $J h_L U$ 的上盖。按[角分布 (2)](circle.md#混合式的一个不紧支槽)，右侧趋于 $\langle v,h' B_G U\rangle$。其中 $a'(Q_L)Q_L$ 一致有界，$\mu(q_L')$ 在 $U$ 上支配收敛，含 $g,g'$ 的单积分项只见固定位置紧片。左侧第一项趋于零，由 $hU\in\ker J$ 及 $Gv\in\operatorname{Dom}(D^{-1}J)$。余项取极限给 (1)，以共同图核逼近及共同谱截断确认定义域，步骤同 07 稿 (5)。

## 条件分布

在 $U$ 上取位置概率 $\mu$ 的联合谱分布，以 $p(r)dr$ 分解。将每份位置概率按 $x\mapsto x/r$ 送成概率 $\zeta$。其条件分布与 $r$ 无关，记成 $\mathbb P_X$。确实[相对位置 (1) 的证明](shape.md#压缩一份位置)可用于任意有限乘积 $\prod_i\mu(f_i)$。它保质量型域，与真长度对易，且
$$
 \tfrac12[Q,[M^2,\textstyle\prod_i\mu(f_i)]]
       =2\sum_i\mu(x f_i')\prod_{j\ne i}\mu(f_j)
$$
在真长度内带成立，由乘积公式或相同截断直接得。压缩后用单磁约化及一维质量型，得条件均值的尺度导数。再使每个 $f_i(x)$ 随 $r$ 换成 $f_i(x/r)$，全部导数恰好抵消。取可数决定族和有界读数的混合矩即可。因此
$$
 \begin{aligned}
    C_{FG}(r)
       &=\mathbb E_X\left[
            \zeta(f(r\,\cdot))\
            \frac r2 \int \big((1+t^2) g'(rt)-2t g(rt)/r\big)
                                                      d\zeta(t)\right],\\
    \langle FU,h B_G U\rangle &= \int h(r) C_{FG}(r)p(r)\,dr .
 \end{aligned}                                                     \tag{2}
$$
$C_{FG}$ 在每个正轴内紧段有共同的任意阶导数界，只用 $f,g$ 的固定支撑和半范数。由 (1) 及 $J$ 的自伴性，
$$
 \boxed{\qquad
   \int h' C_{FG}\,p
      =\langle h F U,J G U\rangle
                         -\langle J F U,h G U\rangle .
       \qquad}                                                     \tag{3}
$$
此处以及下文只需实 $h$。复测试按线性拆分。

## 系数不会全部消失

任取实际零代价切线列 $X_i$。可取子列使 $\mathbb P_{X_i}\to\mathbb P$ 弱收敛，并使 (2) 的系数对每一对固定窗局部光滑收敛。对每个 $r_0>0$ 有某一对 $f,g$ 使
$$
                      C_{FG,\infty}(r_0)\ne0 .                       \tag{4}
$$
特别在原族上、每个固定正内紧段，可以用有限对窗得到共同正的最大绝对值下界。

证明。各 $\zeta$ 二次矩为一，故由二次矩至多一之集的紧性给所需子列。由[角分布 (1)](circle.md)，$\mathbb E\zeta(dt)=2dt/(\pi(1+t^2)^2)$，极限相同。若所有系数在一处均零，第二因子本身是某个实光滑紧窗的读数，取作第一因子知它几乎处处为零。按可数稠密集及分布方程 $((1+t^2)^2\zeta)'=0$，得到 $\zeta$ 几乎必然等于上述平均分布。

另取子列 $X_i\to X$。按[极限 (1)](resistance.md)及位置强传递，$X$ 的 $U$ 上也有同一条件分布。具体先在真实长度内带乘连续长度窗，对每个 $\mu(f)$ 的平方与一次矩强传递，右侧用 (2) 之前的条件积分和 $p_i\to p$。如 $\zeta$ 确定，则对每个 $f$ 有
$$
             F U=b_f(\Lambda)U,\qquad
             b_f(r)=\int f(rt)\frac{2\,dt}{\pi(1+t^2)^2}.
$$
故同式对两端乘任意内带窗仍成立。取实内紧窗 $k$，比较 $\langle kU,\Gamma(F) kU\rangle$ 的两个计算。用[投影代价 (3)](channel.md#投影代价)对 $kU,F kU,F^2 kU$ 的型配对，给 $\int k^2(b_f')^2p$，这里不需要极限切线零代价。用[内部型 (1)](../review/internal.md)则得 $\int k^2 (b_{(f')^2}-b_{f'}^2)p$。取非零奇的 $f$，前者为零，后者严格正，因为 $f'$ 非恒定且 $p>0$ 几乎处处。矛盾，证 (4)。有限对的说法由紧性和系数连续性得到。

[power]: ../../20261211-ising-c4-07-radial-comparison/commutator/power.md
