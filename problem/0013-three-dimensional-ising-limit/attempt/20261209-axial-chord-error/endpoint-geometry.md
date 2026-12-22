# 冻结一组真实磁根后的相遇率与边际四点

固定三维最近邻、单位耦合、零场、精确临界的无限自由 Ising 态，并设 $p_*=3/2$。写 $G(x)=\langle\sigma_0\sigma_x\rangle$、$q(r)=G(re_1)$、$Q_r=[-r,r]^3\cap\mathbb Z^3$、$B_r=\sum_{Q_r}G^2$。取二幂 $R$，在 $Q_R$ 内预先选择任意非空一组完整二幂壳，记

$$
 S_j=Q_{2^j}\setminus Q_{2^{j-1}},\quad
 I=\bigcup_{j\in L}S_j,\quad b_j=\sum_{x\in S_j}G(x)^2,\quad
 D=\sum_{j\in L}b_j,\quad \omega=\frac{\sum_{j\in L}b_j^2}{D^2}.
$$

各指标 $j\ge1$。选定四枚距原点至少 $8R$ 的磁端 $a_1,\ldots,a_4$，可以取两两分离的宏观端。独立抽四份真实有源电流，源分别为 $0a_i$。令 $K_{12}$ 是前两份并图的原点分量，$K_{34}$ 是后两份并图的原点分量。观测量 $N=|I\cap K_{12}\cap K_{34}|$ 只计所选壳。令

$$
 p_i(x)=\frac{G(x)G(a_i-x)}{G(a_i)},\qquad
 \mu=\sum_{x\in I}p_1(x)p_3(x),\qquad
 \pi_R(u)=\Pr_{K_{12}}\!\left\{
  \Pr_{K_{34}}(N\ge\mu/4\mid K_{12})\le u\right\}.
$$

冻结的是第一组实际两磁源的整簇。内层概率可通过固定其在 $I$ 上的足迹、独立重抽同一对外端的第二组电流估计。$\mu\asymp D$，所有常数对四个远端及所选壳一致。采用下述仓内全尺度两点比较后，对 $0<u\le1/2$ 有

$$
 \pi_R(u)\le C\sqrt{\omega+u B_R/D}.                               \tag{1}
$$

令 $d_r(f)=3-E[M_r(f)^4]/E[M_r(f)^2]^2$，其中 $M_r(f)=\sum_x f(x/r)\sigma_x$，$f$ 是固定光滑非负紧支窗，在一个立方上有正下界。再用仓内原格反泡四点下界，可得

$$
 \max_{j\in L}d_{2^j}(f)\ \ge\ c_f\frac{D}{B_R}\pi_R(u)^2-C_fu .   \tag{2}
$$

因此，若沿一列 $R\to\infty$ 所选壳承担固定份额 $D/B_R\ge\delta>0$，且 $u_R\downarrow0$ 时有固定正份额的第一组根满足上述条件成功率 $\le u_R$，则在所选壳中有一列实际宽度，其方差归一磁化场有非高斯极限。这里保留四个指定的远端，抽取四点缺口的宽度可以小于 $R$。

## 共享一根时的原格方差

