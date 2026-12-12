# 排除饱和导数立方根的零集

Lacia，ising-09。采用[正根集等式 (1)–(17)](match.md)、[固定源立方根 (1)–(15)](root.md)、[任选编号 (1)–(4)](../exchange/select.md)、[自选体探针 (2)](adaptive.md)及其上游的候选输入。保留[正根集稿](match.md)的全部假设、取价顺序与记号，特别是 $0<p<3/22$。本页只在测度上讨论零集，未在每一个拓扑支撑点作断言。

## 结论

按[摊开价格 (2)](../exchange/slope.md)的选列和[正根集稿 (2)](match.md)的联合平均，
$$
   \boxed{\qquad Z>0,\qquad Z^3 L_\infty=c_*P'_\mu
                                     \quad\mu\text{ 几乎处处}.\qquad}      \tag{1}
$$
在该路线的候选输入下，主张 (1) 必须同时满足。$L_\infty$ 中包含全部平移平均的 $X$ 胞费以及同一枚分离探针的两个归一斜率。尚未从这些等式推出硬钉序。

本页的要点有两处。在外梯度可能过小时，先在**未除以梯度**的计价函数上做单侧割线。随后使用[双边夹逼 (6)](sandwich.md)中保留的球读数来控制乘以累计价格后的误差。

## 摊开后的胞费导数不超过原表太多

先在有界体密度上，取 $h=s\mu_n$，$s\ge1$ 固定，$n$ 足够大使 $h\le H_n$。以下暂以 $v$ 表其摊开表，
$$
       v=\sum_C Q(h|_C)\rho_C,\qquad
       w=\sum_{C\in I}\mu_n(C)\rho_C,\qquad 0\le w\le C_0 v .
$$
$I$ 可按平移 $\sigma$ 任取，末式由[正根集稿 (7) 前](match.md)的同剂量容量比较。用 $\Lambda_{\le J}$ 记截到第 $J$ 层的两种 $X$ 胞费。令 $H_J^{\rm err}$ 表[自选体探针 (1)](adaptive.md)中的 $H_J$，右侧各层能量可用 $H_n$ 的。则
$$
 \boxed{\quad
    \mathbb E_\sigma\sum_C\mu_n(C)
       \left((D\Lambda_{\le J}(v)-D\Lambda_{\le J}(h))[\rho_C]\right)_+
                  \le C (1+J)^{p/6}\sqrt{H_J^{\rm err}} .
 \quad}                                                             \tag{2}
$$

先核对在 $0\le d\le d_0$ 段上的共同误差上盖，
$$
     |\Lambda_{\le J}(h+d w)-\Lambda_{\le J}(v+d w)|
                      \le e_J(\sigma),\qquad
              \mathbb E_\sigma e_J\le C H_J^{\rm err}.             \tag{3}
