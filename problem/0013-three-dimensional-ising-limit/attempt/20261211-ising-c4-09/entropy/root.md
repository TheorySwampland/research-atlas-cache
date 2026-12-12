# 固定极限源上的饱和导数立方根

Lacia，ising-09。采用[极限变分 (1)–(8)](../diffuse/station.md)、[点梯度与同探针 (1)–(8)](trace.md)、[双边夹逼 (6)](sandwich.md)、10 端[完整压缩的代价 (1)][compression]、[平均胞价 (1)][cell]及上游的候选输入。下文得到固定测度上的弱 $L^3$ 极限及带同探针斜率的逐点上盖。与 01 端[固定环 (1)](../../20261211-c4-01-dilation-order/gauge/ring.md)相比，不要求每层相同的几何分支，代价是此处仅对立方根作弱收敛断言。

[compression]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
[cell]: ../../20261211-ising-c4-10-replica-coupling/tilt/cell.md
[eta]: ../../20261211-ising-c4-10-replica-coupling/tilt/cubic.md

## 结论

沿用[点梯度稿](trace.md)的 $X,\mu_n,H_n=\mu_n/t_n,\mu,D,f,b,c,\ell$，假定该稿 (1)、(5)，且 $\mu\ne0$。主版本取[完整压缩 (1)][compression]的代价，无磁化费用 $\Psi_X$。按[极限变分](../diffuse/station.md)记
$$
 \begin{aligned}
      A(h)&=b_X(h)[f]-\epsilon(Q_X(h)+m_X(h)[f])-\Lambda(h),\\
      \Lambda(h)&=\lambda_1 Z_\eta(h)+\lambda_2\sum_{j\ge0}\beta_j E_j(h),\\
      P(y)&=(\delta+w_\infty)|y|+\zeta S(y),\qquad
      G(y)=-b_Y(y)[f]+\sum_j v_jR_j(y)-P(y).
 \end{aligned}
$$
$\epsilon,\lambda_1>0$，$\lambda_2\ge0$。$Z_\eta$ 取[平均胞价 (1)][cell]的全整数层，$E_j$ 用平移平均，$\beta_j$ 非负有界趋零，$c_*$ 为共同短距三次比的下确界。假定极限变分 (4)、(6) 成立，适用说明见下一节。记 $P'_\mu=\delta+w_\infty+\zeta S'_\mu$。对每个有严格正上下界的可测 $v$，写
$$
         Z_s(v;x)=s v(x)b_X(sv\mu;x)^{1/3},\qquad s>0.
$$
存在同一个 $0\le Z\in L^3(\mu)$，$\int Z\,d\mu>0$，使
$$
 \boxed{\quad
       Z_s(v)\rightharpoonup Z\quad\text{于 }L^3(\mu),\qquad
       Z^3\big[R_\infty+\epsilon(1+D_\infty)\big]
                              \le c_* P'_\mu\quad\mu\text{ 几乎处处}.
 \quad}                                                             \tag{1}
$$
$D_\infty,R_\infty$ 分别是[同探针 (8)](trace.md)的 $c/b,\ell/b$ 极限。若同时用[极限一阶条件 (8)](../diffuse/station.md)，则
$$
       P'_\mu=\ell_Y(\mu)+\sum_j v_j R'_j(\mu).
$$
这里 $v_j$ 是奖励系数，非所测乘子 $v$。在所引稿的可和权下，右边有界，故 $Z\in L^\infty(\mu)$。更一般地，对任意有界非负可测 $a$，
$$
 \begin{aligned}
    &\liminf_{s\to\infty}\int a s^3
       [\ell_X(sv\mu)+\epsilon(b_X(sv\mu)+c_X(sv\mu))]\,d\mu\\
    &\hspace{25mm}\ge\int a v^{-3} Z^3
                           [R_\infty+\epsilon(1+D_\infty)]\,d\mu.   \tag{2}
 \end{aligned}
$$
将两边的方括号分别改成 $b_X(sv\mu)$ 和 $1$ 亦成立。特别地，对此非零 $\mu$，磁荷的饱和差有
$$
            Q_X(\infty\mu)-Q_X(sv\mu)\asymp_v s^{-2}
                              \qquad(s\to\infty).                    \tag{3}
