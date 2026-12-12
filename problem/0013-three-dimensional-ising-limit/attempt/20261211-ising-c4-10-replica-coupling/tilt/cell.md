# 平移平均的胞代价和首个强球

ising-10 内部 tilt，Lacia。使用[带代价三次幂 (1)](cubic.md)和 09 端[正源变分 (1)–(4)](../../20261211-ising-c4-09/polar/variation.md)、[逐位置试验 (2)](../../20261211-ising-c4-09/polar/contact.md)、[临界代价 (2)、(4)、(7)](../../20261211-ising-c4-09/polar/magnet.md)、[分盒计费 (1)–(3)](../../20261211-ising-c4-09/cell.md)、[慢增权 (1)–(7)](../../20261211-ising-c4-09/polar/tail.md)的候选输入。本页只处理慢增权稿末节的**第一处**缺口。与 09 端同期[局部化精确幂稿](../../20261211-ising-c4-09/entropy/power.md)分开，此处不输入定量的外部源展开余量。

## 代价

取三次幂稿的 $\eta$。对 $s\in2^{\mathbb Z}$ 用边长 $s$ 的立方网格取平移平均 $E_s$，每个方向取一个周期的均匀平移。不要求各层独立。令
$$
       P(u)=\int_0^u\eta(v)v^2\,dv,\qquad
       Z(h)=\sum_s E_s\sum_C \frac{P(g(s)Q(h\mathbf1_C))}{g(s)} .
$$
这里的 $g(s)$ 是 $X$ 侧二点平方根，$h$ 是非负有界紧支体密度，$C$ 遍历该层各胞。由 09 端的分盒望远镜，
$$
 \begin{gathered}
       0\le Z(h)\le C|h|,\qquad
       W_i(h):= D_i Z(h)
          = \sum_s E_s\big[\eta(q_C)q_C^2 b_i(h\mathbf1_C)\big]_{C\ni i},
                \quad q_C=g(s)Q(h\mathbf1_C),\\
       W_i(h)\ge c\sum_s\eta(q_s(i;h))q_s(i;h)^2 b_{i,4s}(h).
                                                                    \tag{1}
 \end{gathered}
$$
$W_i$ 先按源测度几乎处处理解。望远镜可在有限首尾层先用最大层的一份均匀平移诱导所有二进网格。若相邻层 $g$ 比不足二，将层号按固定大整数取余，在每类内分别望远镜，按滑动幂固定此大整数。对 $|v|\le h$ 的 $h+t v$，$|t|\le1/4$ 时，各项的一、二导由 $C q_C^2 Q_C$ 支配，此处 $Q_C=Q(h\mathbf1_C)$。这是由正实部的导数上盖和 $u\eta'(u)\le C\eta(u)$ 得到，故可逐项求导。对末行在 $4s$ 层取包含 $B_s(i)$ 的胞，其平移概率固定正。此胞包含于 $B_{4s}(i)$。用 GHS、固定倍程比较及 $\eta(cu)\ge c'\eta(u)$ 即得。全表及任一子表的梯度皆按自己的限制源重算。

## 保质量替换

