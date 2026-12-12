# 任意正窗的有场方差下盖和 Fourier 衰减

本端 ising-c4-01。候选。只用三维临界原格的[任意实背景交叉比 (3)][posterior]与[全尺度接线混合 (1)–(4)][mix]，另用 FKG、Ding–Song–Sun 协方差上盖、GHS 和 Wick。没有假设尺度律、正场质量隙或形状固定的内部平台。本稿的常数在所有非负窗及所有实际切线上统一。应用于[单场斜率的严格亏量](deficit.md)。

## 结论

取有限支撑非负站权 $h=(h_i)$，$U=\sum_i h_i\sigma_i$，$K(t)=\log E e^{tU}$。$E_\gamma$ 表按 $e^{\gamma U}$ 归一倾斜，$M=K'(1)$。对任意 $B\ge1$，有只依赖模型与 $B$ 的 $\epsilon_B,c_B>0$，当 $\max h_i\le\epsilon_B$ 时
$$
 \boxed{\quad
      K''(\gamma)\ge c_B M,\qquad
      |E_\gamma e^{i\rho U}|\le \exp(-c_B\rho^2 M)
                \qquad (|\gamma|\le B,\quad|\rho|\le B).
     \quad}                                                         \tag{1}
$$
特别地，第一式在原格上处理强度有限但支撑与形状任意的非负稀疏表，唯一的小量要求施于**单站剂量**。不要求总磁化小。单站剂量无界时甚至第一式都不可能有一致常数。