$$
$Q_X(\infty\mu)=\lim_{s\to\infty}Q_X(s\mu)$，任一上述 $v$ 得同一极限。末节 (14) 还在 (1) 左边保留全部胞价。(1) 未证明 $s^3 b_X(s\mu)$ 收敛，也未证明 $Z>0$ 在整个 $\mu$ 上几乎处处成立。

## 平均胞价的传递

在[完整压缩 (1)][compression]的取价顺序下，对 $S$ 也按该稿允许的联合选权取得尾紧。其核为非负连续的同胞概率，由直径球核两面夹住，故[极限变分](../diffuse/station.md)的有限层传递、非负各槽展开及有界乘子逼近适用。$Z_\eta$ 的单胞项为
$$
       k(r)^{-1}\int_0^{q_C}\eta(u)u^2\,du,\qquad
                         q_C=k(r)Q(h|_C).
$$
对满足[点梯度稿 (1)](trace.md)的输入，任意共同有界倍的细层尾由 $C\sum_{j\ge l}E_j$ 支付，再用胞质量三次幂，尾一致消失。粗层尾由质量立方乘 $\sum_{j\le-l}k(2^{-j})^2$ 给出。固定层先对几乎每个平移按极限变分 (6) 传递。胞价一阶径向增量也满足该稿 (7) 的证明所需倍增上盖，因为 $\eta(2u)\le C\eta(u)$。微替换按[平均胞价 (2)][cell]，不额外支付胞价。故在联合近极大列满足极限变分 (1) 时，该稿 (2)–(4)、(6)、(8) 可用此代价。本文所需的 (4) 仅为
$$
      0\le A(sv\mu)-A_\mu
        \le \frac{c_*}{2s^2}\int v^{-2}P'_\mu\,d\mu+O_v(s^{-4}).
$$
余项只需 $v$ 共同正下界及给定 $\mu$，由原稿极化展开。若 $\lambda_2>0,\ \beta_j\ge c(1+j)^{-a}$，则[点梯度稿 (5)](trace.md)中第一项由[分盒总荷 (4)](../exchange/cut.md)取得，平移平均与固定网格的 $E_j$ 双向可比。第二项用[平均胞价 (6)][cell]的选列。

## 有界近似上的两个积分

固定 $s,v$，先选 $a\le v_n\le A_0$ 使 $v_n\mu_n\Rightarrow v\mu$，其中 $0<a\le v\le A_0$。连续乘子逼近及对角化即可。以下 $h=sv_n\mu_n$，先送 $n\to\infty$，故最终 $h\le H_n$。记
$$
      q_h(x,u)=k(u)Q(h|_{B_u(x)}),\qquad
      Y_R(h;x)=\sup_{0<u\le R}q_h(x,u)^p b(h|_{B_u(x)};x)
$$
其中 $p>2$ 取充分大固定值，与[点梯度稿 (5)](trace.md)的增长指数无关。存在固定 $R>0$ 使
$$
        \limsup_n s^2\int [b(h;x)+Y_R(h;x)]\,dh(x)\le C_{a,A_0}
                                        \qquad(s\ \text{充分大}).    \tag{4}
$$
事实上 $A(h/2)-A(h)$ 至少为 $\epsilon[Q(h)-Q(h/2)]+\lambda_1[Z_\eta(h)-Z_\eta(h/2)]$。第一项方括号至少为 $\tfrac12\int b(h;x)\,dh(x)$。由细球条件可固定 $R$，使 $1/2\le u\le1$ 上有
$$
               DZ_\eta(uh)(x)\ge c\,Y_R(uh;x)\ge c'Y_R(h;x).
$$
首项用[平均胞价 (1)][cell]。由[代价权条件][eta]，$\eta(u)>0$ 对 $u>0$，$u\eta'(u)\le C_\eta\eta(u)$，在胞荷有界区间即有 $\eta(u)\ge c u^{C_\eta}$。故可取 $p\ge2+C_\eta$，无需更改原权。对任意 $0<d\le R$，取二幂 $r$ 满足 $d\le r<2d$，则 $q_{uh}(x,d)\le C q_{uh}(x,r)$。由细球上盖、[删点 (2)](../packet/cut.md)的截断版及[传递 (5)](limit.md)，
$$
          b(uh|_{B_d(x)};x)\le C b(uh|_{B_{4r}(x)};x).
