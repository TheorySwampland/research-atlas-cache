# 切线传递与第一枚强球

Lacia，ising-09。用[局部精确幂 (1)](power.md)、[切口估计 (1)–(2)](../packet/cut.md)、[点标远端系数 (4) 及其证明](../../20261211-ising-kac-fold/extremal/point.md)、[磁荷传递](../../20261211-scale-rigidity/capacity/continuum.md)和[逐点梯度代表](../polar/shell.md)。保留这些上游的候选状态。以下 $X$ 为任意实际切线，单位可乘固定正常数。用最大范数作球，$h$ 为非负有界紧支体密度。令
$$
 \begin{aligned}
    k(r)&=\sqrt{K_X(r)},\quad Q(h)=Q_X(h),\quad b(h;x)=DQ_X(h)(x),\\
    h_{x,s}&=h\mathbf1_{B_s(x)},\quad q_h(x,s)=k(s)Q(h_{x,s}),\\
    Y_R(h;x)&=\sup_{0<s\le R} q_h(x,s)^P b(h_{x,s};x),
                      \qquad 0<P<\infty .
 \end{aligned}
$$
$Y_R$ 是本页的函数，与另一枚实际切线 $Y$ 无关。允许 $R=\infty$。梯度用单标连续代表。球壁为零体积，故 $Y_R$ 也可按稠密半径取上确界。

## 两种局部式

存在仅依赖 $P$ 和上游常数的 $\epsilon_*>0,C$。若 $\sup_{x,s>0} q_h(x,s)\le\epsilon_*$，则
$$
 \boxed{\qquad
     Q(h)\le C\int h(x)[b(h;x)+Y_\infty(h;x)]^{1/3}\,dx .
 \qquad}                                                           \tag{1}
$$
特别 $Q(h)^3/|h|^2\le C^3(DQ(h)[h]+\int h Y_\infty)$，非零源时适用。

若仅 $\sup_{x,0<s\le4r} q_h(x,s)\le\epsilon_*$，则对任意 $z$ 有
$$
 \boxed{\qquad
     Q(h_{z,r})\le C\int_{B_{2r}(z)} h(x)
                     [b(h_{x,4r};x)+Y_{4r}(h;x)]^{1/3}\,dx .
 \qquad}                                                           \tag{2}
$$
不要求 $h_{z,r}$ 在自有支撑内继承原表的梯度上盖。上式以原表的球读数控制子球磁荷，代价只是把积分放大二倍。

## 原格逼近

取给出 $X$ 的格宽分母 $n\to\infty$，格胞场为 $u_n\sigma$，$u_n\asymp1/g(n)$，$g$ 在本节取原来的 $\sqrt G$。令 $h_i^{(n)}=u_n\int_{\mathrm{胞}_i}h$，站距下限取一。$\max h_i^{(n)}\le C_h n^{-3+\beta}\to0$，故 $p_i^{(n)}=\tanh h_i^{(n)}$ 与 $h_i^{(n)}$ 之比在正站上一致趋一，参数梯度与站场梯度亦如此。写 $Q^{\rm lat},b_i^{\rm lat}$ 表原格量。

若 $i_n/n\to x$，$s_n/n\to s\in(0,\infty)$，令 $w_n=h^{(n)}\mathbf1_{B_{s_n}(i_n)}$，则
$$
 \begin{aligned}
      u_n g(s_n)&\to k(s),\qquad Q^{\rm lat}(w_n)/u_n\to Q(h_{x,s}),\\
      b_{i_n}^{\rm lat}(w_n)&\to b(h_{x,s};x).                      \tag{3}
 \end{aligned}
$$
后两式也允许去掉球截断，或另加有限枚有收敛中心及正半径的球截断。第一式由[逐点磁矩](../../20261211-tangent-uniqueness/field/point-zero.md)。说明标记梯度的传递。令 $W_w=e^{\sigma(w)}/E e^{\sigma(w)}$，则
$$
 b_i^{\rm lat}(w)=\ell(\sigma_i W_w)-(\ell(W_w)/u_n)
                                                  E(u_n\sigma_i W_w).