取任意实际磁切线 $X$，任意非负 Schwartz 窗 $f$，$U=X(f)$。此时 (1) **无小量要求**，可以将 $U$ 换成任意正常数倍。于是某个统一的 $c>0$ 给
$$
 \boxed{\qquad
       c\le\frac{t K''(t)}{K'(t)}\le1,\qquad
       \lambda^{1+c}\le \frac{K(\lambda t)}{K(t)}
                           \le\lambda^2
                      \quad(t>0,\ \lambda\ge1,\ f\ne0) .
       \qquad}                                                      \tag{2}
$$
上盖用 GHS。下盖从 (1) 作用于 $tU$、$\gamma=1$ 后积分，即 $K'(\lambda t)\ge\lambda^c K'(t)$。原格在 $\lambda t\max h_i\le\epsilon_1$ 也有同样两点间的比较。对真实切线任意非负窗还有
$$
                   |E e^{it U}|\le \exp(-c t K'(t)),\qquad t>0 .
                                                                    \tag{3}
$$
因此方差一时 $|E e^{itU}|\le\exp(-c' |t|^{1+c})$ 于 $|t|\ge1$，常数不依赖窗形状。确实 $K(1)\ge\log(1+E U^2/2)$，$tK'(t)\ge K(t)$。这给一维方差一正窗的整密度与任意固定阶导数的共同上盖。

## 一种按有场磁化计量的选盒

原格上写
$$
        \nu_i=h_i E_1\sigma_i\ge0,\quad \sum_i\nu_i=M,\qquad
        U_A=\sum_{i\in A}h_i\sigma_i,\quad V_A=E U_A^2 .
$$
对任意站集 $A$，由 FKG 和压力凸性，
$$
       \nu(A)\ge
          \frac{E[U_A e^{U_A}]}{E e^{U_A}}
                      \ge \log E e^{U_A}
                      \ge \log(1+V_A/2).
                                                                    \tag{4}
$$
所以小的外盒 $\nu$ 质量自动给出小的零场方差。这一点不需要先对权值取逐层上确界。

给出所需的几何事实。以下 $Q_r(x)$ 为最大范数半宽 $r$ 的格立方，$b Q_r(x)=Q_{br}(x)$。取充分大的固定整数 $a$，$d=4a$，$b=100d$。给非负有限支撑的 $\nu$，设 $\max_i\nu_i<\delta$ 且 $M\ge2\delta$。可选至少 $c_0 M/\delta$ 组核心 $A_i$ 和包围区域 $E_i$，满足

* 各 $E_i$ 两两不交且不相邻。
* $A_i\subset E_i$，$\nu(A_i)\ge\delta$，$\nu(E_i)\le C_0\delta$。
* 每个 $E_i$ 是 $a B_i$，或是 $a B_i$ 去掉一枚立方 $D_i$，其中 $B_i$ 也是立方。$A_i\subset B_i$，有洞时 $A_i$ 还在 $(b/d)D_i$ 之外。允许洞接触外壁。

证明在剩余的 $\nu$ 质量至少 $\delta$ 时，取中心属于剩余支撑、剩余质量至少 $\delta$ 的最小整数半宽立方 $B_i=Q_{r_i}(x_i)$。记录 $A_i=B_i\setminus\bigcup_{j<i}b B_j$，再删去 $b B_i$ 内的剩余质量。因原子小，$r_i\ge1$。每次删掉的质量至多 $C_b\delta$。事实上将 $b B_i$ 划为 $O_b(1)$ 块直径小于 $r_i$ 的小块，非空块以自身某枚剩余站为中心均能放入半宽 $r_i-1$ 的盒。最小性给每块质量小于 $\delta$。故最终记录数 $n\ge M/(2 C_b\delta)$。

先对全部记录置
$$
                       E_i=a B_i\setminus\bigcup_{j<i}d B_j .
$$
因为 $r_j\ge1$ 且 $d-a>1$，两两无邻接。考察在 $i$ 之前按包含关系极大的 $d B_j$ 中，有几枚碰到 $a B_i$。每一枚这样的 $j$ 以后**不再**是极大者。确实新中心 $x_i$ 在 $bB_j$ 外，故
$$
          b r_j<|x_i-x_j|_\infty\le a r_i+d r_j .
$$
这给 $2d r_j<(d-a)r_i$，于是 $dB_j$ 严格含于 $dB_i$。因此按 $i$ 求和的相碰次数至多 $n$。至少一半的记录只需零枚或一枚洞。又 $\sum_i\nu(E_i)\le M$，故把 $\nu(E_i)>8 C_b\delta$ 的记录删除至多损失 $n/4$ 枚。保留的至少 $n/4$ 枚即合要求。后续弃去部分记录不改变已构造的核心与洞。

## 任意外记录下的核心下盖

对一组 $A\subset E$ 如上，固定 $E$ 外的全部自旋，记条件律为 $\mathbb P_\gamma^{\rm out}$。在 $A$ 上，它相对于全格仅施加 $\gamma U_E$ 的边际，密度比在 $[C_1^{-1},C_1]$ 内。常数仅依赖 $a,d,b$ 及全尺度混合常数，且与 $\gamma$ 和外记录无关。

确实给定 $E$ 外时外部磁场本身不影响条件律。在仅有内部磁场的全格中，先指定 $aB_i$ 外的记录，由[实背景交叉比 (3)][posterior]和[内外接线界][mix]，$B_i$ 内全部自旋边际的密度比有共同上、下界。再指定洞内尚未指定的记录。已固定站删去，只在其余站产生公共实场。洞在 $D_i$ 内，$A$ 在 $(b/d)D_i$ 外，因而第二次仍有共同界。删图的零场接线只会下降。可先在有限盒操作后送自由耗尽，给定无限外部只需其内邻边界。这里不要求洞与外壁分离。相同的密度上、下界也适用于本来已在全部站施加 $\gamma h$ 的律在 $A$ 上的边际，因为它是这些条件律的混合。

由 (4)，取 $\delta$ 小使 $V_E\le2(e^{C_0\delta}-1)\le C_2\delta$。于是
$$
  \delta\le\nu(A)=E_1 U_A
       \le C_1\frac{E[|U_A|e^{U_E}]}{E e^{U_E}}
       \le C_1 e^{V_E}\sqrt{V_A},
                   \qquad V_A\ge c_2\delta^2 .                     \tag{5}
$$
用了 Cauchy–Schwarz 与 Wick。对 $|\gamma|\le B$，仅在 $E$ 上施场时，$U_A$ 的二阶原矩至少 $V_A$，由 GKS 与翻号。均值模至多 $|\gamma|\sqrt{V_A V_E}$，可由 DSS 控制沿线段的协方差，再用非负权。取 $B^2 V_E\le1/2$，得方差至少 $V_A/2$。方差为减常数后二阶矩的下确界，故上述共同下密度界给出条件方差的同阶下盖。由条件律的 FKG，
$$
          \operatorname{Var}_{\gamma}^{\rm out}(U_E)
               \ge\operatorname{Var}_{\gamma}^{\rm out}(U_A)
               \ge c_3 \delta^2 .                                  \tag{6}
$$
此处使用的是 $\nu$ 质量选出的核心，允许权重在核心内极不均匀。

## 防止相位绕回

同一条件律下，无论外记录为何，$U_E$ 减均值后是参数 $V_E\le C_2\delta$ 的次高斯。沿任意实倾斜，DSS 把每个截断二点上盖到无场自由删图二点，GKS 再补回全格，故对数矩母函数减一次项至多 $V_E t^2/2$。令 $Z$ 为两份独立条件副本的 $U_E$ 之差，则
$$
        E Z^2\ge 2c_3\delta^2,\qquad
        E[Z^2\mathbf1_{|Z|>1/B}]\le C_B e^{-c_B/\delta}.
$$
最后固定 $\delta$ 充分小，使第二项至多 $c_3\delta^2$。因为 $1-\cos u\ge u^2/4$ 于 $|u|\le1$，有
$$
       |E^{\rm out}_\gamma e^{i\rho U_E}|^2
                =E\cos(\rho Z)\le1-c_4\rho^2\delta^2
                              \qquad (|\rho|\le B).                \tag{7}
$$
截掉固定阈值的指数尾是为避免四次余项只给出 $O(\delta^2)$，与 (6) 同阶。

取 $\epsilon_B=\delta/2$，则 $\nu_i<\delta$。若 $M\ge2\delta$，条件于所有选定 $E_i$ 并集外的自旋，各 $E_i$ 的条件律独立。按 (6) 加方差、按 (7) 乘特征函数模，因数目至少 $c_0 M/\delta$，得 (1)。若 $M<2\delta$，由 (4) 对全图知 $V=E U^2\le C\delta$，且 $M\le V$。由 GKS 与 DSS，$\operatorname{Var}_\gamma U\ge V(1-B^2 V)\ge V/2$。上面同样的差副本证明，阈值尾用 $C_B e^{-c_B/V}\le V/2$ 即得 (1)，$V=0$ 时直接成立。

沿任一实际切线的实现格列，固定有界紧支非负窗在每站的强度至多固定倍 $R^{-3}/g(R)\to0$，故 (1) 无小量限制传递到该窗。指数与其固定阶导数的收敛由 Wick。一致常数允许再作 $L^2$ 磁读数极限，例如非负 Schwartz 窗、体盒指示窗和满足二点能量逼近的非负奇异源。全程未将一枚固定平台的常数当成所有窗统一的常数。

[posterior]: ../../20261211-tangent-uniqueness/box/posterior.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