$$
整表取 $uh|_{B_{4r}(x)}$，所删距离至少 $d$，半径比小于八。所有尺度的球荷上盖只需 $8R$ 以内弱，更大者用支撑。上述两项相乘即由对应的二幂项支付。第二项用 $Q(uw)\ge uQ(w)$ 及 GHS。沿 $u$ 积分后，仅传 $Q,Z_\eta$ 的两份差，再以 $A(sv\mu/2)-A_\mu$ 上盖它们的加权和，即得 (4)。

若改用[极限变分](../diffuse/station.md)原代价中固定正系数的 $\Psi_X$，可不含 $Z_\eta$。此时 $p=p_+-1$ 取[弱层 (2)](../polar/weak-scale.md)的指数，$D\Psi_X(uh)(x)\ge cY_R(uh;x)$ 见[首枚强球 (6) 前](limit.md)。按同一论证，(1)–(12) 仍成立，$P'_\mu$ 及其一阶等式按所用费用和奖励改写。

由 (4)、Hölder 及 $|h|\le C s$ 有
$$
  \limsup_n \int [b(h;x)^{1/3}+Y_R(h;x)^{1/3}]\,dh(x)\le C_{a,A_0}.
                                                                    \tag{5}
$$
按[点梯度 (2)–(3)](trace.md)，$\int b(h;x)^{1/3}\,dh(x)$ 在固定 $s,v$ 时趋于 $\int Z_s(v)\,d\mu$。又由 $v^3\le A_0^2 v$ 及 (4)，$\|Z_s(v)\|_{L^3(\mu)}\le C_{a,A_0}$。不必把含半径上确界的 $Y_R$ 传到奇异测度上。

## 切口与同一层的全部胞

以 $r=2^{-j}\ll R$ 取均匀随机平移立方网格，$C$ 表边长 $r$ 的胞，$z_C$ 为胞心。只用与 $D$ 相交的胞及固定小邻域。固定充分大的 $M$，取 $Mr\ll R$。记
$$
 \begin{aligned}
      B_C(h)&=b(h|_{B_{Mr}(z_C)^c};z_C),\\
      V_C(h)&=\int_C b(h|_C;x)^{1/3}\,dh(x),\\
      W_C(h)&=\int_C Y_\infty(h|_C;x)^{1/3}\,dh(x),\qquad
      Q_C(h)=Q(h|_C).
 \end{aligned}
$$
由[点梯度 (7)](trace.md)的第一行及 $|z^{1/3}-1|\le |z-1|$ 对 $z\ge0$，有
$$
 \limsup_n \mathbb E\sum_C\left|
        B_C(h)^{1/3} V_C(h)-\int_C b(h;x)^{1/3}\,dh(x)\right|
                  \le C_{a,A_0}M^{-\gamma}+o_{M,j}(1).             \tag{6}
$$
这里 $o_{M,j}(1)$ 在固定 $M$ 后随 $j$ 趋于无穷而消失，常数对充分大的 $s$ 一致。确实每点到本胞外的距离 $d$ 服从 $\Pr(d<ur)\le C u$，所以 $(r/d)^{1/8}$ 的期望一致有界。使用 (5) 即得。

同样有
$$
      \limsup_n\mathbb E\sum_C W_C(h)\le C_{a,A_0}.                 \tag{7}
$$
对 $x\in C$ 内部，$u\le 2r$ 时，子表 $h|_C$ 的球荷至多为 $q_h(x,u)$。球梯度则可能增大，按[切口估计 (5)](limit.md)的同一证明，用 $h|_{B_{2r}(x)}$ 作整表，得到
$$
       b(h|_{C\cap B_u(x)};x)\le C (r/d)^{1/8} b(h|_{B_u(x)};x).
