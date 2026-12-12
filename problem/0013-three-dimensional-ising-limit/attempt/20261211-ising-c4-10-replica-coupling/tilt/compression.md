# 平移平均格上的完整压缩费用

ising-10 内部 tilt，Lacia。接 09 端[慢增权 (1)–(7)](../../20261211-ising-c4-09/polar/tail.md)、[双源包络 (1)–(4)](../../20261211-ising-c4-09/packet/pair.md)、[原质量计费 (1)–(4)](../../20261211-ising-c4-09/packet/transfer.md)、[奖励恒等式及条件界 (1)–(5)](../../20261211-ising-c4-09/tail/reward.md)、[联合选权](../../20261211-ising-c4-09/diffuse/joint.md)和本端[胞代价](cell.md)、[重叠摊开 (1)–(7)](overlap.md)的候选输入。以下补奖励稿 (3) 的一个完整版本。使用平移平均格，$X$ 侧代价只取胞荷代价，$Y$ 侧慢增项取平移平均胞质量的幂和。本稿**不含** 09 端另设的平方奖励及磁化代价。此前的各稿仍待独立复核。没有把本稿结论用于具有任意其它代价的近极值列。

## 两个网格与取价顺序

取任一实际磁切线的正倍数 $X$、$Y=X(k\,\cdot)$，$k=2$ 或 $3$。记 $Q_Z$ 为单腿磁荷，$b_Z=DQ_Z$。给定有正距的有限个等边长开立方的并 $D$，及与 $\overline D$ 正距的非负光滑紧支概率窗 $f$。试验输入 $u$ 为 $D$ 内有界非负紧支体密度，$\mu=u\,dx$，$h=u/t$。记 $g_j=\sqrt{K_X(2^{-j})}$，$r_j=2^{-j}$。所有 $\mathbb E\sum_{P\in\mathcal P_j}$ 均为在宽 $r_j$ 的立方格上平移一个周期的平均。另用 $\sigma$ 作为压缩时所取的随机平移，和定义费用的平移独立。设
$$
 \begin{aligned}
 E_j&=g_j^2\,\mathbb E\sum_{P\in\mathcal P_j} Q_X(h\mathbf1_P)^3,
              &T_j&=\mathbb E\sum_{P\in\mathcal P_j} Q_X(h\mathbf1_P),\\
 R_j&=\mathbb E\sum_{P\in\mathcal P_j}Q_Y(u\mathbf1_P),
              &D_j&=|\mu|-R_j,\qquad e_j=R_{j+1}-R_j .
 \end{aligned}
$$
$e_j\ge0$，由共同均匀平移下网格嵌套。$R_j\uparrow|\mu|$ 在每张固定表上成立。层号非负，$Z_\eta$ 一项可用全部整数层。由固定倍覆盖，$E_j,T_j$ 与任意预定格的量双向可比，**$D_j$ 不据此作同样替换**。