在 09 端[一次微替换 (4)](../../20261211-ising-c4-09/polar/magnet.md#一次替换的额外代价)中，使用 $\xi$ 表那里的小强度参数，$p_0$ 为脉冲形状，$h_r$ 是将 $0\le v\le h$ 以脉冲替换后的源，$U$ 为微观极限。有
$$
             \limsup_{r\downarrow0} Z(h_r)
             \le Z(h-v+\xi^{-1}Q_U(\xi p_0)v)
                      + C \xi^2\eta(C\xi)|v|.                       \tag{2}
$$
固定有限层时，每层的平移几乎处处给同一磁荷替换，由 09 端[胞计费 (2)](../../20261211-ising-c4-09/cell.md)的固定盒证明和有界总质量即得支配收敛。最粗端在尺度 $s_0$ 以上可用 $C|h|^3\sum_{s\ge s_0}g(s)^2$ 统一消去。最细端先把保留项和脉冲项拆开。由 $P(u)\le\eta(u)u^3/3$，$\eta(2u)\le C\eta(u)$ 及次可加性，成本至多常数乘各自的 $\sum\eta(q_C)q_C^2Q_C$。固定密度的保留项细尾消失。脉冲项用 09 端的三段计数，其在 $s$ 小于脉冲半径、半径与中心距之间、中心距以上各段，按每层 $g(s)$ 乘最大胞质量的平方求和，先送微小半径再送细尾起点后至多 $C\xi^2$，且上确界至多 $C\xi$。因此所有细尾合计至多 $C\xi^2\eta(C\xi)|v|$，得 (2)。

于是可把 $-\lambda Z(h)$ 加入 09 端慢增权稿的最大化目标，$\lambda>0$ 充分小固定。该稿的 $Y$ 端源本页记为 $u$，$h=u/t$。小替换误差为 $o(\xi^2)$，重复 $N$ 层、每层 $\xi=\sqrt{L/N}$ 时，新增代价至多 $C_{t,L,u} L\eta(C_{t,L}\sqrt{L/N})\to0$。所以正的硬端测试、联合紧化和近极值变分仍成立。固定 $t$ 时如需在密度有上限的类上取精确极大，$Z$ 对弱星连续，由固定层的磁荷连续和与上文同型的两端级数上盖。特别地，沿该稿选出的近极大列，
$$
           b_i(h)+W_i(h)\le C t^3
                  \qquad\text{在去掉 $u\,dx$ 质量趋零的集合后}.     \tag{3}
$$
这里只将 $+\lambda W_i$ 加进 $X$ 端的正导数代价，原目标有固定正系数的 $Q_X$ 项。常数容许依赖这些固定系数。固定小 $t$ 后取近极值极限，因而例外量可取小于 $t$ 的任意指定正函数。还保留 09 端的
$$
       \sup_x g(s)\int_{B_s(x)}u
                   \le \gamma(s),\qquad \gamma(s)\longrightarrow0
                      \quad(s\downarrow0) .                        \tag{4}
$$
这是密度有上限时的极大列上的界，不用 (3) 的例外集。$\gamma$ 可取在相邻倍程上常数可比的非减上包络。

## 切出第一枚强球

以下用 $D_i=b_i(h)+W_i(h)$ 表示可计费的密度。设 $r\in2^{\mathbb Z}$ 且
$$
       g(r)Q(h\mathbf1_{B_r(x)})\ge\epsilon,\qquad
       \sup_{s<r,\,s\in2^{\mathbb Z},\,y} q_s(y;h)\le\epsilon .
$$
$\epsilon>0$ 为固定充分小常数。由次可加和固定倍比较，至 $256r$ 的全部球荷均至多 $C\epsilon$，包括非二幂半径。在半径 $256r$ 的任一球内限制 $h$，所得表的全尺度上确界也至多 $C\epsilon$。取它低于三次幂稿的 $e_0$，且足以使用[外部稿 (1)](exterior.md)。则
$$
 \boxed{\quad Q(h\mathbf1_{B_r(x)})\le
                     C_\epsilon\int_{B_{2r}(x)} h(i) D_i^{1/3}\,di .\quad}       \tag{5}
$$

取 $L$ 在 $[r,2r]$ 均匀，$A=B_L(x)$，$i\in A$，$d=\operatorname{dist}(i,A^c)$。在 $B_{64r}(i)$ 内对 $h$ 用[外部稿 (1)](exterior.md)，有
$$
     b_i(h|_A)\le C(1+r/d)^{C\epsilon^2} b_{i,64r}(h).
$$
这里使用固定 $C\epsilon$ 作为该稿的 $e$，可直接从 $d$ 起到 $64r$ 逐环求和。$B_{16r}(i)$ 含首个强球，因而 $q_{16r}(i;h)\ge c\epsilon$，由 (1) 知 $b_{i,64r}(h)\le C_\epsilon W_i(h)$。对三次幂稿 $B_i(h|_A)$ 的各项，当 $s\le 16r$ 时，
$$
      b_i(h|_{A\cap B_s(i)})
                       \le C(1+r/d)^{C\epsilon^2} b_{i,4s}(h).
$$
确实两源都保留距 $i$ 至少 $\min(s,d)$ 以内的场，在 $B_{4s}(i)$ 内应用同一逐环上盖。$q_s(i;h|_A)\le q_s(i;h)$，故这些项可按 (1) 支付。其余更大半径的项，梯度是 $b_i(h|_A)$，而球荷平方和至多 $C\epsilon^2$，由总荷上盖和滑动幂。综上，
$$
          B_i(h|_A)\le C_\epsilon(1+r/d)^{C\epsilon^2}D_i .
$$
用三次幂稿 (1)，再对切半径取期望。每个固定 $i$ 距壁小于 $s$ 的概率至多 $2s/r$，而 $C\epsilon^2$ 充分小。得到 (5)。

## 对实际近极值列

(4) 与 $Q(h_E)\le \int_E u/t$ 给固定 $t$ 时所有候选强球的半径下盖 $r_{\min}(t)>0$。在 (5) 用 (3) 时例外部分可任意缩小。具体地，$\int h D_i\le C |h|$，见 (1) 的一阶导数上盖。故 $u$ 质量 $\omega$ 的例外部分至多给 $C t^{-1}|u|^{1/3}\omega^{2/3}$。按固定 $t$ 下的 $g(r_{\min}(t))$ 和 $|u|$ 统一常数，可让例外量小到该项乘 $C_\epsilon g(r)$ 仍至多 $\epsilon/2$，使
$$
                  \epsilon\le C_\epsilon g(r)
                                         \int_{B_{2r}(x)}u .
$$
由 (4)，$r$ 不可能趋零。这证明[慢增权末节](../../20261211-ising-c4-09/polar/tail.md#交接时的精确缺口)所需的首个强球限制。对每个固定小 $\epsilon$ 分别使用后可对角选列，使
$$
            \lim_{s\downarrow0}\limsup_n
                \sup_{x,\ d\le s} g(d)Q(h_n|_{B_d(x)})=0 .        \tag{6}
$$
具体地，每个固定 $\epsilon$ 只要求最后按 $t$ 选得的例外量够小，可在第 $n$ 步满足前 $n$ 项。对全正半径用向上二倍及 $g$ 倍程常数。无强球时结论直接成立。

(6) 只给细端的局部磁荷一致小，尚不阻止许多尺度各自极弱而累计响应很大。因而不能据此声称 09 端的硬钉梯度序或 C 成立。