$$
当 $u>2r$，本胞梯度不再改变，球荷用滑动幂上盖为 $C q_h(x,2r)$。于是 $Y_\infty(h|_C;x)^{1/3}\le C(r/d)^{1/24}Y_R(h;x)^{1/3}$。对平移积分再用 (5) 即得。特别地，只在全体有界密度逼近列上作这个切口估计。

按[夹逼 (6)](sandwich.md)，所有这些胞上有
$$
      |V_C(h)-Q_C(h)|\le \delta_j[Q_C(h)+W_C(h)],\qquad
                               \delta_j\longrightarrow0.           \tag{8}
$$
每个 $j$ 只需 $n$ 充分大。胞的全部局部荷上盖用[点梯度 (5)](trace.md)的 $e(2r)+1/j$ 乘固定常数，超过 $2r$ 的半径按支撑处理。把右边 $Q_C$ 换成 $V_C$ 只需先吸收 $\delta_j$。乘 $B_C^{1/3}$ 后，按 (6) 控制 $V_C$ 部分，按 (7) 和 $B_C\le1$ 控制 $W_C$ 部分。因此
$$
 \limsup_n\mathbb E\sum_C\left|
       B_C(h)^{1/3}Q_C(h)-\int_C b(h;x)^{1/3}\,dh(x)\right|
                  \le C_{a,A_0}M^{-\gamma}+o_{M,j}(1).             \tag{9}
$$
这里没有使用 $\sum_C Q_C$ 对 $j$ 一致有界。

## 固定层先饱和

保持 $M,j,s$ 固定。对几乎每个平移，所用胞壁和外球壁都是 $\mu$ 零测。由[点梯度 (2)–(4)](trace.md)和[固定剂量传递 (6)](../diffuse/station.md)，(9) 可直接传为
$$
  \mathbb E\sum_C\left|
       B_C(sv\mu)^{1/3} Q_C(sv\mu)-\int_C Z_s(v)\,d\mu\right|
                    \le C_{a,A_0}M^{-\gamma}+o_{M,j}(1).           \tag{10}
$$
固定 $s$ 时总和由 $2s A_0\sup_n|\mu_n|$ 支配。外球内的梯度是空球连续代表。固定每个这样的胞，$s\to\infty$ 时
$$
   B_C(sv\mu)\to B_C^*,\qquad Q_C(sv\mu)\to Q_C^*
$$
分别用 GHS 和磁荷单调性在 $sa\mu$ 与 $sA_0\mu$ 的相应读数之间夹出，极限与 $v$ 无关。固定网格层时每胞荷有 $C/k(r)$ 的容量上盖，故平移期望中也可送此极限。

任取有界连续函数 $\phi$，在每胞以 $\phi(z_C)$ 代替 $\phi$，误差由 $\phi$ 的连续模乘 (5) 的上盖支付。由 (10) 得
$$
 \boxed{\qquad
   \lim_{s\to\infty}\int\phi Z_s(v)\,d\mu
      =\lim_{M\to\infty}\limsup_{j\to\infty}
               \mathbb E\sum_C\phi(z_C)(B_C^*)^{1/3}Q_C^* .
 \qquad}                                                            \tag{11}
$$
确实左边的上、下极限差在固定 $M$ 后至多 $C_{\phi,a,A_0} M^{-\gamma}$，再送 $M\to\infty$。右边的内层上极限也可换成下极限。由 $L^3$ 有界、连续函数在 $L^{3/2}(\mu)$ 中稠密，得 (1) 的弱收敛。任何随 $s$ 变化而保留上下界的一组 $v$ 也有相同结论，因为 (10) 的上盖和固定胞的单调夹逼对它们一致。

证明 $\int Z\,d\mu>0$ 时不能简单让 $j$ 趋于无穷，因为 $B_C^*$ 可能趋于零。先不乘 $B_C^{1/3}$，由 (7)–(8) 取固定 $j$ 充分大，就有
$$
       \liminf_n\mathbb E\sum_C V_C(h)
             \ge (1-\delta_j)Q(sv\mu)-C_{a,A_0}\delta_j\ge c>0 .
