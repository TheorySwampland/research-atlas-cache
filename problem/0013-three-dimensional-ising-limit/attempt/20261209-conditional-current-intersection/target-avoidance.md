# 保留内环未命中条件的远端转换

在这里及[半径预算](annulus-budget.md)中，概率都取原临界最近邻无限自由态。$X$ 为整数截止，$M=2+\max_{r\le X}r^{3/2}G(re_1)$。用 $P_{y,z}$ 表示两份独立的 $(0y,\varnothing)$、$(0z,\varnothing)$ 根簇律。给定 $S\subset Q_s$，写 $H_S=\{T\cap S=\varnothing\}$、$h_{y,z}=P_{y,z}(H_S)$。$S$ 可以是前面若干段的并，也可先固定独立撒下的标点。即使 $H_S$ 读取完整非局部根簇，下述估计也适用。

在截止的固定小份内使用以下两个尺度估计，$r=|v|_\infty\ge1$，

$$
 cM^{-1}r^{-3/2}\le G(v)\le CM r^{-3/2},\qquad
 \left|\frac{G(v-u)}{G(v)}-1\right|\le CM^2\,\frac{|u|}{r}
 \quad (|u|\le r/2).                                                \tag{7}
$$

可取 $r\le X/8$，一切实际位移保留在 $X/2$ 以内。轴向下盖由原点态折叠式 $r q(r)\sum_{l\le r}(1+l)q(l)\ge c$ 及 $q(l)\le Ml^{-3/2}$ 给出。MMS 用 $q(|v|_1)$ 与 $q(|v|_\infty)$ 夹住 $G(v)$，原加性梯度沿坐标求和再除以下盖给第二式。小半径以 $1+r$ 调整常数。[有限截止的二点与相对梯度，式 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/local-bubble-jump.md) · [二点加性梯度，§5.5](https://arxiv.org/html/1912.07973v4#S5.SS5)

## 只对旧标点更换远端

有绝对常数 $C_0,C_1$ 满足如下估计。给定 $0<\varepsilon<1/4$、$s\ge1$，若

$$
 \log\frac{m}{1+s}\ \ge\ g,\qquad
 g=C_0(M/\varepsilon)^{C_1},\qquad m\le X/16,                       \tag{8}
$$

则对 $m\le |y|,|z|,|y'|,|z'|\le X/16$ 和任意上述 $S$，

$$
                       |h_{y,z}-h_{y',z'}|\le C\varepsilon .        \tag{9}
$$

常数与靶集合的基数无关。下面只替换第一枚远端 $y$，全过程保留第二枚真远端 $z$。选取 $J$ 个不同的连续物理二幂壳 $D_i=\{t_i\le|u|<2t_i\}$，$t_{i+1}=2t_i$。每壳给质量 $1/J$，壳内各格点均分，所得确定概率权记 $\nu(u)$。对第一根簇 $K_y$ 定义

$$
 p_y(u)=\frac{G(u)G(y-u)}{G(y)},\qquad
 V_y=\sum_u \nu(u)\frac{\mathbf1_{\{u\in K_y\}}}{p_y(u)} .
$$

一访公式给 $EV_y=1$。写 $t_-=t_1,\ t_+=2t_J$，取 $t_+\le m/(CM^2)$。由两访公式

$$
                \operatorname{Var}V_y\le CM^C(J^{-1}+t_+/m).        \tag{10}
$$

具体地，对 $|v|\ge2|u|$，两种访问次序的链权除以 $p_y(u)p_y(v)$ 分别是

$$
 \frac{G(v-u)}{G(v)}\frac{G(y)}{G(y-u)},\qquad
 \frac{G(v-u)}{G(u)}\frac{G(y)}{G(y-v)} .
$$

由 (7)，前者至多 $1+CM^C(|u|/|v|+t_+/m)$，后者至多 $CM^C(|u|/|v|)^{3/2}$。不同非相邻壳的半径比按壳号差几何求和。相邻及同壳的尺度写作 $t$，上述两项的和至多 $CM^C t^{3/2}(1+|u-v|)^{-3/2}$，按两点均匀平均为 $O(M^C)$，包括 $u=v$。这些壳对只占 $O(1/J)$。扣除 $(EV_y)^2$ 即 (10)。取 $J\ge CM^C\varepsilon^{-2}$、$t_+/m\le(\varepsilon/(CM))^C$，再取 $t_-/(1+s)\ge(CM/\varepsilon)^C$。将三个条件的所需半径比取对数，花费为 $J\log2+O(\log(M/\varepsilon))$，可由 (8) 同时支付。

用 $V_y$ 乘 $H_S$ 的指标，均值只变动 $O(\varepsilon)$。按 $u$ 做一访换源，第一组的总流在条件 $u\in K_y$ 下等于独立 $(u0,uy)$ 之和，根取 $u$。给定另一簇后的靶为 $S'=S\cap K_z$。对确定靶，加入一条 $uy$ 磁腿对命中率的增量介于零和 $P^{uy,\varnothing}(K_u\cap S'\ne\varnothing)$ 之间，此为 (A.18)。平均另一簇后，这个上界至多