取本端[胞代价 (1)](cell.md#代价)的 $Z_\eta$ 和固定的非增正权 $\beta_j\downarrow0$，设置
$$
 \begin{aligned}
   \Lambda(h)&=\lambda_1 Z_\eta(h)+\lambda_2\sum_{j\ge0}\beta_j E_j,\\
    S(u)&=\sum_{j\ge0} a_j g_j^q\,
               \mathbb E\sum_{P\in\mathcal P_j}\mu(P)^{q+1},
                 \qquad q>2\text{ 为整数},\\
     A(x)&=b_X(x)[f]-\epsilon (Q_X(x)+m_X(x)[f])-\Lambda(x),\\
     F_t(u)&=A(u/t)-b_Y(u)[f]
               +\sum_{j\ge0}v_j R_j-(\delta+w_\infty)|\mu|-\zeta S(u),\\
         M_t&=\sup_u F_t(u),\qquad \Delta_t(u)=M_t-F_t(u).
 \end{aligned}                                                     \tag{1}
$$
$\lambda_1,\lambda_2,\epsilon,\delta,\zeta>0$ 固定。先选 $\beta$，再依[变长度替换](../../20261211-ising-c4-09/packet/pair.md#反复替换)的可数族选 $1\le a_j\uparrow\infty$，可要求 $a_j\le C(j+2)$ 和 $a_j/a_{j-1}\le C$。最后选 $0\le w_j\uparrow w_\infty\le\delta/4$，$w_{-1}=0$，$v_j=w_j-w_{j-1}$，$W_j=w_\infty-w_j$。如用 09 端[联合选权](../../20261211-ising-c4-09/diffuse/joint.md)同时使 $S$ 尾紧，可将 $a_j$ 再乘由 $w$ 给出的 $[1,2]$ 内非减因子。本页不假设 $W_j=O(\beta_j)$。

核验上述选项。胞质量平均幂和的核为
$$
   \prod_{b=1}^3
     \left(1-\frac{\max_{0\le l\le q} z_l^b-\min_{0\le l\le q} z_l^b}{r_j}
     \right)_+ .
$$
核非负连续，在直径小于 $r_j/2$ 时有正下盖，直径超过 $r_j$ 时为零。因此[慢增权 (1)–(6)](../../20261211-ising-c4-09/polar/tail.md)的未加权额外代价、固定层连续、共同选权、求导和逐点小球上盖均适用。$\Lambda$ 的第一项按[本端 (2)](cell.md#保质量替换)，第二项的微替换固定层先传，细尾由 $\sup_{j\ge l}\beta_j$ 乘实际总质量的固定倍上盖，见 09 端[内场费用末节](../../20261211-ising-c4-09/tail/charge.md#使用顺序)。这一步始终固定 $t$。平均 $R_j$ 逐个固定层、固定平移先传，按质量上盖积分，再用 $\sum v_j<\infty$。因此双源包络适用，且 09 端的固定 $t$ 接触式、联合紧化及本端[首个强球 (6)](cell.md#对实际近极值列)不变。若硬钉序失败，可先固定软见证及中间剂量，再选各项固定正系数足够小保留 $M_{0+}>0$，见[正端见证](../../20261211-ising-c4-09/polar/magnet.md)。没有把取价顺序反过来。

## 压缩不等式

采用 09 端的[短距常数和透视函数](../../20261211-ising-c4-09/tail/charge.md#结论)。记 $c=\inf A_V(p)/A_U(p)$，取 $X,Y$ 在共同短距极限上的光滑正体窗，$A_Z(p)=-[s^3]Q_Z(sp)$。假设 $ct^2\le1/2$。以 $0<d_0\le1$ 表 $b_Y(u;x)$ 在 $\mu$ 几乎处处的下盖。$F(x,y)=x\phi(y/x)$，$\phi(z)=z/\sqrt{1-c z^2}$ 直至 $z_*=\sqrt{(1-d_0^2/4)/c}$，此后沿切线延拓。对 $C\in\mathcal P_J^\sigma$ 写 $M_C=\mu(C), x_C=Q_X(h|_C), y_C=Q_Y(u|_C)$。零质量胞略去。设
$$
   G_J=\mathbb E_\sigma\sum_C
            (M_C-\sqrt{1-ct^2}F(x_C,y_C))_+,\qquad
   H_J=2^{-\gamma J}+\sum_{l\ge0}2^{-\gamma|l-J|}E_l .
$$

取 (1) 的一批输入，要求 $|\mu|,S(u)$ 一致有界，$b_Y$ 的 $d_0$ 下盖共同成立，且
$$
       \sup_{x,\,0<r\le r_j}\sqrt{K_X(r)}\,Q_X(h|_{B_r(x)})
                                  \le \eta_j,\qquad \eta_j\downarrow0 .
$$
在上述选出的联合近极大列上可取到此条件。确实先按[首个强球](cell.md)对角，固定有限个先头输入在细端的荷分别趋零，故可取共同包络。则存在 $\omega_J\downarrow0$ 和 $\gamma>0$，使充分大 $J$ 有
$$
 \boxed{\quad
   (\delta+w_\infty)G_J+\Lambda_{>J}(h)
     \le \Delta_t(u)
          +C\big(H_J+tT_J+\omega_J D_J\big)
          +\sum_{l\ge J} W_l e_l .
 \quad}                                                            \tag{2}
$$
$\Lambda_{>J}$ 表 (1) 两项只留 $j>J$。常数依固定参数、弱荷包络和已选定价格，$\omega$ 在包络确定后选。所用 $Y$ 奖励尾即 09 端[奖励稿 (1)](../../20261211-ising-c4-09/tail/reward.md#逐层结算)。本式额外保留了 $X$ 侧被撤下的全部原细层费用。未声称其中一定存在统一严格余量。

## 有效源与原质量

取一套 $\sigma$，令
$$
   M'_C=\max\{t x_C,\min(M_C,\sqrt{1-ct^2}F(x_C,y_C))\},
   \qquad
   y'_C=\frac{M'_C}{\sqrt{1-ct^2+c(M'_C/x_C)^2}} .
$$
因为 $t x_C\le M_C$，有 $t x_C\le M'_C\le M_C$，$t x_C\le y'_C\le M'_C$。逐胞有
$$
 \begin{aligned}
    M_C-M'_C&\ge (M_C-\sqrt{1-ct^2}F(x_C,y_C))_+-t x_C,\\
    (y_C-y'_C)_+&\le C_{d_0}
                    (\sqrt{1-ct^2}F(x_C,y_C)-M_C)_+ .
 \end{aligned}                                                     \tag{3}
$$
第二行在不需截断时由反函数的 Lipschitz 上盖，在 $\phi$ 线性段时由 $y_C\ge d_0M_C$ 得到。见 09 端[对应的微替换 (3)](../../20261211-ising-c4-09/tail/charge.md#对应的微替换)。当 $y_C<t x_C$ 时，提高到 $t x_C$ 只使 $y'_C$ 更大。

由[原质量计费 (1)](../../20261211-ising-c4-09/packet/transfer.md)和[能量尾 (4)](../../20261211-ising-c4-09/audit/compact.md#从分盒损失到三次能量)，
$$
        \mathbb E_\sigma\sum_C(y_C-y'_C)_+\le C\omega_J D_J.        \tag{4}
$$
确实每份 $\sigma$ 可同时作为其后所有层的平移，$b_Y\ge d_0$ 给出 $y_P\ge d_0 M_P$，由该格的质量三次能量尾上盖，将 $\sum_{l\ge J}\omega_l g_l^2\sum_{P\in\mathcal P_l^\sigma}M_P^3$ 控制至 $C\omega_J(|\mu|-\sum_C y_C)$。原质量稿的速度只依给定局部包络及模型等参数，与网格平移无关。最后作平均。

取非负光滑概率核 $\kappa$，支于单位球。记 $\kappa_r(x)=r^{-3}\kappa(x/r)$。令 $L_J$ 在 $D$ 的每个分立方上绕该立方中心作同一比例 $1-C_D r_J$ 的收缩，$C_D$ 固定足够大。对 $J$ 大有
$$
          |L_J z-z|\le C r_J,\qquad
       |(L_J z-z)-(L_J z'-z')|\le C r_J |z-z'|
                         \quad(z,z'\in D).
$$
跨分立方时用正距。收缩后的像距域外至少 $2r_J$。定义
$$
  \rho_C=\kappa_{r_J}*(L_J)_\#(\mu|_C/M_C),\quad
  m'=\sum_C M'_C\rho_C,\quad x'=\sum_C x_C\rho_C,\quad
  y'=\sum_C y'_C\rho_C,\quad \bar y=\sum_C y_C\rho_C .
$$
这是[重叠摊开](overlap.md)允许的密度。两份有效源可用 $x',y'$，真实收费质量最多 $m'$。靠这一点可在 $Y$ 侧按原荷作外部比较。具体地，09 端[双源包络 (1)](../../20261211-ising-c4-09/packet/pair.md#透视函数)的未截断 $m_{t,c}$ 为凸、齐次函数，$m_{t,c}(x_C,y'_C)=M'_C$，故重叠后 $m_{t,c}(x',y')\le m'$。每次固定表和 $J$ 只有有限胞，$y'/x'$ 在共同正支撑上满足包络所需的紧区间条件。收费的质量及 $S$ 均非减，故
$$
 M_t\ge A(x')-b_Y(y')[f]+\sum_i v_i R_i(y')
                         -(\delta+w_\infty)|m'|-\zeta S(m') .       \tag{5}
$$

## 慢增项与支撑

有 $m'\le\kappa_{r_J}*(L_J)_\#\mu$。对任意正测度，卷积在 $S$ 上不增，因为每层是平移不变的凸函数，可先对所有固定层用 Jensen。收缩使同一组 $q+1$ 个标记的位置直径至多相对改变 $C r_J$，每个坐标的跨度至多改变 $C r_J$ 乘原最大范数直径。故上文所列核的增加至多 $C r_J$ 乘原直径不超过 $2r_j$ 的指标。该指标由第 $j-2$ 层核的常数倍上盖，$j<2$ 时直接用质量。相邻固定层的 $a_j,g_j$ 比有界，从而
$$
                S(m')\le S(u)+C r_J(S(u)+|\mu|^{q+1}).             \tag{6}
$$
这一步不要求微替换后的脉冲源本身在空间上等于卷积，只对 (5) 中实际收费的有效原质量使用。

## 外部读数

对 $X$ 用[重叠 (1)、(3)](overlap.md)，适当取小的 $\gamma$，得
$$
         \mathbb E_\sigma[A(x')-A(h)]
                                \ge\Lambda_{>J}(h)-C H_J .
$$
对 $Y$，有 $Q_Y(u|_P)\le C Q_X(h|_P)$ 对任一可测 $P$ 成立，应用[三点容量比较 (7) 的用法](../../20261211-ising-c4-09/tail/charge.md#随机分组)。所以 $Y$ 的弱荷条件成立，$Y$ 的几何能量和由 $C H_J$ 支付。由 (4)、[分离探针导数 (1)](../../20261211-ising-c4-09/polar/contact.md)和 $0\le b_Y\le1$，将 $y'$ 在两项非减目标 $-b_Y(\cdot)[f],R_i(\cdot)$ 中换为 $\bar y$ 时，作为下盖只需支付 $C\omega_J D_J$。这是**同一表**的绝对差估计。没有将两张表的梯度放在互相贴壁的外部场中比较，见 [09 两胞反测 (1)](../../20261211-ising-c4-09/exchange/wall.md)。

由[重叠 (1)–(2)](overlap.md)，
$$
 \mathbb E_\sigma |b_Y(\bar y)[f]-b_Y(u)[f]|
        +\sup_{0\le i\le J}\mathbb E_\sigma
                    |R_i(\bar y)-R_i(u)|\le C H_J .
$$
层号上确界只在平移期望外取。因 $\sum_i v_i=w_\infty$，前 $J$ 层的奖励损失至多 $C H_J$。对细层用 $R_i(\bar y)\ge R_J(\bar y)$，由相同上盖及交换求和，
$$
 \begin{aligned}
    \sum_{i>J} v_i\big(R_i(u)-\mathbb E_\sigma R_i(\bar y)\big)
       &\le C H_J+\sum_{i>J}v_i(R_i(u)-R_J(u))\\
       &= C H_J+\sum_{l\ge J}W_l e_l .
 \end{aligned}
$$
由 (3) 的收费下降、(5)、(6) 及以上估计，取期望整理即得 (2)。

## 固定层极限

例如取 $\beta_j=(1+j)^{-p}$，$0<p<1/3$。在选出的联合近极值列上，$\sum\beta_j E_j$ 有共同上盖，故[切口 (4)](../../20261211-ising-c4-09/exchange/cut.md#直接后果)给 $T_j\le C(1+j)^p$。固定层及所有层号量可沿子列取极限。$e_j$ 由 $Y$ 紧化具一致小尾，$E_l$ 在几何权下可一致消去细尾。于是 (2) 给
$$
       (\delta+w_\infty)G_J+\liminf\Lambda_{>J}(h_n)
             \le C H_J+C\omega_JD_J+\sum_{l\ge J}W_l e_l .          \tag{7}
$$
左边 $G_J$ 取上述标量极限。这里 $t_n T_J\to0$ 先对固定 $J$ 使用。对 $N\le J\le 2N$ 平均，$H_J$ 的均值为 $O(N^{p-1})$。同[奖励稿 (4)](../../20261211-ising-c4-09/tail/reward.md#条件性的必要限制)，$D_J\ge c(1+J)^{-2p}$ 逐层成立，由每份平移的剂量比下盖在统一 $\lambda=C(1+J)^p$ 下做平均即可。因此可在该段选一层使 $H_J=o(D_J)$，并在这些层得到
$$
       G_J=o(D_J),\qquad
       \liminf\Lambda_{>J}(h_n)=o(D_J),\qquad
       \mathbb E_\sigma\sum_C|M_C-F(x_C,y_C)|=o(D_J).                \tag{8}
$$
末式指先取列极限，正差一侧由原质量稿 (1) 上盖。若要把 $\liminf$ 换成极限，可在共同子列上预先抽取所有这些标量。保留 09 端原质量稿的凸余量也能取得[奖励稿 (5)](../../20261211-ising-c4-09/tail/reward.md#条件性的必要限制)的平均格版本。此处并不排除该稿的标量树或 01 端[真实成本](../../20261211-c4-01-dilation-order/gauge/cost.md)中所用的慢退化机制。