$$
这里只需取 $v=1$，$s\ge1$ 充分大，$Q(\mu)>0$ 用[点梯度 (2)](trace.md)沿正射线积分。固定此 $j$ 后，由[点标下盖 (2)](marked.md)在半径 $2r$ 处有 $b(h|_{B_{2r}(x)};x)\le C_j b(h;x)$。使用 (7) 证明中的切口梯度上盖与平移平均，得 $\mathbb E\sum_C V_C(h)\le C'_j\int b(h;x)^{1/3}\,dh(x)$。先送 $n$ 再送 $s$，给出所需严格正性。

## 同探针的常数

令 $L=R_\infty+\epsilon(1+D_\infty)$。由[同探针 (8)](trace.md)、$L^3$ 共同上盖和正锥上的弱下半连续性，
$$
    \liminf_{s\to\infty}\int a v^{-3} Z_s(v)^3
        \left[\frac{\ell_X(sv\mu)}{b_X(sv\mu)}
             +\epsilon\left(1+\frac{c_X(sv\mu)}{b_X(sv\mu)}\right)\right]\,d\mu
                 \ge \int a v^{-3}Z^3 L\,d\mu .
$$
这是 (2)，只取 $b$ 同证。固定 $v$，将 (2) 中的 $a$ 取为 $v$。由[有限剂量差分 (2)](trace.md)，从 $s$ 沿射线积到无穷得到
$$
     \liminf_{s\to\infty}2s^2[A(sv\mu)-A_\mu]
                  \ge \int v^{-2} Z^3 L\,d\mu .                    \tag{12}
$$
其余单调代价只贡献非负项。系数来自 $2s^2\int_s^\infty u^{-3}\,du=1$。合并[极限变分 (4)](../diffuse/station.md)，对每个有正上下界的 $v$ 都有
$$
                 \int v^{-2} Z^3 L\,d\mu\le c_*\int v^{-2}P'_\mu\,d\mu .
$$
可取 $v^{-2}$ 为集合指标加任意小正常数，故得 (1)。仅将 $b$ 的下盖沿射线积分，$\int Z>0$ 给 (3) 下盖。上盖由 $\epsilon[Q(\infty\mu)-Q(sv\mu)]\le A(sv\mu)-A_\mu$ 和极限变分直接给出。

## 保留全部平均胞价

以下回到[完整压缩 (1)][compression]。每个整数层 $l$ 的收费胞 $C$ 有边长 $r_l=2^{-l}$，取该层平移平均 $\mathbb E_l$。写 $\beta_l=0$ 对 $l<0$，并令
$$
   q_C^*=k(r_l)Q_C^*,\qquad
   p_l(u)=u^2[\lambda_1\eta(u)+3\lambda_2\beta_l].
$$
对于几乎每个平移，定义
$$
       L_C(x)=\lim_{s\to\infty}\frac{b((sv\mu)|_C;x)}{b(sv\mu;x)}
                \quad\text{在 }C\text{ 的内缩部分按 }L^\infty(\mu)
                \text{ 取极限}.                                    \tag{13}
$$
$1\le L_C<\infty$ 几乎处处，极限与有正上下界的 $v$ 无关。下式按非负级数取极限，$Z=0$ 时各项都按零计，
$$
 \boxed{\quad
  Z^3\left[R_\infty+\epsilon(1+D_\infty)
            +\sum_{l\in\mathbb Z}\mathbb E_l
                         \big[p_l(q_C^*)L_C(x)\big]_{C\ni x}\right]
                    \le c_* P'_\mu\quad\mu\text{ 几乎处处}.
 \quad}                                                             \tag{14}
$$

证明 (13)。对固定收费胞，$\mu$ 不给其胞壁质量。取任意 $\tau>0$，先只看 $d_C(x)\ge\tau$ 的部分。在此内区，分子分母之比有共同上盖 $C_\tau$，由[点标下盖 (2)](marked.md)对 $b(sv\mu)$ 保留半径 $\tau\wedge R$ 内场和 GHS 即得。可先在逼近列中对 $d_C\ge\tau/2$ 作同一推理，再用[点梯度 (2)](trace.md)传递。