$$
将各个未归一量按指数展开，$\ell$ 除以 $u_n$，每枚磁标各乘 $u_n$。互异点处的极限由[点标稿 (4) 的证明](../../20261211-ising-kac-fold/extremal/point.md)中的原始奇矩和零场逐点偶矩给出。每个积分槽上的球掩膜几乎处处收敛。逐项上盖是 Wick 配对，带一条远腿时可先去掉任一枚与远腿相配的磁标再对所有选择求和。格胞化后二点因子在固定有界域按 $C(|y-y'|+n^{-1})^{-2\beta}$ 上盖，紧支窗和给定支撑共用常数。若一端为移动的固定标记，则 $y'$ 换为 $i_n/n$。各槽只用一次，故取 $a>1$ 且 $2\beta a<3$ 时每一固定项有一致 $L^a$ 界。与移动标记相撞的零测集不影响极限。指数展开的 $m$ 阶积分项由 $C_h^{m+1}(m+2)!!/m!$ 上盖，可求和。分母至少为一。这样得到 (3)，并按对固定标记的积分识别为梯度代表。固定有界可测密度可直接用格胞积分，不要求逐站取密度值。

由 (3) 在正紧半径段上可用紧性处理移动的中心与半径。两端还需上盖。对任意站 $i$ 和格半径 $s_n\ge1$，写 $v=s_n/n$，有
$$
    g(s_n)Q^{\rm lat}(h^{(n)}\mathbf1_{B_{s_n}(i)})
       \le C_h
          \begin{cases}
             v^{3-\beta}, & v\le1,\\
             v^{-\alpha}, & v\ge1 .
          \end{cases}                                               \tag{4}
$$
确实 $Q^{\rm lat}$ 至多为站剂量和，前者以格胞并的体积估算，后者用总质量，再用滑动幂。常数 $C_h$ 只需对单个固定 $h$ 有限。连续量也有同一幂上盖。因此弱条件先取小于原格门槛的固定余量，即可保证最终所有格球同时服从原格弱条件。若有违反，按 (4) 将半径限在正紧段，中心也有界，再取收敛子列与 (3) 矛盾。

同样，对于任意 $i_n/n\to x$，原格 $y_{i_n}$ 的**上极限**至多为 $Y_\infty(h;x)$。在每个 $n$ 取逼近上确界的半径，极限正时由 (4) 和参数梯度至多一排除两端，再用 (3)。下极限用固定半径即得，故实际收敛。由此将[原格 (1)](power.md)除以 $u_n$，右侧逐胞改写为对 $h\,dx$ 的积分，利用统一有界的读数和有界收敛，得到 (1)。并有
$$
             \sum_i p_i^{(n)}x_i^{(n)}/u_n\to DQ(h)[h].
$$
在这些步骤中不除以任何连续梯度。

## 一次随机切边

在 (2) 的条件下固定 $R\in[r,2r]$，记 $A=B_R(z)$，$h'=h\mathbf1_A$。任意球半径 $s\le4r$ 时局部荷只降，半径更大时用 $Q(h')\le Q(h_{z,2r})$ 和滑动幂，故 $h'$ 满足 (1) 的条件。此处把 (2) 的门槛相对 (1) 预先再缩小固定倍。

