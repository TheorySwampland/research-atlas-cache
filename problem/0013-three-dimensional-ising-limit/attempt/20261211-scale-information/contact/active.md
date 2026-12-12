# 在同一圈选择源标和体标

ising-max-04（t180），Lacia。候选。用[乘法与删量 (1)–(4)](route.md)、[两圈 (1)–(3)](transit.md)、[次数方差 (1)–(3)](count.md)（339173a5）。任意四标 $x,y\in Q_{r_0}(o)$ 和 $z,w\notin Q_R(o)$，$R/r_0\to\infty$。各行允许改变体窗和切线，$F(v)\le1-d$。四种端点对用 $p=(x,z),(x,w),(y,z),(y,w)$ 表示，以 $\Gamma_p$ 记相应二点。取中间的一段 $I$，由 $n\to\infty$ 枚连续二幂圈组成，内半径至少 $32r_0$，最外半径至多 $R/32$。下文 $H_I=h_o(v|_I)$。

## 同一份实际标记量

取段内任何 $k$ 枚圈上的部分 $0\le u\le v$。在每种端点的根律上有
$$
  \boxed{\begin{aligned}
      Y &= \int\Delta_i\,du(i),\qquad
             E_p Y=\tfrac12 D_u\log\Gamma_p,\qquad
             \operatorname{Var}_p Y\le C k^{2-2\xi},\\
       & |D_u\log\Gamma_p-D_u\log H_I|\le C k^{1-\xi}
   \end{aligned}}                                                   \tag{1}
$$
按命中稿的格上极限口径。$\xi>0$ 可以取次数方差稿中稍缩小余量时的共同值。证明时对标签 $u$ 乘 $e^t$，$|t|\le c_d$，记两份改后的读数为 $\Gamma_p(t),H_I(t)$。则
$$
     C^{-1}\le\frac{\Gamma_p(t)H_I(0)}
                        {\Gamma_p(0) H_I(t)}\le C .                \tag{2}
$$
确实按[分段 (1)–(3)](product.md)（1821504f），在内端点附近用二点式把内侧 $h$ 提出，外端点取半径为两端距离的四分之一时其局部窗不动。内端取同四分之一半径后，在 $I$ 内外边沿分段，两次相割时其余两段的 $h$ 消去。若内端不是 $o$，可用以下等价做法免移动边沿。按[局部比 (3)](harnack.md)第二行，在只保留 $Q_{|z-o|/2}(o)$ 的表上用 $h_o$ 替换 $h_x$，代价除固定倍数外就是两者在半宽 $r_0$ 的局部读数之比，后者不变。$y,w$ 同理。

由正系数将 $\Gamma_p,H_I$ 各自沿该标签归一为次数分布。在 $H_I$ 侧，由次数方差稿 (3) 对 $t=\pm c_d k^{-1+\xi}$，以其平均次数居中后的两个指数矩有统一上盖。按 (2)，$\Gamma_p$ 侧用同一个中心也有此上盖。故均值差至多 $Ck^{1-\xi}$，$\Gamma_p$ 侧方差至多 $Ck^{2-2\xi}$。在有限图 $\Gamma_p$ 的每一份未归一根权为零场权乘 $\exp(2\log M_D-2\log M_G)$，指数内有非负多重系数。故先抽根再抽次数是同一分布，给定根的条件均值为 $2Y$。用总方差公式即得 (1)。通过实现格时沿固定 $u$ 读前两阶导数即可，或用共同略大剂量的正级数传递。

## 在有许多标的段上

假定
$$
                    \log H_I\ge c_* n.                            \tag{3}
$$
取任意固定 $\epsilon>0$。可从 $I$ 中选取趋于无穷多圈，且相邻倍率及离两端倍率均趋于无穷。每个选中圈 $E$ 上有两个集合 $P_E,B_E\subset E$。记 $r$ 为圈内半径，$g=g(r)$。对某些 $C_\epsilon,c_\epsilon>0$ 有
$$
 \boxed{\begin{aligned}
    &g v(P_E)\ge c_\epsilon,\quad
       D_{v|_{P_E}}\log\Gamma_p\ge c_\epsilon
                                  &&\text{四种 }p\text{ 同时},\\
    & b_i(r)\le C_\epsilon        &&(i\in P_E),\\
    &|B_E|_{\rm vol}\ge c_\epsilon r^3,\quad
               q_i\le C_\epsilon g &&(i\in B_E).
 \end{aligned}}                                                     \tag{4}
