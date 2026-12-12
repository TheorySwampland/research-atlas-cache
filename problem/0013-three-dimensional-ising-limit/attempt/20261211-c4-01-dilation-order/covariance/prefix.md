# 任意形状的倒根前缀与严格次线性排名损失

Lacia，`ising-c4-01`。候选。使用[全排名变分式 (11)](../rank/count.md)、[三点能量与首根 (1)](../../20261211-ising-c4-09/limit.md)及[二分幂和](../terminal/power.md)的盒方法。这里在连续磁切线上取**任意非零非负有界紧支体窗** $f$，其上界、支撑及各自方差都不限制。平面版若采用同样的平面输入也成立。不能对固定格距上任意高的排名照搬。

## 结论

取维数 $d=3$，或平面 $d=2$。记 $g(r)$ 为给定切线二点的正平方根，$F=\lambda_1$，$\lambda_j$ 为正特征根倒数，按重数非增。取[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的
$$
  c(r/R)^\beta\le g(R)/g(r)\le C(r/R)^\alpha\quad(0<r\le R),
       \qquad 1/2<\alpha\le\beta<3/4 .
$$
置 $\gamma=1-\alpha/d$、$q=1/\gamma>1$。则
$$
       \boxed{\quad
           \lambda_j(f)\le C(k/j)^\gamma\lambda_k(f)
                             \qquad(1\le j\le k).
       \quad}                                                       \tag{1}
$$
常数与切线、正常数单位及所用排名无关。对 $1\le p<q$，
$$
           \sum_{j\le k}\lambda_j(f)^p
                              \le C_p k\lambda_k(f)^p.             \tag{2}
$$
若 $k(f)=\#\{j:\lambda_j(f)\ge1\}$，则
$$
     k(a f)\le C a^q k(f)\quad(0<a\le1),\qquad
     \sum_{\lambda_j(f)>H}\lambda_j(f)\le C H^{1-q} k(f)
                                   \quad(H\ge1).                   \tag{3}
$$
(2) 直接求和。(3) 第一式在 $k(af)>0$ 时用 (1) 比较 $k(af)$ 与 $k(f)+1$，后一项倒根严格小于一，且 $k(f)+1\le2k(f)$。再按层积分即得第二式。对固定格距的一站窗，倒根只按 $1/j$ 衰减，所以 (1) 与 (3) 需要连续源能继续分出更小的空间尺度。

## 先控制能切出的份数

令 $P(f)$ 表能在 $f$ 中分出的正子窗 $h_i$ 的最大个数，其中 $F(h_i)\ge1$、$\sum_i h_i\le f$。子窗可测，不要求不交。按[全排名稿 (11)](../rank/count.md)此数有限，相同的变分式可用于有界紧支可测窗。一种说明是将任一固定可测窗和各子窗同时正磨光。反向对磨光窗的子窗取弱星极限，二点能量由共同紧支与共同上盖的近对角控制连续，详见该稿 (12) 后的证明。目标是
$$
            F(f)\le C P(f)^\gamma\qquad(F(f)\ge1).                \tag{4}
$$

固定一套嵌套二分格，使一枚大立方包含整个支撑。记 $b_Q=g(\operatorname{side}Q) f(Q)$，$f(Q)$ 为质量。选模型常数 $B\ge1$ 充分大，对 $s\ge1$ 写
$$
                  \mathcal B_s=\{Q:b_Q\ge Bs\}.
$$
每族有限，零端用 $\|f\|_\infty$ 及 $d>\beta$，无穷端用总质量。按[二分幂和稿反向分摊](../terminal/power.md)，
$$
         \sum_{Q\in\mathcal B_1} b_Q
                    \le C B\#\mathcal B_1\le C' P(f).             \tag{5}
$$
为使阈值清楚，令 $D_Q$ 为 $Q$ 去掉所有属于 $\mathcal B_1$ 的真子盒，置 $d_Q=g(\operatorname{side}Q) f(D_Q)$。每个 $D_Q$ 只落在不属此族的直接孩子中，所以 $d_Q\le C B$。各 $D_Q$ 不交，且沿祖先求和用 $\alpha>0$ 得 $\sum b_Q\le C\sum d_Q$，两边均对本族求和。故 $\sum_{d_Q\ge c B} d_Q\ge c' B\#\mathcal B_1$。对这些剩余块，按三点能量的整块下盖 $F(f\mathbf1_{D_Q})\ge c''d_Q$，$B$ 足够大时每块至少能给一份。证明 (5)。

现在对 $Q\in\mathcal B_s$ 下钻固定的 $l$ 层。若第 $l$ 层后代 $R$ 不属 $\mathcal B_1$，则
$$
              g(\operatorname{side}Q)f(R)\le C B 2^{-\alpha l}.
$$
这类后代最多 $2^{dl}$ 枚。对充分大的 $s$，选最大非负整数 $l$ 使 $C 2^{(d-\alpha)l}\le s/2$。余下后代至少保留 $b_Q/2$ 的原单位质量，换成各自的 $b_R$ 单位后合计至少 $c B s 2^{\alpha l}\ge c' B s^q$。不同 $Q$ 所指派的第 $l$ 层后代作为**带层的立方体**不会重复，因为每枚后代只有一个上推 $l$ 层的祖先。对所有 $Q$ 求和套用 (5)，小 $s$ 直接用 (5)，得到
$$
                     \#\mathcal B_s\le C P(f) s^{-q}
                                            \qquad(s\ge1).        \tag{6}
$$
尤其 $\max b_Q\le C P(f)^\gamma$，并且
$$
                  \sum_{b_Q\ge B} b_Q^3\le C P(f)^{3\gamma}.      \tag{7}
$$
后一式从 $B$ 到 $C P(f)^\gamma$ 按层积分，因 $q<3$。

## 小盒内已失去首根时停止计费

取任意 $0\le h\le f$，质量 $m>0$。按[二分幂和稿 (2)](../terminal/power.md)的三点直径分层，其三次能量由下式常数倍上盖，
$$
                     \sum_Q g(\operatorname{side}Q)^2 h(Q)^3 .
$$
直径属于某层的三点至多落在该层有界多个邻盒中，用质量立方和控制。反向，固定一枚上层盒后，其全部后代包括自身的上述和由盒内三点能量的常数倍上盖。因为每个三元组只向含住它的各层祖先付费，用滑动幂形成几何和。

对 $F(f\mathbf1_Q)<1$ 的极大盒，依次把其整棵子树归并。极大盒存在且不交，因为含全部支撑的一枚盒及其祖先都有首根倒数至少一。每棵树按反向控制和三点能量定理至多付 $C h(Q)$，所有已归并项总计至多 $C m$。余下的盒均有 $F(f\mathbf1_Q)\ge1$，故每层最多 $P=P(f)$ 枚。固定边长 $r$ 一层，令 $a=g(r)m$。该层代价除以 $m$ 后至多
$$
    \frac{\sum_{Q\text{ 余下}}(g(r)h(Q))^3}{a}
                  \le C\min\{a^2,\ P^{3\gamma}/a\}.
$$
第一界用总质量，第二界对 $b_Q\ge B$ 用 (7)，其余只用每层最多 $P$ 枚和 $3\gamma>1$。在 $a\asymp P^\gamma$ 两侧按滑动幂求和，共得 $C P^{2\gamma}$。取 $h$ 的上确界并用三点能量上盖即得 (4)。

## 从首根到任意前缀

由[全排名变分式 (11)](../rank/count.md)，可取 $j$ 枚子窗，和至多 $f$，各自 $F(h_i)\ge c\lambda_j(f)$。令 $l=\lceil k/j\rceil$、$v=c'\lambda_j(f)l^{-\gamma}$，其中 $c'>0$ 足够小。由 (4) 用于 $h_i/v$，每份至少能给 $l$ 份首根倒数 $\ge v$ 的子窗。共可得 $k$ 份，故同一变分式的下盖给 $\lambda_k(f)\ge v/2$。这证明 (1)。
