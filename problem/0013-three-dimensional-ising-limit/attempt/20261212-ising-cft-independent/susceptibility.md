# 不带权的降温正相截断磁化率

采用[连通盒集 (1)](animal.md)、[非齐次局部传递](transport.md)、[热差](response.md)及其候选前提。$I\Subset(0,\infty)$，$t\in I$ 为降温参数。以下 $J=\beta_c+t\lambda_R/(3R^3)$，
$$
  \chi_R^+(t)=\frac{u_R^2}{R^3}\sum_{y\in\mathbb Z^3}
                             \langle\sigma_0;\sigma_y\rangle^+_t .
$$
在同一原磁列，充分大 $R$ 后有
$$
 \boxed{\quad
          \int_a^b\chi_R^+(t)\,dt
                 \le C_I [m_R(b,0)-m_R(a,0)]\qquad([a,b]\subset I).
             \quad}
 \tag{1}
$$
格上正相无限体积先取。$m_R=u_R\langle\sigma_0\rangle^+$。由[选相](selection.md)及非负性，极限正支亦满足
$$
       c_I\le\chi_X^+(t):=\int
          \operatorname{Cov}_{\mathbb P_X^{t,+}}
                    (X(\psi),X(\psi(\cdot-y)))\,d^3y,\qquad
         \chi_X^+(t)\,dt\le C_I\,d M_X(t),
 \tag{2}
$$
$\psi$ 为任一非负光滑紧支概率窗，第二个不等式按测度。特别该积分几乎处处有限，不假设 $M_X$ 可微。上盖**不**直接逐温度成立。

## 固定格距的两域记录

取[连通集稿](animal.md)的记号，$G$ 为连壁的同号域，$C$ 遍历分歧域 $D$ 各实簇。对 $D$ 不设正鬼点。所用恒等式为
$$
 \begin{aligned}
  \operatorname{Cov}_+(\sigma_x,\sigma_y)&=2\Pr(x\xleftrightarrow D y),\\
  \operatorname{Cov}_+(\sigma_x,\sigma_y\sigma_z)
     &=2 E\sum_C\mathbf1_{\{x\in C\}}
         [\mathbf1_{\{y\in C,z\in G\}}+\mathbf1_{\{z\in C,y\in G\}}] .
 \end{aligned}                                                     \tag{3}
$$
有限正盒中用 $S=(\sigma-\tau)/2,T=(\sigma+\tau)/2$ 展开协方差即得，因为未接鬼的簇均独立公平着色。关于 $G$ 保留是否连壁的逐站标记。$D$ 的局部极限须再排除从无穷远回接。

