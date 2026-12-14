# 真临界尺度上随机删簇与确定性预解的二阶差

**结论**　在 [Huang 第 9 节][paper] 的泊松删簇实验中，用真实临界二点作为初值。打钟可以在有体积的盒，也可以在仅一格厚的分隔面。对所有宏观分离的两端，在一个与尺度无关的正时间段内，
$$
 \boxed{\quad Q_t(a,b)-\mathbb E A_t(a,b)\asymp t^2 q(R).\quad}        \tag{1}
$$
这里用未除以盒磁化率的单位。左边还有不要求分离的半正定矩阵序。即使只读一对非负分离窗，真实删簇和预解的差也保留到极限。本页检验论文把两者视为接近的步骤能否脱离其反证前提。没有否定原论文在该前提下的估计。

## 1　只要求钟的势有界

取整数 $R$，$X=\chi_R$，$q=q(R)\asymp X/R^3$。固定 $L,\rho>0$。记 $V=Q_{\lceil LR\rceil}$，$G$ 为无限体积自由二点在 $V$ 的压缩。任取 $V$ 上非负钟速 $p_i$，$P$ 为对应的对角矩阵，只要求
$$
 \boxed{\quad q\sum_i p_i\ge c_0>0,\qquad
             \sup_{a\in V}\sum_i G(a,i)p_i\le C_0.\quad}             \tag{2}
$$
以下常数允许依赖 $L,\rho,c_0,C_0$，不依赖布点及足够大的 $R$。

* 在 $|S|\ge\delta R^3$ 的 $S\subset V$ 上用原文速率 $1/X$，由[二半径比较](bubble.md)满足 (2)。
* 另用[严格滑动幂 (1)][slide] 时，任一概率 $\mu$ 若有 $\mu(Q_r(x))\le C(r/R)^d$，$1\le r\le R$，$d>2\gamma$，就可取 $p_i=\mu_i/q$。因为 $G(a,i)\lesssim q(R/(1+|a-i|))^{2\gamma}$ 于 $V$，分壳可和。故 $d=2$ 的一格厚方盒边界、平方面片均可，速率与 $1/(R^2 q)$ 同阶。
* 任一满足 (2) 的布局均有 $\sum_i p_i\asymp 1/q$。且 $\sum_{i\in Q_r(x)}p_i\lesssim (r/R)/q$，$x\in V,\ 1\le r\le R$，因为 $G(x,i)\gtrsim q(r)\gtrsim (R/r) q$ 于该小盒。这只用基本的二半径比较。

在足够大的自由盒 $D$ 上取临界最近邻耦合。由[四标下盖 (6)](bubble.md)，先给定 $R$ 再增大 $D$，可令
$$
                     J_D(a,b,i,l)\ge c_L q^2 \quad(a,b,i,l\in V).
$$
因此 (1) 在 v3 的记录列上只用记录泡界和 (2)，对所有尺度则另用[全尺度泡界][full]。删后图上用 $G$ 逐项支配即可，不假设还保有体积下界。

两份独立真空电流上，各站独立打速率 $p_i$ 的泊松钟。响铃就删去该站的整个双电流簇，已被删时不再动作。记 $D_s$ 为余图，$A_s$ 为余图二点补零后在 $V$ 上的压缩，$H_s=\mathbb E A_s$。记
$$
 Q_s=G_0(I+s P G_0)^{-1},\qquad G_0=A_0=G_D|_{V\times V}.
$$
对于 $a,b\in V,\ |a-b|\ge\rho R$，(1) 在 $0<t\le t_0$ 成立，$t_0>0$ 也与尺度无关。固定 $R$ 时，结论对 $D$ 耗尽的每个聚点成立，故不必先构造无限图上的同一套随机电流。

以下反复用一条逐项估计。在 $a,i,b$ 中，连接 $i$ 的两段至少有一段长达 $|a-b|/2$。由二点比较，
$$
 G(a,i)G(i,b)\le C G(a,b)\big(G(a,i)+G(i,b)\big),\qquad
             G P G\le C G,\qquad G P G P G\le C G .                 \tag{3}
$$
后两式用 (2)，允许重根。这一步避免在二维钟面上硬求平方泡。

## 2　前一段时间保持四标交会

固定互距都至少 $\eta R$ 的 $a,b,i,l$，$\eta>0$。用标记源 $ab,il$ 的双电流，记 $E$ 为四标同簇，在 $E$ 上记该簇为 $C$。有
$$
  \mathbb E J_{D_s}(a,b,i,l)
     =G_D(a,b)G_D(i,l)\mathbb E^{ab,il}_D
                        [1_E \exp(-s\sum_{z\in C}p_z)].              \tag{4}
$$
这里 $p$ 在 $V$ 外补零。固定时间前响过的站集，揭示两真空中与之相遇的全部簇及相邻空边。余图上两份真空独立，用 $J$ 乘余图权即往两色各插入一对源并要求相遇。回收揭示记录，恰得到有源图中共同簇未碰到任何响过的站。任一端被删时按零计。平均钟即得 (4)。

在 $E$ 上控制共同簇访问 $z$ 的权。沿 $az$ 换源再舍去连通条件，得
$$
 \begin{aligned}
 G_D(a,b)G_D(i,l)\mathbb P_D^{ab,il}(E,\ z\in C)
      &\le G_D(b,z)\langle\sigma_a\sigma_z\sigma_i\sigma_l\rangle_D\\
      &\le C_\eta q G(b,z)
         \big(G(a,z)+G(i,z)+G(l,z)\big).
 \end{aligned}