$$
 \sum_{w\in Q_s}
 \frac{G(w-u)G(y-w)}{G(y-u)}
 \frac{G(w)G(z-w)}{G(z)}
 \ \le\ CM^2\left(\frac{1+s}{t_-}\right)^{3/2}.                    \tag{11}
$$

远端比均有界，$\sum_{Q_s}G(w)\le CM(1+s)^{3/2}$。留下的 $(u0,\varnothing)$ 根簇从 $u$ 或 $0$ 读取相同。由此 $h_{y,z}$ 距 $\sum_u\nu(u)h_{u,z}$ 至多 $C\varepsilon$，而该加权和对 $y,y'$ 完全相同。先比较 $y,y'$，再固定真正的 $y'$ 比较 $z,z'$，得到 (9)。[一次访问后换源 (A.12)、确定集合的两侧比较 (A.18)](https://arxiv.org/html/1912.07973v4#A1.SS2)

## 新一段在真实失败历史下的矩

取新环 $J_*=(m,b]$，用 $Z=X_{J_*}$ 表示其加权交点数，$t=t_{J_*}$、$\mu=E Z$。设 $b\le X/16$，两枚原远端 $x,z$ 距根均在 $[d,X/16]$，$\xi=CM^2 b/d$ 充分小，且旧靶 $S\subset Q_s$ 与新环满足 (8)。下文 $h=h_{x,z}$。所得两矩为

$$
 \begin{split}
 |E[Z\mathbf1_{H_S}]-\mu h|&\le C\varepsilon\mu,\\
 E[Z^2\mathbf1_{H_S}]&\le (h+C\varepsilon)
       [\,\mu^2+C(1+t+\xi t^2)\,].                                 \tag{12}
 \end{split}
$$

第一式逐顶点 $v\in J_*$ 验证。两簇都访问 $v$ 后，根移到 $v$，两对源变成 $(v0,vx)$、$(v0,vz)$。对 $H_S$ 依次去掉两条向外的腿。每次先固定另一组应用 (A.18)。在 $w\in Q_s$，被去掉的 $vx$ 或 $vz$ 的一访率至多 $CMm^{-3/2}$，$v0$ 腿加真空的一访率至多 $CG(w)$。若另一组尚有两条磁腿，(A.18) 的单点上界给这两项之和。因此两次去腿的总误差至多 $CM^2[((1+s)/m)^{3/2}+((1+s)/m)^3]\le C\varepsilon$。留下的 $h_{v,v}$ 由 (9) 替回 $h$。乘回两份一访概率与 $1/B_{|v|}$ 求和，正得第一式。

为证第二式，先说明如何在两访链中保留 $H_S$。只看一组源为 $a,b'$ 的增广电流，固定任意靶 $S'$。另在同一有限自由图抽两份真空电流，揭示其总流里碰到 $S'$ 的全部分量，删除这些分量的顶点，余图为 $D$。记 $G_D(i,j)$ 为余图自由二点，被删端点使其等于零。按已揭分量分解两流配分和，得

$$
 P^{ab',\varnothing}(K_a\cap S'=\varnothing)
       =\frac{E_{00}G_D(a,b')}{G(a-b')}.
                                                                    \tag{13}
$$

此处 $E_{00}$ 指双真空。因为避靶时两个源都在余图，已揭分量及零流切边在前后分解中的权相同。若额外要求 $v,w\in K_a$，分子变成 $E_{00}[G_D(a,b')P_D^{ab',\varnothing}(v,w\in K_a)]$，被删磁端的乘积置零。在 $D$ 上用命题 A.3，再以 Griffiths 单调性放大每个次序的后两条磁腿，保留紧邻原根的第一条 $G_D(a,i)$。由 (13)，

$$
 P^{ab',\varnothing}(v,w\in K_a,\ K_a\cap S'=\varnothing)
 \le\sum_{(i,j)=(v,w),(w,v)}
 \frac{G(a-i)G(i-j)G(j-b')}{G(a-b')}
 P^{ai,\varnothing}(K_a\cap S'=\varnothing).                      \tag{14}
$$

这是有限图等式和不等式的组合，有限图中每一条腿均用同图二点。先取 $S'=S\cap K_z$ 冻结第二簇，对第一簇用 (14)。再固定新第一簇，以它与 $S$ 的交为靶，对带两访指标的第二簇用 (14)。四个有序链乘积各保留一个真实的 $h_{i,i'}$，$i,i'\in\{v,w\}$。由 (9) 可同时上盖为 $h+C\varepsilon$。余下的链和正是旧加权方差证明在扣去均值平方**以前**估的非负图和，其上界为 $\mu^2+C(1+t+\xi t^2)$。这给 (12)。[靶簇配分和分解，附录 A.1](https://arxiv.org/html/1912.07973v4#A1.SS1) · [两访链和的远、近径向求和](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md)

自由耗尽时先固定截止、全部源和有限靶。单组有限盒电流局部弱收敛，任一有限路径都是开通的局部见证。将每个待测点的完整根簇访问指标一同取子列极限，极限指标至少为无限图真实指标。两者的均值相等，因为在各有限盒和无限自由态一访率都等于同一二点比的相应版本，且有限盒二点收敛。因此对有限个待测点，访问向量随自由耗尽收敛到真实向量。两次独立试验可联合取极限。这样 (14) 经两组应用后的两侧只剩源加真空试验及有限组二点，(7) 和链和估计均可在极限上使用。此论证容许完整连接绕出被测环。[无限体积一访等式，(A.10)](https://arxiv.org/html/1912.07973v4#A1.SS2)

由 $\mu=(1+O(\xi))t$，对 $t\ge1$ 在 (12) 中展开 $E[(Z-\mu)^2\mathbf1_{H_S}]$，得到

$$
 P(H_S,\ Z<t/2)\ \le\
          C[(1+t)^{-1}+\xi]\,P(H_S)+C\varepsilon .                 \tag{15}
$$

例如取 $t$ 为一个足够大的固定常数，$\xi$ 小到方括号乘 $C$ 至多 $1/4$，且 $P(H_S)\ge4C\varepsilon$，则真实条件律下至少有 $1/2$ 的机会取得 $Z\ge t/2$。把阈值提高为 $7t/8$ 也有 (15)，只需改变绝对常数并预取 $\xi$ 充分小，使 $\mu-7t/8\ge t/16$。$S$ 取为此前各环的全体顶点时，这是条件于这些环确实零共同访问的原电流律。$S$ 取为此前各环独立抽的标点时，同时平均 (12)–(15) 给条件于标记失败的精确律。分母小于误差时，(15) 的联合形式仍可递推。

若直接条件于前段加权共同访问的总量 $Y$ 低于一个**正的硬阈值**，记 $H_a=\{Y\le a\}$。对任意 $\lambda>0$，逐点以 $1-e^{-\lambda/B_{|w|}}$ 标记，给定电流的旧环全不命中概率恰为 $e^{-\lambda Y}$。由 (15) 和 $\mathbf1_{H_a}\le e^{\lambda a}e^{-\lambda Y}$，有

$$
 P(Z<t/2\mid H_a)\le
 \frac{e^{\lambda a}\{C[(1+t)^{-1}+\xi]\,E e^{-\lambda Y}
                                      +C\varepsilon\}}{P(H_a)}.     \tag{16}
$$

其分母为正时适用，且 $E e^{-\lambda Y}\le P(Y\le a')+e^{-\lambda a'}$ 对每个 $a'>a$ 成立。(16) 的右端保留了阈值附近质量与稀有历史的费用。对任意指定硬阈值统一下盖相遇率，还需控制这笔费用。随机标记使 $e^{-\lambda Y}$ 对应一个真实事件，可直接用 (15) 闭合总量下尾。[指定硬阈值的两段式 (6)](two-annulus.md)
