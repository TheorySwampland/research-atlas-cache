# 只在中心点检验的相位屏障

取[清洁盒](buffer.md)的零场原格和记号。主要依据 05 端[屏障 (3)–(9)][barrier]、[复鞅差 (1)][martingale]及[清洁中转 (1)、(3)][relay]。在屏障中把最终读数换为指定站，代价按距离计算。同 01 端[有条件回流 (1)–(2)][reflux]对照，此处允许检查相位之前仅知道一枚虚磁读数小，结论也含其导数。按所引候选输入使用。

## 固定端点

假定非负源在剂量 $t$ 仍在首根前，且
$$
       \{x:R/2\le |x-o|_\infty\le 3R/2\}
$$
无源。选择一枚固定站 $y$，满足 $|y-o|_\infty\le R/4$ 或 $|y-o|_\infty\ge2R$，允许 $y$ 本身带源。记 $L=R\vee |y-o|_\infty$，$d=g_L^2$，以及
$$
   \mathcal A(u)=g_R q_y(u)/d,\qquad 0\le u\le t .
$$
存在统一的 $c,C>0$，使
$$
 \boxed{\quad
    \mathcal A(t)\le c
      \quad\Longrightarrow\quad
       \Phi_P(u)\le C\mathcal A(u),\qquad
       D_P(u)\le C\mathcal A'(u)
       \quad(0\le u\le t)
       \quad}                                                       \tag{1}
$$
对 $P\subseteq\{x:3R/4\le |x-o|_\infty\le5R/4\}$ 成立。可以对任意这类 $y$ 做概率平均，在假设和结论同时把 $\mathcal A$ 换成平均。先只取有限支撑的概率。

特别地，若 $Q_{2R}(i)$ 无源且
$$
             q_i(t)\le c g_R,                                      \tag{2}
$$
则 [清洁盒 (1)–(4)](buffer.md) 的相位假设可去掉，在半径 $R$ 上的全部结论成立。取 $o=y=i$，故 $d=g_R^2$，对 $P=\partial Q_R(i)$ 应用 (1)，减小 $c$。由最近邻性，给定全内盒的条件特征函数只读其边界，故整盒全正相位恰为外壁相位。对 (2) 中的 $q_i$ 也可用 $Q_{R/4}(i)$ 内的概率平均作为触发条件，所得 (1)–(4) 仍可用中心站读数书写。

## 证明与 05 端屏障的差异

在 05 端[小盒不等式 (4)][barrier]的记号，$x$ 位于清环，$s\le R/2$，$P_x=Q_{\lfloor\alpha s\rfloor}(x)$，$S=\partial Q_{\lfloor s/4\rfloor}(x)$。使用这份不等式时只取 $s\le R/2-\big||x-o|_\infty-R\big|$，故 $y$ 在 $S$ 的外部且距 $x$ 可比于 $L$，$G(x,y)\asymp d$。假定 $\Phi_{P_x},\Phi_S\le B\le1/16$。则对足够大的二幂 $s$，
$$
            D_{P_x}\le C g_s\,q_y'(u)/d+C B^2 D_S .                \tag{3}
$$

确实对只读 $S$ 的中心化递增 $H$，按[中转 (3)、(1)][relay]依次得
$$
      E[H\mid P_x+]\le C\,E[H\sigma_x]/g_s
                      \le C(g_s/d)\,E[H\sigma_y] .
$$
用于 [05 复鞅差][martingale]的 $H_S=\partial_u U_S+K B D_S U_S$。该稿 (1) 正是
$$
    E[H_S\sigma_y]
         \le C q_y'(u)+C B D_S E[U_S\sigma_y].
$$
此外
$$
                    |E[U_S\sigma_y]|\le C B d/g_s.                 \tag{4}
$$
在 $s/L$ 小时，把 $\sigma_y$ 在自身半宽固定小倍 $L$ 的盒内先换成给壁预测，绝对值至多 $C g_L$。其余由 t16v [有号投影 (1)–(2)][signed]对两端只收 $C g_L/g_s$，另有 $\|U_S\|_\infty\le C B$。若 $s/L$ 有固定正下界，则仅第一步即够。故 $E[H_S\mid P_x+]$ 的上盖正是 (3)。给定 $S$ 后小盒与源条件独立，(5) 的正端导数界见[清洁盒](buffer.md)，给 $cD_{P_x}\le E[H_S\mid P_x+]$，完成 (3)。

对于小 $s$，有一致有界个站。单站相位导数至多 $q_z'$，09 端[三站传递 (2)][transfer]给 $q_z'\le q_y'/G(z,y)\le C q_y'/d$，再用[覆盖 (1)][cover]。此处每枚 $z\in P_x$ 到 $y$ 的距离都可比于 $L$。所得式子无 $D_S$ 余项。以上对各 $y$ 的估计可作任意固定概率平均，因被控制的相位与 $D$ 均不随 $y$ 变化。

这样 [05 屏障 (7)–(9)][barrier]可逐行使用，把 $J(u)$ 换成 $q_y(u)/d$ 或该量的概率平均。具体而言，可用半径改为
$$
 R/2-\big||x-o|_\infty-R\big|-K_*R\mathcal A(u).
$$
在首次触及小相位阈值以前，(3) 与逐片覆盖给所有可用盒 $D_{P_x}\le C(g_s/g_R)\mathcal A'(u)$。在首次达到阈值的小盒上，向过去按正钉包含性用同中心最大可用二幂尺度来上盖原盒导数。积分代价至多
$$
                   \frac{C}{K_*R g_R}\int_1^{R} g_r\,dr
                                      \le C'/K_* .
$$
取 $K_*$ 充分大排除首次触及，再把 (1) 的门槛取小，使中央子环始终留有可用半径 $R/8$，固定枚小盒覆盖即可。$R$ 有界时直接用刚才的单站比较和覆盖。未要求 $q_y'(u)$ 有正下界。

此证只在首根前使用。即使 $y$ 位于没有源的盒心，一枚固定窗的首根极限也可能使 (2) 失败。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[martingale]: ../../20261211-ising-c4-05/zero/martingale.md
[cover]: ../../20261211-ising-c4-05/zero/cover.md
[relay]: ../../20261211-ising-c4-05/relay.md
[reflux]: ../../20261211-c4-01-dilation-order/walk/reflux.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[transfer]: ../../20261211-ising-c4-09/deform/transfer.md
