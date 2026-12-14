# 二阶式的负部由一阶损失控制

任一实际切线，在球心 $a$、半径 $r$ 的紧参数窗内，内端 $F$ 为实二次单位读数，支在所有这些球内，离壁有统一正缓冲。$Q=Q(r,a)$ 是该读数的球面预测平方范数。用[记录矩 (1)–(5)](kcrowd.md)、[硬球二阶式 (2)–(4)](jsshape.md)、[全弦 (3)–(6)](ksbudget.md)、[未扰动硬球](ksraw.md)、[角测度 (1)](jsward.md)及各自所用候选前提。以下为纸面候选。

## 1　相对界

写 $M=-\partial_r Q$，$J=\nabla_a Q$（本篇 $M$ 不是质量）。有
$$
 \boxed{\begin{gathered}
     |J|\le M\le C,\qquad
     (\partial_r^2-\Delta_a-2r^{-1}\partial_r)Q
                     \ge -C M\log^\beta(B/M),\\
     \partial_r(M/r^2)+\operatorname{div}_a(J/r^2)
                     \le C (M/r^2)\log^\beta(B/M),
               \qquad \beta=3/2-p<1/2 .
 \end{gathered}}                                                   \tag{1}
$$
$1<p<\min(3/2,1+\kappa)$ 用[倾斜臂](kstilt.md)的余幂，$B$ 固定大于 $e\sup M$，零处右边取零。常数允许依赖紧窗和缓冲。二阶式本身已有有界密度，(1) 的新处是**负部必须随真实一阶损失一起小**。它可用于所有低扇区都保留的情形，不用假设非固定轨道有固定短端。

## 2　在同一概率空间里先消去删站的差别

格距 $h$。只用一格宽独立过渡，取[全弦稿第 2 节](ksbudget.md)中的 $H=0$，$P_i=P((|x_i-a|-r)/h)$，$b_i=P'((|x_i-a|-r)/h)/h$。格预测平方均值记 $q$。一阶式 $m=-\partial_r q=\sum_i b_i E p_i^2$，这里
$$
     p_i=\operatorname{Cov}(F,\sigma_i\mid\mathcal H_i)/
                     \sqrt{\operatorname{Var}(\sigma_i\mid\mathcal H_i)}
$$
用全部决定中只去掉 $i$ 所得的记录 $\mathcal H_i$。所有 $p_i$ 在同一完整样本上计算。对任意原格二次单位输入，按[近壁第 2 节](jsmicro.md)先取内部有界中间壁代表，条件均值不变，故可取 $|F|\le C$。令 $d$ 为物理弦长二幂档，$d\le |x_i-x_j|<2d$，先限 $d\le d_0$，用
$$
      A_i=A_i(\epsilon d/h;M_i)
$$
为去掉 $i$ 后的局部振幅，$\epsilon>0$ 固定充分小。取 $d\ge C_*h$ 使盒有余量。$A_i$ 不读 $j$ 的记录和决定。同样，$|p_i|\le C A_i$，因为给定小盒壁后站与内端分离。在 $d_0$ 尺度以固定多盒覆盖、用[单层 (1)](kshard.md)，即得 $m\le C$。

给定 $\mathcal H$ 为去掉 $i,j$ 后的记录，写 $\widehat p_i,\widehat p_j$ 为在它之下算的标准化协方差，$c$ 为两站条件相关系数。由两壁分离和[倾斜臂 (1)](kstilt.md)，
$$
     |c|\le C A_i A_j,\qquad
       A_i,A_j\le C(h/d)^p,\qquad 1-c^2\ge c_0>0.
$$
后一界由单站有限能。令 $E_*$ 为给定 $\mathcal H$ 后对遗漏的自旋与决定取平均。则
$$
      \widehat p_i^2\le C E_* p_i^2+C c^2\widehat p_j^2 .
