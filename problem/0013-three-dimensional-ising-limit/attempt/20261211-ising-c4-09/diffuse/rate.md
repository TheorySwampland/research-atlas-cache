# 把奖励尾的速度和 X 侧降权一起选择

Lacia，ising-09。采用[联合代价](joint.md)、[慢增选权 (1)–(4)](../polar/tail.md)、[紧化 (1)](../audit/compact.md)、[直接首球 (1)–(5)](first.md)和[双源包络 (2)](../packet/pair.md)的候选输入。本页只处理选权和由此可读的速度。关键是 $t$ 的紧化在同一原质量上允许向上截断，费用按 $t^2$ 而 $X$ 的无权总能量按 $t^{-1}$ 增长。

## 联合参数

固定[平移平均代价][cost]的 $\epsilon,\delta,\zeta,\lambda_1,\lambda_2>0$，$0<\xi_0=w_\infty\le\delta/4$，以及 $X$ 的 $\eta_i$。$S_i^0(u)=a_i^0 g_i^q \mathbb E\sum_P\mu(P)^{q+1}$，$S^0=\sum_i S_i^0$，$a_i^0$ 先按[慢增权的可数选取](../polar/tail.md#同时选取权)固定，$a_i^0\le C\log(2+i)$。这一步不需要知道 $\beta$ 或奖励的选择。确实微替换时 $X$ 的二次胞费只用 $\sup_{j\ge N}\beta_j\to0$ 乘[无权望远镜](../polar/magnet.md#统一上盖)，对固定的真实替换序列先取任意有限层再去尾即可。这里不要求对全部 $\beta$ 有共同的趋零速度。取 $\eta_i$ 满足[直接首球末节](first.md#后续证明分别要用的正则性)的保质量替换条件。

给定任意非增 $0<\beta_j^0\le1$、$\beta_j^0\to0$，任意固定 $\gamma>3/2$，以及任意非减整数函数 $b(j)\to\infty$，$b(j)\ge0$。可取 $b(j)=\lfloor j/2\rfloor$。在两份趋零非增序列中同时取
$$
 \begin{aligned}
    0\le W_j\le\xi_0,\qquad
       \max\{\beta_j^0,W_{b(j)}^\gamma\}\le\beta_j\le1 .
 \end{aligned}                                                       \tag{1}
$$
这里取 $\xi_0<1$。写
$$
        w_j=\xi_0-W_j,\qquad v_j=w_j-w_{j-1},\quad w_{-1}=0,
        \qquad a_j=(2-W_j/\xi_0)a_j^0 .
$$
以 $d=(W,\beta)$ 表参数，$\mathcal D$ 为 (1) 给出的闭集，取 $c_0\times c_0$ 的一致范数拓扑。用
$$
  E_j^X(t,u)=g_j^2\,\mathbb E\sum_{P\in\mathcal P_j}
                                    Q_X((u/t)|_P)^3,\qquad
  e_j(u)=R_{j+1}(u)-R_j(u)+(\zeta/\xi_0)S_j^0(u).
$$
沿用有界非负紧支体密度 $u$，$d\mu=u\,dz$，$R_j$ 是 $Y$ 表的平移平均分盒磁荷。非负性及 $\sum_j(R_{j+1}-R_j)=|\mu|-R_0$ 用共同平移嵌套和有界体密度。以 $F_{t,d}$ 表完整压缩的目标，$M_t(d)$ 其上确界。

**结论。** 在 $\mathcal D$ 的稠密 $G_\delta$ 子集中，每个固定 $d$ 均有
$$
  \boxed{\quad
    \lim_{J\to\infty}\limsup_{n\to\infty}
           \sum_{j>J}e_j(u_n)=0
       \quad\text{对所有 }t_n\downarrow0,\ \
               M_{t_n}(d)-F_{t_n,d}(u_n)\to0 .
  \quad}                                                             \tag{2}
$$
所以 $Y$ 分盒损失与 $S$ 同时尾紧，且 $W_{b(j)}\le\beta_j^{1/\gamma}$。沿任意满足 (2) 的列仍可取密度有上限的极大点作通常的极限分析。若需要正极值，按[联合正见证](joint.md#联合选权)先选见证、中间剂量和固定小系数，可对所有 $d$ 保留共同正下盖。这里只用 $\beta_j\le1,\ a_j\le2a_j^0,\ W_j\le\xi_0$。下文不依赖正下盖。

[cost]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md

## 同一个有上界的紧化问题

固定 $t_0>0$ 充分小，$c t_0^2<1/2$。一切 $d$ 有 $0\le M_t(d)-M_0(d)\le C t^2$，用[直接首球末节](first.md#后续证明分别要用的正则性)的硬端包络，常数一致。令 $K>C$，在 $0<t\le t_0$ 上联合极大化
$$
   \mathcal J_d(t,u)=F_{t,d}(u)-K t^2
        =F^0(t,u)+\sum_{j\ge0} W_j e_j(u)
                      -\lambda_2\sum_{j\ge0}\beta_j E_j^X(t,u).
                                                                    \tag{3}
$$
这里 $F^0$ 为去掉 $\lambda_2$ 项、取 $W=0$ 的目标再减去 $K t^2$。等式用
$\sum v_j R_j=\xi_0 R_0+\sum W_j(R_{j+1}-R_j)$。联合上确界恰为 $M_0(d)$。可预先把 $|\mu|,S^0(u),\lambda_1Z_\eta(u/t)$ 均限于固定常数以下，其外所有目标均低于 $-1$，取界足够大即可。该候选集不依赖参数，增大 $t$ 时保持可行。$E(u)=\sum_j e_j(u)$ 和 $F^0$ 均有统一绝对值上盖。无权望远镜给
$$
             \sum_{j\ge0}E_j^X(t,u)\le C/t .                       \tag{4}
$$

取原候选在坐标
$$
         (F^0,E,(e_j)_{j\ge0},(E_j^X)_{j\ge0})
$$
上的积拓扑闭包 $\mathscr K$。每个固定 $E_j^X$ 由支撑域和单胞容量上盖，故为紧度量空间。记 $\mathcal J_d$ 仍为 (3) 在闭包上的表达式，允许负无穷。它对 $(d,x)\in\mathcal D\times\mathscr K$ 联合上半连续，因 $\sum W_j e_j$ 联合连续，最后的负级数可取递减的有限截断。

闭包上的最大值仍为 $M_0(d)$，且任一有限目标的闭包点都可同时逼近其目标下盖及 $E$。这一步需要排除 $X$ 费用的尾项在闭包中被白白丢失。取一列收敛到给定点的原候选，把每个 $t$ 改为 $\widehat t=\max(t,\tau)$，$0<\tau<t_0$。则
$$
   E,e_j\ \text{完全不动},\qquad
   F^0(\widehat t,u)\ge F^0(t,u)-K\tau^2,\qquad
   E_j^X(\widehat t,u)\le E_j^X(t,u).
$$
最后一项按 (4) 的整尾费用在层 $J$ 后至多 $C\beta_{J+1}/\tau$。先固定 $\tau,J$，用改动前的坐标传递至 $J$ 的有限项下盖，所得改动后目标的下极限至少为
$$
           \mathcal J_d(x)-K\tau^2-C\beta_{J+1}/\tau .
$$
先送 $J\to\infty$ 再送 $\tau\downarrow0$，即得所需。特别原上确界关于 $d$ 下半连续，因每个真实候选的目标连续。结合闭包紧性与联合上半连续性，得到 $M_0(d)$ 连续且极大点图闭。

## 在稠密开集排除逃逸

$\mathscr K$ 上的 $D=E-\sum e_j$ 非负且上半连续。给定 $\varepsilon>0$，所有极大点都满足 $D<\varepsilon$ 的参数组成开集。现证稠密。

在任一给定参数邻域内，先取 $d=(W,\beta)$ 使 $W$ 最终为零、$W_0<\xi_0$，并在 $W_{b(j)}>0$ 时有 $\beta_j>W_{b(j)}^\gamma$。只需把原 $W$ 乘略小于一的正数后截断，保留原 $\beta$。记 $M=M_0(d)$，令 $E_*$ 为旧极大点中 $E$ 的最大值。由极大点图闭性，参数充分接近时新极大点的 $E$ 均不超过 $E_*+\varepsilon/4$。

给定
$$
                    \tfrac12<a<\gamma-1 .
$$
预取 $\lambda>0$ 足够小。对每个整数 $N\ge0$ 都可以作以下扰动，
$$
       W'_j=W_j+\lambda\mathbf1_{j\le N},
             \qquad \beta'_j=\max\{\beta_j,(W'_{b(j)})^\gamma\}.
$$
两份新序列仍非增趋零。需照顾的旧正项只有有限枚，故 $\lambda$ 可取到使该处 $\beta'_j=\beta_j$，于是处处 $0\le\beta'_j-\beta_j\le\lambda^\gamma$，不依赖 $N$。新参数留在给定邻域和前述极大点控制邻域内。

由上节，可取原候选 $(t,u)$ 使 $\mathcal J_d(t,u)>M-\lambda\varepsilon/16$ 且 $E(u)>E_*-\varepsilon/16$。再把 $t$ 提至 $\max(t,\lambda^a)$。这至多损失 $K\lambda^{2a}$，而在**同一份**新候选上，$X$ 降权改变的总费用至多 $C\lambda^{\gamma-a}$，由 (4)。两项和为 $o(\lambda)$，可预取为小于 $\lambda\varepsilon/16$。现在选 $N$ 使 $\sum_{j\le N} e_j(u)>E_*-\varepsilon/8$。故
$$
          M_0(d')> M+\lambda(E_*-\varepsilon/4).
$$
任意新极大点 $y$ 在旧目标中至多得 $M$，且 $\beta'\ge\beta$。由 (3) 即有 $\sum_{j\le N}e_j(y)>E_*-\varepsilon/4$，从而 $D(y)<\varepsilon/2$。这就证明稠密性。这里 $\lambda$ 在选原候选之前已固定，未假定其 $t$ 或逼近速度有任何下盖。

按 Baire 定理交 $\varepsilon=1/n$ 的开集。每份所得参数的全部极大点都有 $D=0$。若 (2) 失败，取相应近极大列在 $\mathscr K$ 中的收敛子列，极限为极大点，但每个有限截断的 $E-\sum_{j\le N}e_j$ 均有同一个正下盖，矛盾。

## 原质量下的一阶松量有幂次速度

以下另取[直接首球末节](first.md#后续证明分别要用的正则性)中通向[体位置接触](ambient.md)的条件。令 $\eta_i$ 预先固定，使 (5) 的细荷包络可在 (1) 的全部参数上一致选取。例如取固定的正 $\eta(v)$，允许任意高的固定幂。式 (3) 的首球估计此时只保留 $\lambda_1$ 项，原质量用 $a_i\ge a_i^0$。所以[原质量稿 (1)](../packet/transfer.md)给出**选参之前**可固定的 $\omega_J\downarrow0$，对任一所得极限和几乎处处平移的同一层胞有
$$
       (y_C-\widehat y_C)_+\le C\omega_J d_C,
       \qquad\widehat y_C=\frac{M_C}{\sqrt{1+c r_C^2}} .
$$
证明如[删除系数 (5)](loss.md)，$d_0$ 可以统一。取 $b(j)=\lfloor j/4\rfloor$，可将 $\omega_J$ 截为至多一而略去有限个初始层。预选
$$
        \beta_j^0=\max\{(1+j)^{-p_0},\,\omega_{b(j)}^\gamma\},
                      \qquad 0<p_0<1/3 .
$$
这里 $p_0$ 为幂指数，与[体位置稿](ambient.md)中的质量价 $p(z)$ 区分。此后取 (2) 给出的任一参数及相应联合近极大列，满足体位置稿的其余前件。其几何误差 $H_J^\circ$ 仍按[删除系数稿](loss.md)取足够小的固定指数。用该稿与体位置稿的 $M_C,x_C,r_C,L_C,G_C,d_C,p_C,H_*,l,p,\lambda_C,\rho_C$，定义非负量
$$
   D_C^* =x_C \int\rho_C(z)
             \{H_*(z)-\lambda_C l(z)+r_C p(z)\}\,dz .
$$
则
$$
  \boxed{\qquad
    \mathbb E_\sigma\sum_C
       \left(D_C^*-C\beta_{2J}^{1/\gamma}L_C\right)_+
                     \le C\log(2+J)H_J^\circ .
  \qquad}                                                           \tag{5}
$$

保留[删除系数 (3)](loss.md)之前的定量估计，给
$$
   \mathbb E_\sigma\sum_C\big(
      G_C+\zeta DS_{>J}(\mu)[\nu_C]
                  -C (\omega_J+W_J)L_C\big)_+
                  \le C\log(2+J)H_J^\circ .
$$
记 $m$ 如该稿，$W=W_{J-2m}$，$b_C^0$ 如[体位置稿 (5)](ambient.md)。下文 $e_C$ 可取非负，$\mathbb E_\sigma\sum_C e_C\le C\log(2+J)H_J^\circ$，允许增大固定倍和有限次相加。由该稿 (5) 前两行及 (7)，
$$
     D_C^*
      \le U_C-\widehat y_C(b_C^0+W)+M_C p_C
                   +C\zeta DS_{>J}(\mu)[\nu_C]+e_C .
$$
这里直接使用 $x_C\lambda_C=\widehat y_C$。$\Delta_C L=L(\mu)-L(\mu-\nu_C)$ 的粗奖励及分离项用[删除系数 (7)](loss.md)积分，细奖励用质量上盖，于是
$$
    \Delta_C L\le b_C^0 y_C+W M_C+e_C,\qquad
    M_C p_C-\Delta_C P
               \le C\zeta DS_{>J}(\mu)[\nu_C]+e_C
$$
第二式用[同胞二阶 (4)](loss.md)。因 $U_C=\Delta_C L-\Delta_C P$，有
$$
     D_C^*\le C\omega_J d_C+C W L_C
                         +C\zeta DS_{>J}(\mu)[\nu_C]+e_C .
$$
用 $d_C\le G_C+C L_C$，$\omega_J+W\le 2\beta_{2J}^{1/\gamma}$ 得 (5)。这一步没有用 $y'_C$ 的差分插值，故不损失平方根。

取固定 $\tau>0$ 满足
$$
         \tau<1/\gamma,\qquad (3+\tau)p_0<1 .
$$
在[体位置稿 (3)](ambient.md)的层、平移、原质量及体窗联合抽样下，有
$$
  \boxed{\qquad
      \frac{H_*(z)-\lambda_C l(z)+r_C p(z)}{r_C^{3+\tau}}
                              \longrightarrow 0
                              \qquad\text{依概率}.
  \qquad}                                                           \tag{6}
$$
因此 $\tau$ 可预选为任意严格小于 $2/3$ 的正数，再选 $\gamma,p_0$。验证所用的两个荷比下盖。由 $\sum_j\beta_j E_j\le C$、$\beta_j$ 非增和[分盒望远镜 (4)](../exchange/cut.md#直接后果)，$T_J\le C/\beta_{2J}$。这里将该式的几何尾分成 $J<l\le 2J$ 和 $l>2J$，前一段用 $\beta_l\ge\beta_{2J}$，后一段用多项式上盖消去。无须 $\beta$ 在相邻层缓变。故任意 $\delta>0$，
$$
         \mathbb E_\sigma\sum_{r_C<\beta_{2J}^{1+\delta}} M_C
                       \le C\beta_{2J}^\delta .
$$
选 $\delta$ 使 $(1+\delta)\tau<1/\gamma$，在其余胞上 $\beta_{2J}^{1/\gamma}/r_C^\tau\to0$ 一致。另取 $b_0>p_0$ 使 $(2+\tau)b_0+p_0<1$。$r_C<J^{-b_0}$ 的平均质量至多 $C J^{p_0-b_0}\to0$。在同时保留的胞上，按原质量和 $\rho_C$ 积分 (6) 左边，正部余量的贡献由
$$
      C J^{(2+\tau)b_0}\log(2+J)H_J^\circ
$$
上盖，因为 $M_C/x_C=r_C$。按 $N\le J<2N$ 平均后趋零，证得 (6)。此结论只对原质量抽样，未对每个方向的高阶余项给统一速度。

(6) 在同模型替代 $A=1-\epsilon Q_X-\Lambda,\ X=Y$ 的其余前提下仍成立。若另试一枚更细的真脉冲，仍须核对 $X$ 新增的 $\beta$ 费用以及 $Y$ 的 $a_j$ 费用。这里的联合选择约束的是 $W$ 和 $\beta$，未使任意给定的脉冲免除这两笔费用。
