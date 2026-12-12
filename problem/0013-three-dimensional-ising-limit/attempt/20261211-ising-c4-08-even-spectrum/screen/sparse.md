# 低能真面波的分块检验

本端 ising-c2-08，Lacia。取三维最近邻、单位耦合、精确临界、零场、无限自由态的实际磁切线，允许随列变。使用 07 [方片隙 (7)][square]、[去缝稿的两种分隔估计与 (4)][gap]，即 t16w 的[严格自由壁臂 (1)][wall]、[一维分块 (1)–(3)][prefix]和 t16v [任意实场交叉比 (3)][odds]、[片迹条件核 (2)][trace]及其候选前提。此处没有零面型或磁系数假设。

考虑一条长的窄缝。设联合读数中一侧仅能检验总覆盖数 $o(N)$ 的片。以下证明在共同普通能量型上界下，长度仍可到 $N^{1+\epsilon}$，$\epsilon>0$ 只看体臂和壁臂的严格幂。做法是将绝大部分长段分成有间距的块，给定已读的间隔与远处。一个块的**整段**与其余块的条件联合律接近乘积。低能量使需要同时读的块数远小于总块数。

## 几何与命题

在真面 $L^2(\pi)$，$D$ 是物理普通能量，$\Omega=1$。以 $\Pi_A$ 表给出 $A$ 上资料的投影，$P_A=\Pi_{A^c}$。矩形边线均按片迹约定忽略。坐标 $(x,y)$。取固定 $d>0$，$N\to\infty$，$Y=N^{1+\epsilon}$，$R\ge4Y$，$\log R=O(\log N)$。令 $E$ 为要读取的区域，满足

* $E\subset\{|x|>d,\ |x|,|y|<R\}$，$|y|\le Y$ 内取全部 $d<|x|<R$。
* $|y|>Y$ 时正侧 $E\cap\{x>d\}$ 能以 $o(N)$ 枚相对方片覆盖。相对方片指中心 $(x_i,y_i)$、边长 $c_0 x_i$，$c_0>0$ 固定充分小。负侧不计数。可取 $|x|>|y|N^{-a}$ 的外侧，$0<a<1$ 固定。

区域用有限矩形组合，外段也可作阶梯近似。设实向量 $z=z_N$ 满足
$$
                 \|z\|^2+\langle z,Dz\rangle_{\rm form}\le C .
$$
假设每个 $\delta>0$ 都有固定 $A_\delta$ 和 $E$ 可测实函数 $F^0$，使
$$
       \|\Pi_E z-F^0\|\le\delta,\qquad
       \|F^0\|_\infty\le\exp(A_\delta N).                           \tag{1}
$$
若后面的检验不限制上确界，则可略去 (1)。要求对于任意固定 $A_0$，有 $\nu>0$，在所用 $o(N)$ 覆盖数上对 $E$ 的任一子片 $E'$ 和每个只读 $E'$ 的实函数 $G$ 满足
$$
 \begin{gathered}
    \|G\|_2\le1,\qquad \|G\|_\infty\le\exp(A_0N),\qquad
       E'\cap\{x>d\}\text{ 可由 }o(N)\text{ 枚相对方片覆盖}\\
        \Longrightarrow\quad
                    |\langle z,G\rangle|\le C_{A_0}e^{-\nu N}.
 \end{gathered}                                                       \tag{2}
$$
只需下文构造的有限表，$\nu$ 可随 $A_0$ 变。则 $\epsilon>0$ 充分小时
$$
                 \boxed{\quad \|\Pi_E z\|\longrightarrow0 .\quad}   \tag{3}
$$
若 $z$ 先以一份同能量条件的 $z'$ 逼近到 $o(1)$，可以只在 (2) 中用 $z'$，但同一 $z'$ 必须适用于全表。误差在低次近似合并之后一次支付。不能给 (2) 的每个子片各加一份任意的 $o(1)$。

## 条件交叉比的可和上盖