$$
采用[任选编号稿的粗层证明](../exchange/select.md#逐个编号的替换)，逐个编号把 $h_C$ 换成 $Q(h|_C)\rho_C$，而 $d w$ 始终原样保留。为免去对共同背景的隐含要求，核对如下。

* 取 $d_0$ 使 $d_0C_0\le1$。每步支配表可取 $h+2v$。单胞增量的远场部分及两侧被替换的主项与原证明相同，$d w$ 在近邻内的部分单独放入邻组 $N$，即使与当前 $U$ 完全重叠也如此。对近邻的零背景混合损失，在[重叠稿 (5)](../../20261211-ising-c4-10-replica-coupling/tilt/overlap.md)的总合并上盖中，把所有新编号分量和附加分量都按其质量计。合计至多是原场切口损失加 $\int 2v_*(1-b_{h_*+2v_*})$，$*$ 表所需固定邻域。故[重叠稿 (6)](../../20261211-ising-c4-10-replica-coupling/tilt/overlap.md)照用，只有固定倍数变化。
* 对整枚编号的祖先衰减，所需的整组下盖按原标准配置成立，加入非负公共背景使实际磁荷只增。上盖用上述支配表。因此[祖先稿 (9)–(10)](../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md)给同一累计费用。若收费网格切到被替换编号，变化仅由这一编号的原分量和新分量支付，公共 $d w$ 未动。按独立平移作壁概率平均仍是原上盖。
* 所有费用只算截至 $J$ 的 $\Lambda$，不用慢增费用 $S$，故由[任选编号稿](../exchange/select.md)粗层的 $C H_J^{\rm err}$ 支付，无对数。各上盖均不依赖 $I,d$。这里没有将 $h+d w$ 当成与摊开平移独立的原表。

接着写单层单胞费用为 $\Phi_i(Q)$。按[平均胞价 (1)](../../20261211-ising-c4-10-replica-coupling/tilt/cell.md)，在磁荷范围内
$$
      0\le\Phi_i'(Q)\le C k_i^2 Q^2,\qquad
      0\le\Phi_i''(Q)\le C k_i^2 Q .
$$
对 $h+d w$ 的正向二阶导数只取**上盖**。$Q$ 的二阶项非正，其余至多
$$
       C\sum_{i\le J}k_i^2\mathbb E_i
                \sum_P Q((h+d w)|_P)w(P)^2
                         \le C(1+J)^{p/3}.                          \tag{4}
$$
证明按[自选体探针 (6)](adaptive.md)的中段 Hölder。$w$ 的质量三次和有共同上盖，由 $\mu_n$ 的三点能量及半径 $C r_J$ 以内的移动。$h+d w$ 的磁荷三次和至多 $C(1+J)^p$。负层用总质量或整盒容量及 $k_i^2$ 的几何和。

对 $v+d w$ 的正向二阶导数只取**下盖**。此时可舍去 $\Phi_i''$ 项。令 $P$ 为第 $i$ 层含 $y$ 的收费胞，$F=(v+d w)|_P$。由 $0\le w|_P\le C_0 F$、GHS 及[完全单调性](../polar/variation.md#近极值的两个导数)，
$$
       0\le -D b_F(y)[w|_P]\le C_0(-D b_F(y)[F])
                              \le C b_{F/2}(y).
$$
末步对 $u\mapsto b(\sqrt u F;y)$ 取 $1/4$ 至 $1$ 的凸函数割线即可。按[平方势下盖 (3)](../../20261211-ising-kac-fold/response/deficit.md)，若 $d_P(y)>2^{-m}r_i$，则
$$
      b_{F/2}(y)
          \le C\exp\!\left(-c\sum_{a\ge i+m}\widehat q_a(y)^2\right),
         \qquad
      \widehat q_a(y)=k_a Q(v|_{B_{r_a}(y)}).
$$
这里只用胞内整球和 $Q(v'/2)\ge Q(v')/2$。另一方面 $\Phi_i'(Q(F))\le C\widehat q_i(y)^2$。取 $m$ 为最小可用正整数，独立收费平移有 $\Pr(m>k)\le C2^{-k}$。缩小 $c$ 后可补回遗漏的至多 $m$ 层，代价至多 $C2^{m/2}$，因每层归一荷有模型上盖。于是负部在 $y$ 上按平移平均再对层求和至多
$$
    C\sum_{i\le J}\widehat q_i(y)^2
            \exp\!\left(-c'\sum_{a\ge i}\widehat q_a(y)^2\right)
                         \le C .
$$
最后是指数差的望远镜。对 $w(y)\,dy$ 积分，得 $v+d w$ 侧二阶导不小于 $-C$。可先对有限层作二阶式，再对割线送粗端至无穷。

在 (3) 对两侧取从零起长度 $d$ 的正割线，用上述相反方向的二阶上盖，得
$$
     (D\Lambda_{\le J}(v)-D\Lambda_{\le J}(h))[w]
             \le 2 e_J(\sigma)/d+C d(1+J)^{p/3}.
$$
取 $I$ 为 (2) 中括号正的编号。若 $H_J^{\rm err}\le d_0^2$，取 $d=(1+J)^{-p/6}\sqrt{H_J^{\rm err}}$ 即得 (2)。若大于该门槛，左边有常数上盖，因 $w\le C_0 v$ 时
$$
 D\Lambda_{\le J}(v)[w]\le C\int w(y)\sum_{i\le J}
          \mathbb E_i\big[k_i^2 Q(v|_P)^2 b(v|_P;y)\big]_{P\ni y}\,dy
              \le C
$$
与前段相同。证毕。

## 真表上的探针上盖

沿用[正根集稿](match.md)的 $B_i(h;x),q_i(h;x)$ 和两份饱和值。固定充分大的 $i_0$，记
$$
      T_J^*(x)=1+\sum_{i=i_0}^J
                   \frac{p_i(q_i^*(x))}{B_i^*(x)} .
$$
此处的 $T_J^*$ 是按点的累计量，与分盒总荷无关。以下性质同时对 $\mu$ 几乎所有 $x$ 成立，
$$
 \begin{aligned}
     B_J^*(x)T_J^*(x)&\le C,\\
     T_J^*(x)&\le C T_J^*(y)
                          && (y\text{ 亦典型},\ |x-y|\le 2 r_J),\\
     Z(x)T_J^*(x)^{1/3}&\le C\mathbf1_{\{Z>0\}}(x).
 \end{aligned}                                                      \tag{5}
$$
先核对第一行。对 $J\ge i\ge i_0$ 有
$$
       \frac{B_J^*(x)}{B_i^*(x)}
                \le C \exp\!\left(-c\sum_{a=i}^J q_a^*(x)^2\right).
                                                                    \tag{6}
$$
先在 $h=s\mu_n$ 上，从 $x$ 周围撤去 $B_{\lambda r_J}$，对余表在 $B_{\lambda r_i}$ 作[相对分离 (1)](factor.md)。外项是原表的 $B_i(h;x)$，内项由[平方势下盖 (3)](../../20261211-ising-kac-fold/response/deficit.md)给出。各个 $a$ 的球荷在删除内球后，损失至多 $C k_a/k_J$，由次可加及整盒容量。对应平方和一致有界。半径的固定倍率可由倍增和层移处理，最外固定几层只需常数。故得体窗版 (6)。固定 $i,J,s$ 送 $n$ 再送 $s$，由所选球壁零测和空球读数传递得 (6)。因 $p_i(u)\le C u^2$，指数差望远镜即得 (5) 首行。

第二行用球包含 $q_i^*(x)\le C q_{i-d}^*(y)$，固定 $d$ 即可。外梯度有 $B_i^*(x)\asymp B_{i-d}^*(y)$，按[正根集稿 (6)](match.md)中移心及定倍比较。$p_i$ 用权的倍增，略粗的固定层由空球下盖支付。第三行在 $Z>0$ 上由[正根集稿 (15)](match.md)和[立方根 (14)](root.md)直接取得，在 $Z=0$ 上每个 $J$ 都恰为零。

记 $x'$ 为[正根集稿](match.md)的固定 $\mu$ 摊开表。我们要证明，对 $C$ 中 $\mu$ 典型的 $x$，
$$
 \limsup_{s\to\infty}D\Lambda_{\le J}(s\mu)[\rho_C]
                  \le C B_J^*(x) T_J^*(x).                          \tag{7}
$$
左边的有限剂量方向按逐层磁荷正割线取。先在体密度 $h=s\mu_n$ 上。对 $z\in\operatorname{supp}\rho_C$，按[正根集稿 (6)](match.md)，$b(h;z)\le C B_J(h;x)$。对 $i_0+d\le i\le J$ 用该稿 (14) 的同一证明，
$$
        D_z\Lambda_i(h)
             \le C B_J(h;x)\,p_{i-d}(q_{i-d}(h;x))/B_i(h;x).
$$
此时 $z$ 距 $x$ 至多固定倍 $r_J$，上式中的球荷比较只需包含，甚至无需摊开。外梯度在固定倍数内可比。粗层之和至多 $C B_J(h;x)$，由同稿 (13) 后对负层的统一上盖和固定层的壁平均。积分后送 $n\to\infty$，每个固定收费层按[点梯度 (2)](trace.md)用参考测度 $\mu_n+\rho_C\,dz$ 和几乎每个平移传递。粗端先截断即可。送 $s\to\infty$ 得 (7)。

于是可在[正根集稿 (2)](match.md)的联合分布下使用
$$
      D\Lambda_{\le J}(x')[\rho_C]
                  \le C B_J^*(x) T_J^*(x)+e_C,\qquad
        \mathbb E_{J,\sigma}\sum_C M_C e_C
                               \le C N^{-1/2+2p/3},\qquad e_C\ge0. \tag{8}
$$
具体地，固定 $J$ 在 (2) 中先送 $n$，此时 $v$ 的摊开系数趋于 $Q((s\mu)|_C)$，按[正根集稿 (3) 前](match.md)的固定层传递可取极限。$h$ 的导数按 (7) 证明中的传递。再送 $s$，可将 $e_C$ 取为摊开导数减去 (7) 左边的正部，按 Fatou 即可。右边在层段平均由 $\sum_{i\le3N} E_i(H_n)\le C N^p$ 与几何尾给出。

## 零集上的有权夹逼

令 $S_0=\{Z=0\}$，设 $x,y$ 为同一第 $J$ 层胞 $C$ 中的典型点。定义
$$
 R_C^*=\frac1{M_C}\int_C
             \mathbf1_{S_0^c}(y)\big(r_J/d_C(y)\big)^{1/24}\,d\mu(y)
                    \qquad(M_C>0).
$$
存在每胞非负量 $a_C$，使充分大 $J$ 时
$$
 \begin{aligned}
      X_C (B_J^*(x)T_J^*(x))^{1/3}
              &\le C R_C^*+a_C,\\
           \mathbb E_\sigma\sum_C M_C a_C&\longrightarrow0 .
 \end{aligned}                                                      \tag{9}
$$

为证，仍先令 $h=s\mu_n$。由[立方根 (7)–(8)](root.md)，
$$
 \begin{aligned}
      Q(h|_C)&\le 2\int_C b(h|_C;y)^{1/3}\,dh(y)
                                   +2\delta_J W_C(h),\\
      \limsup_n\mathbb E_\sigma\sum_C W_C(h)&\le C,\qquad
                                \delta_J\to0 ,
 \end{aligned}
$$
其中 $W_C$ 是夹逼余项，常数对充分大的 $s$ 一致。取固定 $J,s$ 送 $n$，再送 $s$。第一份积分的极限为
$$
                        \int_C Z(y)L_C(y)^{1/3}\,d\mu(y),           \tag{10}
$$
这里 $L_C$ 是[立方根 (13)](root.md)给固定胞的比，不是[摊开价格](../exchange/slope.md)中的收费量。事实上固定 $s$ 后用[点梯度 (3)](trace.md)传递，所得积分为 $\int_C Z_s(1;y)[b((s\mu)|_C;y)/b(s\mu;y)]^{1/3} d\mu$。其乘子按[立方根 (13)](root.md)在内缩胞一致收敛，且对固定 $J$ 由 $C_J(r_J/d_C(y))^{1/24}$ 上盖。后者对几乎每个平移属于 $L^{3/2}(\mu|_C)$，因壁概率尾为一次。配以 $Z_s$ 的弱 $L^3$ 收敛即得 (10)。故有
$$
       x_C\le 2\int_C Z L_C^{1/3}\,d\mu+e_C',\qquad
                  \mathbb E_\sigma\sum_C e'_C\le C\delta_J
$$
可按左边减第一项的正部取 $e_C'$，由两次 Fatou 即得。关键是此处的 $e'_C$ 以**未乘外梯度**的磁荷计。

又由[分胞 (7)](trace.md)及[固定倍外梯度比较](match.md#外梯度的分母)，有
$$
            B_J^*(x)L_C(y)\le C(r_J/d_C(y))^{1/8}.
$$
取辅助半径倍率为充分大固定值即可。于是将 $x_C$ 的上盖乘 $(B_J^*(x)T_J^*(x))^{1/3}$，第一项用 (5) 后两行，第二项只用 (5) 首行，除以 $M_C$ 即得 (9)，取 $a_C=C e'_C/M_C$。

在 $S_0$ 上，$R_C^*$ 在联合分布下的积分趋零。确实该积分为
$$
     \mathbb E_\sigma\int_{S_0^c}
           \frac{\mu(S_0\cap C(y))}{M_{C(y)}}
                    (r_J/d_{C(y)}(y))^{1/24}\,d\mu(y).
$$
第一因子在 $L^2(\mu)$ 趋于 $\mathbf1_{S_0}$，一致于平移，用连续函数逼近和胞平均的收缩性即可。第二因子有平移平均的二次矩上盖，故结论由 Cauchy 得到。合并 (9)，
$$
          \int_{S_0} X_C(B_J^* T_J^*)^{1/3}\,d\mu
                      \longrightarrow0
                  \qquad\text{在层号、平移平均下}.                  \tag{11}
$$

## 与逐位置价格对照

对 (8) 的 $e_C$ 项，取 $p<b<1/6-2p/9$，这由 $p<3/22$ 可行。联合分布下 $X_C>N^b$ 的质量趋零，因 $\mathbb E_\sigma\sum_C x_C\le C J^p$。其余位置上 $X_C e_C^{1/3}$ 的积分至多 $C N^{b-1/6+2p/9}\to0$。故 (8)、(11) 及 Jensen 说明
$$
       X_C[D_z\Lambda_{\le J}(x')]^{1/3}
                \longrightarrow0
           \quad\text{在联合分布限制到 }x\in S_0\text{ 的概率意义}.
$$
同样地，$b(x';z)\le C\bar b_J(x';x)$，由[正根集稿 (5)、(9)](match.md)。该稿 (7) 给 $\bar b_J(x';x)$ 与 $\bar b_J^*(x)$ 之差在联合分布下的绝对积分至多 $C N^{-1/2+2p/3}$，而 $\bar b_J^*(x)\le C B_J^*(x)$。以同一阈值和 (11) 得 $X_C b(x';z)^{1/3}\to0$ 在 $S_0$ 上依概率成立。$c,\ell$ 各自至多为 $b$ 的固定倍，由[点梯度 (6)](trace.md)或其体窗证明。于是
$$
                 X_C[-D_z A_{\le J}(x')]^{1/3}
                              \longrightarrow0
                         \quad\text{在 }S_0\text{ 上依概率}.
$$
可是[正根集稿 (3)–(4)](match.md)使它与 $(c_*P'_\mu(x))^{1/3}$ 之差在联合分布的 $L^1$ 趋零，且 $P'_\mu\ge\delta>0$。只可能 $\mu(S_0)=0$。合并[正根集等式 (1)](match.md)，得本页 (1)。

## 原导数与最高幂的强收敛

10 端另有[同一内胞取等 (7)–(12)][equal]及[共同割线 (1)–(2)][secant]的独立零集排除，取 $p<1/8$，与本稿共用[立方根](root.md)等上游。其关键是在同时包含一枚大缓冲球的全部祖先上提出同一内梯度，贴壁项按[分胞 (7)](trace.md)以相对误差付费。$H^0/b\ge\epsilon$ 使这一项的归一加性误差也可乘回，故不需先给 $Z$ 正下盖。这里从本稿 (1) 直接援引该端[强收敛段][strong]，保留 $p<3/22$。

对每个固定有正上下界的有界可测 $v$，
$$
 \boxed{\quad
 \begin{aligned}
    Z_s(v)&\to Z &&\text{在 }L^3(\mu)\text{ 强收敛},\\
    s^3 b_X(sv\mu)&\to v^{-3} Z^3 &&\text{在 }L^1(\mu)\text{ 强收敛},\\
    2s^2[A(sv\mu)-A_\mu]&\to c_*\int v^{-2}P'_\mu\,d\mu,\\
    2s^2[Q_X(\infty\mu)-Q_X(sv\mu)]&\to\int v^{-2}Z^3\,d\mu .
 \end{aligned}\quad}                                                \tag{12}
$$
具体地，[立方根 (12)–(14)](root.md)的下极限和[极限变分 (4)](../diffuse/station.md)的上极限在 (1) 后完全相同。每个固定非负分项也须取等，因其余项按有限层截断的下盖再送层数到无穷即可。特别能提出 $\epsilon Q_X$。令 $F(s)=Q_X(sv\mu)$，则 $F'$ 非增，用 $[s/\lambda,s]$ 和 $[s,\lambda s]$ 的均斜率夹住 $F'(s)$，先送 $s$ 再送 $\lambda\downarrow1$，即得
$$
          \int v^{-2} Z_s(v)^3\,d\mu=s^3 F'(s)
                   \longrightarrow \int v^{-2}Z^3\,d\mu .
$$
配合弱收敛和 $L^3$ 一致凸性即得 (12) 首行，立方后得次行。

还可把测度上的强收敛写成包括全部胞价的式子，
$$
       \boxed{\quad s^3[-D A(sv\mu)]\to c_* v^{-3}P'_\mu
                                    \quad\text{在 }L^1(\mu).\quad}   \tag{13}
$$
保留任意固定有限层时，由[同探针 (8)](trace.md)、[固定胞比 (13)](root.md)及其平移平均的 $L^\infty$ 收敛，导数逐项乘 $s^3$ 在 $L^1(\mu)$ 强收敛到 $v^{-3}Z^3$ 乘相应归一斜率。设 $\Lambda_{\rm tail}$ 只留 $|i|>l$ 的两份胞价，$L_{\rm tail}$ 为 $L_\infty$ 的相应尾。沿 $u v\mu,\ s/2\le u\le s$，每胞的 $q_P$ 至少为端点值的一半，$p_i(q_P)$ 至少为端点值的固定倍，且 $b_P$ 不小于端点梯度。因此
$$
 s^3 D\Lambda_{\rm tail}(sv\mu)[v\mu]\le
    C s^2\big[\Lambda_{\rm tail}(sv\mu)-\Lambda_{\rm tail}(sv\mu/2)\big].
$$
逐层差分可由非负性求和。对每个固定 $l$，由 (12) 及提出有限层项的取等，上极限至多 $C'\int v^{-2}Z^3L_{\rm tail}\,d\mu$，随 $l$ 趋于无穷而消失。特别地，全导数表示为非负项求和，沿固定有界相对方向的求导可由相同的倍数区间控制尾部，或先在每个固定 $s$ 用正实部导数上盖逐层传递。最后用 $v$ 的正下盖及 (1) 得 (13)。以上未声称 $v$ 随 $s$ 变化时仍有强收敛。

[equal]: ../../20261211-ising-c4-10-replica-coupling/tilt/equal.md
[secant]: ../../20261211-ising-c4-10-replica-coupling/tilt/secant.md
[strong]: ../../20261211-ising-c4-10-replica-coupling/tilt/equal.md#强收敛