用到的两点输入是所有二幂 $t\ge s\ge1$ 上 $q(t)/q(s)\le Cs/t$、固定倍径的反向比较及 $\sum_{Q_t}G\asymp t^3q(t)$。这些是仓内全尺度壳比较及已发表滑动红外估计的推论，具体依赖见本尝试的三距离稿。由 MMS 及固定倍径比较，$b_j\asymp2^{3j}q(2^j)^2$，$p_i(x)\asymp G(x)$ 于 $Q_R$。已发表的梯度估计在此还给 $G(y-x)/G(y)=1+O(|x|/|y|)$ 于 $|x|\le |y|/4$。沿三坐标分别平移，各中间点离原点仍与 $|y|$ 可比即可，全文距离取最大范数。[全尺度两点比较 (2) 及证明状态](three-radius.md) · [Aizenman–Duminil-Copin，命题 5.9，式 (5.46)](https://arxiv.org/html/1912.07973v4#S5.SS5)

先将每组中的一份磁源换为真实同温无源。以 $K_i^0$ 记 $0a_i$ 源加一份独立无源的原点分量。公开的换源一访给 $\Pr(x\in K_i^0)=p_i(x)$。冻结 $K_1^0$，它与一份独立 $K_3^0$ 的共同站数的条件均值为

$$
 U=\sum_{x\in I}p_3(x)\mathbf1_{\{x\in K_1^0\}},\qquad
 EU=\mu,\qquad \operatorname{Var}U\le C\sum_{j\in L}b_j^2.          \tag{3}
$$

说明末项何以只付各壳平方。若 $x\in S_j$、$y\in S_k$、$k\ge j+3$，有序两访上盖的两个次序除以 $p_1(x)p_1(y)$ 后分别为

$$
 \frac{G(y-x)}{G(y)}\frac{G(a_1)}{G(a_1-x)},\qquad
 \frac{G(y-x)}{G(x)}\frac{G(a_1)}{G(a_1-y)} .
$$

第一项至多 $1+C2^{j-k}$，第二项至多 $C2^{j-k}$。扣除均值乘积，乘上 $p_3(x)p_3(y)$ 并求和，这对壳的方差贡献至多 $C2^{j-k}b_jb_k$。对相距至多两级的壳，置 $t=2^j$。两访至多 $C[G(x)+G(y)]G(x-y)$，所以其贡献至多 $C t^3 q(t)^3\sum_{Q_{8t}} G\le C'b_j b_k$，包括 $x=y$。在所有壳对上用 $2b_jb_k\le b_j^2+b_k^2$ 及几何级数即得 (3)。其中第一访问者保持同一完整试验，另一份源的方向任意。[一访与两访次序，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

若改读两组源加无源的实际共同站数 $N^0=|I\cap K_1^0\cap K_3^0|$，独立性与同一两访上盖给

$$
 E[(N^0)^2]\le C\sum_{x,y\in I}
       [G(x)^2+G(y)^2]G(x-y)^2\le C'D B_R.                           \tag{4}
$$

末步用 $B_{2R}\le CB_R$。现仅冻结一份 $K_1^0$，将独立的 $K_3^0$ 重抽 $m$ 次并平均所得 $N^0$，记结果为 $\bar N_m^0$。全方差公式给

$$
 \frac{\operatorname{Var}\bar N_m^0}{\mu^2}
 \le C\left(\omega+\frac{B_R}{mD}\right).                          \tag{5}
$$

式 (3) 支付共同的首根，式 (4) 支付每次独立重抽的真实共同站。两笔方差均在精确临界原格计算。

## 用避靶换源转回四个远端

同样冻结一份 $K_{12}$，重抽 $m$ 份独立的 $K_{34}$，令 $\bar N_m$ 为平均数。对每个 $s\ge0$ 有

$$
 E e^{-s\bar N_m/\mu}\le E e^{-s\bar N_m^0/\mu}.                  \tag{6}
$$

每次独立以概率 $1-\exp[-s/(m\mu)]$ 标记 $I$ 的每个站。左边是全部重抽都避免在真实共同站上留标的概率。固定各伙伴根及各次的标点，首根所须避开的站恰为各份「伙伴根与其标点的交」的并。对这个确定靶，公开换源不等式 (A.18) 容许把 $K_{12}$ 换成 $K_1^0$ 来上盖避免概率。再固定 $K_1^0$ 和标点，对各独立伙伴分别作同一比较，将 $K_{34}$ 换成 $K_3^0$。撤去标点即得 (6)。此处只对确定靶使用已发表的避免概率比较。[Aizenman–Duminil-Copin，式 (A.18)](https://arxiv.org/html/1912.07973v4#A1.SS2)

取 $m=\lfloor1/u\rfloor$、$\xi=\omega+uB_R/D$。若 $\xi\ge1$，(1) 直接成立。否则令 $s=2\log(1/\xi)$。由 (5) 和 Chebyshev，(6) 的右侧至多 $C\xi+e^{-s/2}$。而在定义 $\pi_R(u)$ 的首根报告上，所有 $m$ 次都给 $N<\mu/4$ 的条件概率至少为 $(1-u)^m\ge1/4$。因此左侧至少为 $\pi_R(u)e^{-s/4}/4$。两式合并即证 (1)。每次所用的靶都是有限集，(A.10)、(A.11)、(A.18) 直接在无限自由态给出相应的一访、两访及避靶概率。完整根的路径允许离开 $Q_R$ 后返回。[原电流在无限态的连通比较，附录 A](https://arxiv.org/html/1912.07973v4#A1)

## 几何量传给哪个四点

原宽窗反泡下界给 $d_{2^j}(f)\ge c_f b_j/B_{2^j}$，其中用到上述 $b_j\asymp2^{3j}q(2^j)^2$。因 $\omega\le\max_{j\in L} b_j/D$，(1) 平方后即可推出 (2)。若 (2) 的前件在无界 $R$ 成立，可选择使 $b_j\ge cD$ 的壳。$B_R\to\infty$ 使这些宽度也趋于无穷。首碰换源的固定四端版本还给，在这同一列 $t=2^j$ 及 $Q_{t/64}$ 中，每组互隔固定比例 $t$ 的确定外端都有 $-U_4\ge c q(t)^2$。具体地，用离四端各宏距的一枚体立方试探，一访分子为 $\gtrsim t^3q(t)^4$，二访分母为 $\lesssim t^3q(t)^4B_t$，得 $-U_4\gtrsim q(t)^2 b_j/B_t$。用四个分隔的正窗亦得同一结论。两种反泡下界均为仓内研究稿输入，独立复核仍待完成。[原格宽窗反泡下界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [四个确定端的首碰及测试盒证明](../20261205-four-source-bubble/four-point.md)

还可以只抽最初的 $K_{12}$，对它的实际站求和。记 $S(K)=\sum_{x\in K\cap I}p_3(x)$、$v_R=\Pr_{K_{12}}(S(K_{12})\le\mu/2)$。则

$$
 v_R\le C\omega^{1/3},\qquad
 \max_{j\in L}d_{2^j}(f)\ge c_f(D/B_R)v_R^3.                       \tag{7}
$$

逐站以 $1-e^{-h p_3(x)/\mu}$ 标记并用 (A.18)，得 $E e^{-h S(K_{12})/\mu}\le E e^{-hU/\mu}$。式 (3) 给 $\Pr(U<3\mu/4)\le C\omega$，故 $v_Re^{-h/2}\le e^{-3h/4}+C\omega$。取 $h=(4/3)\log(1/\omega)$ 即得首式，其余与 (2) 相同。这个检验使用一份条件磁根的实际足迹，以及原零场两点确定的逐站标权。

在全高斯反设下 $d_t(f)\to0$，从而 $b_j/B_{2^j}\to0$。对每一批 $D\ge\delta B_R$ 的壳有 $\max_{j\in L} b_j/D\to0$，固定个数的初壳由 $B_R\to\infty$ 支付。因此 $\omega\to0$。特别可以按原 $B$ 的首个二幂翻倍选择整环。给定任意容许的首根例外概率 $\varepsilon>0$，可以固定一个 $u(\varepsilon,\delta)>0$，使每个充分晚的这样的环、每组指定外端，除去至多 $\varepsilon$ 的首根报告后，第二组实际磁根以至少 $u(\varepsilon,\delta)$ 的条件概率在同一环共同访问 $cD$ 个站。这里同一首根是两枚不同远源的并图。三维最近邻的仓内结果另给 $B_R/\log R\to\infty$，故固定泡份额上的这个站数门槛超过任意固定倍的 $\log R$。公开的 Duminil-Copin–Panis 注 1.9 给平方泡的较弱增长下界。[近邻超对数平方泡 (7)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md) · [Duminil-Copin–Panis，注 1.9](https://arxiv.org/html/2404.05700v2#S1.SS2)

Panis 定理 1.9 及推论 1.11 的三维边际模型取 $J_{xy}=C|x-y|_1^{-9/2}$，在那里带泡图改进的树图给方差归一高斯极限。近邻原格的仓内逐环删簇证明则要求整个尾部 $q(t)\asymp t^{-3/2}\ell(t)$，$\ell$ 正慢变，并由此推出 $d_t(f)\to0$。即使 $\ell(t)=(\log t)^a\exp[b(\log t)^\gamma]$、$b>0$、$0<\gamma<1$，仍有 $d_t(f)\asymp(\log t)^{\gamma-1}$。这些允许的几何说明整份历史平方泡可以提供许多**已经给定共同根**的回访。要由 (2) 得到非高斯子列，仍需在真实的某列泡环上观察到正比例的首根，其条件成功率趋零。原格上尚未证明这项低尾，也未判定边际指数本身是否发生。[Panis，定理 1.9 及推论 1.11](https://arxiv.org/html/2309.05797v2#S1.SS2.SSS1) · [近邻原模型的逐环删簇及慢变振幅 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)