记体臂幂 $\alpha>1/2$、壁臂幂 $p>1$，$\lambda=\alpha(1-1/p)>0$。取宽度 $w$、纵间距 $g$、块长 $B$，$1+d\ll w\ll g\ll B\ll Y$。在 $[-Y,Y]$ 取 $m\asymp Y/B$ 个互距至少 $g$ 的闭区间 $I_i$，长在 $[B,2B]$，它们距两端至少 $g$，总未覆盖长度 $O(mg)$。例如先留两端间隔，再按整数取块数，均分剩余。记
$$
   A_i=\{|x|\le w,\ y\in I_i\},\qquad
   X_i=A_i\cap E,\qquad
   C=E\setminus\bigcup_i X_i,\qquad
   \widetilde A_i=\{|x|\le w,\ \operatorname{dist}(y,I_i)\le g/4\}.
$$
关键预算为
$$
          \rho=(w/g)^\lambda+(B/w)(w/g)^p .
$$
给定 $C$ 及任意若干其它 $X_j$ 后，$X_i$ 与 $\widetilde A_i$ **以外**任一批未给出的资料，其条件联合律相对条件边际乘积有上、下界
$$
                         \boxed{\quad e^{\pm C_1\rho}.\quad}          \tag{4}
$$
这里包括只取其它块或读出整个 $\widetilde A_i$ 外余部。

在有限原格上证明。先把 $X_i$ 补到 $A_i$，包括中央未读的细缝。把 $A_i$ 分成长宽可比 $w$ 的块，沿长轴编号。对两份完整的 $A_i$ 图样，逐小块更改，始终固定同一 $A_i$ 中其余所有站，比较两份远资料的对数赔率之差。对每一步，远资料距小块至少 $g/4$，故体臂给 $C(w/g)^\alpha$。若小块与纵端之间至少有 $j$ 个小块，取 $j$ 为两端较小者。半径 $c\min(jw,g)$ 内其余整面已钉住，因为 $A_i$ 内的其余图样固定，外侧 $|x|>w$ 的记录在 $C$ 中。于是 $j$ 大于固定常数时，可改用壁臂给 $C(w/\min(jw,g))^p$。比较时其它图样相同，按[实背景赔率][odds]在删图上使用自由壁，不需要先验的条件场正性。

每个 $j$ 至多固定个块。至 $jw\le g$ 的和上盖为
$$
          C\sum_{j\ge1}\min\big((w/g)^\alpha,j^{-p}\big)
                                \le C'(w/g)^\lambda
$$
并吸收端点的有限项。其余费用不超过 $C(B/w)(w/g)^p$。对两份 $A_i$ 和两份远图样的总对数交叉比得到 (4) 的指数，取边际归一化以及积分掉中央细缝仍保留。此处若只逐次揭露 $X_i$，会缺少钉满整面的假设。无限格和真面先在有限盒间取测试，再用[片迹条件核][trace]传递到任意固定矩形表，最后按条件鞅穷尽。

记 $\pi_C$ 为 $C$ 边际，$\pi_i(\cdot\mid C)$ 为第 $i$ 块读数在给定 $C$ 后的边际。由 (4) 逐个与此前块比较，保留片的真实联合律 $\pi_E$ 与
$$
                \pi_*=\pi_C\prod_i\pi_i(\cdot\mid C)
$$
之密度在 $[e^{-C_1m\rho},e^{C_1m\rho}]$。以下选参使 $m\rho=o(1)$。尤其任何二次范数均可换成乘积律的范数，只有 $1+o(1)$ 的因子。

## 有效块数

令 $F=\Pi_E z$，$Q_i$ 是在 $L^2(\pi_*)$ 中对第 $i$ 块取条件均值。则
$$
           \boxed{\quad
       \sum_i \|(1-Q_i)F\|_{\pi_*}^2
           \le C_2 w\langle z,Dz\rangle_{\rm form}
                        + C_2 m\rho^2\|z\|^2 .
                 \quad}                                             \tag{5}
$$
由最小二乘与上节的范数等价，左边至多是原律下 $\sum_i\|(\Pi_E-\Pi_{E\setminus X_i})z\|^2$ 的两倍。对单项，令 $z_i=P_{\widetilde A_i}z$。给定 $E\setminus X_i$ 后，由 (4) 的条件密度减一至多 $C\rho$，所以
$$
      \|(\Pi_E-\Pi_{E\setminus X_i})z_i\|
                                \le C\rho\|z\|.
$$
这里固定的 $E\setminus X_i$ 允许与 $\widetilde A_i$ 重合，$z_i$ 只读它以及 $\widetilde A_i$ 的外部。剩下的 $z-z_i$ 不放大。