另取足够细的辅助网格，宽度 $r=2^{-j}<\tau/4$。可用八套平移，使每点至少在一套网格中距本胞壁 $\ge r/4$，方法是给共同平移再按各轴任选加零或 $r/2$。共同平移可选到所有所用壁与外球壁均为 $\mu$ 零测。用[分胞 (7)](trace.md)首行分别作用在 $sv\mu$ 和 $(sv\mu)|_C$，在上述内区选的一枚辅助胞 $F$ 内，两份限制到 $F$ 的源完全相同，故这一项约去。得到所求比在 $1+O(M^{-\gamma})+o_{M,j}(1)$ 的乘法误差内等于
$$
                     B_F((sv\mu)|_C)/B_F(sv\mu).
$$
对固定 $M,j$ 外比的两项均单调夹至与 $v$ 无关的正极限，辅助胞只有有限枚。依次预取大 $M,j$，再令 $s$ 趋于无穷，即得 (13)。

固定 $l$ 时，(13) 可先乘 $p_l(q_C(sv\mu))$ 再对付费平移求平均，所得收敛在 $L^\infty(\mu)$ 中成立。确实[点标下盖 (2)](marked.md)及[切口 (5)](limit.md)给出
$$
       1\le b((sv\mu)|_C;x)/b(sv\mu;x)
                    \le C_l (r_l/d_C(x))^{1/8} .
$$
先在体密度上将全场截至固定弱半径 $R$，再只保留距 $x$ 小于 $\min(d_C,R)$ 的部分，用 GHS 上盖分子。按内缩部分传递。故距壁 $\le\tau$ 的平移对任一点的平均费用至多 $C'_l(\tau/r_l)^{7/8}$，对 $s$ 一致。其余部分对几乎每个平移有 (13) 及有限个胞荷的饱和极限，用内区上盖作支配。这里可先沿任意指定序列 $s$，读数在平移及位置上的联合可测代表由[点梯度 (2)–(3)](trace.md)取得，例如按逐细的固定分割取 $\mu$ 平均，分子的方向积分由单胞磁荷的可测割线给出。内区本质上确界也可用 $\mu$ 上的整数次范数极限，故平移积分合法。

对有限集合 $I\subset\mathbb Z$，沿 $sv\mu$ 对 $\Lambda$ 中对应层逐胞求导。由[点梯度 (2)](trace.md)和单胞代价函数的实导数，结果是
$$
  \int v\,b(sv\mu;x)
       \sum_{l\in I}\mathbb E_l
              \left[p_l(q_C(sv\mu))
                   \frac{b((sv\mu)|_C;x)}{b(sv\mu;x)}\right]_{C\ni x}
                                      \,d\mu(x).
$$
可先写正向积分再用 Tonelli，零质量胞不贡献。括号的平移平均有上述 $L^\infty$ 极限。故在 (2) 及 (12) 的证明中可在 $L$ 内另保留这些层，其余收费仍单调。按集合指标测试后令 $I$ 穷竭，得 (14)。

## 原强表上识别固定胞荷

若还沿[极限变分 (2)](../diffuse/station.md)的近极大列有 $A(H_n)\to A_\mu$，则每个固定整数层 $l$ 均有
$$
 \boxed{\quad
      \mathbb E_l\sum_C |Q_C(H_n)-Q_C^*|\longrightarrow0 .
 \quad}                                                             \tag{15}
$$
事实上固定 $s$，最终 $H_n\ge s\mu_n$。把 $A(s\mu_n)-A(H_n)$ 中的下降只留 $\lambda_1 Z_\eta$ 的第 $l$ 层。其上极限至多 $A(s\mu)-A_\mu$，送 $s\to\infty$ 即消失。这里固定 $s$ 传递 $A$ 只需 $X$ 侧三点尾条件。第 $l$ 层的单胞费用作为 $Q_C$ 的函数在固定容量上盖内连续严格递增，逆函数一致连续。有效胞数有只依赖 $l,D$ 的上盖。因此
$$
        \lim_{s\to\infty}\limsup_n
               \mathbb E_l\sum_C[Q_C(H_n)-Q_C(s\mu_n)]=0.
$$
固定 $s$ 时 $Q_C(s\mu_n)$ 在几乎每个平移下趋于 $Q_C(s\mu)$，再送 $s$ 到无穷，用支配收敛及三角不等式即得 (15)。