$$
最后一步为 Wick 上盖和定比距离。乘 $p_z$ 求和，应用 (3)，$b$ 与另三站分离。$1-e^{-v}\le v$ 给出
$$
 J_D(a,b,i,l)-\mathbb E J_{D_s}(a,b,i,l)\le C_\eta s q^2.
$$
故有 $s_0>0$，使 $0\le s\le s_0$ 时这些标记的 $\mathbb E J_{D_s}\ge c q^2$。全程没有要求每一份删后图的四点都足够大。

## 3　双访问给跳变平方的下盖

给定已经揭示的信息，余图仍为独立双真空。在 $l$ 额外响一次的矩阵减量记作 $\Delta_l A_s$，已删站减量为零。按[双访问 (2)、(6)](visit.md)，总漂移为 $-A_s P A_s$，跳变二次项为
$$
 W_s(a,b)=\sum_{i,l\in V}p_i p_l
       \mathbb E\big[(\Delta_l A_s)_{ia}(\Delta_l A_s)_{ib}\big].     \tag{5}
$$
括号中还平均一次给定余图在 $l$ 的新跳变。每项非负，且对一切 $a,b$ 有
$$
 W_s(a,b)\le\sum_{i,l}p_i p_l
 G(i,l)G(i,a)G(l,b)\le C G(a,b).
$$
首步用 (6) 上界与 $J\le G(i,a)G(l,b)$，末步用 (3)。

若 $|a-b|\ge\rho R$，取充分小的固定 $\eta>0$，与 $a,b$ 组成四个互距至少 $\eta R$ 的 $i,l$ 总权 $\sum p_i p_l\gtrsim q^{-2}$。确实每次选择只需避开至多三个小盒，按第 1 节质量估计只损失一小部分权。在这些项中，[双访问 (6)](visit.md) 下界和 Jensen 给
$$
 \mathbb E\big[(\Delta_l A_s)_{ia}(\Delta_l A_s)_{ib}\big]
 \ \ge\ \frac{(\mathbb E J_{D_s}(a,b,i,l))^2}{G(a,b)}
 \ \ge\ c q^3 .
$$
这里分母换成较大的无限体积初值，可容许删后图上二点为零。代入 (5) 得 $W_s(a,b)\ge c q$ 于整个 $[0,s_0]$。

现在令 $D_s^*=G_0-A_s$，逐项非负，$\mathbb E D_s^*\le C s G$，因为 $A_s P A_s\le C G$。把一次跳变代入乘积，得到
$$
 \frac{d}{ds}\mathbb E D_s^* P D_s^*
    =W_s+\mathbb E\big[A_s P A_s P D_s^*+D_s^* P A_s P A_s\big].
$$
有限图、有限钟，可直接按小时间内一次响铃计算。最后两项逐项介于零与 $CsG$ 之间，仍用 (3)。减去两个均值的乘积，得到
$$
 \begin{aligned}
 K_s&=\mathbb E (A_s-H_s)P(A_s-H_s)
       =\int_0^s W_u\,du+O(s^2G),\\
  |K_s(a,b)|&\le Cs G(a,b),\qquad
       K_s(a,b)\ge c s q\quad\text{若 }|a-b|\ge\rho R .               \tag{6}
 \end{aligned}
$$
取统一足够小的时间段。这里的误差逐项有界。最后是非对角下界，单靠矩阵非负无法得到它。

## 4　预解的差与删簇量的量纲

写 $F_s=Q_s-H_s$，由漂移取均值得
$$
 \dot H_s=-H_s P H_s-K_s,\qquad
 \dot F_s=K_s-Q_s P F_s-F_s P H_s,\qquad F_0=0.                     \tag{7}
$$
$H_s\le G$，由 (3) 的 Neumann 级数又有 $|Q_s|\le C G$ 于足够小的固定时间段。在范数 $\max_{a,b}|F(a,b)|/G(a,b)$ 下用 (3)、(6) 在 (7) 积分，得 $|F_s|\le Cs^2G$。再代回一次，
$$
                   F_t=\int_0^t K_s\,ds+O(t^3G).
$$
这就证明 (1)。此外对所有 $s\ge0$ 有
$$
 \frac {d}{ds}\left[(I+sG_0 P)F_s(I+sP G_0)\right]
     =(I+sG_0 P)(K_s+F_s P F_s)(I+sP G_0)\succeq0.                 \tag{8}
$$
用 $(I+sG_0P)Q_s=G_0$ 直接微分即可。故 $F_t\succeq0$，无须在长时间控制逆矩阵的逐点号。

特别取两枚相隔正距、各在一个小盒有正下盖的非负有界固定连续窗，格上记为 $f_R,h_R$，支撑在 $V$ 内，则
$$
           (R^3 X)^{-1} f_R^\top F_t h_R\asymp t^2
                      \qquad(0<t\le t_0).                            \tag{9}
$$
所以不能在真临界场上无误差地把删除随机成分替成添加一个确定二次项。该差对一切尺度均有正下盖，若已有固定场也仍然如此。它没有扣除固定点贡献。

[paper]: https://hexagonmath.org/2612.01421v1
[full]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[slide]: ../../20261211-conformal-locality/field/base.md