将每条 $\widetilde A_i$ 按 $w$ 分格。固定条外任意记录，给定其它任意若干格后，相距 $j$ 格的两格有最大相关上盖 $C(1+j)^{-2\alpha}$，近邻取一。这是[去缝稿][gap]的双体臂，和尾可统一控制。[一维分块][prefix]给每条损失平方至多各固定邻域损失平方之和乘常数。每个邻域以边长 $O(w)$ 的方片覆盖，按损失单调性使用[方片隙 (7)][square]。所有方片的重叠数一致有界，故 $\sum_i\|z-z_i\|^2\le C w\langle z,Dz\rangle_{\rm form}$，即得 (5)。这里用的是**宽度**，不付块长 $B$。

各 $Q_i$ 在乘积律下强交换。以 $\mathcal P_{\le k}$ 表 $\sum_i(1-Q_i)$ 的 $[0,k]$ 谱投影。由 (5)，若 $k\gg w$，
$$
              \|\mathcal P_{\le k}F-F\|_{\pi_E}=o(1).
$$
有 (1) 时改取 $F_*=\mathcal P_{\le k}F^0$，则 $\|F_*-F\|_{\pi_E}\le 2\delta+o(1)$。否则取 $F_*= \mathcal P_{\le k}F$。展开
$$
        \mathcal P_{\le k}
               =\sum_{|S|\le k}\prod_{i\in S}(1-Q_i)
                                         \prod_{j\notin S} Q_j .    \tag{6}
$$
各项再展开成带符号的平均，合计至多 $(2m+2)^{k+1}$ 项。每份只读 $C$ 和至多 $k$ 个 $X_i$，在 $\pi_E$ 下二次范数至多固定常数，有 (1) 时上确界不超过 $\exp(A_\delta N)$。

## 选参和覆盖

取充分小的固定 $c>0$，
$$
   \epsilon=c/8,\quad w=N^{c/4},\quad g=N^{1-2c},
      \quad B=N^{1-c},\quad k=\lceil N^{c/2}\rceil .
$$
因 $m\asymp N^{\epsilon+c}$，$m\rho$ 两项的指数在 $c\downarrow0$ 分别趋于 $-\lambda$ 和 $1-p$，均严格负。故可使 $m\rho=o(1)$。且 $w=o(k)$、$k\log(2m+2)=o(N)$。$Y$ 可减到 $N$ 与所列 $N^{1+\epsilon}$ 之间的任意值，端点条件不变。

在内段 $|y|\le Y$，一条长 $H$、起始横距 $s$ 的正侧矩形，用 $x$ 的二幂档共需 $O(1+\log R+H/s)$ 枚相对方片。故每份的内段覆盖费至多
$$
     C_d\left(Y/w+mg+kB+(m+k+1)(1+\log R)\right)=o(N).
$$
三项分别对 $x>w$、间隔的内侧及选中的至多 $k$ 块。外段已按前提。于是 (2) 逐个用在 (6) 展开的表上，合计仍为 $o(1)$。此时 $\langle z,F_*\rangle=o(1)$。若用了 $z'$，$F_*$ 的二次范数一致有界，故只在此处更换即可。由 $\langle z,F\rangle=\|F\|^2$，先取上极限后送 $\delta\downarrow0$ 得 (3)。

**接口。** 取 $N=\log q$，$z$ 为实部或虚部。若用 06 [联合读数 (2)][row]，可在更换锐截之前取 (2)。若用 07 [两岸菱形][diamond]、t16x [单纵窗][bank]和[高度截断 (2)][tail]，使用的是上确界有限表版本，固定 $A_\delta$ 后先选足够大的真空误差精度。此页并不自己给出随虚度比变化的 (1)、(2)，也不估计 $E$ 以外的重抽损失。

[square]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[gap]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md
[wall]: ../../20261211-conformal-locality/surface/arm.md
[prefix]: ../../20261211-conformal-locality/escape/block/prefix.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[trace]: ../../20261211-tangent-uniqueness/fk/subplane.md
[row]: ../../20261211-c4-06-exterior-response/jetcheck/row.md
[diamond]: ../../20261211-ising-c4-07-radial-comparison/pole/diamond.md
[bank]: ../../20261211-ising-kac-fold/mirror/bank.md
[tail]: ../../20261211-ising-kac-fold/mirror/tail.md