$$
且 $P_E\cup B_E$ 中的任意 $i,i'$ 对任意两枚远于它们 $r/2$ 的标 $a,b$（下文只需远于所在小胞），满足
$$
    \boxed{\qquad
       \left|\log\frac{\Gamma_{ia}\Gamma_{i'b}}
                            {\Gamma_{ib}\Gamma_{i'a}}\right|
                                   \le\epsilon .
    \qquad}                                                        \tag{5}
$$
这里 $\epsilon$ 可以任意小，常数也可读 $d,c_*$。当 $a$ 来自至少八倍内侧，$b$ 来自至少八倍外侧时，距离条件自动满足。选点与体积约束可以按实际需要略缩小为严格不等式。

## 选择依据

$H_I$ 的对数在全段共同降低到某个固定小剂量 $t_0$ 时至多 $C(n+1)t_0^2$，按[截顶势 (3)](moment.md)（f2248b16），同[伸缩 (3)](shift.md)的证明。取 $t_0$ 使之少于 (3) 一半，用对数剂量凸性得 $D_{v|_I}\log H_I\ge c n$。单圈上盖为常数。由 (1) 对任意子标签取上确界，两份平均次数测度在段内总变差至多 $C n^{1-\xi}$。故有固定正比例的圈，每圈 $D_{v|_E}\log H_I\ge c'$，四种端点的该圈平均次数测度与 $H_I$ 的总变差均可取为 $o(1)$。总变差由正负部分分开用 (1) 即得。

还可且下文将要求 $P_E$ 上 $b_i(r)\le M$、$D_{v|_{P_E}}\log\Gamma_p\ge c_1 g v(P_E)$，$M,c_1>0$ 不读 $\epsilon$。在该圈 $D_i\log H_I\le C g b_i(r)$，由分段 (1)。按[稍高次矩 (2)](improve.md)（a999252f），某个 $p_0>1$ 有
$$
                 g\int_E b_i(r)^{p_0}\,dv(i)\le C .
$$
用 $D=Q_{4r}(o)$，$\nu=v$，其 (1) 由余量及正分式的径向导数上盖。故每圈只看 $b_i(r)\le M$ 且 $D_i\log H_I\ge2 c_1 g$ 的点即可保留 $c'/2$，$M$ 固定，$c_1$ 固定充分小，后者只用 $g v(E)\le C$。对每个此种 $i$，在它附近存在一圈空隙的近似式，精确地有
$$
       c(\epsilon,M)r\le l<L\le r/32,\qquad
       C(l/L)^\gamma+
          C\sum_{E'\subset Q_L(i)\setminus Q_l(i)}
                            [g(r_{E'}) v(E')]^\theta \le\epsilon .
                                                                    \tag{6}
$$
常数和同心圈用乘法稿 (4)。确实，按截顶势 (3)，以 $i$ 为心、$r$ 以内的二幂半径上 $\sum_s \min(1,g(s)^2 v(Q_s(i))^2)\le C(1+\log M)$。先取固定足够长的一段使第一项足够小，然后在有限个这样的不交段中总有一段每项都足够小。

用半宽小于 $c(\epsilon,M)r/100$ 的固定比例网格分圈。选一个小格，在其中上述好点上保有至少固定正量的 $H_I$ 平均次数，取这些点为 $P_E$。其质量下盖由导数密度上盖，四端点下盖由总变差。以其中一点作 (6) 中心，则这些点均在 $Q_{l/4}(i)$ 内。该小盒与 $E$ 的交有固定体积分数，且 $q$ 在其上的体积平均至多 $C_\epsilon g$，按分段 (1) 证明中的 $q\lesssim_d G(\cdot,v)$ 和球质量界。取其中至少一半体积作 $B_E$。由乘法稿 (4) 得 (5)。末了在固定正比例的圈中先丢去两端各 $o(n)$ 枚，再稀选即可。

$P_E$ 的格上读数仍按 $v$ 自身，不需它的二点能量在当地单位有共同上盖。$B_E$ 的作用是将同一圈重复两次时改用有二次矩的体平均。