这一步引用 [Duminil-Copin、Goswami、Raoufi，定理 1.1](https://arxiv.org/pdf/1808.00439) 的**每个固定 $J>\beta_c$** 正相截断指数衰减，亦见 [Gunaratnam、Panagiotis、Panis、Severo，推论 1.3](https://arxiv.org/pdf/2610.20583)。只用固定格距的结论。对给定 $x$，有限正盒中从 $x$ 经 $D$ 实边到半径 $L$ 的概率至多为该壳各点第一式之和的一半。先耗尽盒，再送 $L\to\infty$，所得上界趋零。故 (3) 保留，几乎处处所有 $D$ 簇有限。这里不对已发表定理的衰减率作任何靠近临界时的一致推断。

## 每条大簇遇到的典型盒

用[连通盒集](animal.md)的固定 $k$，$B_i^*$ 为 $B_i$ 的同心固定倍扩大盒，例如五倍。令 $w_C^*(i)=u_R |C\cap B_i^*|/|B_i|$。有 $c_0>0$ 和随机整数 $N_*$，一致满足 $\Pr(N_*>n)\le C e^{-c n^{1/4}}$，使每个碰 $B_0$ 且命中粗盒集 $\mathcal A_C$ 大小 $n\ge N_*$ 的 $D$ 簇都有
$$
   \sum_i w_C(i)\le C n,\qquad
            \sum_i w_C^*(i)w_G(i)\ge c_0 n .
 \tag{4}
$$

证明上盖。固定 $n$ 个盒组成的根连通集 $\mathcal A$，若有一枚 $D$ 簇在其上的总质量大于 $L n$，给出两域和全部键，公平符号使 $\sum_{i\in\mathcal A} A_i(S)$ 以至少 $1/4$ 的概率大于 $Ln$。只须所选簇取正号且其余总和非负。该论证可先在有限图对局部簇已经实现的事件使用，再传极限。另一方面
$$
  \Pr\left(\sum_{i\in\mathcal A} A_i(S)>Ln\right)
                    \le 2\exp[-c k^3 (L-C')n]
$$
对 $L$ 大成立。由 $S$ 的定义只需上盖一个正相总磁化的正、负尾，负方向的矩母函数不大于正方向，利用任意自旋积的非负性，正方向按[大块上尾](droplet.md#从连壁质量到自旋)估计。令 $L$ 大至并过至多 $C_1^n$ 个连通集仍指数下降。

证明下盖。称粗盒过薄，若有某枚 $D$ 实簇只沿扩大盒内的路径，穿过 $B_i$ 到两倍盒外，而在扩大盒内的簇质量小于 $\epsilon_0 |B_i|/u_R$。给定充分大的固定缓冲外一切分区和实键（不指定符号），该事件概率可令任意小。按[可延用的局部输入](transport.md#只需要磁量级的步骤)套用 t16v [无根薄簇 (2)](../20261211-tangent-uniqueness/box/thin.md)。半径由 $l$ 换成固定 $k l$ 时热窗常数至多改固定倍。也可只在 $B_i$ 至两倍盒之间以边长 $c l$ 的小盒覆盖一层，取横穿路径上的一枚小盒，$k$ 已先固定，所需阈值 $\epsilon_0$ 可依赖 $k$。后者避免任何扩大温度窗的需要。鬼点仅在外面作同号域接线。故用不交缓冲贪心和根连通集计数，出现 $n$ 点集中过薄盒至少 $n/4$ 的概率至多 $e^{-c n}$。

$\mathcal A_C$ 必连通。$n$ 超过固定几何数后，每个被命中盒都有本簇走出五倍盒的路径。由上项和[连壁控制 (1)](animal.md)，除去所述小概率，至少一半的 $i\in\mathcal A_C$ 同时有 $w_C^*(i)\ge\epsilon_0,\ w_G(i)\ge m_*/2$。这就给 (4)。对一切大小求并，可取 $N_*$ 为最后一次例外之后的整数，兼顾固定几何下限。

## 总质量向温度导数计价

$\chi_R^+$ 是
$$
      E\sum_C w_C(0)\sum_i w_C(i)
$$
的 $2 |B_0|/R^3$ 倍，由平移及 (3)。在 $n\ge N_*$ 的簇上用 (4)，对小于 $N_*$ 的簇直接用
$$
 \sum_{|i|_\infty\le N_*}\sum_C w_C(0) w_C(i).
$$
后者期望一致有界。确实每个 $i$ 的内和有一致二阶矩，由 Cauchy 和 $\|\sum_C w_C(i)^2\|_2\le\|A_i(S)\|_4^2$，后式由独立符号条件二阶矩和 Jensen 得到。再用 $N_*$ 的尾和 Cauchy 即可，不要求它与簇独立。故
$$
       \chi_R^+(t)
         \le C+C\sum_i E\sum_C w_C(0) w_C^*(i) w_G(i)
         \le C+C\sum_i \operatorname{Cov}_+(A_0(\sigma),U_i^2),
   \qquad U_i=\frac{u_R}{|B_i|}\sum_{x\in B_i^*}\sigma_x .
 \tag{5}
$$
最后由 (3)，允许把 $G$ 质量也扩大到 $B_i^*$。近端固定数目的 $i$ 用矩上盖。远端用[大块平方的偶传递 (3)](tail.md)，$k$ 已固定，得
$$
          \chi_R^+(t)
              \le C+C\,\frac{u_R\lambda_R}{R^3}
                         \sum_{x\in\mathbb Z^3}
                                      \operatorname{Cov}_+(A_e,\sigma_x)
                =:C+C\,D_R(t).
 \tag{6}
$$
具体先用 $B_i$ 中心的同方向键作热比较，$A_0$ 只在外面。平移回原键 $e$ 后，这些平移的 $B_0$ 正好各覆盖一份格点。$1/|B_0|\le C/R^3$，所有和式非负。$D_R(t)$ 的记号指式中无前置常数的热和。

还须吸收常数。用[温度平均 (2)](plateau.md#以无穷远为第二端)的行列式，在距磁点 $0$ 为 $\delta l$ 和 $(1+\delta)l$ 的两站取粗边，中心有比例缓冲。全格极限的行列式为正相磁化乘两二点之差。取 $\delta$ 小，[磁幂及局部下盖](local.md#图表内二点)给该差至少 $c q_R$。热比较可先在有限正盒，再耗尽，中心小盒有 $\asymp R^3$ 枚同方向键。因此 $D_R(t)\ge c$。该步用单磁点至鬼的行列式，热比较盒半宽可取 $(1/2+\delta/2)l$，两内点和外标都有固定比例的缓冲。

按[温度积分 (4)](tail.md)得 $\int_a^b D_R(t)\,dt\le 3[m_R(b,0)-m_R(a,0)]$，所以 (1) 成立。用 Fatou 和[正支收敛](selection.md)得 (2) 的上盖，平移窗积分和格上求和的关系与[升温 (4)](limit.md)相同。下盖可在原格 $|x-y|\le\delta R$ 用近距二点下盖严格超过正相磁化平方，再对两点和位移积分。极限也可直接在此球上以非负窗测试相应的平移不变二点测度。未由 Fatou 得到两种磁化率相等。