给定 $x\in A$ 内部，令 $d=R-|x-z|>0$。对 $0<s\le4r$ 有
$$
                 b(h'_{x,s};x)
                    \le C(1\vee r/d)^{1/8} b(h_{x,s};x).            \tag{5}
$$
证明时只需截到 $h_{x,4r}$ 作大表。该表所有局部荷满足弱条件，半径 $4r$ 以上同样用支撑和滑动幂控制。格上对近似表用[删点上盖 (2)](../packet/cut.md)的截断版，中心为 $i_n$，半径为 $4rn$ 的取整，细表为半径 $sn$ 截断，离所删站的距离至少 $nd/2$ 对充分大 $n$ 成立。若中心格胞可能无源，可在计算大表时添上一枚趋零的正站剂量，细表仍不添，或取 $h\,dx$ 几乎处处的 $x$ 直接使用正站。截断版的外势假设由 $4r$ 以上的几何衰减和小门槛满足。将原格式先写成乘法式再按 (3) 取极限，即得 (5)。

$h'$ 支在 $B_{4r}(x)$，故 (5) 对 $s=4r$ 控制 $b(h';x)$。又 $s\le4r$ 时 $q_{h'}\le q_h$，$s>4r$ 时子表读数固定而 $k(s)\le C k(4r)$。因此
$$
         Y_\infty(h';x)\le C(1\vee r/d)^{1/8}Y_{4r}(h;x).
$$
对 $h'$ 用 (1) 后令 $R$ 在 $[r,2r]$ 上均匀。左边至少为 $Q(h_{z,r})$，右边每枚点上的 $1_{\{|x-z|<R\}}(1\vee r/d)^{1/24}$ 期望有常数上盖，即得 (2)。

## 第一枚强球

用[弱层 (2)](../polar/weak-scale.md)的 $B$、$r_j=B^{-j}$、$k_j=k(r_j)$、$P=p_+-1>2$ 和代价密度 $U(h;x)$。令 $q_j(x)=q_h(x,r_j)$，$b_j(x)=b(h_{x,r_j};x)$。存在充分小且固定的 $\eta_0>0$，使下述结论对 $0<\eta\le\eta_0$ 适用。设
$$
           \sup_{x,l>j} q_l(x)\le\eta .
$$
固定 $B$ 后，$s\le4r_j$ 的任意球可用半径 $r_l\le s$、$l>j$、$s/r_l\le4B$ 的有界个小球覆盖。由 GHS 次可加及滑动幂，有 $\sup_{x,s\le4r_j}q_h(x,s)\le C_B\eta$。也有 $\sup_x q_j(x)\le C_B\eta$。选 $\eta_0$ 小使 (2) 适用，且对所有 $l\ge j-1$ 可在[弱层 (2)](../polar/weak-scale.md)求和，即
$$
          q_l(x)^P b_{l+4}(x)\le C U(h;x)
                          \quad(l\ge j-1)\qquad h\,dx\text{ 几乎处处}.
$$
当 $0<s\le4r_j$，选 $r_{l+1}<s\le r_l$，则 $l\ge j-1$，$q_h(x,s)\le C_B q_l(x)$ 而 $b(h_{x,s};x)\le b_{l+4}(x)$，故 $Y_{4r_j}(h;x)\le C_B U(h;x)$。

若在 $z$ 处有 $a=q_j(z)>0$，则对 $x\in B_{2r_j}(z)$ 有 $q_{j-1}(x)\ge c_B a$，因为 $B_{r_j}(z)\subset B_{r_{j-1}}(x)$。所以 $b(h_{x,4r_j};x)\le b_{j+3}(x)\le C_B a^{-P}U(h;x)$。代回 (2)，同时可用每个梯度至多一，得
$$
 \boxed{\quad
   Q(h_{z,r_j})\le C\int_{B_{2r_j}(z)}
            h(x)\min\{1,a^{-P/3}U(h;x)^{1/3}\}\,dx .
 \quad}                                                            \tag{6}
$$
若 $a\ge\eta$ 即得到只依赖固定门槛的估计，弱于门槛时仍保留 $a$ 的幂。

以 $h=g/t$、$d\mu=g\,dx$ 代入，$U(h;\cdot)\le A t^3$ 的例外集记为 $W$。于是
$$
 \boxed{\quad
       a^{1+P/3}\le C_A k_j\mu(B_{2r_j}(z))+
                    C k_j \mu(W\cap B_{2r_j}(z))/t .
 \quad}                                                            \tag{7}
$$
只对出现 $a>0$ 的球乘 $a^{P/3}$，$a=0$ 时结论直接成立。$A$ 固定时常数与 $t$、$j$ 及单枚密度上盖无关。

现取[细尾 (5)–(7)](../polar/tail.md)中的有上限极大点逼近列。固定 $t$ 时由该稿 (6) 可取确定整数 $J(t)$，使所有 $l>J(t)$ 的 $q_l\le t^{-1}k_l\sup_x\mu(B_{r_l}(x))<\eta$，一致于该列。取 $t_n\downarrow0$ 时在每一列内再取足够远，使
$$
                       k_{J(t_n)}\mu_n(W_n)/t_n\longrightarrow0.
$$
这是先固定 $t$ 的梯度误差选择，允许任意慢增长的确定 $J(t)$。若从细至粗首个 $q_j\ge\eta$ 的层号趋于无穷，则 $j\le J(t_n)$，(7) 右边趋零，第一项用该稿 (6)，矛盾。故沿这一选取，所有足够细层有公共的弱门槛。对这些层再次用 (7)，在 $j\le J(t_n)$ 时给出随 $j$ 变细的统一小量。还可起初将 $J(t_n)$ 增大，使 $j>J(t_n)$ 时 $q_j\le t_n$。于是
$$
                \lim_{l\to\infty}\limsup_n
                     \sup_{x,j\ge l} q_{h_n}(x,r_j)=0 .             \tag{8}
$$
本页至此不排除第一枚强球位于有界层号的情形。仅有 (8) 还不控制无限多弱层上的平方和。