$$
若 $j$ 不加回是直接的。若加回，将条件协方差按 $\sigma_j$ 分解，条件均值间的协方差除以 $\sigma_i$ 原条件标准差后恰为 $c\widehat p_j$，因为 $\sigma_j$ 二值。其余项用 Cauchy 和有限能。按两种概率平均即可，无需除以 $1-P_j$。

乘 $A_j^2$ 后与对调式相加，误差中 $A_j^2 c^2\le C A_j^4 A_i^2$。取 $C_*$ 充分大吸收，得到
$$
 \frac{2|c\widehat p_i\widehat p_j|}{1-c^2}
    \le C (A_j^2\widehat p_i^2+A_i^2\widehat p_j^2)
    \le C E_* (A_j^2 p_i^2+A_i^2 p_j^2).                           \tag{2}
$$
这一步将二站负项换回一阶式的**同一份**站读数。不能只把两个条件协方差各自换成振幅上盖。

## 3　按实际一阶费用截断行和

把活跃站按边长 $d/B_0$ 的小盒 $D$ 分组，$B_0$ 固定大。每盒只配对常数个 $E$ 盒，可能活跃的盒共 $O(d^{-2})$ 个。写
$$
      W_D=\sum_{i\in D} b_i p_i^2,\qquad
      S_D=\sum_{i\in D} b_i A_i^2,\qquad
      W_D\le C S_D,\qquad \sum_D E W_D=m .
$$
给定全部决定后由[记录矩 (5)](kcrowd.md)，去条件后仍有
$\|d S_D\|_k\le C k^\beta$。二阶式的交叉项取绝对值后，在该弦长档的总和 $N_d$ 按 (2) 至多
$$
   C d^2 \sum_{D,E} E W_D S_E
       \le C d K m+ C d^{-2}\exp(-cK^{1/\beta}),\qquad K\ge1 .     \tag{3}
$$
首项在 $d S_E\le K$ 上求和；其余用 $W_D\le C S_D$、两份四阶矩和尾概率开方。此处角权给 $C d^2$。大于 $d_0$ 的所有弦合为一档，用 $d_0$ 的振幅及固定覆盖，调常数同样成立。

若 $m>0$，取 $K=C_1\log^\beta(B/(dm))$，$d_0\le1$，$C_1$ 足够大，则 (3) 右侧至多 $C d m\log^\beta(B/(dm))$；$m=0$ 直接送 $K\to\infty$。求和后得 $C m\log^\beta(B/m)$。若只取 $d\le\delta$，有更小的 $C\delta m\log^\beta(B/(\delta m))$。

最后 $|x_i-x_j|<2C_*h$，按[全弦稿第 5 节](ksbudget.md)的有限邻点证明，$P'\le C\min(P,1-P)^{7/8}$ 即得 $O(h^{5/8})$，只用 $m\le C$。单站余项 $O(hm)$。舍弃双站两项正平方得
$$
      (\partial_r^2-\Delta_a-2r^{-1}\partial_r)q
                  \ge - C m\log^\beta(B/m)-C h^{5/8}.             \tag{4}
$$
没有要求正负项分别在不同揭示方案中有同一个极限。

## 4　穿过格极限

$q$ 受两张相差 $2h$ 的硬球夹逼，按[未扰动稿 (2)](ksraw.md)和预测收敛得到 $Q$。先用固定体窗的有界磁柱，$m$ 有界，故弱星收敛到 $M$。$x\mapsto x\log^\beta(B/x)$ 在所用区间递增且凹，对任意非负紧支测试，其积分在该极限下上半连续。可用有限个仿射上切线的逐点最小值由上逼近，或先作有限分割用 Jensen。因而 (4) 的方向正好给 (1)。$\nabla_a q$ 由同一组站量乘单位方向相加，得首个界。一般二次输入按固定缓冲内的柱逼近，用收缩性和同一弱星论证。点态可在共同内壁取代表，按所需的二次范数上盖整体除以常数。

式 (1) 在格极限控制了反向项。若只用有界密度上盖，或把右端换为 $CM^{1-\epsilon}$，下篇[球心锥的传播](kcone.md)中的零值结论均不能由同样积分推出。
